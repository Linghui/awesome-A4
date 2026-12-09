from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['family game','drawing','reusable','consider-perspective'],created_at='2026-12-09',languages=[],i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.55 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:5mm}section{margin-top:6mm}.two{display:grid;gap:4mm;grid-template-columns:1fr 1fr;margin:4mm 0;direction:ltr}figure{border:.3mm solid #444;display:grid;justify-items:center;padding:2mm 0 3mm}svg{width:62mm;height:52mm}figcaption{font-weight:700;font-size:14pt}.replay{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
def face(letter,brows):
 return f'<figure><svg viewBox="0 0 120 100" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width="2.4" stroke-linecap="round"><ellipse cx="60" cy="50" rx="41" ry="41"/><path d="M48 68 Q60 70 72 68"/><path d="{brows}" stroke-width="3"/></g><circle cx="45" cy="53" r="3"/><circle cx="75" cy="53" r="3"/></svg><figcaption>{letter}</figcaption></figure>'
pair=face('A','M34 43 Q44 31 54 38 M66 38 Q76 31 86 43')+face('B','M34 37 L54 44 M66 44 L86 37')
for line in (p/'copy.txt').read_text().splitlines():
 l,*v=line.split('|');assert len(v)==9
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return re.sub(r'[AB]',lambda x:'<bdi dir="ltr">'+x.group()+'</bdi>',escape(v[i])) if i==4 else escape(v[i])
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p><div class="two">{pair}</div></section><section><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="replay"><h2>{e(7)}</h2><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 (p/'translations'/f'{l}.json').write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['languages'].append(l);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
