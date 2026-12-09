from pathlib import Path
import json,re
from html import escape
p=Path(__file__).resolve().parent
drawing = """<svg viewBox="0 0 92 48" xmlns="http://www.w3.org/2000/svg"><path d="M10 4H72L85 17V37L77 44H10Q5 44 5 39V9Q5 4 10 4z M19 12h25v7H19z M19 28h25v7H19z" fill="#e7e7e7" fill-rule="evenodd" stroke="#1c1c1c" stroke-width=".65"/><g stroke="#222" stroke-width=".68" fill="none"><circle cx="58" cy="24" r="2.8"/><circle cx="67.5" cy="24" r="2.8"/><circle cx="77" cy="24" r="2.8"/></g></svg>"""
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11.2pt/1.45 'Noto Sans',sans-serif;color:#161616}main{width:210mm;padding:15mm 15mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.15}h2{font-size:12.4pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.31mm solid #333;padding-bottom:4mm;margin-bottom:4mm}figure{border:.28mm solid #666;text-align:center;margin:4.5mm 0;padding:3.5mm}figure svg{display:block;width:100%;height:53mm;margin-top:1.6mm}.cards{margin:3mm 0 6mm;display:grid;grid-template-columns:1fr 1fr;gap:2.7mm}.cards p{margin:0;padding:3mm;border:.25mm solid #777;min-height:13mm}.answer{border-top:.31mm dashed #444;padding-top:4mm}footer{margin-top:5mm;font-size:9pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main,html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.55}"""
langs=('en','zh','es','fr','sw','pt','ar')
tr=p/'translations'
tr.mkdir(exist_ok=True)
meta={}
for l in langs:
 v=json.loads((tr/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  a=escape(v[i])
  if l=='ar': a=re.sub(r'\b[A-D]\.?',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',a)
  return a
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True)
 d='rtl' if l=='ar' else 'ltr'
 cards=''.join(f'<p>{e(i)}</p>' for i in range(5,9))
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{d}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p></header><p>{e(2)}</p><figure><figcaption><h2>{e(3)}</h2></figcaption>{drawing}</figure><h2>{e(4)}</h2><div class="cards">{cards}</div><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'+chr(10))
 meta[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['visual evidence','classroom','family activity','reusable'],created_at='2026-12-09',languages=langs,i18n=meta)
for l,a in meta.items():
 for k,v in a.items():m[k+'_'+l]=v
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
