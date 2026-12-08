from pathlib import Path
from html import escape
from fractions import Fraction
import json,re
D=Path(__file__).resolve().parent
station=((2,4),(6,4))
aims=(((6,0),(2,0)),((4,0),(8,0)))
def hit(p,q,a,b):
 dx,dy=a[0]-p[0],a[1]-p[1]
 ux,uy=b[0]-q[0],b[1]-q[1]
 det=dx*uy-dy*ux
 if det==0:return None
 w,z=q[0]-p[0],q[1]-p[1]
 t=Fraction(w*uy-z*ux,det);u=Fraction(w*dy-z*dx,det)
 assert 0<=t<=1 and 0<=u<=1
 return(p[0]+dx*t,p[1]+dy*t)
assert hit(*station,*aims[0])==(4,2) and hit(*station,*aims[1]) is None and station[0][1]==station[1][1]
def panel(letter,dir):
 X=lambda x:12+8*x
 Y=lambda y:18+8*y
 outline=''.join(f'<path d="M{X(0)} {Y(y)}H{X(8)}"/>' for y in range(6))+''.join(f'<path d="M{X(x)} {Y(0)}V{Y(5)}"/>' for x in range(9))
 nums=''.join(f'<text x="{X(x)}" y="15">{x}</text>' for x in range(9))+''.join(f'<text x="7" y="{Y(y)+1.2}">{y}</text>' for y in range(6))
 l=''
 for (x,y),(a,b),k in zip(station,dir,'PQ'):
  l+=f'<path d="M{X(x)} {Y(y)}L{X(a)} {Y(b)}" fill="none" stroke="#171717" stroke-width=".66" stroke-dasharray="1.8 .75" marker-end="url(#tip-{letter})"/><circle cx="{X(x)}" cy="{Y(y)}" r="1.4"/><text x="{X(x)}" y="{Y(y)+5.1}" font-weight="bold">{k}</text>'
 return f'<svg viewBox="0 0 83 63" xmlns="http://www.w3.org/2000/svg" direction="ltr"><defs><marker id="tip-{letter}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z"/></marker></defs><g fill="none" stroke="#888" stroke-width=".23">{outline}</g><g font-family="DejaVu Sans, sans-serif" text-anchor="middle" font-size="3.7"><text x="42" y="8" font-size="5.2" font-weight="bold">{letter}</text>{nums}{l}</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#181818;font:12pt/1.44 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.25}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}header p,p+p{margin-top:1.5mm}.small,footer{font-size:9.3pt}.maps{direction:ltr;display:flex;gap:2mm}.maps svg{width:50%;height:70mm;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.54}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABPQ]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><div class="maps">{panel('A',aims[0])}{panel('B',aims[1])}</div><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
