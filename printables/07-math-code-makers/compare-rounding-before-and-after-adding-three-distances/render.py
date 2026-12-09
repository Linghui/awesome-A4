from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
def rnd(x):return ((x+5)//10)*10
def sums(a):return sum(a),sum(map(rnd,a)),rnd(sum(a))
assert sums([14]*3)==(42,30,40)
assert sums([16]*3)==(48,60,50)
assert all(abs(s-b)<=abs(s-a) for s,a,b in [sums([x,y,z]) for x in range(1,20) for y in range(1,20) for z in range(1,20)])
def slices(n):
 return '<div class="strips" dir="ltr">'+f'<bdi>{n}</bdi>'*3+'</div>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.52 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2.3mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}section{margin-top:5mm}.strips{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:2mm 0 3mm;text-align:center}.strips bdi{border:.3mm solid #555;padding:2mm;font-size:18pt}.key{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.6}'''
langs=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='07-math-code-makers',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['rounding','estimation','mental math','reusable'],created_at='2026-12-09',languages=langs,i18n={})
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 def e(i):
  s=escape(v[i]);return re.sub(r'(?:[0-9]+ \+ [0-9]+ \+ [0-9]+ = [0-9]+)|[AB]',lambda w:f'<bdi dir="ltr">{w[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><section><h2>{e(4)}</h2>{slices(14)}<p>{e(5)}</p></section><section><h2>{e(6)}</h2>{slices(16)}<p>{e(7)}</p></section><section class="key"><h2>{e(8)}</h2><p>{e(9)}</p><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
