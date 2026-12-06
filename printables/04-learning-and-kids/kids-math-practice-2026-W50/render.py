#!/usr/bin/env python3
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "scripts"))
from cloud_daily_engine import ARITH_I18N, font_for

d = json.loads((HERE / "problems.json").read_text(encoding="utf-8"))
ed_root = HERE / "editions"
trans_dir = HERE / "translations"
trans_dir.mkdir(exist_ok=True)

def grid_items(lst, fmt):
    return "".join(f'<div class="prob" dir="ltr">{fmt(i+1, item)}</div>' for i, item in enumerate(lst))

for lang, t in ARITH_I18N.items():
    title, sub, name_line, h1, h2, h3, h4, ans_lbl, score_lbl = t
    (trans_dir / f"{lang}.json").write_text(json.dumps({"title": title, "sub": sub}, ensure_ascii=False, indent=2), encoding="utf-8")
    dir_attr = ' dir="rtl"' if lang == "ar" else ""
    out_dir = ed_root / lang
    out_dir.mkdir(parents=True, exist_ok=True)

    p1 = f"""
    <div class="sec"><h2>{html.escape(h1)}</h2><div class="pgrid">{grid_items(d['adds'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h2)}</h2><div class="pgrid">{grid_items(d['subs'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} − {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h3)}</h2><div class="pgrid">{grid_items(d['muls'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} × {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h4)}</h2><div class="pgrid">{grid_items(d['miss'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + ____ = {x[2]}')}</div></div>
    """
    p2 = f"""
    <div class="sec"><h2>{html.escape(h1)}</h2><div class="pgrid ans">{grid_items(d['adds'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + {x[1]} = <b>{x[0]+x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h2)}</h2><div class="pgrid ans">{grid_items(d['subs'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} − {x[1]} = <b>{x[0]-x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h3)}</h2><div class="pgrid ans">{grid_items(d['muls'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} × {x[1]} = <b>{x[0]*x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h4)}</h2><div class="pgrid ans">{grid_items(d['miss'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + <b>{x[1]}</b> = {x[2]}')}</div></div>
    """

    doc = f"""<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="UTF-8">
<title>{html.escape(title)} ({d['tag']})</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: {font_for(lang)}; color: #111; background: #fff; }}
  .page {{ width: 210mm; height: 297mm; padding: 11mm 12mm 9mm 12mm; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; overflow: hidden; }}
  .page:last-child {{ page-break-after: auto; }}
  header {{ border-bottom: 1.5pt solid #111; padding-bottom: 2.5mm; display: flex; justify-content: space-between; align-items: flex-end; gap: 6mm; }}
  h1 {{ font-size: 15pt; font-weight: 900; }}
  .sub {{ font-size: 8pt; color: #444; margin-top: 1mm; }}
  .meta-r {{ text-align: end; font-size: 8.2pt; font-weight: 700; white-space: nowrap; }}
  .sec {{ margin-top: 4.5mm; border: 0.8pt solid #222; border-radius: 2mm; padding: 3mm 4mm 3.5mm 4mm; }}
  h2 {{ font-size: 10pt; font-weight: 800; border-bottom: 0.5pt solid #ccc; padding-bottom: 1.2mm; margin-bottom: 2.5mm; }}
  .pgrid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3.2mm 5mm; font-size: 10.2pt; }}
  .prob span {{ color: #666; font-size: 8.2pt; font-weight: 700; margin-right: 1mm; }}
  .pgrid.ans b {{ text-decoration: underline; }}
  .score-box {{ margin-top: 4mm; text-align: end; font-size: 10pt; font-weight: 800; }}
  footer {{ border-top: 0.6pt solid #bbb; padding-top: 1.8mm; font-size: 7pt; color: #555; display: flex; justify-content: space-between; }}
</style>
</head>
<body>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(title)}</h1><div class="sub">{html.escape(sub)}</div></div>
        <div class="meta-r">{html.escape(name_line)}<br>{d['tag']} · {lang.upper()}</div>
      </header>
      {p1}
      <div class="score-box">{html.escape(score_lbl)}</div>
    </div>
    <footer><span>awesome-A4 · CC0 Free Education ({lang.upper()})</span><span>linghui.github.io/awesome-A4 · 1/2</span></footer>
  </section>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(title)} — {html.escape(ans_lbl)}</h1><div class="sub">{d['tag']} · {lang.upper()}</div></div>
        <div class="meta-r">KEY · 48/48</div>
      </header>
      {p2}
    </div>
    <footer><span>awesome-A4 · CC0 Free Education ({lang.upper()})</span><span>linghui.github.io/awesome-A4 · 2/2</span></footer>
  </section>
</body>
</html>
"""
    (out_dir / "source.html").write_text(doc, encoding="utf-8")
