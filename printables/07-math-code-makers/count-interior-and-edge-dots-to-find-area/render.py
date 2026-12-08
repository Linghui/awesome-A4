from math import gcd
from fractions import Fraction
from pathlib import Path
from html import escape
import re,json
polys=[[(0,0),(3,0),(3,2),(0,2)],[(0,0),(4,0),(1,3)]]
def proof(p):
 edges=list(zip(p,p[1:]+p[:1]))
 b=sum(gcd(abs(x2-x1),abs(y2-y1)) for ((x1,y1),(x2,y2)) in edges)
 exact=abs(Fraction(sum(x1*y2-x2*y1 for ((x1,y1),(x2,y2)) in edges),2))
 i=0
 for x in range(5):
  for y in range(5):
   cross=[(u-x0)*(y-y0)-(v-y0)*(x-x0) for ((x0,y0),(u,v)) in edges]
   if all(c>0 for c in cross) or all(c<0 for c in cross):i+=1
 assert exact==i+Fraction(b,2)-1
 return i,b,exact
assert [proof(q) for q in polys]==[(2,10,6),(3,8,6)]
def chart(p, name):
 coords=' '.join(f'{13+17*x},{73-17*y}' for x,y in p)
 dots=''.join(f'<circle cx="{13+17*x}" cy="{73-17*y}" r="1.65" fill="#222"/>' for x in range(5) for y in range(5))
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 93 94" aria-hidden="true"><polygon points="{coords}" fill="none" stroke="#555" stroke-width="1"/>{dots}<text x="47" y="87" text-anchor="middle" font-size="6">{name}</text></svg>'
diagrams='<div class="diagrams" dir="ltr">'+chart(polys[0],'1')+chart(polys[1],'2')+'</div>'
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#1b1b1b}h1{font-size:22pt;margin:0 0 3mm}p{margin:3mm 0}.diagrams{display:flex;justify-content:center;gap:4mm;margin:2mm auto}.diagrams svg{width:70mm;display:block}.formula{font-size:15pt;margin:3mm 0}.answer{border-top:1px dashed #777;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);d='rtl' if lc=='ar' else 'ltr'
 title,start,defn,challenge,answer,repeat=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{d}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{start}</p><p>{defn}</p><p class="formula" dir="ltr">I + B/2 − 1</p>{diagrams}<p>{challenge}</p><p class="answer">{answer}</p><p>{repeat}</p></html>''')
