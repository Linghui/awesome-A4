#!/usr/bin/env python3
"""Render 24 self-checking fraction / decimal / percent matching cards.

Eight exact triples drive the cards, the answer key and the checks. Decimals are
written with the decimal comma in French, Spanish and Portuguese. All content is
original CC0 material.
"""
import json
import re
from decimal import Decimal
from fractions import Fraction
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# id, fraction, decimal (canonical point form), percent (canonical point form)
TRIPLES = [
    ("A", "1/2", "0.5", "50%"),
    ("B", "1/4", "0.25", "25%"),
    ("C", "3/4", "0.75", "75%"),
    ("D", "1/5", "0.2", "20%"),
    ("E", "3/5", "0.6", "60%"),
    ("F", "1/8", "0.125", "12.5%"),
    ("G", "3/8", "0.375", "37.5%"),
    ("H", "7/10", "0.7", "70%"),
]
# type, text, triple id - deliberately shuffled so the three forms are interleaved
CARDS = [
    ("percent", "25%", "B"), ("decimal", "0.6", "E"), ("fraction", "3/8", "G"), ("fraction", "1/2", "A"),
    ("percent", "37.5%", "G"), ("decimal", "0.25", "B"), ("fraction", "3/4", "C"), ("fraction", "1/5", "D"),
    ("percent", "75%", "C"), ("decimal", "0.125", "F"), ("fraction", "7/10", "H"), ("percent", "50%", "A"),
    ("decimal", "0.375", "G"), ("decimal", "0.2", "D"), ("fraction", "1/8", "F"), ("percent", "60%", "E"),
    ("decimal", "0.5", "A"), ("percent", "20%", "D"), ("fraction", "3/5", "E"), ("percent", "12.5%", "F"),
    ("decimal", "0.7", "H"), ("percent", "70%", "H"), ("decimal", "0.75", "C"), ("fraction", "1/4", "B"),
]
COMMA_LOCALES = {"fr", "es", "pt"}


def dec_string(fr):
    value = Decimal(fr.numerator) / Decimal(fr.denominator)
    return format(value.normalize(), "f")


def pct_string(fr):
    value = fr * 100
    text = format(Decimal(value.numerator) / Decimal(value.denominator), "f")
    return text + "%"


def verify():
    assert len(TRIPLES) == 8 and len(CARDS) == 24
    for tid, frac, dec, pct in TRIPLES:
        fr = Fraction(frac)
        assert dec_string(fr) == dec, (tid, dec_string(fr), dec)
        assert pct_string(fr) == pct, (tid, pct_string(fr), pct)
        assert Fraction(dec) == fr and Fraction(pct[:-1]) / 100 == fr, tid
    by_id = {tid: (frac, dec, pct) for tid, frac, dec, pct in TRIPLES}
    assert len({c[1] for c in CARDS}) == 24, "duplicate card text"
    for kind in ("fraction", "decimal", "percent"):
        assert sum(1 for c in CARDS if c[0] == kind) == 8
    for kind, text, tid in CARDS:
        frac, dec, pct = by_id[tid]
        assert (kind, text) in {("fraction", frac), ("decimal", dec), ("percent", pct)}, (kind, text, tid)
    # each triple appears exactly three times, once per form
    for tid in by_id:
        kinds = sorted(c[0] for c in CARDS if c[2] == tid)
        assert kinds == ["decimal", "fraction", "percent"], (tid, kinds)
    # the printed practice answers are exact
    assert dec_string(Fraction(5, 8)) == "0.625" and pct_string(Fraction(5, 8)) == "62.5%"
    assert Fraction(Decimal("0.9")) == Fraction(9, 10)
    assert Fraction(45, 100) == Fraction(9, 20)
    assert Fraction(3, 5) > Fraction(55, 100)
    return [{"id": t, "fraction": f, "decimal": d, "percent": p} for t, f, d, p in TRIPLES]


def fmt_decimal(text, lang):
    return text.replace(".", ",") if lang in COMMA_LOCALES else text


def fmt_percent(text, lang):
    number = fmt_decimal(text[:-1], lang)
    space = "\u00a0" if lang in {"fr", "es"} else ""
    return number + space + "%"


def frac_html(text):
    top, bottom = text.split("/")
    return f'<span class="frac"><span>{top}</span><span>{bottom}</span></span>'


def isolate(text):
    """Keep numeric formulas left-to-right inside Arabic and RTL lines."""
    pattern = re.compile(
        r"\d+ ÷ \d+ = \d+(?:\.\d+)?"
        r"|\d+(?:\.\d+)? × 100 = \d+(?:\.\d+)?%"
        r"|\d+% = \d+/\d+ = \d+/\d+"
        r"|\d+(?:\.\d+)?%"
        r"|\d+/\d+"
    )
    return pattern.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', text)


def number_line(lang):
    width, height, pad = 180.0, 27.0, 11.0

    def x(value):
        return pad + float(value) * (width - 2 * pad)

    marks = [
        (Fraction(0), "0", "0%"),
        (Fraction(1, 8), "1/8", "12.5%"),
        (Fraction(1, 4), "1/4", "25%"),
        (Fraction(1, 2), "1/2", "50%"),
        (Fraction(3, 4), "3/4", "75%"),
        (Fraction(1), "1", "100%"),
    ]
    parts = [f'<line x1="{x(0):.2f}" y1="13.5" x2="{x(1):.2f}" y2="13.5" stroke="#111" stroke-width="0.55"/>']
    for value, fraction, percent in marks:
        cx = x(value)
        parts.append(f'<line x1="{cx:.2f}" y1="10.6" x2="{cx:.2f}" y2="16.4" stroke="#111" stroke-width="0.55"/>')
        parts.append(f'<text x="{cx:.2f}" y="8.6" text-anchor="middle" font-size="3.3" font-weight="700" fill="#111">{fraction}</text>')
        parts.append(f'<text x="{cx:.2f}" y="21.4" text-anchor="middle" font-size="3.0" fill="#333">{escape(fmt_percent(percent, lang))}</text>')
    return (f'<svg class="numline" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr" '
            f'aria-label="number line">{"".join(parts)}</svg>')

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.3mm;margin-bottom:2.6mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.3pt;margin:0 0 1.2mm;font-weight:700}
.how{border:0.7pt solid #555;border-inline-start:2mm solid #111;padding:1.8mm 2.6mm;margin:0 0 2.4mm;font-size:8.8pt;line-height:1.36}
.cards{flex:1;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(6,1fr);border-top:.6pt dashed #666;border-inline-start:.6pt dashed #666}
.card{border-bottom:.6pt dashed #666;border-inline-end:.6pt dashed #666;display:flex;align-items:center;justify-content:center;direction:ltr}
.frac{display:inline-flex;flex-direction:column;align-items:center;line-height:1;font-size:22pt;font-weight:700}
.frac span:first-child{border-bottom:1.2pt solid #111;padding:0 1.8mm .6mm}
.frac span:last-child{padding-top:.9mm}
.value{font-size:22pt;font-weight:700;letter-spacing:.01em}
.guide{border:0.7pt solid #555;padding:2.2mm 3mm;margin:0 0 3mm}
.guide ol{margin:0;padding-inline-start:5mm}
.guide li{font-size:8.9pt;line-height:1.36;margin-bottom:1mm}
.key{display:flex;gap:5mm;align-items:flex-start;margin-bottom:3mm}
.key .tablewrap{flex:none;width:104mm}
.key .practice{flex:1}
table.fdp{width:100%;border-collapse:collapse;direction:ltr;font-variant-numeric:tabular-nums}
.fdp th{font-size:8pt;font-weight:700;border-bottom:1pt solid #111;padding:.6mm 1.4mm 1.1mm;text-align:center}
.fdp td{border-bottom:.4pt solid #bbb;padding:1.35mm 1.4mm;text-align:center;font-size:11pt}
.numline{display:block;direction:ltr;width:180mm;height:27mm;margin:1mm auto 0}
.line{border:0.7pt solid #555;padding:2mm 2.4mm 2.2mm;margin:0 0 3mm}
.line h2{margin-bottom:1.2mm}
.line .cap{font-size:8pt;color:#444;margin:.6mm 0 0;text-align:center}
.fdp td .frac{font-size:11pt}
.fdp td .frac span:first-child{padding:0 1mm .3mm;border-bottom-width:.9pt}
.plist{display:flex;flex-direction:column;gap:1.7mm}
.prow{display:flex;gap:1.8mm;align-items:baseline;font-size:8.8pt;line-height:1.3}
.prow .qn{flex:none;width:4.6mm;font-weight:700;direction:ltr;text-align:start}
.prow .ptext{flex:1;min-width:0}
.practice .pa{color:#444;font-weight:700}
.own{border:0.7pt dashed #555;padding:2.2mm 3mm;margin-top:auto}
.own p{font-size:8.9pt;margin:0}
footer{margin-top:2mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .guide ol,html[dir=rtl] .practice ol{padding-inline-start:5mm}
"""


def page1(t, lang):
    cards = []
    for kind, text, _ in CARDS:
        if kind == "fraction":
            body = frac_html(text)
        elif kind == "decimal":
            body = f'<span class="value">{escape(fmt_decimal(text, lang))}</span>'
        else:
            body = f'<span class="value">{escape(fmt_percent(text, lang))}</span>'
        cards.append(f'<div class="card">{body}</div>')
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <p class="how"><b>{escape(t['play'])}</b> {escape(t['tip'])}</p>
    <div class="cards">{"".join(cards)}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t, lang):
    by_id = {tid: (frac, dec, pct) for tid, frac, dec, pct in TRIPLES}
    rows = "".join(
        f"<tr><td>{frac_html(frac)}</td><td>{escape(fmt_decimal(dec, lang))}</td><td>{escape(fmt_percent(pct, lang))}</td></tr>"
        for tid, frac, dec, pct in TRIPLES
    )
    practice = "".join(
        f'<div class="prow"><span class="qn">{i}.</span><span class="ptext">{isolate(escape(t["p" + str(i)]))} '
        f'<span class="pa">({isolate(escape(t["pa" + str(i)]))})</span></span></div>'
        for i in (1, 2, 3, 4)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['key_title'])}</h1><p class="lead">{escape(t['guide_heading'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="guide"><ol><li>{isolate(escape(t['g1']))}</li><li>{isolate(escape(t['g2']))}</li><li>{isolate(escape(t['g3']))}</li></ol></section>
    <section class="line"><h2>{escape(t['line_heading'])}</h2>{number_line(lang)}<p class="cap">{escape(t['line_caption'])}</p></section>
    <div class="key">
      <div class="tablewrap">
        <table class="fdp"><tr><th>{escape(t['fraction_label'])}</th><th>{escape(t['decimal_label'])}</th><th>{escape(t['percent_label'])}</th></tr>{rows}</table>
      </div>
      <div class="practice"><h2>{escape(t['practice_heading'])}</h2><div class="plist">{practice}</div></div>
    </div>
    <section class="own"><h2>{escape(t['own_heading'])}</h2><p>{isolate(escape(t['own']))}</p></section>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def render():
    metrics = verify()
    for path in sorted((HERE / "translations").glob("*.json")):
        lang = path.stem
        t = json.loads(path.read_text(encoding="utf-8"))
        direction = "rtl" if lang == "ar" else "ltr"
        doc = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title>
<style>{CSS}</style>
</head>
<body>
{page1(t, lang)}
{page2(t, lang)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    for row in render():
        print(row)
