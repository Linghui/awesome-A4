from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
numbers=(24,7,58,90)
def state(d):return d>=5,d%5
assert all(5*state(d)[0]+state(d)[1]==d for d in range(10))
assert [(state(n//10),state(n%10)) for n in numbers]==[((False,2),(False,4)),((False,0),(True,2)),((True,0),(True,3)),((True,4),(False,0))]
assert [state(3),state(6)]==[(False,3),(True,1)]
def art():
 gs=[]
 for i,n in enumerate(numbers):
  x=1+44*i
  g=[f'<rect x="{x+0.6}" y="5" width="40.8" height="55" rx="2" fill="none" stroke="#333" stroke-width=".38"/>']
  g.append(f'<text x="{x+3}" y="10" font-weight="bold">{chr(65+i)}</text>')
  for j,d in enumerate((n//10,n%10)):
   cx=x+13+16*j; above, below=state(d)
   g.append(f'<line x1="{cx}" y1="10" x2="{cx}" y2="58" stroke="#777" stroke-width=".35"/>')
   g.append(f'<text x="{cx}" y="66" text-anchor="middle">×{10 if j==0 else 1}</text>')
   ys=[20.7 if above else 12.7]+[27.3+5.0*k for k in range(below)]+[56-5.0*(3-k) for k in range(below,4)]
   for y in ys:g.append(f'<ellipse cx="{cx}" cy="{y}" rx="3.8" ry="2.25" fill="white" stroke="#111" stroke-width=".55"/>')
  g.append(f'<line x1="{x+1}" y1="24" x2="{x+41}" y2="24" stroke="#222" stroke-width="1.2"/>')
  gs+=g
 return '<svg xmlns="http://www.w3.org/2000/svg" direction="ltr" viewBox="0 2 176 67" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#171717" font-size="4">'+''.join(gs)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.39 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:74mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|×[0-9]+|[A-D]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
