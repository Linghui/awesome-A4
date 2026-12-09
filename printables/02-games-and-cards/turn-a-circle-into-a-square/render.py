from pathlib import Path
p=Path(__file__).resolve().parent
board=[3,3,2,0,1,0,2,0,0,1,3,0]
lines=[]
for y in range(3):
 for x in range(4):
  for dx,dy in ((1,0),(0,1),(1,1),(-1,1)):
   if 0<=x+2*dx<4 and y+2*dy<3:lines.append(tuple((y+i*dy)*4+x+i*dx for i in range(3)))
def wins(z):
 return [k for k in lines if z[k[0]] and z[k[0]]==z[k[1]]==z[k[2]]]
assert len(lines)==14 and not wins(board)
assert [(k,wins(board[:k]+[v+1]+board[k+1:])) for k,v in enumerate(board) if v<3 and wins(board[:k]+[v+1]+board[k+1:])]==[(2,[(0,1,2)])]
def plot(h):
 out='<path d="M16 12H104V78H16Z M38 12V78 M60 12V78 M82 12V78 M16 34H104 M16 56H104" fill="none" stroke="#171717" stroke-width=".72"/>'
 for j,c in enumerate('ABCD'):
  out+=f'<text x="{27+j*22}" y="8">{c}</text>'
 for i in range(3):out+=f'<text x="10" y="{25+i*22}">{i+1}</text>'
 for k,o in enumerate(h):
  x,y=27+k%4*22,23+k//4*22
  if o==1: out+=f'<circle cx="{x}" cy="{y}" r="4.5" fill="none" stroke="#171717" stroke-width=".8"/>'
  if o==2: out+=f'<path d="M{x} {y-5} L{x-5} {y+4} H{x+5} Z" fill="none" stroke="#171717" stroke-width=".8"/>'
  if o==3: out+=f'<rect x="{x-4.5}" y="{y-4.5}" width="9" height="9" fill="none" stroke="#171717" stroke-width=".8"/>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="5 1 103 80"><g text-anchor="middle" font-size="5.2" font-family="sans-serif">{out}</g></svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.4 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.17}h2{font-size:13pt;margin-bottom:1mm}header{border-bottom:.32mm solid #555;padding-bottom:3mm;margin-bottom:3mm}header p{margin-top:1.4mm}.panels{display:grid;grid-template-columns:1.45fr 1fr;gap:3mm;margin:4mm 0}.panels article{border:.28mm solid #777;border-radius:2mm;padding:3mm}.panels svg{display:block;width:100%;height:52mm}.panels article:first-child svg{height:72mm}.key{border-top:.32mm dashed #555;padding-top:3mm;margin-top:4mm}footer{margin-top:4mm;font-size:9pt}"""
import json,re
from html import escape
style+="html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.43}html[lang=ar] main{padding-top:18mm}.rule{margin-top:1.6mm}.chips{display:flex;gap:4mm;justify-content:center;align-items:center;font-size:18pt;font-weight:bold;margin:2mm 0}.small{font-size:9.2pt}.key p+p{margin-top:1.6mm}"
# SVG line art avoids ambiguous circle and triangle font rendering.
chain='<svg viewBox="0 0 132 23" xmlns="http://www.w3.org/2000/svg" height="11mm" aria-hidden="true"><g fill="none" stroke="#161616" stroke-width="1.4" stroke-linejoin="round"><rect x="5" y="4" width="15" height="15" stroke-dasharray="2 1"/><path d="M25 11.5H34 M34 11.5L31 8.5 M34 11.5L31 14.5"/><circle cx="47" cy="11.5" r="7.5"/><path d="M59 11.5H68 M68 11.5L65 8.5 M68 11.5L65 14.5 M82 4 L74.5 19 H89.5 Z M94 11.5H103 M103 11.5L100 8.5 M103 11.5L100 14.5"/><rect x="108" y="4" width="15" height="15"/></g></svg>'
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==12
 di='rtl' if l=='ar' else 'ltr'
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC][123]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset=UTF-8><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p><div class="chips" dir="ltr">{chain}</div><p class="rule">{e(5)}</p></section><div class="panels"><article><h2>{e(6)}</h2><div dir="ltr">{plot([0]*12)}</div></article><article><h2>{e(7)}</h2><div dir="ltr">{plot(board)}</div><p>{e(8)}</p></article></div><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p><p>{e(11)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · Alan Parr</bdi></footer></main></html>\n''')
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil and eraser or reused paper slips'],ink_friendly=True,tags=['family games','strategy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
