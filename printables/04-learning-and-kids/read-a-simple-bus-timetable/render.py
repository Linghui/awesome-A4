"""Build self-contained HTML from hand-localized text. The repository builds PDF/PNG."""
import json
import re
from pathlib import Path
from html import escape

BASE = Path(__file__).resolve().parent
ROUTES = [
    ('A', [('park', ('08:05','09:05','10:05')),('market', ('08:22','09:22','10:22')),('library', ('08:34','09:34','10:34'))]),
    ('B', [('market', ('08:25','08:45','09:40')),('sports', ('08:38','08:58','09:53'))]),
]
CSS = """
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{color:#172934;font:11pt 'Noto Sans',sans-serif}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif;font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body{margin:0}
header{border-block:2px solid #172934;padding-block:2mm;margin-bottom:2.5mm}
h1{font-size:21pt;line-height:1.25;margin:0 0 1.6mm}
h2{font-size:13pt;line-height:1.35;margin:0 0 1.5mm}
p{margin:0}
main{max-width:190mm;margin:auto}
.fiction{padding:1.2mm 2mm;border-inline-start:2px solid #526e77;font-size:9.6pt;margin-bottom:1.8mm}
.clock{font-size:10pt;line-height:1.45;margin-bottom:3mm}
.routes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm;margin-bottom:4mm;align-items:start}
table{inline-size:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.45;font-variant-numeric:tabular-nums}
caption{text-align:start;font-size:12pt;border-block-end:2px solid #172934;padding:1.2mm 0}
th,td{padding:1.7mm .8mm;border-block-end:1px solid #788990;text-align:start}
td{text-align:center}
.cards,.solutions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.3mm}
.q,.a{line-height:1.43;font-size:10pt;display:flex;gap:1.8mm;align-items:baseline}
.q{border:1px solid #607781;border-radius:2mm;padding:2mm;flex-direction:column;gap:.6mm;justify-content:space-between;min-height:24mm}
.q p{display:flex;align-items:baseline;gap:1.8mm}
.n{padding-inline:.5mm}
.write{content:'';inline-size:65%;height:3mm;border-bottom:1px solid #607781;align-self:end;margin-block-end:1mm}
.fold{border-top:1.5px dashed #4e646e;margin-block:4mm 2.6mm;padding-top:1.4mm;font-size:9pt}
.a{border-top:1px solid #9eaab0;padding-top:1.4mm}
footer{border-top:1px solid #607781;margin-top:3mm;padding-top:1.3mm;font-size:8.5pt}
@media screen{body{padding:4vw}}
@media screen and (max-width:600px){.routes,.cards,.solutions{grid-template-columns:1fr}}
"""
def safe(value):
    return re.sub(r'\d{2}:\d{2}',r'<bdi dir="ltr">\g<0></bdi>',escape(value))
def timetable(route, rows, d):
    out=[]
    target=[f'<bdi dir="ltr">{route}-{i}</bdi>' for i in (1,2,3)]
    for stop,times in rows:
        cells=''.join(f'<td>{safe(t)}</td>' for t in times)
        out.append(f'<tr><th scope="row">{safe(d[stop])}</th>{cells}</tr>')
    headers=''.join(f'<th scope="col">{t}</th>' for t in target)
    return f'<table><caption>{safe(d["route"])} <bdi dir="ltr">{route}</bdi></caption><thead><tr><th scope="col">{safe(d["stop"])}</th>{headers}</tr></thead><tbody>{"".join(out)}</tbody></table>'
def html(d,l):
    tables=''.join(timetable(name,rows,d) for name,rows in ROUTES)
    dir='rtl' if l=='ar' else 'ltr'
    park,market,library = [x[1] for x in ROUTES[0][1]]
    departures,arrivals = [x[1] for x in ROUTES[1][1]]
    times=[dict(a=park[0],b=market[0]),dict(a=park[1],b=library[1]),
           dict(a=market[0],b=market[1]),dict(a=departures[0],b=departures[1],c=arrivals[1])]
    quiz=''.join(f'<div class="q"><p><bdi class="n" dir="ltr">{n}.</bdi><span>{safe(q)}</span></p><div class="write" aria-hidden="true"></div></div>' for n,q in enumerate(d['questions'],1))
    answers=''.join(f'<p class="a"><bdi class="n" dir="ltr">{n}.</bdi><span>{safe(a.format(**t))}</span></p>' for n,(a,t) in enumerate(zip(d['solutions'],times,strict=True),1))
    return f"""<!doctype html><html lang="{l}" dir="{dir}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{safe(d['title'])}</title>
<style>{CSS}</style><main><header><h1>{safe(d['title'])}</h1><p>{safe(d['summary'])}</p></header><p class="fiction">{safe(d['fictional'])}</p><p class="clock">{safe(d['clock'])}</p>
<div class="routes">{tables}</div><h2>{safe(d['try'])}</h2><div class="cards">{quiz}</div><h2 class="fold">{safe(d['answers'])}</h2><div class="solutions">{answers}</div>
<footer>{safe(d['instructions'])} · CC0 1.0</footer></main></html>"""
if __name__=='__main__':
    for src in sorted((BASE/'translations').glob('*.json')):
        folder=BASE/'editions'/src.stem
        folder.mkdir(parents=True,exist_ok=True)
        (folder/'source.html').write_text(html(json.loads(src.read_text()),src.stem),encoding='utf-8')
