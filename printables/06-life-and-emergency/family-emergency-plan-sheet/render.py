#!/usr/bin/env python3
"""Render a two-page household emergency plan and practice checklist."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
KEYS = [
    "title", "summary", "instructions", "privacy", "people_heading", "people_note",
    "meet_heading", "meet1", "meet2", "meet3", "contacts_heading", "contact1", "contact2",
    "contact3", "docs_heading", "docs_text", "practice_heading", "practice_text",
    "example_heading", "example_text", "sources_heading", "sources_text", "disclaimer", "tag",
    "check_heading", "check1", "check2", "check3", "check4", "check5",
]


def verify():
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7, len(files)
    for path in files:
        t = json.loads(path.read_text(encoding="utf-8"))
        missing = [k for k in KEYS if not str(t.get(k, "")).strip()]
        assert not missing, (path.stem, missing)
        html = render_doc(t, path.stem)
        assert html.count('class="line"') == 16, (path.stem, html.count('class="line"'))
        assert html.count('class="check"') == 5
        assert "Ready.gov" in t["sources_text"] or "ready.gov" in t["sources_text"]
        assert "href" not in html
        assert "not first-aid" in t["disclaimer"] or "不是急救" in t["disclaimer"] or "pas un guide" in t["disclaimer"] or "no una guía" in t["disclaimer"] or "si mwongozo" in t["disclaimer"] or "não um guia" in t["disclaimer"] or "ليست دليلاً" in t["disclaimer"]
    return {"languages": 7, "fill_lines": 16, "checks": 5}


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
h2{font-size:10.6pt;margin:0 0 1.2mm;font-weight:700}
.privacy{border:.7pt solid #777;padding:1.8mm 2.6mm;font-size:7.8pt;line-height:1.32;margin-bottom:2.4mm}
.people{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm 6mm;margin-bottom:2mm}
.line{border-bottom:.5pt solid #777;height:7mm}
.note{font-size:8pt;color:#555;margin:0 0 1.2mm}
.rows{display:flex;flex-direction:column;gap:1.6mm;margin-bottom:2.4mm}
.row{display:flex;gap:3mm;align-items:flex-end}
.row .lbl{width:52mm;flex:none;font-size:8.6pt;font-weight:700}
.row .line{flex:1}
.box{border:.6pt solid #777;padding:2mm;margin-bottom:2.4mm}
.box .line{border-bottom:.4pt solid #aaa;height:6mm}
.dates{display:flex;gap:8mm}
.dates .row{flex:1}
.checklist{display:flex;flex-direction:column;gap:2.4mm;margin-bottom:2.4mm}
.checkitem{display:flex;gap:2.6mm;align-items:flex-start;font-size:9pt;line-height:1.34}
.check{flex:none;width:5mm;height:5mm;border:.8pt solid #111;margin-top:.4mm}
.example{border-inline-start:2mm solid #111;padding:1.6mm 2.4mm;font-size:8.8pt;line-height:1.34;margin-bottom:2.6mm}
.sources{border-top:1pt solid #111;padding-top:1.8mm;margin-top:auto}
.sources p{font-size:7.6pt;margin:0 0 1mm;line-height:1.3}
.disclaimer{font-size:8pt;border:.7pt solid #555;padding:2mm 2.6mm;margin-top:2.2mm;line-height:1.32}
footer{margin-top:2mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .example{border-inline-start:2mm solid #111}
"""


def page1(t):
    people = "".join('<div class="line"></div>' for _ in range(6))
    meets = "".join(f'<div class="row"><span class="lbl">{escape(t[k])}</span><div class="line"></div></div>' for k in ("meet1", "meet2", "meet3"))
    contacts = "".join(f'<div class="row"><span class="lbl">{escape(t[k])}</span><div class="line"></div></div>' for k in ("contact1", "contact2", "contact3"))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="privacy">{escape(t['privacy'])}</div>
    <h2>{escape(t['people_heading'])}</h2><p class="note">{escape(t['people_note'])}</p>
    <div class="people">{people}</div>
    <h2>{escape(t['meet_heading'])}</h2><div class="rows">{meets}</div>
    <h2>{escape(t['contacts_heading'])}</h2><div class="rows">{contacts}</div>
    <h2>{escape(t['docs_heading'])}</h2><p class="note">{escape(t['docs_text'])}</p>
    <div class="box"><div class="line"></div><div class="line"></div></div>
    <h2>{escape(t['practice_heading'])}</h2><p class="note">{escape(t['practice_text'])}</p>
    <div class="dates">
      <div class="row"><span class="lbl"><bdi dir="ltr">1</bdi></span><div class="line"></div></div>
      <div class="row"><span class="lbl"><bdi dir="ltr">2</bdi></span><div class="line"></div></div>
    </div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    checks = "".join(f'<div class="checkitem"><span class="check"></span><span>{escape(t[f"check{i}"])}</span></div>' for i in range(1, 6))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['check_heading'])}</h1><p class="lead">{escape(t['practice_text'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="example"><h2>{escape(t['example_heading'])}</h2>{escape(t['example_text'])}</section>
    <div class="checklist">{checks}</div>
    <div class="privacy">{escape(t['privacy'])}</div>
    <div class="sources"><h2>{escape(t['sources_heading'])}</h2><p>{escape(t['sources_text'])}</p></div>
    <div class="disclaimer">{escape(t['disclaimer'])}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def render_doc(t, lang):
    direction = "rtl" if lang == "ar" else "ltr"
    return f"""<!DOCTYPE html>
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


def main():
    print(verify())
    for path in sorted((HERE / "translations").glob("*.json")):
        lang = path.stem
        t = json.loads(path.read_text(encoding="utf-8"))
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(render_doc(t, lang), encoding="utf-8")


if __name__ == "__main__":
    main()
