from pathlib import Path
from html import escape as h
import json

root=Path(__file__).resolve().parent
icons={
    "cup": '<path d="M8 13h20v11a7 7 0 0 1-7 7h-6a7 7 0 0 1-7-7zM28 15h4a4 4 0 0 1 0 8h-4M5 34h31"/>',
    "key": '<circle cx="12" cy="15" r="6"/><path d="m17 19 17 13-3 4-4-3-2 2-5-4 2-2-7-6"/><circle cx="11" cy="14" r="1"/>',
    "leaf": '<path d="M8 31c-2-15 6-23 26-23-1 22-10 28-26 23zM5 36 28 13M12 29l-1-7m9 0h7"/>',
    "book": '<path d="M20 13v20M20 13C15 9 9 8 4 10v21c5-2 11-1 16 2 5-3 11-4 16-2V10c-5-2-11-1-16 3zM8 15c3-.5 6-.1 9 1.5M8 20c3-.5 6-.1 9 1.5m6-5c3-1.6 6-2 9-1.5m-9 6.5c3-1.6 6-2 9-1.5"/>',
    "shoe": '<path d="M7 11v14L4 29v5h32v-5c0-4-4-6-8-6h-4l-6-12h-5l-2 7H7M4 29h31m-17-13 4 1m-2 3 4 1"/>',
    "kite": '<path d="m20 4 13 11-13 15L7 15zM7 15h26M20 4v26c0 3 7 2 6 6m-3-4 4-3m-3 5-4 1"/>',
    "bell": '<path d="M7 28c4-4 3-7 4-12a9 9 0 0 1 18 0c1 5 0 8 4 12zM5 31h30M16 34a4 4 0 0 0 8 0M18 7a2 2 0 0 1 4 0"/>',
    "spoon": '<path d="M29 6c-4-2-10 3-12 7-1 3 0 5 2 6L6 31a2.6 2.6 0 0 0 4 4l12-13c3 1 5-1 7-4 3-4 4-10 0-12z"/>',
}
def icon(name):
    return f'<svg viewBox="0 0 40 40" fill="none" stroke="#191919" stroke-width="1.55" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{icons[name]}</svg>'

def row(names, labels, a11y):
    inner="".join(f'<span class="slot" role="img" aria-label="{h(labels[i])}">{icon(i)}</span>' for i in names)
    return f'<div class="row" role="group" aria-label="{h(a11y)}">{inner}</div>'

def page(lang,t):
    rtl=lang=="ar"
    labels=t["labels"]
    before=row(("cup","key","leaf","book"),labels,t["before"])
    after=row(("cup","leaf","key","book"),labels,t["after"])
    cards="".join(f'<div class="card">{icon(i)}<span>{h(labels[i])}</span></div>' for i in icons)
    rules="".join(f'<li>{h(s)}</li>' for s in t["steps"])
    return f"""<!doctype html>
<html lang="{lang if lang!='pt' else 'pt-BR'}" dir="{'rtl' if rtl else 'ltr'}">
<head><meta charset="utf-8"><title>{h(t['title'])}</title><style>
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
html,body{{margin:0;padding:0;background:#fff;color:#151515}}
body{{font:10.7pt/1.34 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}}
main{{padding:11mm 12mm;width:210mm;height:297mm;position:relative}}
h1,h2,p,ol{{margin:0}} h1{{font-size:24pt;line-height:1.12;margin:1.8mm 0}}
h2{{font-size:12pt;font-weight:740;margin-block-end:1mm}}
.eyebrow{{font-size:9pt;font-weight:750}}
.intro{{font-size:11.5pt;margin-block-end:2mm}} .print{{font-size:9pt;color:#333}}
.rules{{margin-block:4mm 3mm;padding-block:2.4mm;border-block:1px solid #777}}
ol{{padding-inline-start:6mm}} li+li{{margin-block-start:1.2mm}}
.svg{{display:block}}
.example{{border:1px solid #777;border-radius:2.5mm;padding:2.4mm 3mm;margin-block-end:4mm}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-block:1.1mm}}
.pair>div{{border:1px solid #999;border-radius:1.8mm;padding:1.1mm 1.5mm}}
.label{{font-size:9pt;font-weight:700}}
.row{{direction:ltr;display:grid;grid-template-columns:repeat(4,1fr);gap:.9mm}}
.row svg{{width:100%;height:12mm;display:block}}
.answer{{font-size:10pt}}
.board{{position:absolute;inset-inline:12mm;bottom:20mm}}
.grid{{direction:ltr;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(2,39mm);border-inline-start:1px dashed #444;border-block-start:1px dashed #444}}
.card{{text-align:center;display:grid;justify-items:center;align-content:center;border-inline-end:1px dashed #444;border-block-end:1px dashed #444;gap:1.5mm;padding:1mm}}
.card svg{{width:28mm;height:25mm;display:block}}
.card span{{font-weight:740;font-size:10.6pt;line-height:1.2}}
footer{{position:absolute;inset-inline:12mm;bottom:11mm;display:flex;justify-content:space-between;font-size:8.3pt;color:#333}}
:lang(ar){{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}}
:lang(ar) h1{{line-height:1.28}}
</style></head>
<body><main>
<p class="eyebrow">{h(t['eyebrow'])}</p><h1>{h(t['title'])}</h1>
<p class="intro">{h(t['summary'])}</p><p class="print">{h(t['instructions'])}</p>
<section class="rules"><h2>{h(t['play'])}</h2><ol>{rules}</ol></section>
<section class="example"><h2>{h(t['example'])}</h2>
<div class="pair"><div><p class="label">{h(t['before'])}</p>{before}</div><div><p class="label">{h(t['after'])}</p>{after}</div></div>
<p class="answer">{h(t['answer'])}</p></section>
<section class="board"><h2>{h(t['cut'])}</h2><div class="grid">{cards}</div></section>
<footer><span>{h(t['footer'])}</span><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></body></html>
"""

languages=("en","zh","es","fr","sw","pt","ar")
meta=json.loads((root/"meta.json").read_text(encoding="utf-8"))
for lang in languages:
    t=json.loads((root/"translations"/f"{lang}.json").read_text(encoding="utf-8"))
    assert set(t["labels"])==set(icons) and len(t["steps"])==4
    assert all(meta["i18n"][lang][k]==t[k] for k in ("title","summary","instructions"))
    out=root/"editions"/lang/"source.html"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(page(lang,t),encoding="utf-8")

b=("cup","key","leaf","book")
a=("cup","leaf","key","book")
assert {x for x in b}=={x for x in a}
assert [i+1 for i,(x,y) in enumerate(zip(b,a)) if x!=y]==[2,3]
