from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
ratings=((5,1),(1,5),(3,3))
sc=lambda ws,r:sum(a*b for a,b in zip(ws,r))
assert [sc((2,1),r) for r in ratings]==[11,7,9]
assert [sc((1,2),r) for r in ratings]==[7,11,9]
assert [sc((1,1),r) for r in ratings]==[6,6,6]
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.52 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2.3mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}table{margin:6mm 0;width:100%;border-collapse:collapse;font-size:13pt}td,th{border:.3mm solid #555;padding:3mm;text-align:center}td:first-child,th:first-child{text-align:start;width:50%}th{background:#f4f4f4}.key{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.6}'''
langs=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='07-math-code-makers',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['weighted total','mental math','family decisions','reusable'],created_at='2026-12-09',languages=langs,i18n={})
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==15
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 def e(i):
  s=escape(v[i]);return re.sub(r'[AB]',lambda w:f'<bdi dir="ltr">{w[0]}</bdi>',s) if l=='ar' else s
 table='<table><tr>'+''.join(f'<th scope="col">{e(i)}</th>' for i in range(4,7))+'</tr>'+''.join(f'<tr><td>{e(i+7)}</td><td>{a}</td><td>{b}</td></tr>' for i,(a,b) in enumerate(ratings))+'</table>'
 di='rtl' if l=='ar' else 'ltr'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p>{table}<p>{e(10)}</p><p>{e(11)}</p><section class="key"><h2>{e(12)}</h2><p>{e(13)}</p><p>{e(14)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
