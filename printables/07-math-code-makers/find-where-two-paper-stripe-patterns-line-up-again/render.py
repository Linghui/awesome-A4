from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
a=set(range(0,121,4))
def b(shift):return set(range(shift,121,5))
assert sorted(a&b(0))==[0,20,40,60,80,100,120]
assert sorted(a&b(1))==[16,36,56,76,96,116]
def scale():
 z=[]
 def x(u):return 14+1.23*u
 def lab(u,y,s):
  return f'<text x="{x(u):.2f}" y="{y}" text-anchor="middle">{s}</text>'
 def strokes(us,y,h,w):
  d=' '.join(f'M{x(u):.2f} {y}v{h}' for u in sorted(us))
  z.append(f'<path d="{d}" fill="none" stroke="#222" stroke-width="{w}"/>')
 def panel(y,n):
  z.append(lab(-7,y+8,str(n+1)))
  strokes(a,y,7,.51);strokes(b(n),y+8,7,.51)
  strokes(range(121),y+17,1.25,.27);strokes(range(0,121,10),y+17,2.4,.5)
  z.extend(lab(u,y+24,str(u)) for u in range(0,121,10))
 panel(5,0)
 strokes(a|b(0),34,16,.83)
 panel(55,1)
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 173 83" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" font-size="3.7">'+''.join(z)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.24}header{border-bottom:.35mm solid #333;padding-bottom:3mm;margin-bottom:3.5mm}header p,p+p{margin-top:2.2mm}.small,footer{font-size:9.5pt}svg{display:block;width:100%;height:90mm;margin:4mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3.5mm;padding-top:2.5mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{scale()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
