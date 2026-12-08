from pathlib import Path
from html import escape
from itertools import product
import json,re
D=Path(__file__).resolve().parent
POINTS=tuple(product(range(3),range(4)))
normal={p:sum(p)%2==0 for p in POINTS}
bad=dict(normal);bad[(1,2)]=not bad[(1,2)]
def valid(grid):
 return grid[(0,0)] and all(
  grid[r,c]!=grid[q] for r,c in POINTS
  for q in ((r+1,c),(r,c+1)) if q in grid)
def flip(grid,key):
 return dict(grid)|{key:not grid[key]}
assert valid(normal) and not valid(bad)
assert [p for p in POINTS if valid(flip(bad,p))]==[(1,2)]
assert [sum((3,c))%2==0 for c in range(4)]==[False,True,False,True]
def panel(label,grid):
 out=['<rect x="1" y="1" width="89" height="66" rx="2" fill="none" stroke="#888" stroke-width=".4"/>',
 f'<text x="6" y="10" font-size="5">{label}</text>']
 xx=[22,40,58,76]; yy=[20,37,54]
 for x in xx: out.append(f'<path d="M{x} 13V60" stroke="#333" stroke-width="3"/>')
 for y in yy: out.append(f'<path d="M11 {y}H84" stroke="#686868" stroke-width="2.1"/>')
 for r,c in POINTS:
  x,y=xx[c],yy[r]
  if grid[r,c]: path=f'M{x-4.5} {y}H{x+4.5}'; tone,w='#686868','2.1'
  else: path=f'M{x} {y-4.5}V{y+4.5}'; tone,w='#333','3'
  out.append(f'<path d="{path}" stroke="white" stroke-width="5.1"/><path d="{path}" stroke="{tone}" stroke-width="{w}"/>')
 return ''.join(out)
def art():
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 186 69" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+panel("A",normal)+'<g transform="translate(94,0)">'+panel("B",bad)+'</g></g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:76mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
