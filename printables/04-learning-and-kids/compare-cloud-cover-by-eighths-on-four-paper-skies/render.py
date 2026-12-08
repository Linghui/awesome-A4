from pathlib import Path
from html import escape
from math import radians,sin,cos
import json,re
D=Path(__file__).resolve().parent
W=([(0,2)],[(1,5)],[(2,5)],[(0,1),(2,3),(4,4.5),(6,6.5)])
assert [sum(b-a for a,b in q) for q in W]==[2,4,3,3]
def art():
 s=[]
 r=21
 for i,ws in enumerate(W):
  x=48+80*(i%2);y=27+53*(i//2)
  def pt(t):
   a=radians(45*t-90)
   return f'{x+r*cos(a):.4f} {y+r*sin(a):.4f}'
  for a,b in ws:
   n=int((b-a)*16)
   poly=[(x,y)]+[tuple(map(float,pt(a+j*(b-a)/n).split())) for j in range(n+1)]
   for off in range(-30,31,3):
    c=x+y+off+.37; hits=[]
    for (u,v),(w,z) in zip(poly,poly[1:]+poly[:1]):
     g=u+v;h=w+z
     if min(g,h)<c<max(g,h):
      t=(c-g)/(h-g);hits.append((u+t*(w-u),v+t*(z-v)))
    if len(hits)==2:
     (u,v),(w,z)=hits
     s.append(f'<path d="M{u:.3f} {v:.3f}L{w:.3f} {z:.3f}" stroke="#333" stroke-width=".43"/>')
  s.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#222" stroke-width=".56" fill="none"/>')
  for t in range(8):s.append(f'<path d="M{x} {y}L{pt(t)}" stroke="#222" stroke-width=".36"/>')
  s.append(f'<text x="{x}" y="{y+28}" text-anchor="middle" font-size="5" font-weight="700">{"ABCD"[i]}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 111" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.44 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.3mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:115mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):return re.sub(r'A4|[0-9]+(?:/[0-9]+)?|[A-D]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
