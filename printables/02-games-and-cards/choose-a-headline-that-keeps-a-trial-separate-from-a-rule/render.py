from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['reusable','read aloud','media literacy','family game'],created_at='2026-12-09',languages=[],i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.52 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:5mm}section{margin-top:6mm}.report{border:.35mm solid #444;padding:4mm}.options{display:grid;gap:2mm;margin-top:3mm}.options div{border:.25mm solid #555;padding:3mm;display:grid;grid-template-columns:9mm auto;align-items:center}.answer{border-top:.3mm dashed #555;padding-top:3mm;margin-top:5mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif;line-height:1.60}'''
for line in (p/'copy.txt').read_text().splitlines():
 l,*v=line.split('|');assert len(v)==13
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return re.sub(r'\b[A-C]\b',lambda x:'<bdi dir="ltr">'+x.group()+'</bdi>',escape(v[i])) if i in(10,12) else escape(v[i])
 opts=''.join(f'<div><bdi dir="ltr"><strong>{c}</strong></bdi><span>{e(i)}</span></div>' for c,i in zip('ABC',(6,7,8)))
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section class="report"><h2>{e(3)}</h2><p>{e(4)}</p></section><section><h2>{e(5)}</h2><div class="options">{opts}</div></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p></section><section><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 (p/'translations'/f'{l}.json').write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['languages'].append(l);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
