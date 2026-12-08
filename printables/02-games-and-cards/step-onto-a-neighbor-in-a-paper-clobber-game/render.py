from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def moves(s,p):
 for a,c in enumerate(s):
  if c!=p:continue
  for b in (a-1,a+1):
   if 0<=b<len(s) and s[b]==1-p:
    t=list(s);t[a]=-1;t[b]=p;yield a,b,tuple(t)
def go(s,p,a,b):return next(t for x,y,t in moves(s,p) if (x,y)==(a,b))
S=(0,1,0,1)
loss=go(go(S,0,2,3),1,1,0);assert not list(moves(loss,0))
win=go(go(go(S,0,0,1),1,3,2),0,1,2);assert not list(moves(win,1))
def board():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 172 91" dir="ltr" aria-hidden="true"><path d="']
 for i in range(5):s.append(f'M{9+i*14} 3v56 M9 {3+i*14}h56 ')
 s.append('" fill="none" stroke="#222" stroke-width=".48"/>')
 def mark(x,y,n,r):
  if n:return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="none" stroke="#444" stroke-width=".52"/>'
  return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#444" stroke-width=".52"/>'
 for i in range(16):s.append(mark(16+14*(i%4),10+14*(i//4),(i//4+i%4)%2,1.25))
 for i in range(16):
  x=83+19*(i%4);y=5+14*(i//4)
  s.append(f'<rect x="{x}" y="{y}" width="10.8" height="10.8" fill="none" stroke="#555" stroke-width=".35" stroke-dasharray="1.1 .7"/>')
  s.append(mark(x+5.4,y+5.4,int(i>=8),2.7))
 for i in range(4):
  x=9+14*i
  s.append(f'<rect x="{x}" y="75" width="14" height="14" fill="none" stroke="#222" stroke-width=".48"/><text x="{x+7}" y="72" text-anchor="middle" font-size="4.8">{chr(65+i)}</text>')
  s.append(mark(x+7,82,i%2,1.4))
 u=''.join(s)+'</svg>';ET.fromstring(u);return u
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.4pt/1.39 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.09;margin:0 0 4mm}p{margin:3.4mm 0}.board svg{width:166mm;height:auto;display:block;margin:2mm auto;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 if l=='ar':c,d=[re.sub('[A-D]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',p) for p in (c,d)]
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="board">{board()}</div><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
