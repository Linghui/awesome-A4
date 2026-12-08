from pathlib import Path
from html import escape
from itertools import combinations,permutations
import json,re
D=Path(__file__).resolve().parent
T=(2,8,20,23,19)
A=(1,13,15,22,24)
M=(1,13,15,22,24)
R=(1,0,1,1,2); C=(1,1,1,1,1)
def adj(a,b):return abs(a//5-b//5)+abs(a%5-b%5)==1
def clear(a,b):return max(abs(a//5-b//5),abs(a%5-b%5))>1
def qty(s,f):return tuple(sum(f(x)==k for x in s) for k in range(5))
q=[x for x in range(25) if x not in T and any(adj(x,t) for t in T)]
p=[a for a in combinations(q,5) if qty(a,lambda x:x//5)==R and qty(a,lambda x:x%5)==C and all(clear(x,y) for x,y in combinations(a,2)) and any(all(adj(x,y) for x,y in zip(T,b)) for b in permutations(a))]
assert p==[A] and all(adj(x,y) for x,y in zip(T,M)) and len(set(M))==5
def tree(x,y):
 return f'<path d="M{x} {y-4}l-3.3 6h6.6zM{x} {y+2}v2.6" fill="#222" stroke="#222" stroke-width=".55"/>'
def tent(x,y):
 return f'<path d="M{x-4} {y+3}l4-6.6 4 6.6zM{x} {y+2.7}v-3.5" stroke="#222" stroke-width=".7" fill="#fff"/>'
def panel(ans=False):
 dim=14
 def xy(i):return (6+(i%5+.5)*dim,9+(i//5+.5)*dim)
 def tx(x,y,n):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="4.4">{n}</text>'
 s=[f'<rect x="6" y="9" width="70" height="70" fill="none" stroke="#222" stroke-width=".5"/>']
 for k in range(1,5):
  m=6+dim*k;n=9+dim*k
  s.append(f'<path d="M{m} 9v70M6 {n}h70" stroke="#555" stroke-width=".35"/>')
 for k in range(5):s.extend([tx(6+(k+.5)*dim,6,C[k]),tx(81,11+(k+.5)*dim,R[k])])
 if ans:
  for t,a in zip(T,M):
   x,y=xy(t);j,k=xy(a);s.append(f'<path d="M{x} {y}L{j} {k}" stroke="#555" stroke-width=".62" stroke-dasharray=".9 .6"/>')
  s+= [tent(*xy(x)) for x in A]
  s+= [f'<circle cx="{xy(x)[0]}" cy="{xy(x)[1]}" r="4.2" fill="white"/>' for x in T]
 s+=[tree(*xy(x)) for x in T]
 return ''.join(s)
def svg(ans=False):
 board=panel(ans)
 if not ans:
  for i in range(5):
   x=96+(i%2)*16;y=12+(i//2)*18
   board+=f'<rect x="{x}" y="{y}" width="12" height="12" fill="none" stroke="#555" stroke-width=".32" stroke-dasharray="1 .7"/>'+tent(x+6,y+6)
 w=88 if ans else 126
 return f'<svg class="{"answer" if ans else "board"}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 82" direction="ltr"><g font-family="Noto Sans,sans-serif">{board}</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.8pt/1.40 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.4mm;margin-bottom:3.3mm}header p,p+p{margin-top:1.8mm}.small,footer{font-size:9.3pt}svg{display:block;direction:ltr}.board{height:83mm;margin:3mm auto}.key{border-top:.35mm dashed #555;padding-top:2.5mm;margin-top:3mm;display:flex;align-items:center;gap:4mm}.answer{width:52mm;min-width:52mm;height:48mm}footer{margin-top:2.6mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.49}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return escape(v[i]).replace('A4','<bdi dir="ltr">A4</bdi>') if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p>{svg()}<p>{e(5)}</p><div class="key">{svg(True)}<p>{e(6)}</p></div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
