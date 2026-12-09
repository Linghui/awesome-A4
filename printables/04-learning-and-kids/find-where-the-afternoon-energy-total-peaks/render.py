from pathlib import Path
from html import escape
from itertools import accumulate
import json,re
p=Path(__file__).resolve().parent
I=(5,8,6,3)
O=(3,5,5,5)
T=('09:00','11:00','13:00','15:00','17:00')
def calc(ins):return list(accumulate((i-o for i,o in zip(ins,O)),initial=10))
assert calc(I)==[10,12,15,16,14] and calc((5,8,4,3))==[10,12,15,14,12]
assert I.index(max(I))==1 and calc(I).index(max(calc(I)))==3
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11.5pt/1.44 'Noto Sans',sans-serif}main{padding:14mm 15mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.17}h2{font-size:13pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:4mm}h1+p,p+p{margin-top:1.8mm}table{width:100%;border-collapse:collapse;margin:5mm 0}th,td{border:.29mm solid #555;padding:2mm;text-align:center;height:11mm}td:first-child{font-variant-numeric:tabular-nums}.answer{border-top:.3mm dashed #555;padding-top:4mm}.answer p{margin-top:1.5mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.53}"""
languages=('en','zh','es','fr','sw','pt','ar');i18n={}
for l in languages:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'\d{2}:\d{2}|\d+(?:، \d+){1,3}',lambda m:f'<bdi dir="ltr">{m[0].replace("،",",")}</bdi>',s) if l=='ar' else s
 th=''.join(f'<th scope="col">{e(i)}</th>' for i in (5,6,7,8))
 rows=''.join(f'<tr><td><bdi dir="ltr">{a}–{b}</bdi></td><td>{i}</td><td>{o}</td><td></td></tr>' for a,b,i,o in zip(T,T[1:],I,O))
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (d/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table><div class="answer"><h2>{e(9)}</h2><p>{e(10)}</p><p>{e(11)}</p></div><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['weather','energy balance','classroom','reusable'],created_at='2026-12-09',languages=languages,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
