from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['fractions','family game','very-low-ink','reusable'],created_at='2026-12-09',languages=L,i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.5 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:5mm}section{margin-top:6mm}.strip{display:flex;justify-content:center;gap:4mm;margin:4mm 0;direction:ltr}.strip svg{width:23mm;height:27mm;flex:none}.options{border-top:.25mm dashed #555;padding-top:3mm}.box{border:.3mm solid #555;padding:4mm;margin-top:5mm}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
def card(mark):
 lines='<path d="M6 27l20 -20 M6 19l12 -12 M14 27l12 -12" fill="none" stroke="#222" stroke-width="1.3"/>' if mark else ''
 return f'<svg viewBox="0 0 32 36" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="28" height="32" rx="3" fill="none" stroke="#222" stroke-width="1.2"/>{lines}</svg>'
before=(True,False,True,False,False)
choices=(False,True)
assert [x for x in choices if (sum(before)+x)*2==len(before)+1]==[True]
assert [n for n in range(3) if (3+n)*2==8]==[1]
strip=lambda items:'<div class="strip">'+''.join(card(s) for s in items)+'</div>'
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return escape(v[i])
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p><div class="box"><h2>{e(5)}</h2>{strip(before)}<h2 class="options">{e(6)}</h2>{strip(choices)}</div></section><section class="answer"><h2>{e(7)}</h2><p>{e(8)}</p></section><section><h2>{e(9)}</h2><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
