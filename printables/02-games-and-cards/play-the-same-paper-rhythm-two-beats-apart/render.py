from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
motif="c.tc.ct."
a=motif+"..";b=".."+motif
assert len(a)==len(b)==10 and [(k+1,x,y) for k,(x,y) in enumerate(zip(a,b)) if x!="." and y!="."]==[(3,"t","c"),(6,"c","c")]
def scale():
 z=['<rect x="11" y="11" width="160" height="25" fill="none" stroke="#333" stroke-width=".55"/>','<path d="M11 23.5H171" stroke="#333" stroke-width=".55"/>']
 def t(x,y,s):return f'<text x="{x}" y="{y}" text-anchor="middle">{s}</text>'
 z.extend((t(4,19,"A"),t(4,31.5,"B")))
 for n,(u,v) in enumerate(zip(a,b)):
  x=19+16*n; left=x-8
  if n:z.append(f'<path d="M{left} 11v25" fill="none" stroke="#555" stroke-width=".35"/>')
  z.append(t(x,7,str(n+1)))
  for mark,y in ((u,17.25),(v,29.75)):
   if mark=="c":z.append(f'<circle cx="{x}" cy="{y}" r="2.8" fill="none" stroke="#111" stroke-width=".85"/>')
   elif mark=="t":z.append(f'<path d="M{x} {y-3.1}l3.25 5.8h-6.5z" fill="none" stroke="#111" stroke-width=".85" stroke-linejoin="round"/>')
   else:z.append(f'<path d="M{x-2.4} {y}h4.8" stroke="#555" stroke-width=".65"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 41" dir="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" font-size="5">'+''.join(z)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:48mm;margin:4mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3.5mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p>{scale()}<p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
