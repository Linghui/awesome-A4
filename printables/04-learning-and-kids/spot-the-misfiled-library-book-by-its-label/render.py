from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
rows={'A':['A02','A07','A12','A15'],'B':['B01','B10','C08','B13'],'C':['C03','C07','C12','C17']}
assert [(r,k) for r,a in rows.items() for k in a if k[0]!=r]==[('B','C08')]
assert sorted(rows['C']+['C08'])[1:4]==['C07','C08','C12']
assert sorted(rows['A']+['A10'])[1:4]==['A07','A10','A12']
assert sorted(['B01','B10','B13','B03'])[:3]==['B01','B03','B10']
table='<table dir="ltr">'+''.join(f'<tr><th scope="row">{r}</th>'+''.join(f'<td>{k}</td>' for k in row)+'</tr>' for r,row in rows.items())+'</table>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.52 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2.3mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}table{margin:6mm 0;width:100%;border-collapse:collapse;text-align:center;font-size:16pt}td,th{border:.3mm solid #555;width:20%;height:17mm}th{font-size:13pt;background:#f4f4f4}.key{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.6}'''
langs=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['library game','label sorting','paper puzzle','reusable'],created_at='2026-12-09',languages=langs,i18n={})
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==9
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 def e(i):
  s=escape(v[i]);return re.sub(r'(?<![A-Za-z])[ABC](?:[0-9][0-9])?(?![A-Za-z])',lambda w:f'<bdi dir="ltr">{w[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p>{table}<p>{e(4)}</p><p>{e(5)}</p><section class="key"><h2>{e(6)}</h2><p>{e(7)}</p><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
