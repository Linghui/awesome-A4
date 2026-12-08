from pathlib import Path
from html import escape
from itertools import product
import json,re
D=Path(__file__).resolve().parent
def solve(attract_first):
 return [(a,b,c) for a,b,c in product(("NS","SN"),repeat=3)
 if a[0]=="N" and (a[1]!=b[0])==attract_first and b[1]==c[0]]
assert solve(True)==[("NS","NS","SN")]
assert solve(False)==[("NS","SN","NS")]
def art():
 g=[]
 for i,name in enumerate("ABC"):
  x=9+59*i
  g.append(f'<rect x="{x}" y="22" width="36" height="21" rx="2" stroke="#444" stroke-width=".8" fill="none"/><path d="M{x+18} 22V43" stroke="#888" stroke-width=".4" stroke-dasharray="1.5 1.5"/>')
  for j in (0,1):
   t='N' if i==j==0 else '?'
   g.append(f'<text x="{x+9+18*j}" y="36" text-anchor="middle" font-size="8">{t}</text>')
  g.append(f'<text x="{x+18}" y="55" font-size="6" text-anchor="middle">{name}</text>')
 for n,x in enumerate((56.5,115.5),1):
  g.append(f'<circle cx="{x}" cy="32.5" r="4" fill="white" stroke="#555" stroke-width=".55"/><text x="{x}" y="34.3" text-anchor="middle" font-size="5">{n}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 172 63" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+''.join(g)+'</g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:66mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'[NS]–[NS]|A4|[ABCNS]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
