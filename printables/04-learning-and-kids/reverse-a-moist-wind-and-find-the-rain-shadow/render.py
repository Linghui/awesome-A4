from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
cases=[('A','B'),('B','A')]
assert [b for _,b in cases]==['B','A']
def art():
 def t(x,y,s,sz=4.9):
  return f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="middle" dominant-baseline="middle">{s}</text>'
 panel=['<path d="M14 35h39l31.5-20 31.5 20h38" fill="none" stroke="#222" stroke-width=".65" stroke-linejoin="round"/>']
 for x,l in [(42,'A'),(127,'B')]:
  panel.append(f'<path d="M{x-4} 35v-6h8v6M{x-5} 29l5-4 5 4M{x} 35v-4" fill="none" stroke="#222" stroke-width=".55"/>')
  panel.append(t(x,41,l))
 def wind(reverse):
  path='<path d="M16 22Q45 22 64 9Q84.5 -4 105 9Q124 22 153 22" fill="none" stroke="#111" stroke-width=".68" stroke-dasharray="1.6 1.25"/><path d="M149 19.7l4 2.3-4 2.3" fill="none" stroke="#111" stroke-width=".68" stroke-linejoin="round"/>'
  return f'<g transform="translate(169 0) scale(-1 1)">{path}</g>' if reverse else path
 return '<svg viewBox="0 0 174 95" xmlns="http://www.w3.org/2000/svg" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif"><g transform="translate(0 4)">'+''.join(panel)+wind(False)+t(10,35,'1',5.8)+'</g><g transform="translate(0 50)">'+''.join(panel)+wind(True)+t(10,35,'2',5.8)+'</g></g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:94mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
