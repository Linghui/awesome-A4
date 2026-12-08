import json
from collections import deque
from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
rules=[((1,0,0,0),(0,3,0,0)),((0,2,0,0),(0,0,1,0)),((0,1,1,0),(0,0,0,1)),((2,0,0,0),(0,0,0,1))]
def solve(start):
 q=deque([(start,[])]);seen={start}
 while q:
  s,m=q.popleft()
  if s[-1]==2:return m
  for no,(take,give) in enumerate(rules):
   if all(a>=b for a,b in zip(s,take)):
    k=tuple(a-b+c for a,b,c in zip(s,take,give))
    if k not in seen:seen.add(k);q.append((k,m+[no+1]))
assert len(solve((1,3,0,0)))==5
assert len(solve((2,3,0,0)))==3
def icon(n,x,y):
 p={0:f'<rect x="{x-2.5}" y="{y-2.5}" width="5" height="5"/>',1:f'<circle cx="{x}" cy="{y}" r="2.5"/>',2:f'<path d="M{x} {y-3}l3 5.5h-6z"/>',3:f'<path d="M{x} {y-3.1}l1 2 2.2 .3-1.6 1.6.4 2.2-2-1.1-2 1.1.4-2.2-1.6-1.6 2.2-.3z"/>'}
 return p[n]
def svg():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 146 56" dir="ltr" aria-hidden="true">']
 def side(arr,left,y):
  ns=[i for i,v in enumerate(arr) for _ in range(v)]
  return ''.join(icon(v,left+9*(i-(len(ns)-1)/2),y) for i,v in enumerate(ns))
 for n,(a,b) in enumerate(rules):
  y=8+13*n
  s.append(f'<rect x="1" y="{y-5.8}" width="144" height="11.6" rx="1.4" fill="none" stroke="#555" stroke-width=".3"/><text x="8" y="{y+1.4}" text-anchor="middle" font-size="4">{n+1}</text><g stroke="#171717" fill="white" stroke-width=".58" stroke-linejoin="round">{side(a,48,y)}{side(b,106,y)}<path d="M70 {y}h9m-2.6 -2.2 2.6 2.2 -2.6 2.2" fill="none"/></g>')
 s.append('</svg>');out=''.join(s);ET.fromstring(out);return out
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:13pt/1.42 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.1;margin:0 0 5mm}p{margin:4mm 0}.board svg{font-family:"Noto Sans",sans-serif;display:block;width:153mm;height:auto;margin:4mm auto}.check{border-top:1px dashed #666;padding-top:3mm;font-size:11pt}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 loc=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d,e=map(escape,ls)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="board">{svg()}</div><p>{b}</p><p>{c}</p><p>{d}</p><p class="check">{e}</p></html>'
 p=Path('editions')/loc;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
print(solve((1,3,0,0)),solve((2,3,0,0)))
