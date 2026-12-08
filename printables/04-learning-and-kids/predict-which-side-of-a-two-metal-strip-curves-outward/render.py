from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
from math import sin,cos,radians
def scale():
 z=[]
 def t(x,y,s):return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="middle">{s}</text>'
 def dot(x,y):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".65" fill="#111"/>'
 z += ['<rect x="47" y="4" width="82" height="12" fill="none" stroke="#222" stroke-width=".5"/>','<path d="M47 10h82" stroke="#333" stroke-width=".35"/>',t(41,7,'A'),t(41,13,'B')]
 for x in range(50,129,4):z.extend((dot(x,7),f'<path d="m{x} 14.5 2-3" stroke="#333" stroke-width=".48"/>'))
 def panel(cx,upper,num):
  cy=70 if upper else 2; sgn=-1 if upper else 1
  # For equal angular spans, the greater radius has the longer arc.
  outer,inner=38,32; assert outer*radians(100)>inner*radians(100)
  edge=[41,35,29] if upper else [29,35,41]
  point=lambda r,d:(cx+r*sin(radians(d)),cy+sgn*r*cos(radians(d)))
  def arc(r):
   (x1,y1),(x2,y2)=point(r,-50),point(r,50)
   return f'<path d="M{x1:.2f} {y1:.2f} A{r} {r} 0 0 {int(upper)} {x2:.2f} {y2:.2f}" fill="none" stroke="#222" stroke-width=".55"/>'
  z.extend(arc(r) for r in edge)
  for delta in [-50,50]:
   (x1,y1),(x2,y2)=point(edge[0],delta),point(edge[2],delta)
   z.append(f'<path d="M{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}" stroke="#222" stroke-width=".55"/>')
  for k,(r,l) in enumerate(zip(([outer,inner] if upper else [inner,outer]),'AB')):
   x0,y0=point(r,43);z.append(t(x0+9,y0+(-1 if k==0 else 2),l))
   for angle in range(-44,49,7):
    x,y=point(r,angle)
    if k==0:z.append(dot(x,y))
    else:
     x1,y1=point(r-1.45,angle-1.8);x2,y2=point(r+1.45,angle+1.8)
     z.append(f'<path d="M{x1:.2f} {y1:.2f} {x2:.2f} {y2:.2f}" stroke="#333" stroke-width=".49"/>')
  z.append(t(cx,55,str(num)))
 panel(43,True,1)
 panel(127,False,2)
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 59" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" font-size="4.6">'+''.join(z)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:67mm;margin:4mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3.5mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{scale()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
