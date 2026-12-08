from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
A=[((0,0),(3,0),(0,4)),((7,0),(7,3),(3,0)),((7,7),(4,7),(7,3)),((0,7),(0,4),(4,7))]
B=[((3,0),(7,0),(3,3)),((7,3),(3,3),(7,0)),((0,3),(3,3),(0,7)),((3,7),(0,7),(3,3))]
def sq(p,q):return sum((a-b)**2 for a,b in zip(p,q))
def ar(p):return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1])))/2
C=((3,0),(7,3),(4,7),(0,4))
assert all(sorted([sq(p[0],p[1]),sq(p[1],p[2]),sq(p[2],p[0])])==[9,16,25] for p in A+B)
assert all(sq(p,q)==25 for p,q in zip(C,C[1:]+C[:1])) and sq(C[0],C[2])==50 and ar(C)==25
assert 49-sum(map(ar,A))==49-sum(map(ar,B))==9+16
U=10
def poly(x,y,p,cut=False):
 points=' '.join(f'{x+U*a},{y+U*b}' for a,b in p)
 return f'<polygon points="{points}" fill="none" stroke="#333" stroke-width=".46"'+(' stroke-dasharray="1.2 .85"' if cut else '')+'/>'
def tx(x,y,k):
 return f'<text x="{x}" y="{y}">{k}</text>'
def scene():
 s=[]
 for label,x,lo in [('A',7,A),('B',101,B)]:
  y=10;s.append(tx(x+35,6,label));s.append(f'<rect x="{x}" y="{y}" width="70" height="70" fill="none" stroke="#111" stroke-width=".64"/>')
  s.extend(poly(x,y,t) for t in lo)
  s+=([tx(x+35,47,'5')] if label=='A' else [tx(x+15,27,'3'),tx(x+50,62,'4')])
 for k in range(4):
  s.append(poly(8+k*45,94,((0,0),(3,0),(0,4)),True))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 137" direction="ltr"><g font-family="Noto Sans,sans-serif" font-size="5.1" text-anchor="middle">'+''.join(s)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.41 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:22.5pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:140mm;margin:2.5mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[AB]|[0-9]+(?: [=+] [0-9]+)*',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{scene()}<p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
