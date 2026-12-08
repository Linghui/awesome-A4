from pathlib import Path
from html import escape
from xml.etree import ElementTree
dirs=[(1,0),(-1,0),(0,1),(0,-1)]
def capture(state,p,d):
 assert d in dirs
 x,y=p;dx,dy=d; a=(x+dx,y+dy);b=(x+2*dx,y+2*dy)
 if p not in state or a not in state or state[a]==state[p] or b in state or not (0<=b[0]<6 and 0<=b[1]<6):return None
 z=dict(state);z[b]=z.pop(p);z.pop(a);return z,b
s={(x,y):('d' if (x+y)%2==0 else 'l') for y in range(6) for x in range(6)}
assert sum(k=='d' for k in s.values())==18
del s[0,0];del s[1,0]
d,j=capture(s,(0,2),(0,-1));assert j==(0,0) and (0,1) not in d
z,j=capture(d,(3,0),(-1,0));assert j==(1,0) and (2,0) not in z
small={(0,0):'d',(1,0):'l',(3,0):'l'}
q,j=capture(small,(0,0),(1,0));assert j==(2,0)
q,j=capture(q,j,(1,0));assert j==(4,0) and len(q)==1
def icon(x,y,k,r,ink="#222"):
 return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{ink if k=="d" else "white"}" stroke="{ink}" stroke-width=".65"/>'
def mat():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 101 101" dir="ltr" aria-hidden="true">']
 l=97;gap=14.5
 s.append('<path d="'+ ' '.join(f'M{10+i*gap:g} 9V96 M10 {9+i*gap:g}H97' for i in range(7))+'" fill="none" stroke="#333" stroke-width=".56"/>')
 for i in range(6):
  s.append(f'<text x="{10+(i+.5)*gap:g}" y="6.2" font-size="4.3" text-anchor="middle">{chr(65+i)}</text><text x="6" y="{10+(i+.5)*gap:g}" font-size="4.3" text-anchor="middle">{i+1}</text>')
 for y in range(6):
  for x in range(6):s.append(icon(12.8+x*gap,11.8+y*gap,'d' if (x+y)%2==0 else 'l',1.05,"#5b5b5b"))
 s.append('</svg>');p=''.join(s);ElementTree.fromstring(p);return p
def pieces():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 173 38" dir="ltr" aria-hidden="true">']
 for i in range(36):
  x=4+14*(i%12);y=2+12*(i//12)
  s.append(f'<rect x="{x}" y="{y}" width="10.5" height="10.5" rx=".45" fill="none" stroke="#555" stroke-width=".36" stroke-dasharray="1.1 .7"/>')
  s.append(icon(x+5.25,y+5.25,'d' if i<18 else 'l',2.5))
 s.append('</svg>');p=''.join(s);ElementTree.fromstring(p);return p
style='''@page{size:A4;margin:14mm}body{margin:0;color:#161616;font:11.6pt/1.31 "Noto Sans",sans-serif}h1{font-size:22pt;line-height:1.08;margin:0 0 3mm}p{margin:2.5mm 0}.board,.tiles{direction:ltr}.board svg{display:block;width:94mm;height:94mm;margin:0 auto;font-family:"Noto Sans",sans-serif}.tiles svg{display:block;width:166mm;height:auto;margin:0 auto}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
def html(loc,w):
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d=map(escape,w)
 return f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="board">{mat()}</div><p>{c}</p><p class="check">{d}</p><div class="tiles">{pieces()}</div></html>'''
import json,re
for f in sorted(Path("translations").glob("*.json")):
 loc=f.stem;t=json.loads(f.read_text(encoding="utf-8"))
 pp=Path('editions')/loc;pp.mkdir(parents=True,exist_ok=True)
 page=html(loc,t)
 if loc=='ar':
  page=re.sub(r'(<p(?:\s+[^>]*)?>)(.*?)(</p>)',lambda m:m[1]+re.sub(r'[A-F][1-6]',lambda n:f'<bdi dir="ltr">{n[0]}</bdi>',m[2])+m[3],page)
 (pp/'source.html').write_text(page)
