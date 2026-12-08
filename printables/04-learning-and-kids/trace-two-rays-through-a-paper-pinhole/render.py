from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
from fractions import Fraction
def hit(y, screen): return 6+Fraction(6-y,6)*(screen-8)
assert tuple(hit(y,14) for y in (3,9))==(9,3)
assert tuple(hit(y,10) for y in (3,9))==(7,5)
def panel(l,s):
 x=lambda n:3+5.3*n
 y=lambda n:9+5.4*n
 g=[f'<rect x=".8" y=".8" width="89.5" height="83" rx="2" stroke="#555" stroke-width=".4" fill="none"/><text x="4" y="7" font-size="5.3">{l}</text>']
 for i in range(1,12):
  yy=y(i)
  g.append(f'<path d="M{x(2)} {yy}H{x(s)+2}" stroke="#aaa" stroke-width=".27" stroke-dasharray=".8 1.1"/><text x="{x(s)+3.3}" y="{yy+1.15}" font-size="3.35">{i}</text>')
 for a,b in ((1,5.71),(6.29,11)):
  g.append(f'<path d="M{x(8)} {y(a)}V{y(b)}" stroke="#333" stroke-width="1.05"/>')
 g.append(f'<path d="M{x(s)} {y(1)}V{y(11)}" stroke="#111" stroke-width="1.23"/>')
 for row in (3,9):
  g.append(f'<path d="M{x(2)} {y(row)}L{x(8)} {y(6)}" stroke="#444" stroke-width=".63"/>')
 g.append(f'<circle cx="{x(2)}" cy="{y(3)}" r="1.60"/><rect x="{x(2)-1.55}" y="{y(9)-1.55}" width="3.1" height="3.1" fill="white" stroke="#222" stroke-width=".65"/>')
 return ''.join(g)
def art():
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 186 85" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+panel("A",14)+'<g transform="translate(94,0)">'+panel("B",10)+'</g></g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:85mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
