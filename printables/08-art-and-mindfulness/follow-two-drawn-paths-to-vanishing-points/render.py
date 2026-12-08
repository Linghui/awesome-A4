from pathlib import Path
from html import escape
from fractions import Fraction
import json,re
D=Path(__file__).resolve().parent
H,Y,Y_NEAR,Y_MID=16,66,34,41
TICKS=(22,43,65)
PANELS=(('A',43,14,72),('B',65,9,57))
def at(v,x,y):return v+Fraction(y-H,Y-H)*(x-v)
for name,v,l,r in PANELS:
 assert at(v,l,H)==at(v,r,H)==v
 assert at(v,r,Y_MID)-at(v,l,Y_MID)==Fraction(r-l,2)
 assert l<r and TICKS.index(v)+1==({'A':2,'B':3}[name])
def panel(name,v,l,r):
 g=[f'<rect x="1" y="1" width="86" height="69" rx="2" fill="none" stroke="#888" stroke-width=".4"/><text x="6" y="9" font-size="5">{name}</text>','<path d="M7 16H82" stroke="#777" stroke-width=".42" stroke-dasharray="1.8 1.15"/>']
 for i,x in enumerate(TICKS,1):
  g.append(f'<circle cx="{x}" cy="16" r="1.5" fill="white" stroke="#333" stroke-width=".52"/><text x="{x}" y="12" font-size="4" text-anchor="middle">{i}</text>')
 for x in (l,r):
  g.append(f'<path d="M{x} {Y}L{float(at(v,x,Y_NEAR)):.2f} {Y_NEAR}" fill="none" stroke="#333" stroke-width="1"/>')
 g.append(f'<path d="M{float(at(v,l,Y_MID)):.2f} {Y_MID}H{float(at(v,r,Y_MID)):.2f}" fill="none" stroke="#555" stroke-width=".57"/>')
 return ''.join(g)
def art():
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 181 72" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+panel(*PANELS[0])+'<g transform="translate(91,0)">'+panel(*PANELS[1])+'</g></g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:76mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
