from pathlib import Path
from html import escape
from fractions import Fraction
import json,re
D=Path(__file__).resolve().parent
lib=((1,1),(5,1),(3,4));read=((1,2),(5,2),(3,1),(3,3))
def ds(t,p):return sum((a-b)**2 for a,b in zip(t,p))
def near(t):
 d=[ds(t,p) for p in lib]
 return ''.join(chr(65+i) for i,v in enumerate(d) if v==min(d))
assert [near(t) for t in read]==['A','B','AB','C']
assert [near(t) for t in [(3,0),(0,Fraction(23,6)),(6,Fraction(23,6)),(3,Fraction(11,6))]]==['AB','AC','BC','ABC']
def panel(o,sol):
 X=lambda x:o+10+10*x
 Y=lambda y:8+10*y
 lines=''.join(f'<path d="M{X(x)} {Y(0)}V{Y(5)}"/>' for x in range(7))+''.join(f'<path d="M{X(0)} {Y(y)}H{X(6)}"/>' for y in range(6))
 out=f'<g stroke="#999" stroke-width=".3">{lines}</g>'
 if sol:
  a=float(Fraction(11,6)); b=float(Fraction(23,6))
  out+=f'<path d="M{X(0)} {Y(b):.2f}L{X(3)} {Y(a):.2f}L{X(6)} {Y(b):.2f} M{X(3)} {Y(a):.2f}V{Y(0)}" fill="none" stroke="#222" stroke-width=".75" stroke-dasharray="1.6 .95"/>'
 for i,(x,y) in enumerate(lib):
  a,b=X(x),Y(y);out+=f'<rect x="{a-3.2}" y="{b-3.2}" width="6.4" height="6.4" stroke="#333" stroke-width=".42" fill="white"/><text x="{a}" y="{b+1.4}" font-weight="bold">{chr(65+i)}</text>'
 for i,(x,y) in enumerate(read):
  a,b=X(x),Y(y);out+=f'<circle cx="{a}" cy="{b}" r="3.2" stroke="#333" stroke-width=".45" fill="white"/><text x="{a}" y="{b+1.4}">{i+1}</text>'
 return out
def diagram():
 return '<svg viewBox="0 0 174 63" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="4">'+panel(4,False)+panel(88,True)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:11.8pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}header p,p+p{margin-top:1.5mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:67mm;direction:ltr;margin:3mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==6
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{diagram()}<p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
