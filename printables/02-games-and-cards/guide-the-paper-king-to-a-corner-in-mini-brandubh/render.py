from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
king=(3,3)
white={(2,3),(3,2),(3,4),(4,3)}
black={(0,3),(1,3),(3,0),(3,1),(3,5),(3,6),(5,3),(6,3)}
assert len(white|black|{king})==13 and (1,3) in black and (1,2) not in white|black|{king}
def art():
 def text(x,y,k,f=4):return f'<text x="{x}" y="{y}" font-size="{f}" text-anchor="middle">{k}</text>'
 def piece(x,y,t):
  if t=='S':return f'<rect x="{x-2.8}" y="{y-2.8}" width="5.6" height="5.6" fill="#222"/>'
  if t=='O':return f'<circle cx="{x}" cy="{y}" r="2.9" fill="none" stroke="#222" stroke-width=".6"/>'
  return text(x,y+1.7,'K',5)
 s=['<rect x="13" y="12" width="77" height="77" fill="none" stroke="#222" stroke-width=".53"/>']
 for x,y in [(0,0),(0,6),(6,0),(6,6),(3,3)]:
  s.append(f'<rect x="{13+x*11+.6}" y="{12+y*11+.6}" width="9.8" height="9.8" fill="none" stroke="#444" stroke-width=".34" stroke-dasharray="1.1 .75"/>')
 for i in range(7):
  if i:
   x=13+11*i;y=12+11*i;s.append(f'<path d="M{x} 12v77M13 {y}h77" stroke="#777" stroke-width=".34"/>')
  s.extend((text(18.5+11*i,9,'ABCDEFG'[i]),text(8,19+11*i,i+1)))
 for t,z in [('S',sorted(black)),('O',sorted(white)),('K',[king])]:
  for y,x in z:s.append(piece(18.5+11*x,17.5+11*y,t))
 for j,t in enumerate('SSSSSSSSOOOOK'):
  x=101+(j%3)*13;y=13+(j//3)*14
  s.append(f'<rect x="{x}" y="{y}" width="9.2" height="9.2" stroke="#444" stroke-width=".3" fill="none" stroke-dasharray="1 .75"/>'+piece(x+4.6,y+4.6,t))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 142 92" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.55pt/1.4 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2.0mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:96mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.3mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[A-G][0-9](?: → [A-G][0-9])*|K|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
