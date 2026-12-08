from pathlib import Path
from html import escape
from itertools import product
import json,re
D=Path(__file__).resolve().parent
start={(0,0):'o',(4,4):'o',(4,0):'s',(0,4):'s'}
def dist(a,b):return max(abs(x-y) for x,y in zip(a,b))
def move(board,src,dst):
 p=board[src];n=dist(src,dst);assert n in (1,2) and dst not in board and all(0<=v<5 for v in dst)
 b=board.copy()
 if n==2:del b[src]
 b[dst]=p
 for k,v in board.items():
  if v!=p and dist(k,dst)==1:b[k]=p
 return b
one=move(start,(0,0),(1,1));two=move(one,(4,0),(2,0))
assert len(one)==5 and one[(0,0)]=='o' and (4,0) not in two and two[(1,1)]=='s' and two[(0,0)]=='o'
three=move(two,(0,0),(2,1))
assert (0,0) not in three and three[(1,1)]==three[(2,0)]==three[(2,1)]=="o"
assert sum(dist((2,2),p)==1 for p in product(range(5),repeat=2))==8 and sum(dist((2,2),p)==2 for p in product(range(5),repeat=2))==16
def art():
 def txt(x,y,s,sz=4.6):return f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="middle" dominant-baseline="middle">{s}</text>'
 out=['<rect x="40" y="10" width="90" height="90" fill="none" stroke="#111" stroke-width=".6"/>']
 for i in range(5):
  if i:
   x=40+i*18;y=10+i*18
   out.append(f'<path d="M{x} 10v90M40 {y}h90" stroke="#555" stroke-width=".36"/>')
  out.extend((txt(49+18*i,5,"ABCDE"[i]),txt(35,19+18*i,i+1)))
 for (x,y),p in start.items():
  x=43.5+18*x;y=13.5+18*y
  s=f'<circle cx="{x}" cy="{y}" r="1.9"' if p=='o' else f'<rect x="{x-1.85}" y="{y-1.85}" width="3.7" height="3.7"'
  out.append(s+' fill="none" stroke="#333" stroke-width=".55"/>')
 return '<svg viewBox="0 0 170 104" xmlns="http://www.w3.org/2000/svg" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif">'+''.join(out)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.5pt/1.39 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:100mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==8
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|Ataxx|[A-E][1-5](?: → [A-E][1-5])?|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p>{e(5)}</p><p>{e(6)}</p><p class="key">{e(7)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
