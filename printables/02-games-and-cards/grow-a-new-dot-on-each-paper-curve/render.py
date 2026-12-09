from pathlib import Path
import json
from html import escape
p=Path(__file__).resolve().parent
locales=('en','zh','es','fr','sw','pt','ar')
example='<svg class="example" viewBox="0 0 100 25" aria-hidden="true"><path d="M12 17 Q50 -1 88 17" fill="none" stroke="#222" stroke-width=".8"/><circle cx="12" cy="17" r="2"/><circle cx="88" cy="17" r="2"/><rect x="48" y="6" width="4" height="4" rx=".3" fill="#222"/></svg>'
def frame(n,lab):
 pts=(40,) if n==1 else (25,55)
 dots=''.join(f'<circle cx="{x}" cy="20" r="1.35"/>' for x in pts)
 return f'<figure><figcaption>{lab}</figcaption><svg viewBox="0 0 80 40" aria-hidden="true">{dots}</svg></figure>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.30 'Noto Sans',sans-serif}main{width:210mm;padding:16mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:19pt;line-height:1.23}h2{font-size:11.7pt}h1+p,p+p,h2+p{margin-top:.8mm}header{border-bottom:.4mm solid #777;padding-bottom:3mm;margin-bottom:3.3mm}section{margin-top:3.2mm}.example{display:block;width:100%;height:19mm}.boards{display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin-top:2.4mm}.boards figure{border:.25mm solid #555}.boards svg{display:block;width:100%;height:34mm}figcaption{padding:1.2mm 2mm;font-size:9pt}footer{margin-top:2.6mm;font-size:8.5pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.34}html[lang=ar] main{padding-top:19mm}"""
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil'],ink_friendly=True,tags=['two-player','Sprouts','line-drawing','low-ink','replayable'],created_at='2026-12-09',languages=locales,i18n={})
for l in locales:
 a=json.loads((p/'translations'/f'{l}.json').read_text())
 assert len(a)==14
 e=lambda i:escape(a[i])
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 s=f'<!doctype html><html lang="{l}" dir="{"rtl" if l=="ar" else "ltr"}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header>'
 for i in (3,5,7,9):
  s+=f'<section><h2>{e(i)}</h2><p>{e(i+1)}</p>'+ (example if i==7 else '')+'</section>'
 s+='<div class="boards">'+''.join(frame(n,e(10+n)) for n in (1,1,2,2))+'</div>'
 s+=f'<footer>{e(13)} <bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'
 (q/'source.html').write_text(s)
 d=dict(title=a[0],summary=a[1],instructions=a[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
