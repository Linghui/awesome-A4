from pathlib import Path
from html import escape
from itertools import product
from fractions import Fraction
import json,re
D=Path(__file__).resolve().parent
FACETS=('circle','stripe')
ROWS=dict(zip('ABCD',product(FACETS,repeat=2)))
assert ROWS=={'A':('circle','circle'),'B':('circle','stripe'),'C':('stripe','circle'),'D':('stripe','stripe')}
weight=lambda _:Fraction(1,2)*Fraction(1,2)
assert sum(map(weight,ROWS))==1 and all(weight(k)==Fraction(1,4) for k in ROWS)
matching=[k for k,(a,b) in ROWS.items() if a==b]
different=[k for k,(a,b) in ROWS.items() if a!=b]
stripes_first=[k for k,(a,b) in ROWS.items() if a=='stripe']
circle_after=[k for k in stripes_first if ROWS[k][1]=='circle']
assert matching==['A','D'] and different==['B','C']
assert stripes_first==['C','D'] and circle_after==['C']
assert sum(map(weight,circle_after))/sum(map(weight,stripes_first))==Fraction(1,2)

def icon(face):
    shape='<circle cx="16" cy="16" r="10"/>' if face=='circle' else '<path d="M6 9H26 M6 16H26 M6 23H26"/>'
    return f'<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round">{shape}</g></svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.36 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.model{border-block:1px solid #666;padding:2.4mm 0;margin:3mm 0 1.8mm;font-size:10.5pt}.orient{font-size:10pt}.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:2.3mm;margin:2.5mm 0}.card{border:1px solid #888;padding:1.1mm 2mm;min-height:31mm;position:relative}.card figcaption{font:700 11pt 'Noto Sans',sans-serif}.pairing{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;direction:ltr;text-align:center;margin-top:-3mm;gap:2mm;padding-inline:6mm}.sym{display:grid;place-items:center;min-width:0}.sym svg{width:13mm;display:block}.sym bdi{font-size:9.2pt}.arrow{font:700 14pt Arial,sans-serif}.qs{display:grid;grid-template-columns:repeat(2,1fr);gap:1.2mm 2.3mm;margin:2.5mm 0 1mm}.qs p{border:1px solid #999;padding:1.4mm 2mm;font-size:10pt}.qs p:last-child{grid-column:1 / -1}.turn{font-size:9.5pt;margin-top:1.4mm}.answer{border:1.2px dashed;padding:2.1mm 3mm;margin-top:2.4mm}.answer h2{font-size:11pt;margin-bottom:.8mm}.answer p{font-size:9.5pt;margin-top:.7mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    fmt=lambda k:re.sub(r'(?<![A-Za-z0-9])[ABCD](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    def label(k,face):return f'<div class="sym">{icon(face)}<bdi dir="auto">{e(k)}: {e(face)}</bdi></div>'
    cards=''.join(f'<figure class="card"><figcaption><bdi>{key}</bdi></figcaption><div class="pairing" dir="ltr">{label("first",a)}<bdi dir="ltr" class="arrow">→</bdi>{label("second",b)}</div></figure>' for key,(a,b) in ROWS.items())
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="model">{e('model')}</p><p class="orient">{e('boards')}</p><section class="cards">{cards}</section>
<section class="qs"><p><bdi>1.</bdi> {e('q1')}</p><p><bdi>2.</bdi> {e('q2')}</p><p><bdi>3.</bdi> {e('q3')}</p></section><p class="turn">{e('pair')}</p>
<section class="answer"><h2>{e('cover')}</h2><p><bdi>1.</bdi> {fmt('a1')}</p><p><bdi>2.</bdi> {fmt('a2')}</p><p><bdi>3.</bdi> {fmt('a3')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
