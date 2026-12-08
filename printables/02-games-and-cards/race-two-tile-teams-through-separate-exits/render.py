from collections import deque
from pathlib import Path
from html import escape
import re,json
start=((4,8),(13,14))
gate=(7,2) # D2 right exit, C1 upper exit
def choices(st,p):
 mine=st[p]; allp=st[0]+st[1]
 forward=(0,1) if p==0 else (-1,0)
 sides=((-1,0),(1,0)) if p==0 else ((0,-1),(0,1))
 found=[]
 for a in mine:
  r,c=divmod(a,4)
  if a==gate[p]:
   new=tuple(q for q in mine if q!=a)
   found.append((a,None,(new,st[1]) if p==0 else (st[0],new)))
  for dr,dc in (forward,*sides):
   rr,cc=r+dr,c+dc
   if 0<=rr<4 and 0<=cc<4 and (b:=4*rr+cc) not in allp:
    new=tuple(sorted(q if q!=a else b for q in mine))
    found.append((a,b,(new,st[1]) if p==0 else (st[0],new)))
 return found or [(None,None,st)]
def demo(winner):
 q=deque([(start,0,())]); seen=set()
 while q:
  st,p,h=q.popleft()
  if (st,p) in seen:continue
  seen.add((st,p))
  if not st[winner]: return h
  if not st[1-winner]:continue
  if len(h)>=24: continue
  for a,b,new in choices(st,p):q.append((new,1-p,h+((p,a,b),)))
for i in range(2):
 g=demo(i);assert g
 print(i,len(g),g)
assert any(a==4 and b==5 for a,b,_ in choices(start,0))
assert not any(a==4 and b==8 for a,b,_ in choices(start,0))
assert all(b is not None for a,b,_ in choices(start,0))
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12pt/1.34 "Noto Sans",sans-serif}h1{font-size:22pt;margin:0}p{margin:2.9mm 0}.board svg{display:block;width:139mm;margin:3mm auto}.rounds{width:100%;border-collapse:collapse;margin-top:2mm}.rounds td{width:8.33%;height:7mm;border:1px solid #666;text-align:center;font-size:10pt}small{font-size:10pt}'''
board=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 139 84" dir="ltr" aria-hidden="true"><g transform="translate(12 14)" fill="none" stroke="#222" stroke-width=".6">']
board+=['<rect width="64" height="64"/>']
for j in range(1,4):board.append(f'<path d="M0 {16*j}h64m{16*j-64} {-16*j}v64"/>')
board.append('<path d="M64 24h11m-3-3 3 3-3 3m-32-27v-10m-3 3 3-3 3 3" stroke-width="1.2"/>')
board.append('<g fill="#222" stroke="none" font-size="4.6" text-anchor="middle"><text x="8" y="68">A</text><text x="24" y="68">B</text><text x="40" y="67.8">C</text><text x="56" y="68">D</text><text x="-4" y="9">1</text><text x="-4" y="25">2</text><text x="-4" y="41">3</text><text x="-4" y="57">4</text></g>')
for r,c in ((1,0),(2,0)):board.append(f'<circle cx="{8+c*16}" cy="{8+r*16}" r="3.1" stroke-dasharray="1.2 1"/>')
for r,c in ((3,1),(3,2)):board.append(f'<rect x="{4.9+c*16}" y="{4.9+r*16}" width="6.2" height="6.2" stroke-dasharray="1.2 1"/>')
for r in (21,46):
 for c in (91,113):
  board.append(f'<rect x="{c}" y="{r}" width="12" height="12" stroke-dasharray="1.1 .8"/>')
  board.append(f'<{"circle" if r==21 else "rect"} '+(f'cx="{c+6}" cy="{r+6}" r="3.1"' if r==21 else f'x="{c+2.9}" y="{r+2.9}" width="6.2" height="6.2"')+' fill="#222" stroke="none"/>')
board=''.join(board)+'</g></svg>'
rounds='<table class="rounds" dir="ltr"><tr>'+''.join(f'<td>{n}</td>' for n in range(1,13))+'</tr></table>'

css+='''html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,setup,moves,exit_rule,win=map(escape,json.loads(f.read_text()))
 if lc=='ar':
  exit_rule=re.sub(r'\b[ABCD][1-4]\b',lambda x:f'<bdi dir="ltr">{x[0]}</bdi>',exit_rule)
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{setup}</p><p>{moves}</p><div class="board">{board}</div><p>{exit_rule}</p><p>{win}</p>{rounds}</html>''')
