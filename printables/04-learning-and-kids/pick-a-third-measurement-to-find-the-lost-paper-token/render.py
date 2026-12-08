from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
pts={'A':(1,3),'B':(5,3),'C':(3,1),'D':(6,3),'P':(3,2),'Q':(3,4)}
def dist(a,b):return sum((x-y)**2 for x,y in zip(pts[a],pts[b]))
assert all(dist(i,'P')==dist(i,'Q') for i in 'ABD')
assert (dist('C','P'),dist('C','Q'))==(1,9)
def art():
 x0,y0,dx=23,9,15
 g=[]
 for x in range(7):
  a=x0+x*dx; g.append(f'M{a} {y0}v75')
 for y in range(6):
  b=y0+y*dx; g.append(f'M{x0} {b}h90')
 s=['<path d="'+''.join(g)+'" stroke="#aaa" stroke-width=".29" fill="none"/>']
 for l,(x,y) in pts.items():
  cx,cy=x0+x*dx,y0+y*dx
  if l in 'PQ':
   s.append(f'<circle cx="{cx}" cy="{cy}" r="2.35" stroke="#252525" stroke-width=".65" fill="white"/>')
  else:
   s.append(f'<rect x="{cx-1.9}" y="{cy-1.9}" width="3.8" height="3.8" fill="#222"/>')
  s.append(f'<text x="{cx+3.2}" y="{cy-3.7}" paint-order="stroke" stroke="white" stroke-width="1.1">{l}</text>')
 return '<svg direction="ltr" viewBox="12 5 113 82" aria-hidden="true"><g font-family="Noto Sans,sans-serif" font-size="5" fill="#171717">'+''.join(s)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.20}header{padding-bottom:2.5mm;border-bottom:.35mm solid #333;margin-bottom:4mm}header p,p+p{margin-top:2.6mm}.small,footer{font-size:9.5pt}svg{width:100%;height:97mm;display:block;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.50}"""
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem; v=json.loads(f.read_text()); assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[A-DPQ]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=p/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
