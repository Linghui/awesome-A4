from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
steps=(0,3,2,1)
assert tuple((3*n)%4 for n in range(4))==tuple((-n)%4 for n in range(4))==steps
assert (1%4,(-1)%4)==(1,3)
def diagram():
 s=['<circle cx="27" cy="25" r="20" fill="none" stroke="#333" stroke-width=".55"/>']
 for px,py in [(27,5),(47,25),(27,45),(7,25)]:
  s.append(f'<circle cx="{px}" cy="{py}" r="2.15" fill="#222"/>')
 for n,k in enumerate(steps):
  x=65+30*n;y=25;r=11
  dx,dy=((0,-7),(7,0),(0,7),(-7,0))[k]
  s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#444" stroke-width=".55"/><path d="M{x} {y}l{dx} {dy}" stroke="#222" stroke-width=".9"/><circle cx="{x+dx}" cy="{y+dy}" r="1.8"/><text x="{x}" y="44">{n+1}</text>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 51" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="4.9" text-anchor="middle">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.5mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:55mm;margin:3mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.54}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{diagram()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
