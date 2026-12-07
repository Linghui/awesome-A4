#!/usr/bin/env python3
"""
Cross-platform multilingual build pipeline for awesome-A4.

Supports two item types under printables/<category>/<slug>/:
  1. Universal / single-edition item:
       meta.json + source.html -> printable.pdf + preview.png
  2. Multilingual item:
       meta.json + render.py + translations/<lang>.json
       -> runs render.py to produce editions/<lang>/source.html
       -> renders editions/<lang>/printable.pdf + editions/<lang>/preview.png
       -> copies primary edition preview to preview.png

Validates exact A4 dimensions (210x297mm / 297x210mm) and expected page counts
on both macOS (PDFKit) and Linux (pdfinfo + pdftoppm in GitHub Actions cloud).
"""

import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageDraw
try:
    from pypdf import PdfReader, PdfWriter
except ImportError:
    PdfReader = None
    PdfWriter = None
from build_discovery import build_discovery
from build_contribute import build as build_contributor_pages
from contributor_credits import FIELD as PUBLIC_CREDIT_FIELD, load_public_credits
from check_language_parity import check_language_parity
from check_content_intake import check_content_intake
from readme_i18n import README_FILES, generate_readme_for_lang

ROOT = Path(os.environ.get("AWESOME_A4_ROOT", Path(__file__).resolve().parent.parent)).resolve()
PRINTABLES_DIR = ROOT / "printables"
SCRIPTS_DIR = Path(__file__).resolve().parent
DOCS_DIR = ROOT / "docs"
CATEGORIES_FILE = SCRIPTS_DIR / "categories.json"

LANG_META = {
    "universal": {"label": "Universal / 通用图解", "short": "Universal", "native": "Universal"},
    "en": {"label": "English", "short": "EN", "native": "English"},
    "fr": {"label": "Français (French)", "short": "FR", "native": "Français"},
    "sw": {"label": "Kiswahili (Swahili)", "short": "SW", "native": "Kiswahili"},
    "es": {"label": "Español (Spanish)", "short": "ES", "native": "Español"},
    "zh": {"label": "中文 (Chinese)", "short": "中文", "native": "中文"},
    "pt": {"label": "Português", "short": "PT", "native": "Português"},
    "ar": {"label": "العربية (Arabic)", "short": "AR", "native": "العربية"},
}

LANG_ORDER = ["en", "fr", "sw", "es", "zh", "pt", "ar", "universal"]

CHROME_CANDIDATES = [
    os.environ.get("CHROME_BIN", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    shutil.which("google-chrome") or "",
    shutil.which("google-chrome-stable") or "",
    shutil.which("chromium") or "",
    shutil.which("chromium-browser") or "",
]


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if c and Path(c).exists():
            return c
    raise RuntimeError("Could not find Chrome/Chromium binary for PDF rendering.")


def compile_swift_renderer(tmp_dir: Path) -> Optional[Path]:
    swift_src = SCRIPTS_DIR / "render_pdf.swift"
    if sys.platform != "darwin" or not shutil.which("swiftc") or not swift_src.exists():
        return None
    bin_path = tmp_dir / "render_pdf"
    cmds = [
        ["arch", "-arm64", "swiftc", "-O", str(swift_src), "-o", str(bin_path)],
        ["swiftc", "-O", str(swift_src), "-o", str(bin_path)],
    ]
    for cmd in cmds:
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and bin_path.exists():
            return bin_path
    print(f"[warn] swiftc failed: {res.stderr}", file=sys.stderr)
    return None


def render_html_to_pdf(chrome: str, html_path: Path, pdf_path: Path, profile_dir: Optional[Path] = None) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
    ]
    if profile_dir:
        cmd.append(f"--user-data-dir={profile_dir}")
    cmd.append(html_path.resolve().as_uri())
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size == 0:
        raise RuntimeError(f"Chrome PDF export failed for {html_path}:\n{res.stderr}")


def optimize_pdf_lossless(pdf_path: Path, tmp_dir: Path) -> None:
    """Losslessly compress PDF to minimize mobile data usage while keeping 100% crisp vector quality."""
    best_path = pdf_path
    uid = uuid.uuid4().hex[:10]

    if PdfReader and PdfWriter:
        py_out = tmp_dir / f"py_{uid}.pdf"
        try:
            reader = PdfReader(str(pdf_path))
            writer = PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
            for page in writer.pages:
                page.compress_content_streams(level=9)
            writer.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
            writer.add_metadata({"/Producer": "awesome-A4"})
            with open(py_out, "wb") as f:
                writer.write(f)
            if py_out.exists() and 0 < py_out.stat().st_size < best_path.stat().st_size:
                best_path = py_out
        except Exception as e:
            print(f"[warn] pypdf compression skipped for {pdf_path}: {e}", file=sys.stderr)

    qpdf = shutil.which("qpdf")
    if qpdf:
        q_out = tmp_dir / f"qpdf_{uid}.pdf"
        res = subprocess.run(
            [
                qpdf,
                "--object-streams=generate",
                "--compress-streams=y",
                "--recompress-flate",
                "--compression-level=9",
                "--remove-unreferenced-resources=yes",
                str(best_path),
                str(q_out),
            ],
            capture_output=True,
            text=True,
        )
        if res.returncode in (0, 3) and q_out.exists() and 0 < q_out.stat().st_size < best_path.stat().st_size:
            best_path = q_out

    if best_path != pdf_path:
        shutil.copyfile(best_path, pdf_path)


def inspect_pdf_linux(pdf_path: Path) -> Tuple[int, List[Tuple[float, float]]]:
    if not shutil.which("pdfinfo"):
        return 0, []
    res = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True)
    if res.returncode != 0:
        return 0, []
    pages = 0
    sizes: List[Tuple[float, float]] = []
    for line in res.stdout.splitlines():
        if line.startswith("Pages:"):
            pages = int(line.split(":")[1].strip())
        elif line.startswith("Page size:"):
            m = re.search(r"([\d.]+)\s*x\s*([\d.]+)\s*pts", line)
            if m:
                w_mm = float(m.group(1)) * 25.4 / 72.0
                h_mm = float(m.group(2)) * 25.4 / 72.0
                sizes.append((w_mm, h_mm))
    if pages and len(sizes) == 1:
        sizes = sizes * pages
    return pages, sizes


def render_pdf_pages(
    swift_bin: Optional[Path], pdf_path: Path, out_dir: Path, dpi: int = 135
) -> Tuple[int, List[Tuple[float, float]], List[Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    if swift_bin:
        res = subprocess.run(
            [str(swift_bin), str(pdf_path), str(out_dir), str(dpi)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"PDFKit render failed for {pdf_path}:\n{res.stderr}")
        pages = 0
        sizes: List[Tuple[float, float]] = []
        for line in res.stdout.splitlines():
            if line.startswith("PAGES:"):
                pages = int(line.split(":")[1].strip())
            elif line.startswith("PAGE:"):
                dims = line.split(":")[2].strip()
                w, h = dims.split("x")
                sizes.append((float(w), float(h)))
        pngs = sorted(out_dir.glob("page_*.png"), key=lambda p: int(p.stem.split("_")[1]))
        return pages, sizes, pngs

    if shutil.which("pdftoppm"):
        subprocess.run(
            ["pdftoppm", "-png", "-r", str(dpi), str(pdf_path), str(out_dir / "page")],
            check=True,
            capture_output=True,
        )
        pngs = sorted(out_dir.glob("page-*.png"))
        pages, sizes = inspect_pdf_linux(pdf_path)
        return (pages or len(pngs)), sizes, pngs

    out_png = out_dir / "page_1.png"
    subprocess.run(
        ["sips", "-s", "format", "png", "-Z", "1200", str(pdf_path), "--out", str(out_png)],
        check=True,
        capture_output=True,
    )
    return 1, [], [out_png]


def make_framed_preview(page_pngs: List[Path], out_preview: Path) -> None:
    if not page_pngs:
        raise RuntimeError("No page PNGs to compose preview.")
    shown = page_pngs[:2]
    imgs = [Image.open(p).convert("RGB") for p in shown]

    target_h = 520 if len(imgs) == 1 else 335
    resized = []
    for im in imgs:
        scale = target_h / im.height
        nw = int(round(im.width * scale))
        resized.append(im.resize((nw, target_h), Image.Resampling.LANCZOS))

    pad = 24
    gap = 20
    total_w = sum(i.width for i in resized) + pad * 2 + gap * (len(resized) - 1)
    total_h = target_h + pad * 2

    canvas = Image.new("RGB", (total_w, total_h), (242, 243, 246))
    draw = ImageDraw.Draw(canvas)

    x = pad
    for im in resized:
        draw.rectangle(
            [x + 4, pad + 5, x + im.width + 4, pad + im.height + 5],
            fill=(216, 219, 226),
        )
        canvas.paste(im, (x, pad))
        draw.rectangle(
            [x, pad, x + im.width - 1, pad + im.height - 1],
            outline=(192, 196, 204),
            width=1,
        )
        x += im.width + gap

    out_preview.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("L").quantize(colors=32).save(out_preview, "PNG", optimize=True)


def validate_a4(label: str, meta: Dict, actual_pages: int, sizes: List[Tuple[float, float]]) -> None:
    expected_pages = int(meta["pages"])
    if actual_pages != expected_pages:
        raise ValueError(
            f"[{label}] Page count mismatch: expected {expected_pages}, got {actual_pages}. "
            f"Check CSS height/margins for unintended overflow!"
        )
    orientation = meta.get("orientation", "portrait")
    exp_w, exp_h = (210.0, 297.0) if orientation == "portrait" else (297.0, 210.0)
    for idx, (w, h) in enumerate(sizes, start=1):
        if abs(w - exp_w) > 2.0 or abs(h - exp_h) > 2.0:
            raise ValueError(
                f"[{label}] Page {idx} size mismatch: expected {exp_w}x{exp_h}mm ({orientation}), "
                f"got {w:.1f}x{h:.1f}mm."
            )


def sort_langs(langs: List[str]) -> List[str]:
    return sorted(langs, key=lambda l: (LANG_ORDER.index(l) if l in LANG_ORDER else 99, l))


def generate_readme(categories: List[Dict], items: List[Dict]) -> str:
    by_cat: Dict[str, List[Dict]] = {c["id"]: [] for c in categories}
    for it in items:
        by_cat.setdefault(it["category"], []).append(it)

    total_items = len(items)
    total_pdfs = sum(len(i["editions"]) for i in items)
    all_langs = sort_langs(
        sorted({lang for it in items for lang in it["editions"].keys() if lang != "universal"})
    )

    lines = [
        '<div align="center">',
        "",
        "# 📄 awesome-A4",
        "",
        "**Free, Open-Source, Multilingual, Ink-Saving A4 Printables for Everyone on Earth**  ",
        "**免费、开源、多语言、黑白省墨的 A4 可打印内容合集——用几分钱的一张纸，把知识与快乐带到世界每个角落**",
        "",
        f"![Titles](https://img.shields.io/badge/Titles-{total_items}-111111?style=flat-square) "
        f"![A4 PDFs](https://img.shields.io/badge/Multilingual%20PDFs-{total_pdfs}-2563eb?style=flat-square) "
        f"![Languages](https://img.shields.io/badge/Languages-{'%20%C2%B7%20'.join(l.upper() for l in all_langs)}-059669?style=flat-square) "
        f"![License](https://img.shields.io/badge/Content-CC0%20Public%20Domain-16a34a?style=flat-square) "
        f"![Cloud Auto](https://img.shields.io/badge/Cloud%20Auto--Update-GitHub%20Actions-7c3aed?style=flat-square)",
        "",
        "[🌐 Interactive Web Gallery / 网页浏览与一键打印](https://linghui.github.io/awesome-A4/) · "
        "[📋 Roadmap / 持续更新选题池](BACKLOG.md) · "
        "[🤝 Contributing & Translations / 参与贡献与翻译](CONTRIBUTING.md)",
        "",
        "</div>",
        "",
        "---",
        "",
        "## 🌍 Mission / 项目初心",
        "",
        "**用一张纸，把知识和快乐分享给更多人。**",
        "",
        "把学到的、好玩的、会做的，做成免费的 A4 打印页。印出来，不用电、不用网，也能递给下一个人。",
        "",
        "**Share knowledge and joy, one sheet at a time.**",
        "",
        "Turn what we know, make and enjoy into free A4 printables. Once printed, they can be passed from hand to hand with no power or internet.",
        "",
        "[贡献作品、翻译或试印 / Contribute, translate, or test-print](CONTRIBUTING.md)",
        "",
        "- **🗣️ Native Multilingual Editions / 原生多语言版本**：凡涉及文字的内容，均通过结构化翻译模板独立生成清晰的单语 A4 PDF——首批即支持 **English (`EN`)、Français (`FR`)、Kiswahili (`SW`)、Español (`ES`)、中文 (`ZH`)、Português (`PT`)、العربية (`AR`)**，并开放社区一键新增更多语种！",
        "- **🖤 Ink-Saving & B&W First / 黑白省墨优先**：专为最便宜的普通黑白打印机优化，线条清晰、高对比度、无大面积色块。",
        "- **☁️ Cloud-Native Continuous Updates / 云端持续自动运行**：通过 GitHub Actions 云端流水线持续生成新内容、构建多语言 PDF 并自动部署网页画廊，不依赖个人电脑。",
        "- **🕊️ 100% Free Forever / 永久免费可商用**：全部原创内容采用 `CC0 1.0` 公有领域奉献协议，学校、公益组织、家庭与图书馆可无限量免费印刷与分发。",
        "",
        "---",
        "",
        "## 📚 Category Index / 8 大内容分类",
        "",
        "| # | Category / 分类 | Titles | PDFs | Focus / 内容方向 |",
        "| :-: | :--- | :-: | :-: | :--- |",
    ]

    for idx, c in enumerate(categories, start=1):
        cat_items = by_cat.get(c["id"], [])
        pdf_cnt = sum(len(i["editions"]) for i in cat_items)
        lines.append(
            f"| {idx:02d} | {c['emoji']} [**{c['name_zh']}** · {c['name_en']}](#{c['id']}) | **{len(cat_items)}** | {pdf_cnt} | {c['desc_zh']}<br>_{c['desc_en']}_ |"
        )

    lines.append("")
    lines.append("---")
    lines.append("")

    tools_map = {
        "none": "无需工具 / None",
        "scissors": "剪刀 / Scissors",
        "pen": "笔 / Pen",
        "colored-pencils": "彩笔 / Pencils",
        "ruler": "直尺 / Ruler",
    }

    for c in categories:
        cat_items = by_cat.get(c["id"], [])
        lines.append(f'<a id="{c["id"]}"></a>')
        lines.append(f"## {c['emoji']} {c['name_zh']} / {c['name_en']}")
        lines.append("")
        lines.append(f"> {c['desc_zh']}  ")
        lines.append(f"> _{c['desc_en']}_")
        lines.append("")

        if not cat_items:
            lines.append("_Coming soon — see [BACKLOG.md](BACKLOG.md)!_")
            lines.append("")
            continue

        lines.append("| Preview / 预览 | Printable / 作品详情 | Spec / 规格 | Download A4 PDFs / 多语言下载 |")
        lines.append("| :---: | :--- | :--- | :--- |")

        for it in cat_items:
            editions = it["editions"]
            primary_lang = it["default_edition"]
            primary_pdf = editions[primary_lang]["pdf"]
            img_rel = it["preview"]

            tools_txt = ", ".join(tools_map.get(t, t) for t in it.get("tools_needed", ["none"]))
            orient_txt = "竖版 Portrait" if it["orientation"] == "portrait" else "横版 Landscape"
            spec_cell = (
                f"**{it['pages']} 页 A4**<br>"
                f"{orient_txt}<br>"
                f"工具: {tools_txt}<br>"
                f"协议: `{it['license']}`"
            )
            detail_cell = (
                f"**{it['title_zh']}**<br>"
                f"*{it['title_en']}*<br><br>"
                f"{it['summary_zh']}<br>"
                f"<sub>{it['summary_en']}</sub><br>"
                f"<sub>🖨️ {it['instructions_zh']}</sub>"
            )

            dl_links = []
            for lang in sort_langs(list(editions.keys())):
                ed = editions[lang]
                short = LANG_META.get(lang, {}).get("native", lang.upper())
                dl_links.append(f"[**📄 {short}**](https://linghui.github.io/awesome-A4/{ed['pdf']})")
            files_cell = "<br>".join(dl_links)

            lines.append(
                f'| <a href="https://linghui.github.io/awesome-A4/{primary_pdf}"><img src="https://linghui.github.io/awesome-A4/{img_rel}" width="175" alt="{it["title_en"]}" /></a> '
                f"| {detail_cell} | {spec_cell} | {files_cell} |"
            )

        lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## 🖨️ Printing Tips / 通用打印指南",
            "",
            "1. **Actual Size (100% Scale)**：打印纸飞机、1:1 打印尺/量角器、一纸八页口袋书时，请选择 **100% 实际大小**（关闭缩放）。",
            "2. **US Letter Users**：北美 Letter 纸张用户除 1:1 尺子外，选择 **Fit to Page（适应页面）** 即可完美打印。",
            "3. **Ultra-Low-Cost Distribution**：所有页面均可使用最普通的 `70g` 复印纸黑白单面打印，成本最低仅需几分钱。",
            "",
            "---",
            "",
            "## ☁️ Cloud Automation & Adding Languages / 云端自动运行与新增语种",
            "",
            "- **GitHub Actions Cloud CI** (`.github/workflows/build-and-deploy.yml`)：任何新提交或翻译 PR 都会在云端自动渲染高清 A4 PDF、校验版面并更新 GitHub Pages。",
            "- **Scheduled Cloud Content Generator** (`.github/workflows/cloud-weekly-pack.yml`)：每周在 GitHub 云端自动生成全新的可解数学练习、数独/迷宫互动纸笔游戏包（7 种语言），无需依赖个人电脑开机！",
            "- **Add a New Language in 2 Minutes**：在任意多语言作品的 `translations/` 目录下新增一个 JSON 文件（如 `ha.json` 豪萨语、`am.json` 阿姆哈拉语、`pt.json` 葡萄牙语、`hi.json` 印地语），提交 PR 后云端会自动编译出对应的 A4 PDF！",
            "",
            "---",
            "",
            '<div align="center"><sub>Made with ❤️ for learners, children, and communities worldwide · Content CC0 1.0 · Code MIT</sub></div>',
            "",
        ]
    )

    return "\n".join(lines)


def build_item(
    item_dir: Path,
    chrome: str,
    swift_bin: Optional[Path],
    tmp_dir: Path,
    should_render: bool,
) -> Dict:
    meta = json.loads((item_dir / "meta.json").read_text(encoding="utf-8"))
    item_id = meta["id"]
    rel_path = item_dir.relative_to(ROOT).as_posix()

    render_py = item_dir / "render.py"
    editions_data: Dict[str, Dict] = {}

    if render_py.exists():
        # Multilingual edition-based printable
        editions_dir = item_dir / "editions"
        trans_dir = item_dir / "translations"
        expected_langs = {p.stem for p in trans_dir.glob("*.json")} if trans_dir.exists() else set()
        existing_langs = {d.name for d in editions_dir.iterdir() if d.is_dir() and (d / "source.html").exists()} if editions_dir.exists() else set()
        need_render_py = should_render or (not editions_dir.exists()) or bool(expected_langs - existing_langs)
        if need_render_py:
            print(f"-> Generating HTML editions for {rel_path} ...")
            res = subprocess.run(
                [sys.executable, str(render_py)],
                cwd=str(item_dir),
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                raise RuntimeError(f"render.py failed for {rel_path}:\n{res.stderr}\n{res.stdout}")

        lang_dirs = [d for d in editions_dir.iterdir() if d.is_dir() and (d / "source.html").exists()]
        if not lang_dirs:
            raise RuntimeError(f"No edition source.html generated in {editions_dir}")

        sorted_lang_dirs = sorted(
            lang_dirs,
            key=lambda d: (LANG_ORDER.index(d.name) if d.name in LANG_ORDER else 99, d.name),
        )

        def build_one_edition(lang_dir: Path) -> Tuple[str, Dict]:
            lang = lang_dir.name
            html_path = lang_dir / "source.html"
            pdf_path = lang_dir / "printable.pdf"
            preview_path = lang_dir / "preview.png"

            if should_render or not pdf_path.exists() or not preview_path.exists():
                prof = tmp_dir / f"prof_{item_id}_{lang}"
                render_html_to_pdf(chrome, html_path, pdf_path, profile_dir=prof)
                optimize_pdf_lossless(pdf_path, tmp_dir)
                page_tmp = tmp_dir / f"{item_id}_{lang}"
                actual_pages, sizes, pngs = render_pdf_pages(swift_bin, pdf_path, page_tmp, dpi=135)
                validate_a4(f"{item_id}/{lang}", meta, actual_pages, sizes)
                make_framed_preview(pngs, preview_path)

            return lang, {
                "lang": lang,
                "label": LANG_META.get(lang, {}).get("native", lang.upper()),
                "pdf": f"{rel_path}/editions/{lang}/printable.pdf",
                "html": f"{rel_path}/editions/{lang}/source.html",
                "preview": f"{rel_path}/editions/{lang}/preview.png",
                "pdf_kb": round(pdf_path.stat().st_size / 1024.0, 1) if pdf_path.exists() else 0,
            }

        workers = 2 if sys.platform == "darwin" else 4
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            for lang, ed_info in pool.map(build_one_edition, sorted_lang_dirs):
                editions_data[lang] = ed_info

        # Pick default preview (prefer en -> zh -> first available)
        default_lang = "en" if "en" in editions_data else ("zh" if "zh" in editions_data else next(iter(editions_data)))
        root_preview = item_dir / "preview.png"
        shutil.copyfile(item_dir / "editions" / default_lang / "preview.png", root_preview)

        langs_str = ",".join(editions_data.keys())
        print(f"   OK: {rel_path} ({meta['pages']}p A4, editions: {langs_str})")
        languages_list = sort_langs(list(editions_data.keys()))
    else:
        # Single / universal printable
        html_path = item_dir / "source.html"
        pdf_path = item_dir / "printable.pdf"
        preview_path = item_dir / "preview.png"
        if not html_path.exists():
            raise FileNotFoundError(f"Missing source.html or render.py in {item_dir}")

        if should_render or not pdf_path.exists():
            print(f"-> Building {rel_path} ...")
            render_html_to_pdf(chrome, html_path, pdf_path)
            optimize_pdf_lossless(pdf_path, tmp_dir)
            page_tmp = tmp_dir / item_id
            actual_pages, sizes, pngs = render_pdf_pages(swift_bin, pdf_path, page_tmp, dpi=135)
            validate_a4(item_id, meta, actual_pages, sizes)
            make_framed_preview(pngs, preview_path)
            print(f"   OK: {rel_path} ({actual_pages}p A4, {pdf_path.stat().st_size / 1024.0:.1f} KB)")

        default_lang = "universal"
        editions_data["universal"] = {
            "lang": "universal",
            "label": "Universal / 通用",
            "pdf": f"{rel_path}/printable.pdf",
            "html": f"{rel_path}/source.html",
            "preview": f"{rel_path}/preview.png",
            "pdf_kb": round(pdf_path.stat().st_size / 1024.0, 1) if pdf_path.exists() else 0,
        }
        languages_list = meta.get("languages", ["universal"])

    entry = dict(meta)
    # Never accept a public contributor byline directly from submitted metadata.
    entry.pop(PUBLIC_CREDIT_FIELD, None)
    entry["path"] = rel_path
    entry["languages"] = languages_list
    entry["default_edition"] = default_lang
    entry["preview"] = f"{rel_path}/preview.png"
    entry["editions"] = editions_data
    return entry


def main() -> None:
    check_content_intake(ROOT)
    chrome = find_chrome()
    categories = json.loads(CATEGORIES_FILE.read_text(encoding="utf-8"))
    cat_order = {c["id"]: i for i, c in enumerate(categories)}

    args = sys.argv[1:]
    incremental = "--incremental" in args
    slug_args = [a for a in args if not a.startswith("--")]
    only_slugs = set(slug_args) if slug_args else None
    meta_files = sorted(PRINTABLES_DIR.glob("*/*/meta.json"))
    if not meta_files:
        print("No printables found under printables/*/*/.")
        sys.exit(1)

    with tempfile.TemporaryDirectory(prefix="awesome_a4_build_") as td:
        tmp_dir = Path(td)
        swift_bin = compile_swift_renderer(tmp_dir)
        print(f"Using Chrome: {chrome} | incremental={incremental}")
        print(f"PDF renderer: {'macOS PDFKit (swift)' if swift_bin else 'poppler/sips'}")

        catalog_items: List[Dict] = []
        for meta_path in meta_files:
            item_dir = meta_path.parent
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            should_render = (not incremental) and ((only_slugs is None) or (meta["id"] in only_slugs))
            entry = build_item(item_dir, chrome, swift_bin, tmp_dir, should_render)
            catalog_items.append(entry)

        public_credits = load_public_credits(ROOT)
        if public_credits.keys() - {item["id"] for item in catalog_items}:
            raise ValueError("Public-credit register contains an unknown work ID")
        for item in catalog_items:
            if item["id"] in public_credits:
                item[PUBLIC_CREDIT_FIELD] = public_credits[item["id"]]

        check_language_parity(ROOT, catalog_items)

        catalog_items.sort(key=lambda x: (cat_order.get(x["category"], 999), x["id"]))

        catalog_payload = {
            "project": "awesome-A4",
            "languages": LANG_META,
            "categories": categories,
            "items": catalog_items,
        }

        catalog_json_str = json.dumps(catalog_payload, ensure_ascii=False, indent=2) + "\n"
        (ROOT / "catalog.json").write_text(catalog_json_str, encoding="utf-8")
        DOCS_DIR.mkdir(parents=True, exist_ok=True)
        compact_json = json.dumps(catalog_payload, ensure_ascii=False, separators=(",", ":"))
        (DOCS_DIR / "catalog.json").write_text(compact_json, encoding="utf-8")
        (DOCS_DIR / "data.js").write_text(
            f"window.AWESOME_A4_DATA={compact_json};\n", encoding="utf-8"
        )

        build_contributor_pages(DOCS_DIR / "contribute")
        build_discovery(ROOT, catalog_payload)

        for code, fname, _ in README_FILES:
            md = generate_readme_for_lang(code, categories, catalog_items, LANG_META, sort_langs)
            (ROOT / fname).write_text(md, encoding="utf-8")

        total_pdfs = sum(len(i["editions"]) for i in catalog_items)
        print(f"\nDone! Built {len(catalog_items)} titles ({total_pdfs} A4 PDFs) + 7 language READMEs across {len(categories)} categories.")


if __name__ == "__main__":
    main()
