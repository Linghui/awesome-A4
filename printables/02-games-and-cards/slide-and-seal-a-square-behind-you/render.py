from pathlib import Path
from itertools import product
import json,re
from html import escape
p=Path(__file__).resolve().parent
R=range(5)
cells=set(product(R,repeat=2)); dirs=set(product((-1,0,1),repeat=2))-{(0,0)}
a,b=(1,3),(4,0)
walls={(0,1),(1,2),(2,0),(2,2),(3,0),(3,4),(4,1)}
def rays(s,occ):
 for dx,dy in dirs:
  x,y=s[0]+dx,s[1]+dy
  while (x,y) in cells and (x,y) not in occ:
   yield (x,y)
   x+=dx;y+=dy
pairs=[(v,k) for v in rays(a,walls|{b}) for k in rays(v,walls|{b})]
assert set(rays(b,walls|{a}))=={(3,1)}
assert len(pairs)==55 and [(v,k) for v,k in pairs if not list(rays(b,walls|{v,k}))]==[((3,3),(3,1))]
assert (2,2) in set(rays((0,0),{(4,4)})) and (3,3) in set(rays((2,2),{(4,4)}))
def board(puzzle):
 out='<path d="M12 12H92V92H12Z M28 12V92 M44 12V92 M60 12V92 M76 12V92 M12 28H92 M12 44H92 M12 60H92 M12 76H92" fill="none" stroke="#222" stroke-width=".70"/>'
 for i in R:
  out+=f'<text x="{20+16*i}" y="9">{"ABCDE"[i]}</text><text x="8" y="{22+16*i}">{i+1}</text>'
 for x,y in walls if puzzle else ():
  q,r=12+16*x,12+16*y
  out+=f'<path d="M{q+2} {r+9}l7 -7 M{q+2} {r+14}l12 -12 M{q+7} {r+14}l7 -7" fill="none" stroke="#555" stroke-width=".56"/>'
 for (x,y),symbol in zip((a,b) if puzzle else ((0,0),(4,4)),('O','S')):
  X,Y=20+16*x,20+16*y
  out+=f'<circle cx="{X}" cy="{Y}" r="4.4" fill="none" stroke="#171717" stroke-width="1.3"/>' if symbol=='O' else f'<rect x="{X-4.5}" y="{Y-4.5}" width="9" height="9" fill="none" stroke="#171717" stroke-width="1.3"/>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 3 92 92"><g font-family="sans-serif" text-anchor="middle" font-size="4.8">{out}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22.5pt;line-height:1.15}h2{font-size:12.7pt;margin-bottom:1.1mm}header{border-bottom:.31mm solid #555;padding-bottom:3mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.7mm}header p+p,.steps p+p{margin-top:1.4mm}.small,footer{font-size:9.5pt}.boards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.boards article{border:.27mm solid #666;border-radius:1.8mm;padding:2.7mm}.boards svg{display:block;width:100%;height:76mm}.boards p{margin-top:1.5mm}.key{border-top:.3mm dashed #555;margin-top:3.8mm;padding-top:3mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.44}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-E][1-5]|(?<![A-Za-z])X(?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section class="steps"><h2>{e(3)}</h2><p>{e(4)}</p><p>{e(5)}</p></section><div class="boards"><article><h2>{e(6)}</h2><div dir="ltr">{board(False)}</div><p>{e(8)}</p></article><article><h2>{e(7)}</h2><div dir="ltr">{board(True)}</div><p>{e(9)}</p></article></div><section class="key"><h2>{e(10)}</h2><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · Walter Zamkauskas</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['two distinct markers and scrap bits, or pencil and eraser'],ink_friendly=True,tags=['family games','strategy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
