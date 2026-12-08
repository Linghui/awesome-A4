from pathlib import Path
from html import escape
from math import sin,cos,radians
import json,re
D=Path(__file__).resolve().parent
def frame(x,deg,l):
 a=radians(deg)
 def rot(p):
  u,v=p;return(x+u*cos(a)-v*sin(a),33+u*sin(a)+v*cos(a))
 L,R,T=[rot(p) for p in [(-16,0),(16,0),(0,-22)]]
 S,E=[rot(p) for p in [(-21,0),(21,0)]]
 J,K=[rot(p) for p in [(0,-11.7),(0,-8.3)]]
 H,I=[rot(p) for p in [(-96/11,-10),(96/11,-10)]]
 assert (L[1]<R[1] and deg>0) or (L[1]>R[1] and deg<0) or (L[1]==R[1] and deg==0)
 xy=lambda p:f'{p[0]:.2f} {p[1]:.2f}'
 tx,ty=T
 floor_y=33+(tx-x)*sin(a)/cos(a)
 bar_y=33+(tx-x)*sin(a)/cos(a)-10/cos(a)
 assert ty < bar_y < 27 < 30 < floor_y
 return f'<path d="M{xy(S)}L{xy(E)}" stroke="#444" stroke-width=".57"/><path d="M{xy(L)}L{xy(T)}L{xy(R)}" fill="none" stroke="#333" stroke-width=".62"/><path d="M{xy(H)}L{xy(I)}" stroke="#555" stroke-width=".50"/><path d="M{xy(J)}L{xy(K)}" stroke="#111" stroke-width=".92"/><path d="M{tx:.2f} {ty:.2f}V27" stroke="#333" stroke-width=".46" stroke-dasharray="1.25 .65"/><path d="M{tx-1.75:.2f} 27H{tx+1.75:.2f}L{tx:.2f} 30Z" fill="#202020"/><text x="{x}" y="51" text-anchor="middle" font-size="4.8">{l}</text>'
def dia():
 return '<svg viewBox="0 0 174 54" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g font-family="DejaVu Sans, sans-serif">'+''.join(frame(x,a,l) for x,a,l in [(29,15,'A'),(87,0,'B'),(145,-15,'C')])+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}header p,p+p{margin-top:1.6mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:60mm;direction:ltr;margin:3mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{dia()}<p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
