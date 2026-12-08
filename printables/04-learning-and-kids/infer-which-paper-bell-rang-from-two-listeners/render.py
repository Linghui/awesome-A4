from pathlib import Path
from html import escape
from xml.etree import ElementTree
L=(2,1);R=(6,1)
points={'A':(0,1),'B':(4,1),'C':(8,1),'D':(4,4)}
dist=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))
cmp=lambda a,b:(a>b)-(a<b)
assert {k:cmp(dist(p,L),dist(p,R)) for k,p in points.items()}==dict(A=-1,B=0,C=1,D=0)
assert cmp(dist((3,4),L),dist((3,4),R))==-1
def picture():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 161 86" dir="ltr" aria-hidden="true">']
 x,y=lambda n:18+n*15.6,lambda k:72-k*15.6
 for i in range(9):s.append(f'<path d="M{x(i):g} {y(0):g}V{y(4):g}" stroke="#aaa" stroke-width=".32" fill="none"/>')
 for i in range(5):s.append(f'<path d="M{x(0):g} {y(i):g}H{x(8):g}" stroke="#aaa" stroke-width=".32" fill="none"/>')
 for k,(i,j) in points.items():
  xx=x(i);yy=y(j)
  s.append(f'<circle cx="{xx:g}" cy="{yy:g}" r="5" stroke="#222" stroke-width=".72" fill="white"/><text x="{xx:g}" y="{yy+1.6:g}" font-size="4.6" text-anchor="middle">{k}</text>')
 for k,(i,j) in [('1',L),('2',R)]:
  xx=x(i);yy=y(j)
  s.append(f'<rect x="{xx-6:g}" y="{yy-5:g}" width="12" height="10" fill="white" stroke="#222" stroke-width=".74"/><text x="{xx:g}" y="{yy+1.6:g}" font-size="5" text-anchor="middle">{k}</text>')
 s.append('</svg>')
 q=''.join(s);ElementTree.fromstring(q);return q
scene=picture()
style='''@page{size:A4;margin:14mm}body{margin:0;color:#161616;font:12pt/1.38 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.08;margin:0 0 3.2mm}p{margin:3mm 0}.picture{direction:ltr;border:.25mm solid #777;margin:4mm 0}.picture svg{width:100%;height:auto;display:block;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #777;padding-top:2.8mm;margin-top:5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
def html(loc,w):
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d=map(escape,w)
 return f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="picture">{scene}</div><p>{b}</p><p class="check">{c}</p><p>{d}</p></html>'''
import json,re
for f in sorted(Path("translations").glob("*.json")):
 loc=f.stem;t=json.loads(f.read_text(encoding="utf-8"))
 pp=Path('editions')/loc;pp.mkdir(parents=True,exist_ok=True)
 page=html(loc,t)
 if loc=='ar':
  page=re.sub(r'(<p(?:\s+[^>]*)?>)(.*?)(</p>)',lambda m:m[1]+re.sub(r'[A-D]',lambda n:f'<bdi dir="ltr">{n[0]}</bdi>',m[2])+m[3],page)
 (pp/'source.html').write_text(page)
