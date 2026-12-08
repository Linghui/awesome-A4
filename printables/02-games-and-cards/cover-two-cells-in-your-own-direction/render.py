from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def moves(n,s,vertical):
 occupied=set(s)
 for y in range(n):
  for x in range(n):
   a=(x,y);b=(x+int(not vertical),y+int(vertical))
   if b[0]<n and b[1]<n and a not in occupied and b not in occupied: yield (a,b)
a=((0,0),(0,1));b=((1,0),(2,0))
assert a in moves(4,(),True) and b in moves(4,a,False)
assert all(not list(moves(2,m,not v)) for v in (True,False) for m in moves(2,(),v))
def svg():
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 162 84" dir="ltr" aria-hidden="true">']
 for n,x,y,k in [(4,11,12,16),(2,107,24,17)]:
  for j in range(n+1):
   p.append(f'<path d="M{x+j*k} {y}v{n*k} M{x} {y+j*k}h{n*k}" fill="none" stroke="#191919" stroke-width=".5"/>')
  if n==4:
   for j in range(n):
    p.append(f'<text x="{x+(j+.5)*k:g}" y="8" text-anchor="middle" font-size="4.5">{chr(65+j)}</text><text x="7" y="{y+(j+.6)*k:g}" text-anchor="middle" font-size="4.5">{j+1}</text>')
 p += ['</svg>'];out=''.join(p);ET.fromstring(out);return out
style='''@page{size:A4;margin:16mm}body{margin:0;color:#161616;font:13pt/1.42 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 4mm}p{margin:3.5mm 0}.board svg{font-family:"Noto Sans",sans-serif;width:165mm;height:auto;display:block;margin:0 auto}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 loc=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d,e=map(escape,ls)
 if loc=='ar':c=re.sub(r'[ABC][12]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',c)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="board">{svg()}</div><p>{c}</p><p class="check">{d}</p><p>{e}</p></html>'
 p=Path('editions')/loc;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
