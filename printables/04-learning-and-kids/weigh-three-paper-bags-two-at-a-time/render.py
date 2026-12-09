from pathlib import Path
from itertools import product
from html import escape
import json,re
p=Path(__file__).resolve().parent
pair=(12,14,16);options=list(product(range(1,17),repeat=3))
assert [q for q in options if (q[0]+q[1],q[0]+q[2],q[1]+q[2])==pair]==[(5,7,9)]
assert all((a+b,a+c)==pair[:2] for a,b,c in [(4,8,10),(6,6,8)])
def scale(a,b,n):
 def bag(x,label):
  return f'<path d="M{x-6} 10l-2 -5h16l-2 5c4 6 9 11 9 19q0 8 -8 8 h-14q-8 0 -8 -8c0 -8 5 -13 9 -19z M{x-6} 11h12" fill="white" stroke="#222" stroke-width=".85" stroke-linejoin="round"/><text x="{x}" y="29" font-size="10" font-weight="650">{label}</text>'
 return f'<svg viewBox="0 0 92 66" xmlns="http://www.w3.org/2000/svg"><g font-family="sans-serif" text-anchor="middle">{bag(25,a)}{bag(67,b)}<path d="M4 38h84l-7 7h-70Z" fill="#eee" stroke="#222" stroke-width=".75"/><rect x="24" y="48" width="44" height="14" rx="2" fill="white" stroke="#222" stroke-width=".8"/><text x="46" y="58.5" font-size="10" font-weight="650">{n}</text></g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:12.7pt;margin-bottom:1mm}header{border-bottom:.31mm solid #555;padding-bottom:3mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.8mm}header p+p,.answer p+p{margin-top:1.5mm}.small,footer{font-size:9.5pt}.charts{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.charts div{border:.25mm solid #777;border-radius:1.6mm;padding:2mm}.charts svg{display:block;width:100%;height:41mm}.group{margin-top:3.6mm}.answer{border-top:.3mm dashed #555;padding-top:3mm;margin-top:4mm}footer{margin-top:3.6mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.46}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'[ABC] = [5-9]|B \+ C|\([\d, ]+\)|[ABC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 charts=''.join(f'<div dir="ltr">{scale(a,b,n)}</div>' for (a,b),n in zip(('AB','AC','BC'),pair))
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="charts">{charts}</div><section class="group"><h2>{e(5)}</h2><p>{e(6)}</p><p dir="ltr" style="text-align:center;margin-top:2mm">A = ____　 B = ____　 C = ____</p></section><section class="group"><h2>{e(7)}</h2><p>{e(8)}</p></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['mental arithmetic','logic','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
