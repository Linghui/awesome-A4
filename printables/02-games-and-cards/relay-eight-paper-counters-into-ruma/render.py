from collections import deque
from pathlib import Path
from html import escape
import json
START=(2,2,2,2,0)
def relay(st,j):
 a=list(st);n=a[j];a[j]=0;seen=set()
 for _ in range(1000):
  key=(tuple(a),n,j)
  if key in seen:return None
  seen.add(key)
  for k in range(n):
   j=(j+1)%5
   a[j]+=1
  if j==4:return tuple(a)
  if a[j]==1:return None
  n=a[j];a[j]=0
 raise AssertionError('relay search did not terminate')
st=START
for j in [2,3,2,3,1,3]:
 st=relay(st,j)
 assert st is not None and sum(st)==8
assert st==(0,0,0,0,8)
assert [j for j in range(4) if relay(START,j)]==[2]
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#191919}h1{font-size:23pt;line-height:1.08;margin:0 0 3mm}p{margin:3mm 0}.board svg{display:block;width:174mm;margin:5mm auto}.key{border-top:1px dashed #777;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}.code{white-space:nowrap;font-weight:600}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);d='rtl' if lc=='ar' else 'ltr'
 title,setup,move,goal,busy,empty,example,sol,replay=map(escape,json.loads(f.read_text()))
 board=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 60" aria-hidden="true" dir="ltr">']
 for j,x in enumerate((1,30,59,88,117)):
  width=55 if j==4 else 25
  board.append(f'<rect x="{x}" y="12" width="{width}" height="34" rx="4" fill="none" stroke="#333" stroke-width=".45"/>')
  board.append(f'<text x="{x+width/2}" y="19" text-anchor="middle" font-size="4.4">{j+1 if j!=4 else "Ruma"}</text>')
  if j!=4:
   for k in (-4.5,4.5):board.append(f'<circle cx="{x+width/2+k}" cy="30" r="3" fill="none" stroke="#777" stroke-width=".42" stroke-dasharray="1 .6"/>')
 board.append('<path d="M14 9h125m-3-3 3 3-3 3m7 37v5H13v-5m-2 2 2-2 2 2" fill="none" stroke="#555" stroke-width=".75"/></svg>')
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{d}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{setup}</p><p>{move}</p><div class="board">{''.join(board)}</div><p>{goal}</p><p>{busy}</p><p>{empty}</p><p>{example}</p><p class="key">{sol} <bdi class="code" dir="ltr">3, 4, 3, 4, 2, 4</bdi></p><p>{replay}</p></html>''')
