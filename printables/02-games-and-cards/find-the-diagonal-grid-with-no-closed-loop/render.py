from pathlib import Path
from itertools import product
from html import escape
import json,re
D=Path(__file__).resolve().parent
clues={0:1,1:1,6:4,9:4}
boards=[(0,0,1,0,1,0,1,0,0),(0,0,0,0,1,0,1,0,0),(0,0,1,0,1,0,1,0,1)]
def edges(q):
 for i,b in enumerate(q):
  r,c=divmod(i,3); yield (r*4+c,(r+1)*4+c+1) if not b else (r*4+c+1,(r+1)*4+c)
def check(q):
 n=[0]*16;p=list(range(16));loop=False
 def f(i):
  while i!=p[i]:i=p[i]
  return i
 for a,b in edges(q):
  n[a]+=1;n[b]+=1
  if f(a)==f(b):loop=True
  else:p[f(a)]=f(b)
 return all(n[i]==d for i,d in clues.items()),loop,n[6]
assert [check(q) for q in boards]==[(True,False,4),(False,False,3),(True,True,4)]
assert [q for q in product(range(2),repeat=9) if check(q)[:2]==(True,False)]==[boards[0]]
def art():
 out=[]
 for j,q in enumerate(boards):
  x=10+57*j;s=14;y=13
  at=lambda k:(x+s*(k%4),y+s*(k//4))
  grid=''.join(f'<path d="M{x} {y+s*i}h{3*s} M{x+s*i} {y}v{3*s}"/>' for i in range(4))
  mark=''.join(f'<path d="M{a} {b}L{c} {d}"/>' for u,v in edges(q) for (a,b),(c,d) in [(at(u),at(v))])
  labs=''.join(f'<circle cx="{a}" cy="{b}" r="2.9" fill="#fff" stroke="#222" stroke-width=".35"/><text x="{a}" y="{b+1.23}" font-size="3.7">{n}</text>' for k,n in clues.items() for a,b in [at(k)])
  out.append(f'<text x="{x+1.5*s}" y="7" font-size="5.2" font-weight="bold">{chr(65+j)}</text><g fill="none" stroke="#999" stroke-width=".3">{grid}</g><g fill="none" stroke="#171717" stroke-width="1.18">{mark}</g>{labs}')
 return '<svg viewBox="0 0 174 61" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g text-anchor="middle" font-family="DejaVu Sans, sans-serif">'+''.join(out)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:11.8pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:3.5mm}header p,p+p{margin-top:1.5mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:65mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.4mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · Slant · CC0 1.0</bdi></footer></main></html>\n''')
