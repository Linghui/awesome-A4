from pathlib import Path
from itertools import product
from html import escape
import json,re
p=Path(__file__).resolve().parent
C=set(product(range(5),repeat=2));rings={(1,1),(2,1),(1,2),(3,3)};crosses={(0,0),(3,0),(4,1),(4,3)}
wins=[]
for x,y in C:
 for dx,dy in ((1,0),(0,1),(1,1),(1,-1)):
  scene={(x+i*dx,y+i*dy) for i in range(4)}
  if scene<=C:wins.append(scene)
 if x<4 and y<4:wins.append({(x+i,y+j) for i,j in product((0,1),repeat=2)})
assert len(wins)==44 and rings not in wins and crosses not in wins
pairs=[(a,b) for a in rings for b in C-rings-crosses if max(abs(a[0]-b[0]),abs(a[1]-b[1]))==1]
assert [(a,b) for a,b in pairs if (rings-{a}|{b}) in wins]==[((3,3),(2,2))]
def board(filled):
 o='<path d="M12 12H92V92H12Z M28 12V92 M44 12V92 M60 12V92 M76 12V92 M12 28H92 M12 44H92 M12 60H92 M12 76H92" fill="none" stroke="#222" stroke-width=".72"/>'
 for i,c in enumerate('ABCDE'):
  o+=f'<text x="{20+16*i}" y="9">{c}</text><text x="8" y="{22+16*i}">{i+1}</text>'
 if filled:
  for x,y in sorted(rings):o+=f'<circle cx="{20+16*x}" cy="{20+16*y}" r="4.7" fill="none" stroke="#111" stroke-width="1.25"/>'
  for x,y in sorted(crosses):
   j,k=20+16*x,20+16*y
   o+=f'<path d="M{j-4} {k-4}l8 8 M{j+4} {k-4}l-8 8" fill="none" stroke="#111" stroke-width="1.25"/>'
 return f'<svg viewBox="4 3 92 92" xmlns="http://www.w3.org/2000/svg"><g font-family="sans-serif" text-anchor="middle" font-size="4.9">{o}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22.5pt;line-height:1.16}h2{font-size:12.7pt;margin-bottom:1.1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.8mm}header p+p,.rules p+p{margin-top:1.3mm}.small,footer{font-size:9.5pt}.boards{display:grid;grid-template-columns:1.26fr 1fr;gap:4mm;margin:4mm 0;align-items:start}.boards article{border:.28mm solid #666;border-radius:1.7mm;padding:2.7mm}.boards svg{display:block;width:100%;height:68mm}.boards article:first-child svg{height:81mm}.boards p{margin-top:1.5mm}.answer{border-top:.3mm dashed #555;padding-top:3mm;margin-top:3.7mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.43}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-E][1-5]|2 × 2',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section class="rules"><h2>{e(3)}</h2><p>{e(4)}</p><p>{e(5)}</p><p>{e(6)}</p></section><div class="boards"><article><h2>{e(7)}</h2><div dir="ltr">{board(False)}</div></article><article><h2>{e(8)}</h2><div dir="ltr">{board(True)}</div><p>{e(9)}</p></article></div><section class="answer"><h2>{e(10)}</h2><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · John Scarne</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['four markers of each of two kinds'],ink_friendly=True,tags=['family games','strategy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
