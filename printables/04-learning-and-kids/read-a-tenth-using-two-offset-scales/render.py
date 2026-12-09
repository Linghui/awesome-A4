"""Original idealized teaching scale geometry, not a real measurement tool."""
def alignments(index):
 return [(j,index+9*j) for j in range(10) if (index+9*j)%10==0]
def scale(index):
 match=alignments(index)
 assert len(match)==1
 # Tick intersection occurs strictly via positions, not color or dotted clues.
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 166 39" dir="ltr">','<g transform="translate(7 3)" font-family="sans-serif" font-size="3.4" text-anchor="middle" fill="#151515" stroke="#212121" stroke-width=".32">','<path d="M0 9h150"/>']
 for which in range(16):
  x=which*10
  p.append(f'<path d="M{x} 9v6.8"/><text x="{x}" y="6.6" stroke="none">{which}</text>')
 p.append(f'<path d="M{index} 22h81"/>')
 for which in range(10):
  x=index+9*which
  p.append(f'<path d="M{x} 22v-6.1"/><text x="{x}" y="29" stroke="none">{which}</text>')
 p += ['</g>','</svg>']
 return ''.join(p)
from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
assert alignments(24)==[(4,60)] and alignments(57)==[(7,120)]
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11.1pt/1.4 'Noto Sans',sans-serif}main{width:210mm;padding:16mm 15mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.14}h2{font-size:13pt}header{padding-bottom:4mm;border-bottom:.3mm solid #333;margin-bottom:4mm}p+p,h1+p,h2+p{margin-top:1.7mm}section.work{margin:4mm 0;border:.27mm solid #555;padding:3.5mm}section.work svg{width:100%;height:44mm;display:block}section.key{border-top:.28mm dashed #555;padding-top:3.5mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main,html[lang=ar] main{padding-top:19mm}html[lang=ar] body{font-family:'Noto Sans Arabic',sans-serif;line-height:1.5}"""
langs=('en','zh','es','fr','sw','pt','ar')
data={}
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 def e(i):
  s=escape(v[i]);return re.sub(r'\b[A-B]\b|\d+(?:\.\d+)?',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True)
 direction='rtl' if l=='ar' else 'ltr'
 html=f'''<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><section class="work"><h2>{e(4)}</h2>{scale(24)}<p>{e(5)}</p></section><section class="work"><h2>{e(6)}</h2>{scale(57)}<p>{e(7)}</p></section><section class="key"><h2>{e(8)}</h2><p>{e(9)}</p><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (d/'source.html').write_text(html+chr(10));data[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['measurement','decimals','science','reusable'],created_at='2026-12-09',languages=langs,i18n=data)
for l,v in data.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
