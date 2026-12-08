from pathlib import Path
from html import escape
from fractions import Fraction
import json,re
D=Path(__file__).resolve().parent
start,front=67,12
spots={'A':(52,), 'B':(39,), 'C':(26,), 'X':(52,26)}
distance=lambda y:Fraction(start-y,start-front)
assert all(front<y<start for row in spots.values() for y in row)
assert [(k,tuple(distance(y) for y in v)) for k,v in spots.items() if set(v).issubset(spots['X']) and k!='X']==[('A',(Fraction(3,11),)),('C',(Fraction(41,55),))]
assert [k for k,v in spots.items() if v==(39,)]==['B']
def art():
 g=['<rect x="4" y="5" width="176" height="68" rx="2" fill="none" stroke="#777" stroke-width=".4"/>',
    '<path d="M5 12H179" stroke="#333" stroke-width=".55" stroke-dasharray="2 2"/><path d="M5 67H179" stroke="#333" stroke-width=".65"/>']
 for x in (23,68,113,158):
  g.append(f'<path d="M{x} 13V66" stroke="#8a8a8a" stroke-width=".28"/>')
 for (l,ys),x in zip(spots.items(),(23,68,113,158)):
  for y in ys:g.append(f'<circle cx="{x}" cy="{y}" r="2.2"/>')
  g.append(f'<text x="{x}" y="81" text-anchor="middle" font-size="5.5">{l}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 184 84" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+''.join(g)+'</g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:83mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABCX]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
