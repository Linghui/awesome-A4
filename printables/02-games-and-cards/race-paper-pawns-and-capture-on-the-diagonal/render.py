from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
from functools import lru_cache
S=tuple([1]*3+[-1]*3+[0]*3)
def moves(st,p):
 step=1 if p else -1
 for a,c in enumerate(st):
  if c!=p:continue
  row,col=divmod(a,3)
  for dc in (0,-1,1):
   y,x=row+step,col+dc
   if not (0<=y<3 and 0<=x<3):continue
   b=3*y+x
   if (dc==0 and st[b]==-1) or (dc and st[b]==1-p):
    t=list(st);t[a]=-1;t[b]=p;yield a,b,tuple(t)
def example(a,b,st,p):return next(t for x,y,t in moves(st,p) if (x,y)==(a,b))
x=example(7,4,S,0);y=example(0,4,x,1);z=example(8,4,y,0)
assert z[4]==0 and z[0]==z[7]==z[8]==-1
@lru_cache(None)
def win(st,p):
 if p in st[(0 if p==0 else 6):(3 if p==0 else 9)]:return True
 if 1-p in st[(6 if p==0 else 0):(9 if p==0 else 3)]:return False
 return any(not win(s,1-p) for _,_,s in moves(st,p))
assert not win(S,0)
def board():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 156 85" dir="ltr" aria-hidden="true"><path d="M25 15h57v57H25z M44 15v57m19-57v57M25 34h57m-57 19h57" stroke="#222" fill="none" stroke-width=".65"/>']
 for i in range(3):
  x=34.5+i*19
  s.append(f'<text x="{x}" y="10.6" font-size="5" text-anchor="middle">{chr(65+i)}</text><text x="20" y="{26+i*19}" font-size="5" text-anchor="middle">{i+1}</text><circle cx="{x}" cy="62.5" r="1.8" fill="none" stroke="#666" stroke-width=".45"/><rect x="{x-1.5}" y="23" width="3" height="3" fill="none" stroke="#666" stroke-width=".45"/>')
 s.append('<path d="M12 69v-16m-2.3 3.3 2.3-3.3 2.3 3.3M90 17v16m-2.3-3.3 2.3 3.3 2.3-3.3" stroke="#222" fill="none" stroke-width="1"/>')
 for i in range(6):
  x=101+15*(i%3); y=22+20*(i//3)
  s.append(f'<rect x="{x}" y="{y}" width="11.5" height="11.5" fill="none" stroke="#666" stroke-dasharray="1.1 .8" stroke-width=".4"/>')
  s.append(f'<rect x="{x+3}" y="{y+3}" width="5.5" height="5.5" fill="none" stroke="#222" stroke-width=".75"/>' if i<3 else f'<circle cx="{x+5.75}" cy="{y+5.75}" r="3" fill="none" stroke="#222" stroke-width=".75"/>')
 h=''.join(s)+'</svg>';ET.fromstring(h);return h
style='''@page{size:A4;margin:15mm}body{margin:0;color:#161616;font:12.5pt/1.42 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.1;margin:0 0 4mm}p{margin:3.7mm 0}.board svg{width:153mm;height:auto;display:block;margin:3mm auto;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 if l=='ar':d=re.sub(r'[ABC][123]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',d)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="board">{board()}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
