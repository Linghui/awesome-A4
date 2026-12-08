from pathlib import Path
from html import escape
from itertools import product
import json,re
D=Path(__file__).resolve().parent
S=(frozenset(((0,2),(0,3),(5,2),(5,3))),frozenset(((2,0),(3,0),(2,5),(3,5))))
ds=tuple((a,b) for a,b in product((-1,0,1),repeat=2) if a or b)
def closed(p):
 if not p:return False
 q=[min(p)];s=set(q)
 for a,b in q:
  for z in sorted(p-s):
   if max(abs(a-z[0]),abs(b-z[1]))==1:s.add(z);q.append(z)
 return s==p
def moves(s,t):
 a,b=s[t],s[1-t]
 for x in sorted(a):
  for d in ds:
   n=sum((z[0]-x[0])*d[1]==(z[1]-x[1])*d[0] for z in a|b)
   p=[(x[0]+j*d[0],x[1]+j*d[1]) for j in range(1,n+1)]
   y=p[-1]
   if all(0<=v<6 for v in y) and y not in a and not any(z in b for z in p[:-1]):
    h=(a-{x}|{y},b-{y});yield x,y,h if t==0 else h[::-1]
assert all(list(moves(S,t)) and not any(any(map(closed,h)) for x,y,h in moves(S,t)) for t in (0,1))
s=S
for t,x,y in [(0,(0,2),(2,2)),(1,(2,5),(0,3)),(0,(2,2),(4,2))]:
 s=next(h for u,v,h in moves(s,t) if (u,v)==(x,y))
assert tuple(map(closed,s))==(True,False)
def art():
 def text(x,y,k,f=4):return f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="middle">{k}</text>'
 def piece(x,y,t):
  if t==0:return f'<circle cx="{x}" cy="{y}" r="3.1" fill="none" stroke="#222" stroke-width=".65"/>'
  return f'<path d="M{x-2.6} {y-2.6}l5.2 5.2m0 -5.2l-5.2 5.2" stroke="#222" stroke-width=".69"/>'
 s=['<rect x="13" y="12" width="72" height="72" fill="none" stroke="#222" stroke-width=".53"/>']
 for i in range(6):
  if i:
   x=13+12*i;y=12+12*i;s.append(f'<path d="M{x} 12v72M13 {y}h72" stroke="#777" stroke-width=".35"/>')
  s.extend((text(19+12*i,9,'ABCDEF'[i]),text(8,19.4+12*i,i+1)))
 for t in range(2):
  for y,x in sorted(S[t]):s.append(piece(19+12*x,18+12*y,t))
  for j in range(4):
   x=103+(j%2)*16;y=12+(j//2)*16+36*t
   s.append(f'<rect x="{x}" y="{y}" width="10.5" height="10.5" stroke="#555" stroke-width=".3" fill="none" stroke-dasharray="1 .7"/>'+piece(x+5.25,y+5.25,t))
 for j in range(20):
  x=6+13*(j%10);y=91+8*(j//10)
  s.append(f'<rect x="{x}" y="{y}" width="11" height="6.8" fill="none" stroke="#666" stroke-width=".3"/>'+text(x+5.5,y+4.8,j+1,3.75))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 142 107" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.5pt/1.4 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:1.9mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:111mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.3mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|Lines of Action|[A-F][0-9](?: → [A-F][0-9])*|[A-F]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
