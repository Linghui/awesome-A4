from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
wall={0,3,8,20,23};hint={0:2,8:0,20:0,23:1}
answer=(1,4,5,12,18)
P=set(range(25))-wall
directions=((1,0),(-1,0),(0,1),(0,-1))
def line(x,di):
 a,b=divmod(x,5);da,db=di;a+=da;b+=db;r=[]
 while 0<=a<5 and 0<=b<5 and a*5+b not in wall:
  r.append(a*5+b);a+=da;b+=db
 return r
def near(x):return {v[0] for d in directions if (v:=line(x,d))}
vis={x:{x}.union(*(line(x,d) for d in directions)) for x in P}
solutions=set()
def walk(a,lit):
 for q,k in hint.items():
  n=near(q);c=len(n&a)
  if c>k or c+len(n&(P-lit))<k:return
 if lit==P:
  solutions.add(tuple(sorted(a)));return
 x=min(P-lit,key=lambda t:len(vis[t]-lit))
 for y in vis[x]-lit:walk(a|{y},lit|vis[y])
walk(set(),set());assert solutions=={answer}
def board(show=False):
 def xy(c):return 5+14*(c%5+.5),5+14*(c//5+.5)
 s=['<rect x="5" y="5" width="70" height="70" fill="white" stroke="#222" stroke-width=".5"/>']
 for n in range(1,5):
  a=5+14*n;s.append(f'<path d="M{a} 5v70M5 {a}h70" stroke="#777" stroke-width=".3"/>')
 for c in sorted(wall):
  x,y=xy(c);s.append(f'<rect x="{x-6.9}" y="{y-6.9}" width="13.8" height="13.8" fill="#ddd" stroke="#222" stroke-width=".32"/>')
  if c in hint:s.append(f'<text x="{x}" y="{y+1.8}" text-anchor="middle" font-size="5.6">{hint[c]}</text>')
 for c in answer if show else ():
  x,y=xy(c)
  for d in directions:
   p=line(c,d)
   if p:
    a,b=xy(p[-1]);s.append(f'<path d="M{x} {y}L{a} {b}" stroke="#555" stroke-width=".5" stroke-dasharray=".9 .9"/>')
 for c in answer if show else ():
  x,y=xy(c);s.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="white" stroke="#111" stroke-width=".75"/>')
 if not show:
  for a in range(6):
   x=88+(a%2)*17;y=10+(a//2)*18
   s.append(f'<rect x="{x}" y="{y}" width="11" height="11" fill="white" stroke="#555" stroke-width=".3" stroke-dasharray="1 .7"/><circle cx="{x+5.5}" cy="{y+5.5}" r="3.3" stroke="#222" stroke-width=".6" fill="none"/>')
 return f'<svg class="{"ans" if show else "board"}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {80 if show else 121} 80" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:11.75pt/1.40 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.4mm;margin-bottom:3.3mm}header p,p+p{margin-top:1.8mm}.small,footer{font-size:9.3pt}svg{display:block;direction:ltr}.board{height:79mm;margin:3mm auto}.key{border-top:.35mm dashed #555;padding-top:2.5mm;margin-top:3mm;display:flex;align-items:center;gap:4mm}.ans{width:51mm;min-width:51mm;height:47mm}footer{margin-top:2.6mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.49}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p>{board()}<p>{e(5)}</p><div class="key">{board(True)}<p>{e(6)}</p></div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
