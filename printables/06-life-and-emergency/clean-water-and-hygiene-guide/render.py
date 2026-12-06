#!/usr/bin/env python3
"""Build one monochrome print-safe health poster per supported locale."""
from html import escape
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANGS = ("en", "zh", "fr", "es", "sw", "pt", "ar")
REFERENCES = (
    ("CDC", "https://www.cdc.gov/clean-hands/about/index.html"),
    ("CDC", "https://www.cdc.gov/global-water-sanitation-hygiene/about/about-safe-water-storage.html"),
    ("WHO", "https://www.who.int/news-room/fact-sheets/detail/diarrhoeal-disease"),
    ("WHO", "https://www.who.int/news-room/questions-and-answers/item/cholera-outbreaks"),
)
SHAPES = (
    '<path d="M8 5s-4 5-4 8a4 4 0 0 0 8 0c0-3-4-8-4-8Z"/><rect x="15" y="14" width="14" height="9" rx="2"/><path d="M18 18h8"/><circle cx="23" cy="9" r="2"/><circle cx="29" cy="5" r="1.3"/>',
    '<path d="M15 4h8m-7 3v3l-4 5v12h14V15l-4-5V7m-9 13h12"/><path d="M6 17s-2.5 3-2.5 5a2.5 2.5 0 0 0 5 0c0-2-2.5-5-2.5-5Z"/>',
    '<path d="M15 6h15l-2 19H17L15 6Zm3 9h9M3 10h9v13H3Z"/><path d="M5 14h5m-5 4h5"/>',
)
CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; background: white; color: #111; }
body { font-family: "Noto Sans", Arial, "DejaVu Sans", sans-serif; }
html[lang=zh] body { font-family: "Noto Sans CJK SC", "PingFang SC", sans-serif; }
html[lang=zh] section p { font-size: 13.8pt; }
html[lang=ar] body { font-family: "Noto Sans Arabic", "Noto Naskh Arabic", "Arial", "DejaVu Sans", sans-serif; }
main { width: 210mm; min-height: 296mm; padding: 11mm 12mm 10mm; }
header { padding-block-end: 4mm; border-block-end: 1.2pt solid #171717; }
.mark { font: 700 9pt/1.2 "Arial", sans-serif; letter-spacing: .09em; }
h1 { font-size: 27pt; font-weight: 800; line-height: 1.22; margin: 3mm 0 1.3mm; }
header p { font-size: 12.2pt; margin: 0; line-height: 1.4; }
section { display: grid; grid-template-columns: 18mm minmax(0,1fr); gap: 5mm;
  padding-block: 6mm; border-block-end: .7pt solid #b1b1b1; }
.icon { width: 16mm; height: 16mm; border: .8pt solid #1a1a1a; border-radius: 3mm;
  display: grid; place-items: center; color: #151515; margin-block-start: .5mm; }
.icon svg { width: 11mm; height: 11mm; }
h2 { font-size: 16.2pt; font-weight: 750; margin: 0 0 2mm; line-height: 1.25; }
section p { font-size: 13pt; line-height: 1.46; margin: 0 0 2.2mm; }
section p:last-child { margin-bottom: 0; }
.alert { border-inline-start: 1.7pt solid #232323; padding-inline-start: 3mm; font-weight: 700; }
footer { font-size: 8.9pt; line-height: 1.45; padding-block-start: 3.7mm; }
footer p { margin: 0 0 1.4mm; }
footer a { color: #111; text-decoration: underline; }
html[lang=zh] h1 { letter-spacing: .02em; }
html[lang=ar] h1 { line-height: 1.38; }
html[lang=ar] h2 { line-height: 1.39; }
html[lang=ar] section p { line-height: 1.58; }
"""
for lang in LANGS:
    d = {k: escape(v) for k, v in json.loads((HERE/"translations"/f"{lang}.json").read_text(encoding="utf-8")).items()}
    direction = "rtl" if lang == "ar" else "ltr"
    parts = []
    for i, ending in enumerate(("s1_when","s2_storage","s3_warn"),1):
        shape = f'<div class="icon" aria-hidden="true"><svg viewBox="0 0 34 32" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">{SHAPES[i-1]}</svg></div>'
        cls = ' class="alert"' if i==3 else ""
        parts.append(f'<section>{shape}<div><h2>{d[f"s{i}_title"]}</h2><p>{d[f"s{i}_body"]}</p><p{cls}>{d[ending]}</p></div></section>')
    refs = [f'<a href="{url}"><bdi>{org} {i}</bdi></a>' for i,(org,url) in enumerate(REFERENCES,1)]
    html = f"""<!doctype html><html lang="{lang}" dir="{direction}">
<head><meta charset="utf-8"><title>{d["title"]}</title><style>{CSS}</style></head>
<body><main><header><span class="mark"><bdi>awesome-A4</bdi></span><h1>{d["title"]}</h1><p>{d["subtitle"]}</p></header>
{''.join(parts)}<footer><p>{d["note"]}</p><p>{d["references"]}: {d["label_water"]} ({refs[0]}, {refs[1]})<br>{d["label_ors"]} ({refs[2]}, {refs[3]}) · <bdi>CC0 1.0</bdi></p></footer></main></body></html>
"""
    out = HERE/"editions"/lang
    out.mkdir(parents=True,exist_ok=True)
    (out/"source.html").write_text(html,encoding="utf-8")
