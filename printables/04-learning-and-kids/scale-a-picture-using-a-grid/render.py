from pathlib import Path
from html import escape
from itertools import pairwise
import json
D=Path(__file__).resolve().parent
OUTLINE=((1,1),(5,1),(5,3),(3,5),(1,3),(1,1))
WINDOW=((2,2),(3,2),(3,3),(2,3),(2,2))
LINES=(OUTLINE,WINDOW)
scale=lambda p: (p[0]*2,p[1]*2)
LARGE=tuple(tuple(map(scale,shape)) for shape in LINES)
assert LARGE[0]==((2,2),(10,2),(10,6),(6,10),(2,6),(2,2))
assert LARGE[1]==((4,4),(6,4),(6,6),(4,6),(4,4))
# By comparing squared lengths, diagonal sides are checked without rounding too.
length2=lambda a,b:(a[0]-b[0])**2+(a[1]-b[1])**2
for src,target in zip(LINES,LARGE):
    assert all(0<=x<=6 and 0<=y<=6 for x,y in src)
    assert all(0<=x<=12 and 0<=y<=12 for x,y in target)
    assert all(length2(*b)==4*length2(*a) for a,b in zip(pairwise(src),pairwise(target)))
assert OUTLINE[1][0]-OUTLINE[0][0]==4 and LARGE[0][1][0]-LARGE[0][0][0]==8

def grid(n,shapes,origin_mark=True):
    step=10
    e=n*step
    m=3
    lines=''.join(f'<path d="M{i*step} 0V{e} M0 {i*step}H{e}"/>' for i in range(n+1))
    picture=''
    dots=''
    for shape in shapes:
        p=' '.join(f'{x*step},{(n-y)*step}' for x,y in shape)
        picture+=f'<polyline points="{p}"/>'
        dots+=''.join(f'<circle cx="{x*step}" cy="{(n-y)*step}" r="1.28"/>' for x,y in shape[:-1])
    origin=(f'<circle cx="0" cy="{e}" r="2"/>') if origin_mark else ''
    return f'<svg viewBox="-{m} -{m} {e+2*m} {e+2*m}" aria-hidden="true"><g fill="none" stroke="#777" stroke-width=".48">{lines}</g><g fill="none" stroke="#111" stroke-linejoin="round" stroke-width="1.55">{picture}</g><g fill="#151515">{dots}{origin}</g></svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#202020;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,h3,p,figure{margin:0}h1{font-size:23pt;line-height:1.23}.lead{font-size:12pt;margin-top:1.2mm}.print{font-size:9pt;margin-top:.8mm}.guide{border-block:1px solid;padding:2.3mm 0;margin:3mm 0;line-height:1.43}.hint{font-size:10pt;margin-top:1mm}.work{display:flex;gap:7mm;align-items:flex-start;justify-content:center;margin-block:4mm 2.5mm;text-align:center}.paperh{font-size:12pt;margin:0 0 1.2mm}.work svg,.answer svg{display:block;direction:ltr}.small svg{width:52.8mm}.large svg{width:100.8mm}figcaption{font-size:9pt;text-align:left;padding-left:1.8mm}.check{font-size:10.5pt;margin-top:3mm}.answer{border:1.2px dashed;padding:2.2mm 3mm;margin-top:3mm;display:grid;grid-template-columns:1fr 35mm;gap:2mm;align-items:start}.answer h2{font-size:11.5pt;margin-bottom:1mm}.answer p{font-size:10pt}.answer svg{width:33mm;margin-inline:auto}footer{font-size:8pt;margin-top:2.5mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    e=lambda k: escape(t[k])
    dr='rtl' if l=='ar' else 'ltr'
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide"><p>{e('guide')}</p><p class="hint">{e('hint')}</p></section>
<section class="work"><figure class="small"><h2 class="paperh">{e('small')}</h2>{grid(6,LINES)}<figcaption>{e('start')}</figcaption></figure>
<figure class="large"><h2 class="paperh">{e('large')}</h2>{grid(12,())}<figcaption>{e('start')}</figcaption></figure></section>
<p class="check">{e('check')}</p>
<section class="answer"><div><h2>{e('answer')}</h2><p>{e('reason')}</p></div>{grid(12,LARGE)}</section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
