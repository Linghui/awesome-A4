#!/usr/bin/env python3
"""Render exact printable pages to on-demand WebP files in the Pages artifact."""
import argparse
import concurrent.futures
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from PIL import Image

DPI = 150
SOFT_BYTES = 122_880

def write_page(src, target):
    with Image.open(src) as src_image:
        im = src_image.convert("RGB")
        small = io.BytesIO()
        im.save(small, "WEBP", lossless=True, method=4)
        best = small.getvalue()
        if len(best) > SOFT_BYTES:
            for quality in (88, 82, 76):
                b = io.BytesIO()
                im.save(b, "WEBP", quality=quality, method=4)
                v = b.getvalue()
                if len(v) < len(best):
                    best = v
                if len(best) <= SOFT_BYTES:
                    break
    pending = target.with_suffix(".webp.tmp")
    pending.write_bytes(best)
    pending.replace(target)
    return len(best)

def build(task):
    pdf, expected = task
    out = pdf.parent / "preview-pages"
    with tempfile.TemporaryDirectory(prefix="a4-preview-") as tmp:
        prefix = Path(tmp) / "page"
        subprocess.run(["pdftoppm", "-png", "-r", str(DPI), str(pdf), str(prefix)],
                       check=True, capture_output=True, timeout=65)
        images = sorted(Path(tmp).glob("page-*.png"), key=lambda a: int(a.stem.split("-")[-1]))
        if not images or len(images) > 12:
            raise ValueError("unexpected PDF page count")
        if len(images) != expected:
            raise ValueError(f"catalog says {expected} pages; PDF has {len(images)}")
        out.mkdir(exist_ok=True)
        results = [write_page(p, out / f"{i:02}.webp") for i, p in enumerate(images, 1)]
        for page in out.glob("*.webp"):
            if page.stem.isdecimal() and int(page.stem) > len(images):
                page.unlink()
    return len(results), sum(results), max(results)

def stage_download_analytics(site):
    """Align hand-written and generated public PDF pages with the home tracker."""
    home = (site / "index.html").read_text(encoding="utf-8")
    tracker, = re.findall(r'src="(a4-analytics\.js\?v=\d+)"', home)
    # The generated browse/ and works/ pages also contain direct PDF links.
    # Align only existing versioned trackers on known public page paths;
    # missing/duplicate trackers and unknown targets still fail the regression.
    targets = [
        *(site / "browse").glob("*/index.html"),
        *(site / "works").glob("*/*/index.html"),
    ]
    for family in ("language-pilots", "reading-circle"):
        base = site / family
        targets.extend(base.glob("*/index.html"))
        targets.extend(base.glob("*/assets/*.html"))
    for page in targets:
        original = page.read_text(encoding="utf-8")
        updated = re.sub(r'a4-analytics\.js\?v=\d+', tracker, original)
        if updated != original:
            page.write_text(updated, encoding="utf-8")
    # Verify every real PDF URL with the shipped tracker, without sending traffic.
    scripts = Path(__file__).resolve().parent
    subprocess.run(["node", str(scripts / "test_analytics_partial_downloads.cjs"),
                    str(scripts.parent), str(site)], check=True)


def stage_pages_gallery(repo):
    # Only called for the existing Pages _site full build. Treat the optional
    # gallery projection as a transaction so neither a failed validation nor
    # a local second invocation can overwrite an independent staged file.
    from check_gallery_v1 import check
    from stage_gallery_v1 import stage
    from stage_partial_details import stage as stage_details, rollback as rollback_details

    outputs = [repo / name for name in
               ("gallery-data-v1", "gallery-player-v1.js", "gallery-chrome-v1.js", "language-gallery")]
    for output in outputs:
        if output.exists() or output.is_symlink():
            raise ValueError(f"Refusing to overwrite gallery output: {output.name}")
    index = repo / "index.html"
    eager_home = index.read_bytes()
    detail_originals = {}
    try:
        stage(repo)
        manifest = check(repo)
        detail_originals = stage_details(repo)
        manifest = check(repo)
        stage_download_analytics(repo)
    except Exception:
        if detail_originals:
            rollback_details(detail_originals)
        for output in outputs:
            if output.is_dir() and not output.is_symlink():
                shutil.rmtree(output)
            else:
                output.unlink(missing_ok=True)
        if index.read_bytes() != eager_home:
            index.write_bytes(eager_home)
        raise
    print(f"Gallery v1 readback: {manifest['works']} works, "
          f"{len(manifest['generated_files'])} staged locale shards.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("site", type=Path)
    parser.add_argument("--slug", action="append", default=[])
    args = parser.parse_args()
    repo = args.site.resolve()
    if not args.slug and args.site.name == "_site":
        stage_download_analytics(repo)
    catalog = json.loads((repo / "catalog.json").read_text(encoding="utf-8"))
    work = {}
    missing = []
    for item in catalog["items"]:
        if args.slug and item["id"] not in args.slug:
            continue
        for edition in item["editions"].values():
            rel = edition.get("pdf")
            if not isinstance(rel, str) or not re.fullmatch(r"printables/[A-Za-z0-9._/-]+/printable\.pdf", rel):
                raise ValueError(f"invalid printable address for {item['id']}")
            pdf = (repo / rel).resolve()
            if not pdf.is_relative_to(repo / "printables") or not pdf.is_file():
                missing.append(rel)
                continue
            work[pdf] = item["pages"]
    if missing:
        raise ValueError(f"missing staged PDF editions: {missing[:10]}")
    if not work or not shutil.which("pdftoppm"):
        raise RuntimeError("No matched PDF editions or missing pdftoppm")
    pages = size = largest = 0
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        tasks = {pool.submit(build, (pdf, expected)): pdf for pdf, expected in work.items()}
        for job in concurrent.futures.as_completed(tasks):
            try:
                count, n, high = job.result()
                pages += count
                size += n
                largest = max(largest, high)
            except (ValueError, OSError, subprocess.SubprocessError) as exc:
                name=tasks[job].relative_to(repo).as_posix()
                errors.append(name)
                print(f"::warning::Preview not rendered for {name} ({type(exc).__name__})", flush=True)
    if not pages:
        raise RuntimeError("No full-page previews generated")
    print(f"HD previews: {pages} pages, {len(work)-len(errors)}/{len(work)} editions; {size:,} bytes total, largest {largest:,} bytes.")
    # The trusted Pages workflow already calls this exact full-build CLI.
    # Do not modify the home page for a one-slug test or other preview copy.
    if not args.slug and args.site.name == "_site":
        stage_pages_gallery(repo)
    print(f"Uncompressed staged site: {sum(p.stat().st_size for p in repo.rglob('*') if p.is_file()):,} bytes.")
if __name__ == "__main__":
    main()
