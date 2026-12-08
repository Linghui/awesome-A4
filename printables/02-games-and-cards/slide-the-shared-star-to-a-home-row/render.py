from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def slide(p,d,b):
 x,y=p;dx,dy=d;t=(x+dx,y+dy)
 while all(0<=k<5 for k in t) and t not in b:
  x,y=t;t=(x+dx,y+dy)
 return(x,y)
b={(x,r) for r in (0,4) for x in range(5)}|{(2,2)}
assert slide((2,0),(0,1),b)==(2,1)
b.remove((2,0));b.add((2,1))
assert slide((2,2),(0,1),b)==(2,3)
b.remove((2,2));b.add((2,3))
assert slide((0,4),(0,-1),b)==(0,1)
def board():
 q='<svg viewBox="0 0 175 97" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g font-family="DejaVu Sans, sans-serif" text-anchor="middle" font-size="4.1">'
 for x in range(5):
  q+=f'<text x="{54.5+x*14}" y="7">{chr(65+x)}</text>'
 for y in range(5):
  t=11+y*14
  q+=f'<text x="40" y="{t+9}">{y+1}</text>'
  for x in range(5):
   z=47.5+x*14
   q+=f'<rect x="{z}" y="{t}" width="14" height="14" fill="{("#eee" if y in (0,4) else "#fff")}" stroke="#333" stroke-width=".4"/>'
   if (x,y)==(2,2):q+=f'<text x="{z+7}" y="{t+10}" font-size="7">★</text>'
 for i in range(12):
  x=9+13*i
  q+=f'<rect x="{x}" y="85" width="12" height="10" fill="none" stroke="#555" stroke-width=".35"/><text x="{x+6}" y="92">{i+1}</text>'
 return q+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:11.5pt/1.36 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.21}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:3mm}header p,p+p{margin-top:1.4mm}.small,footer{font-size:9pt}svg{display:block;width:100%;height:94mm;direction:ltr;margin:2mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-E][0-9]+|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{board()}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · Neutron · CC0 1.0</bdi></footer></main></html>\n''')
