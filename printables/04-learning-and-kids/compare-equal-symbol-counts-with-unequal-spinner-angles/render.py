from pathlib import Path
from html import escape
from fractions import Fraction
from math import sin,cos,radians
import json
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
angles={'A':(90,90,90,90),'B':(45,135,45,135)}
assert all(sum(vals)==360 for vals in angles.values())
assert [Fraction(v[0]+v[2],360) for v in angles.values()]==[Fraction(1,2),Fraction(1,4)]
def diagram(seq):
 def at(angle,r):return 50+r*cos(radians(angle)),50+r*sin(radians(angle))
 s=['<svg viewBox="0 0 100 100" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="43" fill="#fff" stroke="#222" stroke-width="1"/>'];a=-90
 for i,length in enumerate(seq):
  x,y=at(a,43);s+=[f'<path d="M50 50L{x:.2f} {y:.2f}" stroke="#333" stroke-width="1"/>']
  x,y=at(a+length/2,28); a+=length
  if i%2==0:s+=[f'<path transform="translate({x:.2f} {y:.2f})" d="M0 -7l2.2 4.5 5 .8-3.6 3.5 .8 5L0 4.4l-4.4 2.4 .8-5-3.6-3.5 5-.8Z" fill="none" stroke="#222" stroke-width="1"/>']
  else:s+=[f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.2" fill="none" stroke="#222" stroke-width="1"/>']
 return ''.join(s)+'</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11.2pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:17mm 15mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.25}h2{font-size:12pt}h1+p,h2+p,p+p{margin-top:1.2mm}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}section{margin-top:4mm}.boards{direction:ltr;display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:4mm 0;text-align:center}.boards svg{display:block;height:63mm;width:100%}.boards strong{font-size:13pt}.key{border-top:.3mm dashed #555;padding-top:3mm}footer{font-size:9pt;margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=ar] main{padding-top:19mm}"""
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['probability','geometry','family puzzle','reusable'],created_at='2026-12-09',languages=L,i18n={})
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 e=lambda i:escape(v[i])
 b='<div class="boards">'+''.join(f'<div><strong>{k}</strong>{diagram(a)}</div>' for k,a in angles.items())+'</div>'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p>{b}</section><section><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="key"><h2>{e(7)}</h2><p>{e(8)}</p></section><section><h2>{e(9)}</h2><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
