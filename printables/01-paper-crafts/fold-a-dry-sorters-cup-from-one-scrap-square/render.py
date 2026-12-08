from pathlib import Path
from math import sqrt
from html import escape
import json,re
D=Path(__file__).resolve().parent
q=sqrt(2)-1; t=1-q; u=3-2*sqrt(2); tip=2*t-1
assert abs((1-q)/(1+q)-q)<1e-10 and 0<tip<t
L=(-1,0); R=(1,0); T=(0,1); P=(-q,t); Q=(q,t); U=(-u,0); V=(u,0)
# Reflection across the left crease sends lower-left L to Q.
Ax,Ay=P; Bx,By=U; X,Y=L
s=((X-Ax)*(Bx-Ax)+(Y-Ay)*(By-Ay))/((Bx-Ax)**2+(By-Ay)**2)
assert abs(2*(Ax+s*(Bx-Ax))-X-Q[0])<1e-10 and abs(2*(Ay+s*(By-Ay))-Y-Q[1])<1e-10
def art():
 a=[]
 for j in range(5):
  cx=32+(j%3)*57;cy=37+(j//3)*53;k=18
  def p(t):return f'{cx+k*t[0]:.2f} {cy-k*t[1]:.2f}'
  def poly(g,fill='none'):
   a.append(f'<path d="M{"L".join(map(p,g))}z" stroke="#222" stroke-width=".56" fill="{fill}"/>')
  def dash(l,r):
   a.append(f'<path d="M{p(l)}L{p(r)}" stroke="#666" stroke-width=".45" stroke-dasharray="1.3 .9" fill="none"/>')
  def arrow(x,m,y):
   # Short manual arrowhead preserves plain vector output.
   a.append(f'<path d="M{p(x)}Q{p(m)} {p(y)}" stroke="#111" stroke-width=".68" fill="none"/>')
   dx=y[0]-m[0];dy=y[1]-m[1];g=(dx*dx+dy*dy)**.5
   dx/=g;dy/=g
   a.append(f'<path d="M{p((y[0]-.17*dx+.11*dy,y[1]-.17*dy-.11*dx))}L{p(y)}L{p((y[0]-.17*dx-.11*dy,y[1]-.17*dy+.11*dx))}" stroke="#111" stroke-width=".67" fill="none"/>')
  a.append(f'<text x="{cx}" y="{cy-24}" font-size="4.9" text-anchor="middle">{j+1}</text>')
  if j==0:
   poly([T,L,(0,-1),R]);dash(L,R);arrow((0,-.88),(.45,0),(0,.88))
  if j==1:
   poly([L,R,T]);dash(U,P);arrow((-.95,.01),(-.05,.23),Q)
  if j==2:
   poly([U,R,T,P]);poly([U,P,Q],'#eee');dash(Q,V);arrow((.96,.01),(.1,.25),P)
  if j==3:
   poly([U,V,Q,T,P]);poly([U,P,Q],'#eee');poly([V,Q,P],'#ddd');dash(P,Q);arrow((0,.97),(.3,.63),(0,tip))
  if j==4:
   a.append(f'<path d="M{p((-.66,.56))}Q{p((-.48,-.06))} {p((0,-.10))}Q{p((.48,-.06))} {p((.66,.56))}" stroke="#222" stroke-width=".56" fill="none"/>')
   a.append(f'<ellipse cx="{cx}" cy="{cy-k*.56}" rx="{k*.66}" ry="{k*.20}" fill="white" stroke="#222" stroke-width=".56"/>')
   arrow((0,.58),(0,.71),(0,.90));arrow((0,.53),(0,.41),(0,.25))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 97" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(a)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:101mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
