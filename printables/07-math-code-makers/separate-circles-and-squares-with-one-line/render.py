from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
COORD=((29,24),(62,24),(29,53),(62,53))
A='ccss'; B='cssc'; swap=B[1]+B[0]+B[2:]
def midpoint(i,j):
 return tuple((COORD[i][k]+COORD[j][k])/2 for k in (0,1))
def separates(arr,key,threshold):
 return len({(COORD[i][key]<threshold)==(s=='c') for i,s in enumerate(arr)})==1
assert separates(A,1,38) and separates(swap,0,45)
assert midpoint(0,3)==midpoint(1,2)
def panel(l,data):
 g=[f'<rect x="2" y="2" width="88" height="65" rx="2" stroke="#777" stroke-width=".4" fill="none"/><text x="8" y="11" font-size="5.2">{l}</text>']
 for (x,y),s in zip(COORD,data):
  if s=="c":g.append(f'<circle cx="{x}" cy="{y}" r="5.2" fill="none" stroke="#222" stroke-width="1.2"/>')
  else:g.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="none" stroke="#222" stroke-width="1.2"/>')
 return ''.join(g)
def art():
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 188 70" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+panel("A",A)+'<g transform="translate(94,0)">'+panel("B",B)+'</g></g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:76mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
