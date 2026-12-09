from pathlib import Path
from html import escape
from itertools import permutations,product
import json,re
p=Path(__file__).resolve().parent
c={'A':(0,3,1,1),'B':(2,1,1,1),'C':(0,2,3,1),'D':(3,3,0,1)}
def rotate(a,k):return a[-k:]+a[:-k] if k else a
def sols():
 for tail in permutations("BCD"):
  for rs in product(range(4),repeat=3):
   top='A'+''.join(tail);turn=(0,)+rs
   a,b,d,e=[rotate(c[j],n) for j,n in zip(top,turn)]
   if a[1]==b[3] and a[2]==d[0] and b[2]==e[0] and d[1]==e[3]:yield top,turn
assert list(sols())==[('ADBC',(0,2,1,2))]
def symbol(k,x,y):
 if k==0:return f'<circle cx="{x}" cy="{y}" r="2.6" stroke="#222" stroke-width=".7" fill="none"/>'
 if k==1:return f'<circle cx="{x}" cy="{y}" r="2.1" fill="#222"/>'
 if k==2:return f'<path d="M{x} {y-3}L{x-3} {y+2}H{x+3}Z" stroke="#222" stroke-width=".7" fill="none"/>'
 return f'<path d="M{x-2.2} {y-2.6}v5.2 M{x} {y-2.6}v5.2 M{x+2.2} {y-2.6}v5.2" stroke="#222" stroke-width=".65"/>'
def card(q):
 # The separate orientation bar is close to the top-left, not an edge symbol.
 marks=''.join(symbol(k,x,y) for k,(x,y) in zip(c[q],[(20,6),(34,20),(20,34),(6,20)]))
 return f'<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg" aria-label="{q}"><rect x=".3" y=".3" width="39.4" height="39.4" fill="none" stroke="#444" stroke-dasharray="1.4 1" stroke-width=".45"/><path d="M4 3.8h7" stroke="#222" stroke-width="1.5"/><text x="20" y="23" text-anchor="middle" font-size="9" font-family="sans-serif">{q}</text>{marks}</svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.8pt/1.4 'Noto Sans',sans-serif}main{padding:14mm 14mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.17}h2{font-size:12pt}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.5mm}h1+p,p+p{margin-top:1.5mm}.cards{display:grid;grid-template-columns:repeat(4,34mm);justify-content:center;gap:2mm;margin:4mm 0}.cards svg{display:block;width:34mm;height:34mm}.place{display:grid;grid-template-columns:68mm 1fr;align-items:center;gap:6mm;margin:3mm 0}.place svg{width:68mm;height:68mm}.key{border-top:.3mm dashed #555;padding-top:3mm}.key p{margin-top:1.4mm}footer{margin-top:3mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.45}"""
languages=('en','zh','es','fr','sw','pt','ar');i18n={}
for l in languages:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==9
 def e(i):
  u=escape(v[i]);return re.sub(r'[ABCD]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',u) if l=='ar' else u
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 cards=''.join(map(card,'ABCD'))
 box='<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M.5 .5H79.5V79.5H.5Z M40 .5V79.5 M.5 40H79.5" stroke="#444" fill="none" stroke-width=".55"/><path d="M4 3.8h7" stroke="#777" stroke-width="1"/><text x="20" y="23" fill="#666" text-anchor="middle" font-size="9" font-family="sans-serif" dir="ltr">A</text></svg>'
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><div class="cards" dir="ltr">{cards}</div><section class="place"><div dir="ltr">{box}</div><h2>{e(5)}</h2></section><section class="key"><h2>{e(6)}</h2><p>{e(7)}</p><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['paper cards','spatial puzzle','family games','reusable'],created_at='2026-12-09',languages=languages,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
