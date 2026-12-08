#!/usr/bin/env python3
"""Render a two-disk circular slide rule with logarithmic 1-10 scales."""
import json
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
TICKS = [1.0 + 0.1 * i for i in range(91)]


def angle(v):
    return 360.0 * math.log10(v)


def verify():
    assert len(TICKS) == 91 and TICKS[0] == 1.0 and TICKS[-1] == 10.0
    assert abs(angle(1.0)) < 1e-9 and abs(angle(10.0) - 360.0) < 1e-9
    # addition of log angles is multiplication
    assert abs((angle(2) + angle(3)) % 360 - angle(6)) < 1e-6
    assert abs((angle(4) + angle(5)) % 360 - angle(2)) < 1e-6   # 20 -> 2.0
    assert abs((angle(9) + angle(9)) % 360 - angle(8.1)) < 1e-6
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7
    for p in files:
        t = json.loads(p.read_text(encoding="utf-8"))
        for key in ("title", "summary", "instructions", "cut_note", "use_heading", "step1", "step2",
                    "step3", "ex_heading", "ex1", "ex2", "ex3", "practice_heading", "p1", "p2", "p3",
                    "ans", "why_heading", "why_text", "rule_note", "tag"):
            assert str(t.get(key, "")).strip(), (p.stem, key)
    return {"ticks": len(TICKS), "log_checks": 3}


def pos(r, v):
    a = math.radians(angle(v) - 90.0)
    return r * math.cos(a), r * math.sin(a)


def scale(r_in, r_out, r_label, labels=True):
    out = []
    for v in TICKS:
        major = abs(v - round(v)) < 1e-9
        half = abs(v * 2 - round(v * 2)) < 1e-9 and not major
        length = 4.0 if major else (2.6 if half else 1.4)
        x1, y1 = pos(r_out - length, v)
        x2, y2 = pos(r_out, v)
        width = 0.7 if major else (0.4 if half else 0.25)
        out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="{width}"/>')
    if labels:
        for v in range(1, 10):
            x, y = pos(r_label, v)
            out.append(f'<text x="{x:.2f}" y="{y + 1.5:.2f}" font-size="4.4" text-anchor="middle" fill="#111" stroke="none" font-family="sans-serif">{v}</text>')
    return "".join(out)


def rule_svg():
    out = ['<svg class="rule" viewBox="-80 -80 160 160" style="width:160mm;height:160mm" direction="ltr">']
    # outer ring body and hole
    out.append('<circle cx="0" cy="0" r="77" fill="#fff" stroke="#111" stroke-width="0.9"/>')
    out.append('<circle cx="0" cy="0" r="67" fill="#fff" stroke="#111" stroke-width="0.5" stroke-dasharray="2,1.6"/>')
    # inner disk
    out.append('<circle cx="0" cy="0" r="66" fill="#fff" stroke="#111" stroke-width="0.9"/>')
    # scales: outer ring ticks point inward, labels just outside; inner disk ticks point outward
    out.append(scale(66.5, 71.0, 73.4))
    out.append(scale(63.0, 66.0, 59.0))
    # centre hole
    out.append('<circle cx="0" cy="0" r="2" fill="#fff" stroke="#111" stroke-width="0.7"/>')
    out.append('<text x="0" y="8.5" font-size="3" text-anchor="middle" fill="#666" stroke="none" font-family="sans-serif">pin</text>')
    out.append("</svg>")
    return "".join(out)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.4mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
.rule{display:block;margin:0 auto;direction:ltr}
.note{font-size:8.8pt;line-height:1.34;margin:0 0 1.4mm}
.steps ol{margin:0;padding-inline-start:5mm;font-size:9.2pt;line-height:1.36}
.steps li{margin-bottom:1.2mm}
.ex{border-inline-start:2mm solid #111;padding:1.6mm 2.4mm;font-size:8.8pt;line-height:1.4;margin:1.4mm 0 2mm}
.prac{font-size:9.4pt;line-height:1.5;margin:0 0 1mm}
.ans{font-size:8.8pt;border-top:.6pt solid #999;padding-top:1.2mm;margin:1mm 0 2mm}
.why{border:.7pt solid #555;padding:2mm 2.6mm;font-size:8.6pt;line-height:1.34;margin-bottom:2mm}
.small{font-size:8pt;color:#555;margin:0}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    {rule_svg()}
    <p class="note" style="margin-top:2mm">{escape(t['cut_note'])}</p>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['use_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="steps"><ol><li>{escape(t['step1'])}</li><li>{escape(t['step2'])}</li><li>{escape(t['step3'])}</li></ol></section>
    <h2>{escape(t['ex_heading'])}</h2>
    <div class="ex">{escape(t['ex1'])}<br>{escape(t['ex2'])}<br>{escape(t['ex3'])}</div>
    <h2>{escape(t['practice_heading'])}</h2>
    <p class="prac"><bdi dir="ltr">{escape(t['p1'])}</bdi> · <bdi dir="ltr">{escape(t['p2'])}</bdi> · <bdi dir="ltr">{escape(t['p3'])}</bdi></p>
    <p class="ans"><bdi dir="ltr">{escape(t['ans'])}</bdi></p>
    <div class="why"><h2>{escape(t['why_heading'])}</h2>{escape(t['why_text'])}</div>
    <p class="small">{escape(t['rule_note'])}</p>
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
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(t['title'])}</title><style>{CSS}</style></head>
<body>{page1(t)}{page2(t)}</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
