from pathlib import Path
from html import escape
import json
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='08-art-and-mindfulness',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['printmaking','visual reasoning','very-low-ink','reusable'],created_at='2026-12-09',languages=L,i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.5 "Noto Sans",sans-serif}main{width:210mm;padding:15mm 16mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:3mm}section{margin-top:4mm}.diagram svg{width:100%;height:29mm;display:block}.examples{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;text-align:center;margin-top:2mm}.examples svg{height:36mm}.examples strong{font-size:13pt}.strip{display:flex;justify-content:center;gap:4mm;margin:4mm 0;direction:ltr}.strip svg{width:17mm;height:17mm;flex:none}.options{border-top:.25mm dashed #555;padding-top:3mm}.box{border:.3mm solid #555;padding:4mm;margin-top:5mm}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] main{padding-top:19mm}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
# Shared reference and a second-layer translation, in A just +8 x.
refs=((14,42),(83,42))
def positions(x): return tuple((a+x,b) for a,b in refs)
assert positions(0)==refs and positions(8)==((22,42),(91,42))
def fig(x):
 fid=f'leaf{x}'; t=f'translate({x} 0)'
 s='<div class="diagram"><svg viewBox="0 0 105 52" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
 d='M28 35Q17 12 72 6Q79 33 28 35Z'
 h='M29 34Q24 22 56 15Q60 24 29 34Z'
 lines=' '.join(f'M{k} 40l39-39' for k in range(-10,68,4))
 s+=f'<path d="{d} M25 38L37 28" fill="none" stroke="#222" stroke-width="1"/><rect x="9" y="37" width="10" height="10" stroke="#222" stroke-width=".8" fill="none"/><circle cx="83" cy="42" r="5" fill="none" stroke="#222" stroke-width=".8"/>'
 s+=f'<defs><clipPath id="{fid}"><path d="{h}"/></clipPath></defs><g transform="{t}"><path d="{lines}" clip-path="url(#{fid})" fill="none" stroke="#555" stroke-width=".65"/><rect x="12.5" y="40.5" width="3" height="3" fill="#222"/><circle cx="83" cy="42" r="1.5" fill="#222"/></g>'
 return s+'</svg></div>'
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==13
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 e=lambda i:escape(v[i])
 examples='<div class="examples">'+''.join(f'<div><strong>{k}</strong>{fig(d)}</div>' for k,d in (('A',8),('B',0)))+'</div>'
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p></section><section><h2>{e(5)}</h2><p>{e(6)}</p>{examples}</section><section class="answer"><h2>{e(7)}</h2><p>{e(8)}</p></section><section><h2>{e(9)}</h2><p>{e(10)}</p></section><section><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · The Met: multicolor woodblock printing</bdi></footer></main></html>')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
