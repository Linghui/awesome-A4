#!/usr/bin/env python3
"""Build self-contained, single-page A4 Moon sketch logs and course metadata."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = ("en","zh","es","fr","sw","pt","ar")
STYLE = """@page{size:A4;margin:0}
*{box-sizing:border-box}
html{background:#fff;color:#171717}
body{margin:0;padding:13mm;font:11pt/1.35 "Noto Sans","Noto Sans CJK SC",sans-serif}
[lang="ar"] body{font-family:"Noto Naskh Arabic",sans-serif;font-size:13pt}
h1{font-size:22pt;line-height:1.16;margin:0 0 2mm;max-width:100%}
p{margin:0 0 2mm}
.print,.note{font-size:.86em}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin:4mm 0}
article{border:.75pt solid #555;border-radius:2mm;padding:4mm;break-inside:avoid;min-height:80mm}
.head,.where,.why{display:flex;gap:2mm;align-items:baseline;font-size:.85em}
.head .line,.where .line,.why .line{min-height:4mm;flex:1}
.num{border:.75pt solid #555;border-radius:50%;height:6mm;width:6mm;display:inline-grid;place-items:center;font:bold 10pt sans-serif;flex:none}
.where{margin-top:2mm}
.circle{border:.8pt solid #777;width:43mm;height:43mm;border-radius:50%;margin:3mm auto}
.check{width:3.5mm;height:3.5mm;border:.8pt solid #555;display:inline-block;margin-inline-end:1mm;vertical-align:middle}
.why{margin-top:1mm}
.line{border-block-end:.65pt solid #666}
.response{height:8mm}
footer{display:flex;justify-content:space-between;gap:4mm;align-items:baseline;margin-block-start:3mm}
footer p{margin:0}
footer bdi{white-space:nowrap;font:8pt sans-serif}
"""

def page(lang, t):
    e = {k:html.escape(v) for k,v in t.items()}
    cards = []
    for n in range(1,5):
        cards.append(f"""<article aria-label="{n}">
<div class="head"><b class="num">{n}</b><span>{e['date']}</span><i class="line"></i><span>{e['time']}</span><i class="line"></i></div>
<div class="where"><span>{e['where']}</span><i class="line"></i></div>
<div class="circle" aria-hidden="true"></div>
<div class="why"><span><i class="check"></i>{e['miss']}</span><span>{e['why']}</span><i class="line"></i></div>
</article>""")
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}"><head><meta charset="utf-8">
<title>{e['title']} | AwesomeA4</title><style>{STYLE}</style></head>
<body><main><header><h1>{e['title']}</h1>
<p>{e['step']}</p><p>{e['sketch']}</p><p class="print">{e['instructions']}</p></header>
<div class="grid">{''.join(cards)}</div>
<section><strong>{e['compare']}</strong><div class="response line"></div><div class="response line"></div></section>
<footer><p class="note">{e['note']}</p><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></body></html>"""

def main():
    data = {}
    for lang in LANGS:
        data[lang] = json.loads((ROOT/"translations"/f"{lang}.json").read_text())
        folder = ROOT/"editions"/lang
        folder.mkdir(parents=True,exist_ok=True)
        (folder/"source.html").write_text(page(lang,data[lang]), encoding="utf-8")
    fields = ("title","summary","instructions")
    meta = {"id":ROOT.name,"category":"04-learning-and-kids","license":"CC0-1.0",
            "pages":1,"orientation":"portrait","print_mode":"single-sided",
            "tools_needed":["pencil"],"ink_friendly":True,"created_at":"2026-12-07",
            "tags":["moon","observing","astronomy"],"languages":list(LANGS),
            "i18n":{lang:{k:t[k] for k in fields} for lang,t in data.items()}}
    for lang in ("en","zh"):
        for field in fields:
            meta[f"{field}_{lang}"] = data[lang][field]
    (ROOT/"meta.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

if __name__ == "__main__":
    main()
