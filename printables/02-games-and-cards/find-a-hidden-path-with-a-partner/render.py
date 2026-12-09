from pathlib import Path
from itertools import product
from collections import deque
from html import escape
import json,re
p=Path(__file__).resolve().parent
V=set(product(range(4),repeat=2));G=(3,3); S=(0,0)
walks=[(S,(1,0),(1,1),(2,1),(2,2),(3,2),G),(S,(0,1),(1,1),(1,2),(2,2),(2,3),G)]
opening=[set(walks[0])|{(0,1),(0,2),(2,0)},set(walks[1])|{(1,0),(2,0),(1,3)}]
assert opening[0]!=opening[1]
def minimum(op):
 q=deque([(S,0)]);seen={S}
 while q:
  (x,y),d=q.popleft()
  if (x,y)==G:return d
  for xy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
   if xy in op and xy not in seen:seen.add(xy);q.append((xy,d+1))
for walk,op in zip(walks,opening):
 assert all(sum(abs(a-b) for a,b in zip(k,j))==1 and j in op for k,j in zip(walk,walk[1:]))
 assert minimum(op)==6
def board(blocked):
 o='<path d="M12 12H76V76H12Z M28 12V76 M44 12V76 M60 12V76 M12 28H76 M12 44H76 M12 60H76" fill="none" stroke="#222" stroke-width=".74"/>'
 for i,c in enumerate('ABCD'):
  o+=f'<text x="{20+16*i}" y="9">{c}</text><text x="8" y="{22+16*i}">{i+1}</text>'
 for x,y in sorted(blocked):
  j,k=12+16*x,12+16*y
  o+=f'<path d="M{j+2} {k+9}l7 -7 M{j+2} {k+14}l12 -12 M{j+7} {k+14}l7 -7" fill="none" stroke="#333" stroke-width=".62"/>'
 o+='<circle cx="20" cy="20" r="4.2" stroke="#171717" stroke-width="1.1" fill="none"/><path d="M68 62L69.5 66H74L70.4 68.6L71.8 73L68 70.4L64.2 73L65.6 68.6L62 66H66.5Z" fill="none" stroke="#171717" stroke-width=".91" stroke-linejoin="round"/>'
 return f'<svg viewBox="3 3 76 76" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-family="sans-serif" font-size="4.9">{o}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.7pt/1.34 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.15}h2{font-size:12.4pt;margin-bottom:1mm}header{border-bottom:.3mm solid #555;padding-bottom:2.9mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.8mm}header p+p,.guide p+p{margin-top:1.4mm}.small,footer{font-size:9.4pt}.play{display:grid;grid-template-columns:1.12fr 1fr;gap:4mm;margin:3.7mm 0;align-items:start}.card{border:.28mm solid #555;border-radius:1.6mm;padding:2.4mm}.card svg,.maps svg{display:block;width:100%;height:72mm}.maps{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.maps svg{height:35mm}.maps h2{font-size:10.4pt}.legend{border-top:.28mm dashed #555;margin-top:2.4mm;padding-top:2mm}.legend p{font-size:10pt}.end{border-top:.29mm dashed #555;padding-top:3mm;margin-top:3.3mm}footer{margin-top:3.2mm}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.43}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==14
 def e(i):
  s=escape(v[i]);return re.sub(r'A1|D4',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 def card(i,blocked):return f'<section><h2>{e(i)}</h2><div dir="ltr">{board(blocked)}</div></section>'
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section class="guide"><h2>{e(3)}</h2><p>{e(4)}</p><p>{e(5)}</p><p>{e(6)}</p></section><div class="play"><div class="card">{card(7,set())}</div><div class="card"><div class="maps">{card(8,V-opening[0])}{card(9,V-opening[1])}</div><section class="legend"><h2>{e(10)}</h2><p>{e(11)}</p></section></div></div><section class="end"><h2>{e(12)}</h2><p>{e(13)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['small marker','scrap paper to cover the maps'],ink_friendly=True,tags=['cooperative games','directions','family games','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
