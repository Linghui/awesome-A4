from itertools import permutations
from pathlib import Path
from html import escape
import json,re
cases=[({2:4,14:2,10:3,7:4,0:2,15:3},[(8,9,False)],'2341 / 3214 / 4132 / 1423'),({3:1,8:1,7:2,9:2,12:3},[(14,15,True),(0,1,True),(10,11,False),(6,7,True)],'2431 / 4312 / 1243 / 3124')]
rows=list(permutations(range(1,5)))
def latin(g=()):
 if len(g)==4:
  yield sum(g,())
  return
 for row in rows:
  if all(all(row[c]!=old[c] for old in g) for c in range(4)):
   yield from latin(g+(row,))
ls=list(latin());assert len(ls)==576
for givens,symbols,key in cases:
 ss=[a for a in ls if all(a[k]==v for k,v in givens.items()) and all((a[i]<a[j])==s for i,j,s in symbols)]
 assert len(ss)==1
 assert ''.join(map(str,ss[0]))==key.replace(' / ','')
def grid(ix,givens,symbols):
 q=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 81 89" dir="ltr" aria-hidden="true" style="direction:ltr">']
 q.append(f'<text x="43" y="7" text-anchor="middle" font-size="6">{ix}</text>')
 for k in range(4):
  q.append(f'<text x="{17+17*k}" y="15" text-anchor="middle" font-size="4.2">{chr(65+k)}</text><text x="5" y="{25+17*k}" text-anchor="middle" font-size="4.2">{k+1}</text>')
 for k in range(16):
  y=17+17*(k//4); x=11+17*(k%4)
  q.append(f'<rect x="{x}" y="{y}" width="12" height="12" rx="1" fill="none" stroke="#444" stroke-width=".55"/>')
  if k in givens:q.append(f'<text x="{x+6}" y="{y+8.1}" text-anchor="middle" font-size="6.5">{givens[k]}</text>')
 for a,b,s in symbols:
  assert b==a+1 and a//4==b//4
  q.append(f'<text x="{25.5+17*(a%4)}" y="{25+17*(a//4)}" text-anchor="middle" text-anchor="middle" font-size="5.5" font-weight="600">{"&lt;" if s else "&gt;"}</text>')
 return ''.join(q)+'</svg>'
picture='<div class="grids">'+''.join(grid(i,g,s) for i,(g,s,k) in zip(('1','2'),cases))+'</div>'
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.34 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.08;margin:0 0 3mm}p{margin:3mm 0}.grids{display:flex;direction:ltr;gap:4mm;justify-content:center}.grids svg{width:72mm;display:block}.answer{border-top:1px dashed #777;padding-top:3mm}.numbers{font-weight:600;white-space:nowrap}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,rule,compare,replay,ans,example=map(escape,json.loads(f.read_text()))
 if lc=='ar':
  compare=compare.replace('2 &lt; 4','<bdi dir="ltr">2 &lt; 4</bdi>')
  example=re.sub(r'[CD]2',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',example)

 keys=' '.join(f'<p>{ans} {i}: <bdi class="numbers" dir="ltr">{k}</bdi></p>' for i,(g,s,k) in zip(('1','2'),cases))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{rule}</p><p>{compare}</p>{picture}<p>{example}</p><p>{replay}</p><div class="answer">{keys}</div></html>''')
