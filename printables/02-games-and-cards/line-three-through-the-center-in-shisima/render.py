from collections import deque
from math import sin,cos,pi
from pathlib import Path
from html import escape
import json
spots=tuple((round(42+31*sin(j*pi/4),2),round(42-31*cos(j*pi/4),2)) for j in range(8))+((42,42),)
start=((7,0,1),(3,4,5))
neighbor=[{(j-1)%8,(j+1)%8,8} for j in range(8)]+[set(range(8))]
wins=[{a,a+4,8} for a in range(4)]
def win(st): return set(st) in wins
assert not any(win(st) for st in start)
def path(who):
 q=deque([(start,0,())]);seen=set()
 while q:
  st,p,trace=q.popleft()
  if (st,p) in seen:continue
  seen.add((st,p))
  if win(st[who]):return trace
  if win(st[1-who]):continue
  for a in st[p]:
   for b in sorted(neighbor[a]-set(st[0])-set(st[1])):
    xo=list(st);xo[p]=tuple(sorted(set(st[p])-{a}|{b}))
    q.append((tuple(xo),1-p,trace+((p,a,b),)))
assert path(0) and path(1)
assert len(path(0))<24 and len(path(1))<24
# Confirm both sides have a move in every reachable nonterminal position.
q=deque([(tuple(tuple(sorted(k)) for k in start),0)]);seen=set()
while q:
 st,p=q.popleft()
 if (st,p) in seen:continue
 seen.add((st,p))
 if any(win(x) for x in st):continue
 nxt=[]
 for a in st[p]:
  for b in neighbor[a]-set(st[0])-set(st[1]):
   xo=list(st);xo[p]=tuple(sorted(set(st[p])-{a}|{b}));nxt.append((tuple(xo),1-p))
 assert nxt
 q.extend(nxt)

line=' '.join(f'{x},{y}' for x,y in spots[:8])
board=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 145 89" dir="ltr" aria-hidden="true"><g fill="none" stroke="#555" stroke-width=".65"><polygon points="{line}"/>']
for j in range(4):
 x,y=spots[j];a,b=spots[j+4]
 board.append(f'<path d="M{x} {y}L{a} {b}"/>')
board.append('</g>')
for j,(x,y) in enumerate(spots):
 board.append(f'<circle cx="{x}" cy="{y}" r="6.1" fill="white" stroke="#555" stroke-width=".55"/>')
 if j in start[0]:board.append(f'<circle cx="{x}" cy="{y}" r="2.05" fill="none" stroke="#777" stroke-width=".42" stroke-dasharray=".8 .65"/>')
 if j in start[1]:board.append(f'<path d="M{x} {y-2.4}l2.45 3.9h-4.9z" fill="none" stroke="#777" stroke-width=".42" stroke-dasharray=".8 .65"/>')
for j in range(6):
 x=88+j%3*17;y=24+j//3*20
 board.append(f'<rect x="{x-5.5}" y="{y-5.5}" width="11" height="11" fill="white" stroke="#666" stroke-width=".45" stroke-dasharray="1 .8"/>')
 board.append(f'<circle cx="{x}" cy="{y}" r="2.25"/>' if j<3 else f'<path d="M{x} {y-2.6}l2.6 4.2h-5.2z"/>')
board=''.join(board)+'</svg>'
# Start circles and triangles drawn onto larger 11.8mm positions without touching their neighbors.
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.34 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;margin:0 0 3mm}p{margin:3mm 0}.board svg{width:140mm;display:block;margin:auto}.end{border-top:1px dashed #777;padding-top:4mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);d='rtl' if lc=='ar' else 'ltr'
 title,setup,rule,goal,redo=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{d}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{setup}</p><p>{rule}</p><div class="board">{board}</div><p>{goal}</p><p class="end">{redo}</p></html>''')
