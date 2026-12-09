from pathlib import Path
import json,re
from html import escape
p=Path(__file__).resolve().parent
M=((7,1,2),(3,5,4),(6,9,8))
R=tuple(range(3))
def after(i,j,rows,cols): return M[i][j]+value(tuple(r for r in rows if r!=i),tuple(c for c in cols if c!=j))
def value(rows,cols):
 if not rows:return 0
 if len(rows)==2:return min(max(after(i,j,rows,cols) for i in rows) for j in cols)
 return max(min(after(i,j,rows,cols) for j in cols) for i in rows)
assert [min(after(i,j,R,R) for j in R) for i in R]==[12,14,13]
assert sum(M[i][j] for i,j in ((1,0),(0,2),(2,1)))==14
def board():
 out='<path d="M16 12H106V84H16Z M46 12V84 M76 12V84 M16 36H106 M16 60H106" fill="none" stroke="#222" stroke-width=".7"/>'
 for i in R:
  out+=f'<text x="{31+30*i}" y="9" font-weight="600">{i+1}</text><text x="11" y="{27+24*i}" font-weight="600">{"ABC"[i]}</text>'
  for j in R:out+=f'<text x="{31+30*j}" y="{28+24*i}" font-size="10">{M[i][j]}</text>'
 return f'<svg viewBox="6 1 104 87" xmlns="http://www.w3.org/2000/svg"><g font-family="sans-serif" text-anchor="middle" font-size="5.5">{out}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#161616;font:11pt/1.35 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12.5pt;margin-bottom:1mm}header{border-bottom:.31mm solid #555;padding-bottom:3mm;margin-bottom:3.5mm}header p:first-of-type{margin-top:1.6mm}header p+p,.rounds p+p{margin-top:1.4mm}.small,footer{font-size:9.4pt}.play{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0;align-items:start}.play svg{display:block;width:100%;height:84mm}.play article{border:.26mm solid #555;border-radius:1.7mm;padding:3mm}.reuse{margin-bottom:4mm}.demo,.key{border-top:.3mm dashed #555;padding-top:3mm;margin-top:3mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.46}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'(?<![A-Za-z])[ABC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr'
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="play"><div dir="ltr">{board()}</div><article class="rounds"><p>{e(5)}</p><p>{e(6)}</p></article></div><p class="reuse">{e(7)}</p><section class="demo"><h2>{e(8)}</h2><p>{e(9)}</p></section><section class="key"><h2>{e(10)}</h2><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil and eraser or scrap markers'],ink_friendly=True,tags=['strategy','family games','mental arithmetic','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
