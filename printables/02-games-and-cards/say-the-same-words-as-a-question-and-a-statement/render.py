from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.48 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}section{margin-top:5mm}.scenes,.buttons{margin:4mm 0;display:grid;gap:4mm;grid-template-columns:1fr 1fr}.card,.buttons b{border:.3mm solid #555;padding:4mm}.line{font-size:16pt;font-weight:650}.buttons b{text-align:center}.replay{border-top:.31mm dashed #555;padding-top:4mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.58}'''
langs=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['family game','read aloud','punctuation','reusable'],created_at='2026-12-09',languages=langs,i18n={})
for l in langs:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==14
 assert v[5].rstrip('.。')==v[7].strip('¿?？؟ ').strip(),(l,v[5],v[7])
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return escape(v[i])
 cards=''.join(f'<div class="card"><p>{e(i)}</p><p class="line">{e(i+1)}</p></div>' for i in (4,6))
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><div class="scenes">{cards}</div><section><h2>{e(8)}</h2><p>{e(9)}</p><div class="buttons"><b>{e(10)}</b><b>{e(11)}</b></div></section><section class="replay"><h2>{e(12)}</h2><p>{e(13)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
