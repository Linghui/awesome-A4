from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
G=('AAABB','AABBB','AAABB','AABBB')
sinks={'A':(3,0),'B':(3,4)}
starts={(1,1):1,(1,2):2,(2,2):3,(2,3):4}
def cells():return [(y,x) for y in range(4) for x in range(5)]
def ns(q):
 y,x=q
 return [p for p in ((y+1,x),(y,x-1),(y,x+1),(y-1,x)) if 0<=p[0]<4 and 0<=p[1]<5]
V={p:G[p[0]][p[1]] for p in cells()}
nxt={}
for key,out in sinks.items():
 seen={out};todo=[out]
 for z in todo:
  for t in ns(z):
   if t not in seen and V[t]==key:
    nxt[t]=z;seen.add(t);todo.append(t)
 nxt[out]=(4,out[1])
def who(p):
 while p[0]<4:p=nxt[p]
 return {0:'A',4:'B'}[p[1]]
assert all(who(p)==V[p] for p in cells()) and [who(p) for p in starts]==['A','B','A','B']
def board(ans=False):
 k=15;xx=8;yy=4
 paths=[f'<rect x="{xx}" y="{yy}" width="75" height="60" fill="none" stroke="#222" stroke-width=".55"/>']
 def seg(a,b,wd=.45,extra=''):return f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#333" stroke-width="{wd}" {extra}/>'
 def txt(x,y,s,fs):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{fs}">{s}</text>'
 for w in range(1,5):paths.append(seg((xx+w*k,yy),(xx+w*k,yy+4*k),.28))
 for w in range(1,4):paths.append(seg((xx,yy+w*k),(xx+5*k,yy+w*k),.28))
 for r,c in cells():
  x=xx+(c+.5)*k;y=yy+(r+.5)*k
  if ans:
   paths.append(txt(x,y+1.6,V[(r,c)],4.6))
   for b in ns((r,c)):
    if V[b]==V[(r,c)] or b<(r,c):continue
    s,t=b
    if r==s:paths.append(seg((x+k/2,y-k/2),(x+k/2,y+k/2),1.12))
    if c==t:paths.append(seg((x-k/2,y+k/2),(x+k/2,y+k/2),1.12))
  else:
   rr,cc=nxt[(r,c)];u=cc-c;v=rr-r
   tip=(x+4.7*u,y+4.7*v)
   paths.extend((seg((x-4*u,y-4*v),tip,.54),seg((tip[0]-2.4*u+1.8*v,tip[1]-2.4*v-1.8*u),tip,.54),seg((tip[0]-2.4*u-1.8*v,tip[1]-2.4*v+1.8*u),tip,.54)))
   if (r,c) in starts:paths.append(txt(x-5.0,y-3.5,starts[r,c],3.5))
 for z,c in [('A',0),('B',4)]:paths.append(txt(xx+(c+.5)*k,70,z,4.8))
 return f'<svg class="{"smallmap" if ans else "board"}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 91 72" direction="ltr"><g font-family="Noto Sans,sans-serif">'+''.join(paths)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3.5mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.5pt}svg{display:block;direction:ltr}.board{height:83mm;margin:3mm auto}.key{display:flex;align-items:center;gap:4mm;border-top:.35mm dashed #555;padding-top:2mm;margin-top:3mm}.smallmap{width:54mm;min-width:54mm;height:43mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):return re.sub(r'A4|[0-9]+(?:–[0-9]+)*|[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',escape(v[i])) if l=='ar' else escape(v[i])
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{board()}<p>{e(4)}</p><div class="key">{board(True)}<div><p>{e(5)}</p><p>{e(6)}</p></div></div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
