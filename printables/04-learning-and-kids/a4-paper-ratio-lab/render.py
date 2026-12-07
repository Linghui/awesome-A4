#!/usr/bin/env python3
"""Render the two-page A4 paper-ratio lab in seven languages."""
from html import escape as e
from pathlib import Path
import json
import math
import re

ROOT = Path(__file__).resolve().parent

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
.page{width:210mm;height:297mm;padding:13mm 14mm 12mm;position:relative;overflow:hidden;page-break-after:always;
  font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif;font-size:10.5pt;line-height:1.4}
.page:last-child{page-break-after:auto}
h1{font-weight:600;font-size:20pt;line-height:1.17;margin:0 0 2.5mm}
h2{font-weight:600;font-size:13pt;margin:4mm 0 1.8mm}
p{margin:0 0 2mm}
.lead{font-size:12pt}
.meta{font-size:9.5pt;color:#333}
.diagram{display:flex;justify-content:center;margin:2mm 0 1mm}
svg text{direction:ltr;unicode-bidi:isolate}
.guessline{height:8mm;border-bottom:.2mm solid #999;margin:1mm 0 1mm}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin:2mm 0 2mm}
th,td{border:.25mm solid #555;padding:1.9mm 2mm;font-size:9.5pt;text-align:start;height:9mm}
th{font-weight:600}
td.num{text-align:center}
.box{border:.3mm solid #666;border-radius:1.5mm;padding:2.6mm 3mm;margin:0 0 3mm;font-size:10pt}
.answers{font-size:9.5pt;color:#222;margin:0 0 2mm}
.whyrow{display:flex;gap:6mm;align-items:flex-start}
.whyrow .box{flex:1}
.foot{position:absolute;bottom:8mm;inset-inline:14mm;border-top:.25mm solid #999;padding-top:1.5mm;
  display:flex;justify-content:space-between;font-size:8pt;color:#333}
html[lang=ar] .page{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
html[lang=ar] h1,html[lang=ar] h2{font-weight:500}
html[lang=zh] h1,html[lang=zh] h2{font-weight:500}
"""


def sheets_diagram():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="120mm" height="76mm" viewBox="0 0 120 76" '
        'role="img" aria-label="A4 folded into A5 and A6">'
        '<g fill="none" stroke="#222" stroke-width="0.45">'
        '<rect x="0.5" y="3" width="42" height="59.4"/>'
        '<rect x="55" y="15.5" width="29.7" height="42"/>'
        '<rect x="93" y="24.5" width="21" height="29.7"/>'
        '<path d="M43.5 9H52.5M50 6.5L52.5 9l-2.5 2.5"/>'
        '<path d="M85.5 21H91M89 18.5L91 21l-2 2.5"/>'
        '</g>'
        '<text x="21.5" y="68" font-size="4" text-anchor="middle" fill="#222">A4</text>'
        '<text x="21.5" y="73.4" font-size="3.4" text-anchor="middle" fill="#333">210 × 297 mm</text>'
        '<text x="69.8" y="60.5" font-size="4" text-anchor="middle" fill="#222">A5</text>'
        '<text x="69.8" y="65.9" font-size="3.4" text-anchor="middle" fill="#333">148 × 210 mm</text>'
        '<text x="103.5" y="57.5" font-size="4" text-anchor="middle" fill="#222">A6</text>'
        '<text x="103.5" y="62.9" font-size="3.4" text-anchor="middle" fill="#333">105 × 148 mm</text>'
        '</svg>'
    )


def sqrt2_diagram():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="34mm" height="34mm" viewBox="0 0 34 34" '
        'role="img" aria-label="1 by 1 square with diagonal root 2">'
        '<rect x="1" y="1" width="26" height="26" fill="none" stroke="#222" stroke-width="0.5"/>'
        '<path d="M1 27L27 1" stroke="#222" stroke-width="0.5"/>'
        '<text x="14" y="31.5" font-size="3.4" text-anchor="middle" fill="#222">1</text>'
        '<text x="30" y="15" font-size="3.4" text-anchor="middle" fill="#222">1</text>'
        '<text x="20" y="12" font-size="3.4" text-anchor="middle" fill="#222">√2</text></svg>'
    )


def table(head, rows):
    h = "".join(f"<th>{e(x)}</th>" for x in head)
    body = "".join("<tr>" + "".join(f'<td class="num">{fmt(c) if c else "&nbsp;"}</td>' for c in row) + "</tr>" for row in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>"


def page(inner, t, number):
    return (f'<section class="page">{inner}'
            f'<footer class="foot"><span>{e(t["credit"])}</span><span dir="ltr">{number} / 2</span></footer>'
            f'</section>')


def fmt(s):
    return re.sub(r"\{\{(.+?)\}\}", lambda m: f'<bdi dir="ltr">{m.group(1)}</bdi>', e(s))


def render(t, lang):
    rtl = lang == "ar"
    rows = [(t["row_a4"], "", "", ""), (t["row_a5"], "", "", ""),
            (t["row_a6"], "", "", ""), (t["row_a7"], "", "", "")]
    p1 = (
        f'<h1>{fmt(t["title"])}</h1><p class="lead">{fmt(t["summary"])}</p>'
        f'<p class="meta">{fmt(t["instructions"])}</p><p class="meta">{fmt(t["materials"])}</p>'
        f'<h2>{e(t["predict_title"])}</h2><p>{fmt(t["predict_text"])}</p><div class="guessline"></div>'
        f'<h2>{e(t["measure_title"])}</h2><p>{fmt(t["measure_text"])}</p>'
        f'<div class="diagram">{sheets_diagram()}</div>'
        + table([t["table_sheet"], t["table_long"], t["table_short"], t["table_ratio"]], rows)
        + f'<h2>{e(t["fold_title"])}</h2><p>{fmt(t["fold_text"])}</p>'
        f'<h2>{e(t["notice_title"])}</h2><p>{e(t["notice_text"])}</p>'
    )
    extra_rows = [(t["extra_object"], "", "", "") for _ in range(3)]
    p2 = (
        f'<h2>{fmt(t["why_title"])}</h2>'
        f'<div class="whyrow"><div class="box">{fmt(t["why_text"])}</div>{sqrt2_diagram()}</div>'
        f'<h2>{e(t["area_title"])}</h2><div class="box">{fmt(t["area_text"])}</div>'
        f'<h2>{e(t["answers_title"])}</h2>'
        f'<p class="answers">{fmt(t["answers_ratios"])}</p>'
        f'<p class="answers">{e(t["answers_notice"])}</p>'
        f'<p class="answers">{fmt(t["answers_area"])}</p>'
        f'<h2>{e(t["extra_title"])}</h2><p class="meta">{fmt(t["extra_text"])}</p>'
        + table([t["extra_object"], t["table_long"], t["table_short"], t["table_ratio"]], extra_rows)
        + f'<h2>{e(t["extension_title"])}</h2><p>{fmt(t["extension_text"])}</p>'
    )
    html = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t["title"])}</title>'
            f'<style>{CSS}</style></head><body>'
            + page(p1, t, 1) + page(p2, t, 2) + '</body></html>')
    out = ROOT / "editions" / lang
    out.mkdir(parents=True, exist_ok=True)
    (out / "source.html").write_text(html, encoding="utf-8")


def verify():
    root2 = math.sqrt(2.0)
    assert abs(root2 - 1.41421356237) < 1e-9
    assert abs(root2 ** 2 - 2.0) < 1e-12
    ratios = [297 / 210, 210 / 148, 148 / 105, 105 / 74]
    for r in ratios:
        assert abs(r - root2) < 0.006, r
    assert abs(297 * 210 - 62370) < 1e-9
    assert abs(62500 - 62370) == 130


if __name__ == "__main__":
    verify()
    for f in sorted((ROOT / "translations").glob("*.json")):
        render(json.loads(f.read_text(encoding="utf-8")), f.stem)