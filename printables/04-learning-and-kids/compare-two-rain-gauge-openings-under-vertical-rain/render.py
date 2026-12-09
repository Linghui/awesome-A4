from pathlib import Path
from math import sqrt,hypot
import json,re
from html import escape
p=Path(__file__).resolve().parent
drops=[40+(i+.5)*4 for i in range(-8,8)]
def diagram(tilted):
 dx,dy=(12,12*sqrt(3)) if tilted else (24,0)
 assert abs(hypot(dx,dy)-24)<1e-9
 x0,x1=40-dx,40+dx; y0,y1=40+dy,40-dy
 assert sum(x0<x<x1 for x in drops)==(6 if tilted else 12)
 assert all(x not in (x0,x1) for x in drops)
 ux,uy=(20*sqrt(3)/2,10) if tilted else (0,20)
 o=''
 for x in drops:
  o+=f'<path d="M{x} 8V72" stroke="#666" stroke-width=".44" stroke-dasharray="1.45 1.3"/>'
  o+=f'<path d="M{x-0.85} 6.8L{x} 8.2L{x+0.85} 6.8" fill="none" stroke="#555" stroke-width=".42"/>'
 o+=f'<path d="M{x0} {y0}L{x0+ux} {y0+uy}L{x1+ux} {y1+uy}L{x1} {y1}" stroke="#333" stroke-width=".65" fill="none" stroke-linejoin="round"/>'
 o+=f'<path d="M{x0} {y0}L{x1} {y1}" stroke="#111" stroke-width="1.25"/><circle cx="{x0}" cy="{y0}" r="1.28" fill="#111"/><circle cx="{x1}" cy="{y1}" r="1.28" fill="#111"/>'
 return f'<svg viewBox="0 0 80 76" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{o}</svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:13pt;margin-bottom:1.1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.4mm}header p:first-of-type{margin-top:1.9mm}.small{font-size:9.8pt;margin-top:1.2mm}.figs{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0 3mm}.figs article{border:.28mm solid #666;border-radius:1.7mm;padding:2.5mm}.figs svg{height:78mm;width:100%;display:block}.record{font-weight:650;white-space:pre-wrap;margin:2mm 0 5mm}.key{border-top:.32mm dashed #555;padding-top:3mm}.reuse{margin-top:3.7mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.46}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text()); assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'(?<![A-Za-z])[AB](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr'
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 chart=lambda i,tilt:f'<article><h2>{e(i)}</h2><div dir="ltr">{diagram(tilt)}</div></article>'
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="figs">{chart(5,False)}{chart(6,True)}</div><p class="record">{e(7)}</p><section class="key"><h2>{e(8)}</h2><p>{e(9)}</p></section><section class="reuse"><h2>{e(10)}</h2><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · NWS</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['weather','geometry','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
