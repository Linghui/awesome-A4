from pathlib import Path
from html import escape
import json
from functools import lru_cache
root=Path(__file__).resolve().parent
symbols=('○','△','□')
used={x+str(n) for x in symbols for n in range(1,5)}
P=(('□3 △3 ○4','□1 ○2 ○1','△1 □4 □2','△4 ○3 △2'),('○4 △1 □1','□2 △3 △2','○1 ○3 ○2','□4 △4 □3'))
S=((2,2,3,4,1,4,1,2,3,4,3),(1,2,2,4,2,3,3,3,1,4,4))
for stacks,sol,count in zip(P,S,(7,1)):
 stacks=tuple(tuple(r.split()) for r in stacks)
 assert set(sum(stacks,()))==used and sum(map(len,stacks))==12
 def options(a,last):return [(i,s[-1]) for i,s in enumerate(a) if s and (s[-1][0]==last[0] or s[-1][1]==last[1])]
 def move(a,i):return tuple(r[:-1] if j==i else r for j,r in enumerate(a))
 @lru_cache(None)
 def ways(a,last):
  if not any(a):return 1
  return sum(ways(move(a,i),v) for i,v in options(a,last))
 m=move(stacks,0);k=stacks[0][-1]
 assert ways(m,k)==count
 for step in sol:
  dd=dict(options(m,k));assert step-1 in dd
  k=dd[step-1];m=move(m,step-1)
 assert not any(m)
cards=''
for i,(symbol,n) in enumerate((a,b) for a in symbols for b in range(1,5)):
 x=23+36*(i%4);y=3+22*(i//4)
 cards+=f'<g data-tile="{symbol}{n}"><rect x="{x}" y="{y}" width="29" height="19" fill="none" stroke="#444" stroke-width=".56" stroke-dasharray="1.5 1"/><text x="{x+14.5}" y="{y+12}" text-anchor="middle" font-size="7">{symbol}{n}</text></g>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:9.9pt/1.35 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.2}h2{font-size:10.8pt}header{border-bottom:.35mm solid #333;padding-bottom:1.8mm;margin-bottom:2mm}section{margin:1.45mm 0}.small,footer{font-size:8.5pt}.layout{display:grid;grid-template-columns:repeat(4,1fr);direction:ltr;gap:1mm;margin:.7mm 0 1.7mm}.p{border:.23mm solid #555;text-align:center;padding:1mm;font:9.8pt "DejaVu Sans",sans-serif}.art{width:184mm;height:auto;display:block}.routes{font:8.5pt/1.28 "Noto Sans",sans-serif;direction:ltr;text-align:left}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.42}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 boards=''.join(f'<p class="small">{e("challenge")} {i+1} · {e("order")}</p><div class="layout">' + ''.join(f'<p class="p">{j+1}: {h}</p>' for j,h in enumerate(H))+'</div>' for i,H in enumerate(P))
 answer=''.join(f'<p class="routes">{i+1}: '+','.join(map(str,h))+'</p>' for i,h in enumerate(S))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>{rules}{boards}<p class="small">{e('cut')}</p><svg viewBox="0 0 184 69" class="art" direction="ltr" font-family="DejaVu Sans,sans-serif" aria-hidden="true">{cards}</svg><p class="small">{e('bonus')}</p>{answer}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
