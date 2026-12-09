from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
def run(n,k):
 a=[n];b=[n]
 for _ in range(k):a.append(a[-1]//2);b.append(max(0,b[-1]-4))
 return a,b
assert run(16,4)==([16,8,4,2,1],[16,12,8,4,0])
assert run(8,3)==([8,4,2,1],[8,4,0,0])
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11.5pt/1.45 'Noto Sans',sans-serif}main{padding:14mm 15mm;width:210mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.18}h2{font-size:13pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:4mm}h1+p,p+p{margin-top:1.8mm}table{margin:6mm 0;width:100%;border-collapse:collapse}th,td{border:.28mm solid #555;text-align:center;padding:2.2mm 1.4mm;height:10.5mm}th:nth-child(1){width:20%}td:nth-child(1){font-weight:bold}.key{border-top:.3mm dashed #555;padding-top:3.5mm}.key p{margin-top:1.4mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.5}"""
languages=('en','zh','es','fr','sw','pt','ar')
i18n={}
for l in languages:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 def e(j):
  s=escape(v[j]);return re.sub(r'\d+(?:، \d+){1,3}',lambda m:f'<bdi dir="ltr">{m[0].replace("،",",")}</bdi>',s) if l=='ar' else s
 th=''.join(f'<th scope="col">{e(i)}</th>' for i in (5,6,7))
 rows=''.join(f'<tr><td>{i}</td><td>{16 if i==0 else ""}</td><td>{16 if i==0 else ""}</td></tr>' for i in range(5))
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 (d/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{e(0)}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table><section class="key"><h2>{e(8)}</h2><p>{e(9)}</p><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['mental math','number patterns','family puzzle','reusable'],created_at='2026-12-09',languages=languages,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
