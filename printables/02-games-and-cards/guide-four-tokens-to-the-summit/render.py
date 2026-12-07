from pathlib import Path
from html import escape
import json
from collections import deque
root=Path(__file__).resolve().parent
BOARDS=(( (1,3,2,2,1,1,2),(1,0,1,1,0,2,4) ),( (1,3,0,1,1,1,1),(2,3,2,3,0,3,2) ))
ANS=(((9,10),(10,1),(0,3),(1,4),(17,15),(15,6),(8,2),(2,11),(3,12),(6,3),(11,13)),((0,1),(1,10),(8,7),(7,16),(9,12),(12,3),(10,12),(17,13),(13,4),(16,13)))
goal={3,4,12,13}; start=(0,8,9,17)
def moves(v,p):
 for s in p:
  r,c=divmod(s,9)
  for dest in range(1,17):
   q,d=divmod(dest,9)
   if d in (0,8) or dest in p:continue
   if s in goal:ok=dest in goal and (r==q or d==c)
   elif r!=q:ok=c==d and c not in (0,8)
   else:
    path=range(min(c,d),max(c,d)+1)
    count=sum(i!=c and r*9+i not in p for i in path)
    ok=count==v[q][d-1]
   if ok:yield s,dest
def verify():
 for v,solution in zip(BOARDS,ANS):
  p=start
  for s,d in solution:
   assert (s,d) in moves(v,p),(v,p,s,d)
   p=tuple(sorted(d if n==s else n for n in p))
  assert set(p)==goal
  queue=deque([(start,0)]);seen={start}
  while queue:
   p,steps=queue.popleft()
   if set(p)==goal:break
   for s,d in moves(v,p):
    q=tuple(sorted(d if n==s else n for n in p))
    if q not in seen:seen.add(q);queue.append((q,steps+1))
  assert steps==len(solution)
verify()
def title_cell(k):return 'AB'[k//9]+str(k%9)
def svg(v):
 parts=['<rect x="64" y="7" width="36" height="36" fill="#eee"/>']
 for row in range(2):
  y=7+18*row
  parts.append(f'<text x="6" y="{y+10}" font-size="4.4" text-anchor="middle" fill="#181818">{"AB"[row]}</text>')
  for c in range(9):
   x=10+18*c
   v0=str(v[row][c-1]) if 0<c<8 else '◈'
   parts.append(f'<rect x="{x}" y="{y}" width="18" height="18" fill="none" stroke="#333" stroke-width=".52"/><text x="{x+9}" y="{y+11}" font-size="5.5" text-anchor="middle" fill="#171717">{v0}</text>')
   if row==0:parts.append(f'<text x="{x+9}" y="5" font-size="3.5" text-anchor="middle">{c}</text>')
 return '<svg viewBox="0 0 184 46" class="art" direction="ltr" font-family="sans-serif" aria-hidden="true">'+''.join(parts)+'</svg>'
pieces=''.join(f'<rect x="{24+30*i}" y="3" width="13" height="13" fill="none" stroke="#444" stroke-width=".54" stroke-dasharray="1.5 1.2"/><path d="M{27+30*i} 13l3.5 -7 3.5 7Z" fill="none" stroke="#111" stroke-width=".65"/>' for i in range(4))
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:9.7pt/1.32 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.2}h2{font-size:10.5pt}header{border-bottom:.35mm solid #333;padding-bottom:1.7mm;margin-bottom:1.9mm}.small,footer{font-size:8.4pt}section{margin:1.35mm 0}.art{width:184mm;height:auto;display:block}.route{font:8pt/1.28 "Noto Sans",sans-serif;direction:ltr;text-align:left}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.39}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 diagrams=''.join(f'<h2>{e("challenge")} {i+1}</h2>{svg(v)}' for i,v in enumerate(BOARDS))
 codes=''.join(f'<p class="route">{i+1}: '+', '.join(title_cell(a)+'→'+title_cell(b) for a,b in pairs)+'</p>' for i,pairs in enumerate(ANS))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>{rules}{diagrams}<p class="small">{e('cut')}</p><svg viewBox="0 0 184 19" class="art" aria-hidden="true">{pieces}</svg><p class="small">{e('bonus')}</p>{codes}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
