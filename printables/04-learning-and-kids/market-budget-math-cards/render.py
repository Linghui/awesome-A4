"""Render vector-only, single-sheet fictional market puzzles."""
from html import escape as h
from itertools import combinations
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
PRICES = (2, 3, 5, 7)
A_FUNDS, B_FUNDS, B_CHANGE = 13, 17, 5
A = sorted((sum(PRICES[i] for i in basket), basket)
           for basket in combinations(range(4), 3) if 0 in basket)
B = [basket for basket in combinations(range(4), 2)
     if B_FUNDS - sum(PRICES[i] for i in basket) == B_CHANGE]
assert A[0] == (10, (0, 1, 2)) and A[0][0] < A[1][0]
assert A_FUNDS - A[0][0] == 3 and B == [(2, 3)]

ICONS = (
    'M7 29c0-7 9-13 22-13s22 6 22 13v6c0 3-3 5-7 5H14c-4 0-7-2-7-5Zm10-3 6-5m3 5 6-5m3 5 6-5',
    'M29 19c-4 0-6 4-8 8-3 5-7 7-7 13 0 6 7 10 15 10s15-4 15-10c0-6-4-8-7-13-2-4-4-8-8-8Zm0 0v-7c0-4 2-5 5-6m-5 8c-4 0-8-2-10-6 6-1 9 1 10 6',
    'M14 15h31v34H14zm5-5h31v34m-29-20h16m-16 7h16m-16 7h12',
    'M12 24h34a6 6 0 0 1 6 6v9a6 6 0 0 1-6 6H12a6 6 0 0 1-6-6v-9a6 6 0 0 1 6-6Zm-1 13h36M43 11a3 3 0 1 0 6 0 3 3 0 1 0-6 0Zm-11 5a2 2 0 1 0 4 0 2 2 0 1 0-4 0Z',
)
CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{padding:0;margin:0;color:#161616;background:#fff}
main{width:210mm;min-height:297mm;padding:12mm 13mm;font:11.5pt/1.43 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
h1,h2,p{margin:0}
h1{font-size:25pt;line-height:1.18;margin:1mm 0 2.5mm}
h2{font-size:14pt;line-height:1.25;margin-bottom:1.5mm}
.kicker,.print,.foot{font-size:9pt;color:#333}
.kicker{font-weight:bold}
.print{margin-top:2mm}
header{padding-bottom:4mm;border-bottom:.35mm solid #333}
.shop{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2.5mm;margin:4mm 0}
.item{min-width:0;border:.25mm solid #555;border-radius:2mm;text-align:center;padding:2mm 1mm 2.5mm}
.item strong{display:block;font-size:11pt}
.item svg{width:12mm;height:12mm;display:block;margin:0 auto .6mm;fill:none;stroke:#151515;stroke-width:2.1;stroke-linecap:round;stroke-linejoin:round}
.task{border:.3mm solid #444;border-radius:2mm;margin:4mm 0;padding:3mm 4mm}
.stamp{display:inline-block;vertical-align:middle;font-size:10pt;border:.24mm solid;width:7mm;text-align:center;margin-inline-end:2mm;line-height:1.42}
.task p{margin-bottom:2mm}
.lines{display:grid;grid-template-columns:1.4fr 1fr;column-gap:4mm}
.line{font-size:10pt;font-weight:bold;border-bottom:.2mm solid #777;min-height:10mm;padding-top:1mm}
.line:first-child{grid-column:1/-1}
.work{position:relative;min-height:16mm;border-bottom:.2mm solid #777;padding-top:1mm}
.work:after{content:"";position:absolute;inset-inline:0;bottom:7mm;border-bottom:.2mm solid #777}
.key{border-top:.3mm dashed #555;padding-top:2.5mm;margin-top:5mm}
.key h2{font-size:12pt;margin-bottom:1mm}.key p{font-size:10.1pt;margin-bottom:1mm}
.foot{margin-top:3mm}
'''
def badge(i):
    return '<b class="stamp" dir="ltr">%d</b>' % i

for tr in sorted((ROOT/'translations').glob('*.json')):
    t = json.loads(tr.read_text(encoding='utf-8'))
    lang = 'pt-BR' if tr.stem == 'pt' else tr.stem
    direction = 'rtl' if lang == 'ar' else 'ltr'
    shop = ''.join(
        f'<div class="item"><svg viewBox="0 0 58 58" aria-hidden="true"><path d="{ico}"/></svg>'
        f'<strong>{h(name)}</strong>{h(t["price"].format(p=price))}</div>'
        for name, price, ico in zip(t['items'], PRICES, ICONS, strict=True))
    tasks = ''
    for idx,(title, description) in enumerate(t['tasks'],1):
        description = description.format(a=A_FUNDS,b=B_FUNDS,c=B_CHANGE)
        tasks += (f'<section class="task"><h2>{badge(idx)}{h(title)}</h2><p>{h(description)}</p>'
                  '<div class="lines">'+''.join(f'<div class="line">{h(label)}</div>' for label in t['lines'])
                  +f'</div><div class="work">{h(t["work"])}</div></section>')
    key = ''.join(f'<p><bdi>{n}.</bdi> {h(x)}</p>' for n,x in enumerate(t['answers'],1))
    edition = ROOT/'editions'/tr.stem
    edition.mkdir(parents=True,exist_ok=True)
    (edition/'source.html').write_text(f'''<!doctype html>
<html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{h(t['title'])}</title><style>{CSS}</style>
<body><main><header><p class="kicker">{h(t['eyebrow'])}</p><h1>{h(t['title'])}</h1><p>{h(t['intro'])}</p><p class="print">{h(t['print'])}</p></header>
<div class="shop">{shop}</div>{tasks}
<section class="key"><h2>{h(t['key'])}</h2>{key}</section>
<footer class="foot"><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>
''',encoding='utf-8')
