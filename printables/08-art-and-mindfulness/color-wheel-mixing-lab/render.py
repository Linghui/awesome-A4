#!/usr/bin/env python3
"""Render a 12-hue color wheel and a mixing lab."""
import json
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
HUES = 12
STEP = 360.0 / HUES


def verify():
    assert HUES == 12 and STEP == 30.0
    # primaries at the top and every 120 degrees; secondaries between them
    primaries = [0, 4, 8]
    secondaries = [2, 6, 10]
    assert all(i * STEP % 120 == 0 for i in primaries)
    assert all((i * STEP - 60) % 120 == 0 for i in secondaries)
    assert len(set(primaries + secondaries)) == 6
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7
    for p in files:
        t = json.loads(p.read_text(encoding="utf-8"))
        for key in ("title", "summary", "instructions", "wheel_heading", "primaries", "secondaries",
                    "tertiaries", "mix_heading", "mix1", "mix2", "mix3", "tint_heading", "tint_text",
                    "schemes_heading", "comp", "ana", "tri", "practice", "practice_text", "tag"):
            assert str(t.get(key, "")).strip(), (p.stem, key)
        assert len(t["names"]) == 12
        html = render_doc(t, p.stem)
        assert "href" not in html
    return {"sectors": HUES, "step_deg": STEP}


def wheel_svg(t):
    cx = cy = 80.0
    r_in, r_out, r_lab = 40.0, 68.0, 76.0
    out = ['<svg class="wheel" viewBox="0 0 160 160" style="width:160mm;height:160mm" direction="ltr">']
    for i in range(HUES):
        a0 = math.radians(i * STEP - 90 - STEP / 2)
        a1 = math.radians(i * STEP - 90 + STEP / 2)
        p0 = (cx + r_in * math.cos(a0), cy + r_in * math.sin(a0))
        p1 = (cx + r_out * math.cos(a0), cy + r_out * math.sin(a0))
        p2 = (cx + r_out * math.cos(a1), cy + r_out * math.sin(a1))
        p3 = (cx + r_in * math.cos(a1), cy + r_in * math.sin(a1))
        large = 1 if STEP > 180 else 0
        d = (f'M{p0[0]:.2f} {p0[1]:.2f} L{p1[0]:.2f} {p1[1]:.2f} '
             f'A{r_out:.2f} {r_out:.2f} 0 {large} 1 {p2[0]:.2f} {p2[1]:.2f} '
             f'L{p3[0]:.2f} {p3[1]:.2f} A{r_in:.2f} {r_in:.2f} 0 {large} 0 {p0[0]:.2f} {p0[1]:.2f} Z')
        out.append(f'<path d="{d}" fill="#fff" stroke="#111" stroke-width="0.7"/>')
        mid = math.radians(i * STEP - 90)
        lx, ly = cx + r_lab * math.cos(mid), cy + r_lab * math.sin(mid)
        weight = "700" if i in (0, 4, 8) else "400"
        out.append(f'<text x="{lx:.2f}" y="{ly + 1.2:.2f}" font-size="3.4" text-anchor="middle" font-weight="{weight}" fill="#111" stroke="none" font-family="sans-serif">{escape(t["names"][i])}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in - 1:.1f}" fill="none" stroke="#111" stroke-width="0.5"/>')
    out.append(f'<text x="{cx}" y="{cy - 2:.1f}" font-size="5" text-anchor="middle" fill="#111" stroke="none" font-family="sans-serif">{escape(t["wheel_heading"])}</text>')
    out.append(f'<text x="{cx}" y="{cy + 6:.1f}" font-size="3.2" text-anchor="middle" fill="#666" stroke="none" font-family="sans-serif">0° · 120° · 240°</text>')
    out.append("</svg>")
    return "".join(out)


def chips(n, label):
    return "".join('<div class="chip"></div>' for _ in range(n))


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
.wheel{display:block;margin:0 auto;direction:ltr}
.legend{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin-top:2mm;font-size:8.4pt}
.legend b{display:block;font-size:8.8pt}
.mix{display:flex;flex-direction:column;gap:2.2mm;margin:1.4mm 0 2.4mm}
.mrow{display:flex;align-items:center;gap:2.6mm;font-size:8.8pt}
.chip{width:11mm;height:11mm;border:.7pt solid #111;flex:none}
.chip.small{width:9mm;height:9mm}
.tint{display:flex;gap:2mm;margin:1.4mm 0 2.4mm}
.scheme{display:flex;align-items:center;gap:3mm;margin-bottom:1.8mm;font-size:8.6pt}
.scheme .lbl{width:58mm;flex:none;font-weight:700}
.scheme .chips{display:flex;gap:2mm}
.box{border:.7pt solid #555;padding:2mm 2.6mm;margin-top:2mm}
.box p{margin:0;font-size:8.8pt;line-height:1.34}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    {wheel_svg(t)}
    <div class="legend"><div><b>{escape(t['primaries'])}</b>0° · 120° · 240°</div><div><b>{escape(t['secondaries'])}</b>60° · 180° · 300°</div><div><b>{escape(t['tertiaries'])}</b>30° · 90° · 150° · 210° · 270° · 330°</div></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    mixes = "".join(f'<div class="mrow">{chips(1,"")}<span>{escape(t[k])}</span></div>' for k in ("mix1", "mix2", "mix3"))
    schemes = "".join(f'<div class="scheme"><span class="lbl">{escape(t[k])}</span><span class="chips">{chips(3,"")}</span></div>' for k in ("comp", "ana", "tri"))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['mix_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="mix">{mixes}</div>
    <h2>{escape(t['tint_heading'])}</h2><p class="lead" style="font-size:8.8pt">{escape(t['tint_text'])}</p>
    <div class="tint">{chips(5,"")}</div>
    <h2>{escape(t['schemes_heading'])}</h2>
    {schemes}
    <div class="box"><b>{escape(t['practice'])}</b><p>{escape(t['practice_text'])}</p></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def render_doc(t, lang):
    direction = "rtl" if lang == "ar" else "ltr"
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(t['title'])}</title><style>{CSS}</style></head>
<body>{page1(t)}{page2(t)}</body>
</html>
"""


def main():
    print(verify())
    for path in sorted((HERE / "translations").glob("*.json")):
        t = json.loads(path.read_text(encoding="utf-8"))
        out = EDITIONS / path.stem
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(render_doc(t, path.stem), encoding="utf-8")


if __name__ == "__main__":
    main()
