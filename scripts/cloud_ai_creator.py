#!/usr/bin/env python3
"""
Optional Cloud AI Content Creator for awesome-A4.

Designed to run inside GitHub Actions when GEMINI_API_KEY is configured in
Repository Secrets. Picks the next unchecked printable from BACKLOG.md,
asks Gemini to author a clean, ink-saving, 5-language (EN, FR, SW, ES, ZH)
A4 printable bundle, writes it to printables/<category>/<slug>/, and exits 0
so the workflow can build, validate A4 PDF bounds, and open a Pull Request.
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKLOG = ROOT / "BACKLOG.md"
PRINTABLES = ROOT / "printables"

CATEGORY_HEADING_MAP = {
    "01": "01-paper-crafts",
    "02": "02-games-and-cards",
    "03": "03-public-domain-books",
    "04": "04-learning-and-kids",
    "05": "05-productivity-templates",
    "06": "06-life-and-emergency",
    "07": "07-math-code-makers",
    "08": "08-art-and-mindfulness",
}


def pick_next_backlog_item():
    current_cat = None
    for line in BACKLOG.read_text(encoding="utf-8").splitlines():
        m_cat = re.match(r"^##\s+(\d{2})\s+", line)
        if m_cat and m_cat.group(1) in CATEGORY_HEADING_MAP:
            current_cat = CATEGORY_HEADING_MAP[m_cat.group(1)]
            continue
        m_item = re.match(r"^- \[ \]\s+(.+)$", line.strip())
        if m_item and current_cat:
            return current_cat, m_item.group(1).strip(), line
    return None, None, None


def call_gemini(api_key: str, prompt: str) -> str:
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    body = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4},
        }
    ).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"]


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("GEMINI_API_KEY secret is not set. Skipping AI backlog creation cleanly.")
        sys.exit(0)

    category, topic, raw_line = pick_next_backlog_item()
    if not topic:
        print("All BACKLOG.md items are completed!")
        sys.exit(0)

    print(f"Selected backlog item: [{category}] {topic}")

    prompt = f"""
You are designing a free, public-domain (CC0-1.0), black-and-white ink-saving A4 printable
for awesome-A4 (helping families, children, teachers, and underserved communities worldwide).

Category: {category}
Topic: {topic}

Return a single JSON object with keys:
- "slug": lowercase-kebab-case directory slug (no spaces)
- "meta": valid meta.json object with fields:
    id (same as slug), category ("{category}"), title_zh, title_en, summary_zh, summary_en,
    languages (["en","fr","sw","es","zh","pt","ar"]), i18n (title, summary, instructions per requested language), pages (1), orientation ("portrait" or "landscape"),
    print_mode ("single-sided"), tools_needed (list), ink_friendly (true), license ("CC0-1.0"),
    tags (list), created_at ("YYYY-MM-DD"), instructions_zh, instructions_en
- "editions": object mapping each of "en", "fr", "sw", "es", "zh", "pt" (Brazilian Portuguese), "ar" (Arabic with RTL and preserved numeric geometry) to a COMPLETE, standalone,
  self-contained HTML document string (with @page {{ size: 210mm 297mm; margin: 0; }} for portrait
  or 297mm 210mm for landscape, exact 1-page height, zero external links, crisp inline SVG graphics,
  high-contrast black-and-white ink-saving layout, rich genuinely useful educational/interactive content).
"""

    raw = call_gemini(api_key, prompt)
    payload = json.loads(raw)
    required = {"en", "fr", "sw", "es", "zh", "pt", "ar"}
    assert set(payload["editions"]) == required, "Expected a complete seven-language draft."
    i18n = payload["meta"].get("i18n", {})
    assert all(all(isinstance(i18n.get(lang, {}).get(field), str) and i18n[lang][field].strip()
               for field in ("title", "summary", "instructions")) for lang in required), "Missing localized descriptions."
    slug = re.sub(r"[^a-z0-9-]", "-", payload["slug"].lower()).strip("-")
    item_dir = PRINTABLES / category / slug
    if item_dir.exists():
        print(f"Directory {item_dir} already exists; skipping.")
        sys.exit(0)

    item_dir.mkdir(parents=True, exist_ok=True)
    meta = payload["meta"]
    meta["id"] = slug
    meta["category"] = category
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Write a tiny render.py that keeps editions intact for scripts/build.py
    (item_dir / "render.py").write_text("#!/usr/bin/env python3\nprint('Static AI-generated editions ready.')\n", encoding="utf-8")

    for lang, html_str in payload["editions"].items():
        ld = item_dir / "editions" / lang
        ld.mkdir(parents=True, exist_ok=True)
        (ld / "source.html").write_text(html_str, encoding="utf-8")

    # Mark item done in BACKLOG.md
    backlog_text = BACKLOG.read_text(encoding="utf-8")
    updated = backlog_text.replace(raw_line, raw_line.replace("- [ ]", "- [x]", 1) + f" (`{slug}`)", 1)
    BACKLOG.write_text(updated, encoding="utf-8")
    print(f"Generated {item_dir} in {list(payload['editions'].keys())}.")


if __name__ == "__main__":
    main()
