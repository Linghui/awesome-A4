from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def edge(a,b):return tuple(sorted((a,b)))
def reachable(start,row,walls):
 seen={start};todo=[start]
 while todo:
  x,y=todo.pop()
  if y==row:return True
  for u,v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
   if 0<=u<5 and 0<=v<5 and (u,v) not in seen and edge((x,y),(u,v)) not in walls:
    seen.add((u,v));todo.append((u,v))
 return False
walls={edge((2,0),p) for p in ((1,0),(3,0))}
assert reachable((2,0),4,walls) and reachable((2,4),0,walls)
assert not reachable((2,0),4,walls|{edge((2,0),(2,1))})
def art():
 def t(x,y,s):return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="middle">{s}</text>'
 g=['<rect x="25" y="7" width="90" height="90" fill="none" stroke="#222" stroke-width=".58"/>']
 for i in range(5):
  if i:
   x=25+18*i;y=7+18*i;g.append(f'<path d="M{x} 7v90M25 {y}h90" fill="none" stroke="#555" stroke-width=".37"/>')
  g.extend((t(34+18*i,4,'ABCDE'[i]),t(20,16+18*i,i+1)))
 g.append('<circle cx="70" cy="16" r="3.1" fill="none" stroke="#111" stroke-width=".65"/><rect x="67" y="85" width="6" height="6" fill="none" stroke="#111" stroke-width=".65"/>')
 g.append('<rect x="127" y="15" width="42" height="50" rx="2" fill="none" stroke="#555" stroke-width=".38"/><path d="M132 27h32v23h-32zM132 38.5h32m-21-11.5v23m10-23v23" fill="none" stroke="#555" stroke-width=".36"/>')
 g.append('<path d="M143 27v11.5m10-11.5v11.5" fill="none" stroke="#222" stroke-width="1.5"/>')
 g.append('<circle cx="148" cy="32.8" r="2.2" fill="none" stroke="#222" stroke-width=".58"/><path d="M143 38.5h10" fill="none" stroke="#222" stroke-width=".9" stroke-dasharray="1 .9"/><path d="m146 52 4 4m0-4-4 4" stroke="#222" fill="none" stroke-width=".65"/>')
 g.append('<path d="M148 49v-8m-2.2 2.3 2.2-2.3 2.2 2.3" fill="none" stroke="#222" stroke-width=".6" stroke-linejoin="round"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 100" direction="ltr" aria-hidden="true"><g fill="#171717" font-family="Noto Sans,sans-serif" font-size="4.6">'+''.join(g)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.5pt/1.4 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:99mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|C[15]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
