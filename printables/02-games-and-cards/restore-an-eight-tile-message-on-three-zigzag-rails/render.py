from pathlib import Path
from html import escape
from itertools import permutations
import json,re
D=Path(__file__).resolve().parent
rail=(0,1,2,1,0,1,2,1)
order=sorted(range(8),key=lambda j:rail[j])
def enc(a):return tuple(a[j] for j in order)
def dec(a):return tuple(a[order.index(j)] for j in range(8))
assert enc(tuple(range(1,9)))==(1,5,2,4,6,8,3,7)
assert dec((6,3,1,8,7,2,4,5))==(6,1,4,8,3,7,5,2)
assert all(dec(enc(p))==p for p in permutations(range(1,9)))
def diagram():
 pts=[(10+22*i,9+16*j) for i,j in enumerate(rail)]
 svg=['<path d="M0 9h176M0 25h176M0 41h176" stroke="#777" stroke-width=".32"/>',
 '<path d="M'+'L'.join(f'{x} {y}' for x,y in pts)+'" fill="none" stroke="#222" stroke-width=".65"/>','<path d="M.6 6l3 3-3 3" fill="none" stroke="#222" stroke-width=".5"/>']
 for i,(x,y) in enumerate(pts):
  svg.append(f'<rect x="{x-6.8}" y="{y-6.8}" width="13.6" height="13.6" fill="white" stroke="#333" stroke-width=".52"/>')
  x=2+i*22
  svg.append(f'<rect x="{x}" y="53" width="13" height="13" fill="none" stroke="#555" stroke-width=".35" stroke-dasharray="1 .75"/><text x="{x+6.5}" y="61.3">{i+1}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 68" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="5.4" text-anchor="middle">'+''.join(svg)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:22.5pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:73mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==8
 def e(i):
  s=escape(v[i])
  return re.sub(r'[0-9]+(?:[ /–]+[0-9]+)*',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{diagram()}<p>{e(4)}</p><p>{e(5)}</p><p>{e(6)}</p><p class="key">{e(7)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
