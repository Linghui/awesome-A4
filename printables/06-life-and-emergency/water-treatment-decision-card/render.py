#!/usr/bin/env python3
"""Render a two-page, sourced household water-treatment decision card."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
REQUIRED = [
    "title", "summary", "instructions", "cloudy_heading", "cloudy_text", "methods_heading",
    "boil_title", "boil_text", "chlorine_title", "chlorine_text", "filter_title", "filter_text",
    "sun_title", "sun_text", "danger_heading", "danger_text", "store_heading", "store1", "store2",
    "store3", "help_heading", "help_text", "sources_heading", "sources_text", "disclaimer", "tag",
]
CDC_URL = "https://www.cdc.gov/global-water-sanitation-hygiene/about/about-household-water-treatment.html"
WHO_URL = "https://www.who.int/teams/environment-climate-change-and-health/water-sanitation-and-health/water-safety-and-quality/household-water-treatment-and-safe-storage"
DANGER_WORDS = {
    "en": "bottled", "zh": "瓶装", "fr": "bouteille", "es": "embotellada",
    "sw": "chupa", "pt": "engarrafada", "ar": "معبّأ",
}


def verify():
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7, len(files)
    for path in files:
        t = json.loads(path.read_text(encoding="utf-8"))
        missing = [k for k in REQUIRED if not str(t.get(k, "")).strip()]
        assert not missing, (path.stem, missing)
        assert "1" in t["boil_text"] and "3" in t["boil_text"], path.stem
        assert "6" in t["sun_text"] and "2" in t["sun_text"], path.stem
        assert DANGER_WORDS[path.stem].lower() in t["danger_text"].lower(), path.stem
        assert "CDC" in t["sources_text"] and ("WHO" in t["sources_text"] or "OMS" in t["sources_text"]), path.stem
    sources = (HERE / "sources.md").read_text(encoding="utf-8")
    assert CDC_URL in sources and WHO_URL in sources
    assert "not a substitute" in sources.lower() or "不替代" in sources
    return {"languages": 7, "pages": 2}


def icon(name):
    head = '<svg class="icon" viewBox="0 0 24 24" width="14mm" height="14mm" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">'
    if name == "cloud":
        body = '<path d="M7 17h10a3 3 0 0 0 0-6 5 5 0 0 0-9.6-1.6A3.6 3.6 0 0 0 7 17z" stroke-width="1.1"/><path d="M9 20l1.2 1.4M13 20l1.2 1.4" stroke-width="1"/>'
    elif name == "boil":
        body = '<path d="M5 11h14l-1.4 7.2a2 2 0 0 1-2 1.6H8.4a2 2 0 0 1-2-1.6z" stroke-width="1.1"/><path d="M9 4c-1.4 2 1.4 2.4 0 4.4M14 3.6c-1.4 2 1.4 2.4 0 4.4" stroke-width="1"/>'
    elif name == "chlorine":
        body = '<path d="M9 3h6v3l2 3v10a2 2 0 0 1-2 2h-6a2 2 0 0 1-2-2V9l2-3z" stroke-width="1.1"/><path d="M12 12v6M9.4 15h5.2" stroke-width="1.1"/>'
    elif name == "filter":
        body = '<path d="M4 4h16l-6.2 8v7.5l-3.6-2V12z" stroke-width="1.1"/><path d="M8 8h8" stroke-width="0.8"/>'
    elif name == "sun":
        body = '<circle cx="12" cy="10" r="3.2" stroke-width="1.1"/><path d="M12 3v2M12 15v2M5.5 10h2M16.5 10h2M7.4 5.4l1.4 1.4M15.2 13.2l1.4 1.4M16.6 5.4l-1.4 1.4M8.8 13.2l-1.4 1.4" stroke-width="0.9"/><path d="M9 19h6" stroke-width="1"/>'
    else:
        body = '<path d="M12 3L2.5 20h19z" stroke-width="1.1"/><path d="M12 9v5M12 17v.8" stroke-width="1.2"/>'
    return head + body + "</g></svg>"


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
.box{border:.7pt solid #555;padding:2.2mm 2.8mm;margin-bottom:2.4mm;display:flex;gap:3mm;align-items:flex-start}
.box .txt{flex:1}
.box p{font-size:8.6pt;line-height:1.34;margin:0}
.icon{flex:none;display:block}
.methods{display:flex;flex-direction:column;gap:2mm;flex:1;margin-bottom:2.4mm}
.method{border:.7pt solid #555;padding:2.2mm 2.8mm;display:flex;gap:5mm;align-items:center;flex:1}
.method .top{display:flex;gap:2.6mm;align-items:center;width:54mm;flex:none}
.method h3{font-size:10.4pt;margin:0;font-weight:700}
.method p{font-size:8.8pt;line-height:1.36;margin:0;flex:1}
.danger{border:1.1pt solid #111;padding:2.2mm 2.8mm;display:flex;gap:3mm;align-items:flex-start}
.danger h2{margin-bottom:.8mm}
.danger p{font-size:8.5pt;line-height:1.32;margin:0}
.store{display:flex;flex-direction:column;gap:2.2mm;margin-bottom:2.6mm}
.store .item{display:flex;gap:2.6mm;align-items:flex-start;font-size:9pt;line-height:1.34}
.boxnum{flex:none;width:6mm;height:6mm;border:.8pt solid #111;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:7.6pt;font-weight:700}
.help{border:.7pt dashed #555;padding:2.2mm 2.8mm;margin-bottom:2.6mm}
.help p{font-size:8.7pt;margin:0;line-height:1.34}
.plan{border:.7pt solid #555;padding:2.4mm 3mm;margin-bottom:2.6mm}
.pline{display:flex;gap:3mm;align-items:flex-end;margin-bottom:2.2mm}
.pline span{width:46mm;flex:none;font-size:8.6pt;font-weight:700}
.pline .line{flex:1;border-bottom:.6pt solid #777;height:5mm}
.sources{border-top:1pt solid #111;padding-top:1.8mm;margin-top:auto}
.sources p{font-size:7.6pt;margin:0 0 1mm;line-height:1.3}
.sources a{color:#111;text-decoration:none}
.disclaimer{font-size:8pt;border:.7pt solid #555;padding:2mm 2.6mm;margin-top:2.2mm;line-height:1.32}
footer{margin-top:2mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="box">{icon('cloud')}<div class="txt"><h2>{escape(t['cloudy_heading'])}</h2><p>{escape(t['cloudy_text'])}</p></div></div>
    <h2>{escape(t['methods_heading'])}</h2>
    <div class="methods">
      <div class="method"><div class="top">{icon('boil')}<h3>{escape(t['boil_title'])}</h3></div><p>{escape(t['boil_text'])}</p></div>
      <div class="method"><div class="top">{icon('chlorine')}<h3>{escape(t['chlorine_title'])}</h3></div><p>{escape(t['chlorine_text'])}</p></div>
      <div class="method"><div class="top">{icon('filter')}<h3>{escape(t['filter_title'])}</h3></div><p>{escape(t['filter_text'])}</p></div>
      <div class="method"><div class="top">{icon('sun')}<h3>{escape(t['sun_title'])}</h3></div><p>{escape(t['sun_text'])}</p></div>
    </div>
    <div class="danger">{icon('danger')}<div class="txt"><h2>{escape(t['danger_heading'])}</h2><p>{escape(t['danger_text'])}</p></div></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['store_heading'])}</h1><p class="lead">{escape(t['help_text'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <h2>{escape(t['store_heading'])}</h2>
    <div class="store">
      <div class="item"><span class="boxnum">1</span><span>{escape(t['store1'])}</span></div>
      <div class="item"><span class="boxnum">2</span><span>{escape(t['store2'])}</span></div>
      <div class="item"><span class="boxnum">3</span><span>{escape(t['store3'])}</span></div>
    </div>
    <div class="help"><h2>{escape(t['help_heading'])}</h2><p>{escape(t['help_text'])}</p></div>
    <div class="plan"><h2>{escape(t['plan_heading'])}</h2>
      <div class="pline"><span>{escape(t['plan1'])}</span><div class="line"></div></div>
      <div class="pline"><span>{escape(t['plan2'])}</span><div class="line"></div></div>
      <div class="pline"><span>{escape(t['plan3'])}</span><div class="line"></div></div>
      <div class="pline"><span>{escape(t['plan4'])}</span><div class="line"></div></div>
    </div>
    <div class="sources"><h2>{escape(t['sources_heading'])}</h2>
      <p>{escape(t['sources_text'])}</p>
      <p><bdi dir="ltr">cdc.gov/global-water-sanitation-hygiene · Household Water Treatment</bdi></p>
      <p><bdi dir="ltr">who.int/water-sanitation-health · Household water treatment and safe storage</bdi></p>
    </div>
    <div class="disclaimer">{escape(t['disclaimer'])}</div>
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
{page1(t)}
{page2(t)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
