from pathlib import Path
from html import escape
from math import sqrt
import json,re
D=Path(__file__).resolve().parent
W=20
def geom(x, sin, cos):
 y=61
 edge=x+W/sin
 k=37 if sin==1 else 49
 s=(edge-k*cos,y-k*sin)
 t=(s[0]-W*sin,s[1]+W*cos)
 assert abs((s[0]-t[0])*cos+(s[1]-t[1])*sin)<1e-6
 assert abs((s[0]-t[0])**2+(s[1]-t[1])**2-W**2)<1e-6
 return edge,s,t
assert geom(28,1,0)[0]-28==20 and geom(32,.5,sqrt(3)/2)[0]-32==40
def art():
 g=['<defs><marker id="arrow" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M.4.4 4.4 2.5.4 4.6" fill="none" stroke="#202020" stroke-width=".6"/></marker></defs>']
 for lab,x,yoff,sin,cos in [('A',28,0,1,0),('B',41,86,.5,sqrt(3)/2)]:
  right,m,n=geom(x,sin,cos); x+=yoff;right+=yoff
  g.append(f'<rect x="{yoff+2}" y="3" width="82" height="74" fill="none" rx="2" stroke="#777" stroke-width=".38"/>')
  g.append(f'<text x="{yoff+7}" y="13">{lab}</text>')
  left=yoff+10
  g.append(f'<path d="M{left} 61h73" stroke="#444" stroke-width=".45"/>')
  for gx in range(round(x)-10,round(right)+11,10):
   if gx<yoff+83:g.append(f'<path d="M{gx} 61v10" stroke="#555" stroke-width=".38"/>')
  for a in (0,1,2,3):
   xx=x+(right-x)*a/3
   k=56 if sin==1 else (43,47,51,55)[a]
   assert xx-k*cos>yoff+2
   g.append(f'<path d="M{xx-k*cos:.4f} {61-k*sin:.4f} L{xx-2*cos:.4f} {61-2*sin:.4f}" marker-end="url(#arrow)" stroke="#222" stroke-width=".66" fill="none"/>')
  g.append(f'<path d="M{m[0]+yoff:.4f} {m[1]:.4f}L{n[0]+yoff:.4f} {n[1]:.4f}" stroke="#222" stroke-dasharray="1.2 1" stroke-width=".66" fill="none"/>')
  g.append(f'<path d="M{x} 61H{right}" stroke="#111" stroke-width="2.1"/><path d="M{x} 71H{right}" stroke="#222" stroke-width=".5" fill="none"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 172 80" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222" font-size="5">'+''.join(g)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:83mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
