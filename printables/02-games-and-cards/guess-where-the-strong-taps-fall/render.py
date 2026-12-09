from pathlib import Path
from itertools import accumulate
p=Path(__file__).resolve().parent
groups=((3,3,2),(2,3,3),(3,2,3))
positions=[tuple(i+1 for i in accumulate((0,)+g[:-1])) for g in groups]
assert positions==[(1,4,7),(1,3,6),(1,4,6)]
assert all(sum(t)==8 for t in groups) and len(set(positions))==3
def graphic(a):
    pieces=''
    for i in range(1,9):
        x=22+i*17
        strong=i in a; fill='#171717' if strong else '#fff'
        pieces+=f'<text x="{x}" y="9">{i}</text><circle cx="{x}" cy="20" r="4.5" stroke="#171717" stroke-width=".8" fill="{fill}"/>'
    return f'<svg viewBox="25 1 145 28" xmlns="http://www.w3.org/2000/svg"><g font-family="sans-serif" font-size="5" text-anchor="middle">{pieces}</g></svg>'
cards=''.join(f'<article dir=ltr><b>{name}</b>{graphic(pos)}</article>' for name,pos in zip('ABC',positions))
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11.1pt/1.4 'Noto Sans',sans-serif;color:#171717}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:13pt;margin-bottom:1mm}header{border-bottom:.32mm solid #555;padding-bottom:3mm;margin-bottom:3mm}header p{margin-top:1.4mm}.small,footer{font-size:9pt}.cards{display:grid;gap:2mm;margin:3mm 0}.cards article{border:.28mm solid #777;border-radius:2mm;padding:1.5mm 2.5mm;display:grid;grid-template-columns:13mm 1fr;align-items:center}.cards svg{width:100%;height:20mm}.key{border-top:.32mm dashed #555;margin-top:4mm;padding-top:2.5mm}.again{margin-top:3mm}footer{border-top:.23mm solid #777;margin-top:4mm;padding-top:1.5mm}"""

from html import escape
import json,re
css += "html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.45}html[lang=ar] main{padding-top:17mm}"
langs=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in langs:
 data=json.loads((p/'translations'/f'{l}.json').read_text());assert len(data)==10
 langdir='rtl' if l=='ar' else 'ltr'
 def e(i):
    s=escape(data[i])
    return re.sub(r'(?<![A-Za-z])(?:A4|[ABC]|[0-9]+(?:\+[0-9]+){0,2})(?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if langdir=='rtl' else s
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True)
 (d/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{langdir}"><meta charset="utf-8"><title>{escape(data[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p></section><div class="cards" dir="ltr">{cards}</div><section><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="key"><h2>{e(7)}</h2><p>{e(8)}</p></section><p class="again">{e(9)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
 i18n[l]=dict(title=data[0],summary=data[1],instructions=data[2])
meta=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['music','family games','reusable'],created_at='2026-12-09',languages=langs,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():meta[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
