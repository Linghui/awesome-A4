from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def fai(c):return c*9//5+32
assert [fai(c) for c in range(-40,41,10)]==[-40,-22,-4,14,32,50,68,86,104] and fai(25)==77 and fai(20)-fai(10)==18
def scale():
 a=['<path d="M24 26h144M24 56h144" stroke="#333" stroke-width=".65"/>']
 def text(x,y,t):return f'<text x="{x}" y="{y}" text-anchor="middle">{t}</text>'
 a.extend((text(8,27,'°C'),text(8,57,'°F')))
 for i,c in enumerate(range(-40,41,5)):
  x=24+9*i
  a.append(f'<path d="M{x} 23v36" stroke="#666" stroke-width="{.44 if i%2==0 else .29}"'+(' stroke-dasharray="1 .9"' if i%2 else '')+'/>')
  if i%2==0:a+= [text(x,18,str(c).replace('-','−')),text(x,68,str(fai(c)).replace('-','−'))]
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 177 76" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="4.6">'+''.join(a)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:79mm;margin:4mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3.5mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+ °[CF](?: = [0-9]+ °[CF])?|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{scale()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
