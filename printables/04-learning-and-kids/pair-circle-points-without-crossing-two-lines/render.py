from pathlib import Path
from html import escape
from fractions import Fraction as F
from itertools import permutations
import json,re
D=Path(__file__).resolve().parent
P=dict(A=(50,17),B=(82,49),C=(50,81),D=(18,49))
G=(('AB','CD'),('AC','BD'),('AD','BC'))
def side(a,b,c):
    x,y=P[a];u,v=P[b];i,j=P[c]
    return (u-x)*(j-y)-(v-y)*(i-x)
def cross(p,q):
    a,b=p;c,d=q
    return side(a,b,c)*side(a,b,d)<0 and side(c,d,a)*side(c,d,b)<0
assert {(frozenset(map(frozenset,(p[:2],p[2:])))) for p in permutations(P)}=={frozenset(map(frozenset,g)) for g in G}
assert all((x-50)**2+(y-49)**2==32**2 for x,y in P.values())
assert all(side(a,b,c)>0 for a,b,c in ('ABC','BCD','CDA','DAB'))
assert tuple(cross(*g) for g in G)==(False,True,False)
a,c=P['A'],P['C'];b,d=P['B'],P['D'];intersection=(F(a[0]+c[0],2),F(a[1]+c[1],2))
assert intersection==(F(b[0]+d[0],2),F(b[1]+d[1],2))==(50,49)
assert (intersection[0]-50)**2+(intersection[1]-49)**2<32**2
def art(group,key):
    lines=''
    if key:
        for line,cls in zip(group,('solid','dash')):
            (x,y),(u,v)=map(P.__getitem__,line)
            lines+=f'<path class="{cls}" d="M{x} {y}L{u} {v}"/>'
    points=''.join(f'<circle class="point" cx="{x}" cy="{y}" r="2.4"/><text x="{u}" y="{v}">{label}</text>' for (label,(x,y)),(u,v) in zip(P.items(),((50,11),(92,51),(50,93),(8,51))))
    return f'<svg viewBox="0 0 100 99" aria-hidden="true"><circle class="rim" cx="50" cy="49" r="32"/>{lines}{points}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#222;background:#fff;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1.5mm}.print{font-size:9pt;margin-top:1.2mm}.guide{padding:2.5mm 0;border-block:1px solid #777;margin:3mm 0}.guide p+p{margin-top:1.6mm}.grid{display:grid;direction:ltr;grid-template-columns:repeat(3,1fr);gap:2.2mm}.diagram{text-align:center;border:1px solid #888;padding:2mm .8mm}.diagram svg{width:min(100%,50mm);display:block;margin:auto;direction:ltr}.diagram figcaption{direction:ltr;font:700 12pt Arial,sans-serif}.rim{fill:none;stroke:#888;stroke-width:.9}.point{fill:#111}.solid,.dash{stroke:#222;stroke-width:1.7;fill:none}.dash{stroke-dasharray:3 1.2}text{fill:#222;font:700 7px Arial,sans-serif;text-anchor:middle}.ask{margin-top:2.6mm;padding:2mm;border:1px solid #888}.pair{margin:1.5mm 0 2.7mm}.answer{border:1px dashed #555;padding:2.1mm 2.5mm}.answer h2{font-size:12pt;margin-bottom:1.6mm}.answer .diagram{border:0;padding:0}.answer svg{width:34mm}.answer .diagram figcaption{font:inherit;line-height:1.25;direction:inherit}.answer .why{font-size:10pt;margin-top:2mm}.status{margin-top:.9mm;font-size:9.5pt;unicode-bidi:isolate}footer{margin-top:2mm;font-size:8pt}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[dir=rtl] .answer .status{direction:rtl}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    def figs(key):
        out=[]
        for g in G:
            label=' + '.join('–'.join(pair) for pair in g)
            status=f'<p dir="{dr}" class="status">{e("cross" if cross(*g) else "nocross")}</p>' if key else ''
            out.append(f'<figure class="diagram">{art(g,key)}<figcaption><bdi dir="ltr">{label}</bdi>{status}</figcaption></figure>')
        return ''.join(out)
    why=re.sub(r'(?<![A-Za-z0-9])[ABCD](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e('why'))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide"><p>{e('setup')}</p><p>{e('trace')}</p></section>
<div class="grid">{figs(False)}</div>
<p class="ask">{e('ask')}</p><p class="pair">{e('pair')}</p>
<section class="answer"><h2>{e('key')}</h2><div class="grid">{figs(True)}</div><p class="why">{why}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
