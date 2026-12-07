#!/usr/bin/env python3
"""Render seven offline editions of an original placement and path puzzle."""
from pathlib import Path
import json, html
from collections import deque

ROOT=Path(__file__).resolve().parent
# title, blurb, board label, water, entry, exit, three rules, pieces, instructions, names,
# sample heading, sample caption, use tools.
L={lang:json.loads((ROOT/'translations'/f'{lang}.json').read_text(encoding='utf8'))
   for lang in ('en','zh','es','fr','sw','pt','ar')}
# x,y coordinates; move from the left-hand door to tap and right-hand door.
PORTS=((0,3),(6,0),(6,3))
TREES={(2,0),(4,4)}
SHAPES=[((0,0),(1,0),(2,0)),((0,0),(1,0),(0,1),(1,1)),
        ((0,0),(1,0),(0,1)),((0,0),(1,0)),((0,0),)]
ORIGINS=((0,1),(4,1),(1,4),(4,5),(3,3))
NEIGHBORS=((1,0),(0,1),(-1,0),(0,-1))
BLOCK=set(TREES)
PIECES=[]
for shape,(dx,dy) in zip(SHAPES,ORIGINS):
    p={(x+dx,y+dy) for x,y in shape}
    assert all(0<=x<7 and 0<=y<7 for x,y in p) and not (p&(BLOCK|set(PORTS)))
    PIECES.append(p)
    BLOCK|=p
def neighbors(p):
    return [(p[0]+x,p[1]+y) for x,y in NEIGHBORS
            if 0<=p[0]+x<7 and 0<=p[1]+y<7]
def bfs(start):
    q=deque([start]); parents={start:None}
    while q:
        p=q.popleft()
        for n in neighbors(p):
            if n not in BLOCK and n not in parents:
                q.append(n); parents[n]=p
    return parents
def path(parent,p):
    out=[p]
    while parent[p] is not None:
        p=parent[p];out.append(p)
    return out[::-1]
reach=bfs(PORTS[0])
route=path(reach,PORTS[1])+path(bfs(PORTS[1]),PORTS[2])[1:]
# Prefer the closest accessible non-port square off the demonstration route.
access=[min({v for t in p for v in neighbors(t) if v in reach and v not in PORTS},
            key=lambda n:(n in route,len(path(reach,n)),n)) for p in PIECES]
assert len(route)>0 and all(n in reach for n in access)
assert any(len(path(reach,n))>3 for n in access)
E=html.escape
def square(x,y,s,fill='white',stroke='#313131',w=.45):
    return f'<rect x="{x*s}" y="{y*s}" width="{s}" height="{s}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def text(x,y,t,size=3,bold=False):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle"'+(' font-weight="bold"' if bold else '')+f'>{E(t)}</text>'
def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" style="direction:ltr">{body}</svg>'
def board(lang, labels, small=False):
    s=9.5 if small else 23
    body=''
    for y in range(7):
        for x in range(7):
            p=(x,y)
            f='#eee' if p in PORTS or small and p in BLOCK and p not in TREES else 'white'
            body+=square(x,y,s,f,w=.32)
            if p in TREES:
                origin_x,origin_y=x*s,y*s
                step=1.7 if small else 2.5
                hatches=[]
                for n in range(1,int(2*s/step)+1):
                    k=n*step
                    a,b=max(0,k-s),min(s,k)
                    hatches.append(f'M{origin_x+a} {origin_y+s-k+a}L{origin_x+b} {origin_y+s-k+b}')
                body+=f'<path d="{" ".join(hatches)}" stroke="#555" stroke-width=".39"/>'
    if small:
        body+='<polyline points="'+' '.join(f'{(x+.5)*s},{(y+.5)*s}' for x,y in route)+'" fill="none" stroke="#222" stroke-width=".7" stroke-dasharray=".8 1.3"/>'
        body+=''.join(f'<circle cx="{(x+.5)*s}" cy="{(y+.5)*s}" r="2.3" fill="white" stroke="#111" stroke-width=".45"/>' for x,y in set(access))
        for i,p in enumerate(PIECES):
            x,y=min(p)
            body+=text((x+.5)*s,(y+.68)*s,chr(65+i),3.1,True)
    for i,((x,y),t) in enumerate(zip(PORTS,labels)):
        # Use numerals in the key and solution; the board matches by labeled square.
        key=str(i+1)
        body+=text((x+.5)*s,(y+(.65 if small else .45))*s,key,3 if small else 4,True)
        if not small:body+=text((x+.5)*s,(y+.70)*s,t,2.8)
    return svg(7*s+.5,7*s+.5,f'<g transform="translate(.25 .25)">{body}</g>')
def tile(shape,i):
    s=23
    w=(max(x for x,y in shape)+1)*s; h=(max(y for x,y in shape)+1)*s
    seg=[]
    for x,y in shape:
        pts=[(x*s,y*s),((x+1)*s,y*s),((x+1)*s,(y+1)*s),(x*s,(y+1)*s)]
        for j,(dx,dy) in enumerate([(0,-1),(1,0),(0,1),(-1,0)]):
            if (x+dx,y+dy) not in shape:
                (a,b),(c,d)=pts[j],pts[(j+1)%4]
                seg.append(f'M{a} {b}L{c} {d}')
    b=''.join(square(x,y,s,'#f7f7f7','#999',.28) for x,y in shape)
    b+=f'<path d="{" ".join(seg)}" fill="none" stroke="#111" stroke-width=".8"/>'
    b+=text(s/2,s*.58,chr(65+i),5,True)
    return svg(w+1.2,h+1.2,f'<g transform="translate(.6 .6)">{b}</g>')
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;color:#151515}body{font-family:"Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;font-size:10pt}section{width:210mm;height:297mm;padding:11mm 13mm;break-after:page}section:last-child{break-after:auto}h1{font-size:25pt;line-height:1.2;margin:0 0 1.7mm}h2{font-size:16pt;line-height:1.2;margin:0 0 2.2mm}p{margin:0 0 2.5mm;line-height:1.32}header{padding-bottom:3mm;border-bottom:1px solid #222;margin-bottom:3mm}.tag{font-size:8.5pt;letter-spacing:.1em;margin-bottom:2mm}.board{margin:3mm auto;text-align:center}.board svg{display:block;margin:auto}ol{padding-inline-start:6mm;margin:0}li{margin:0 0 1.5mm;line-height:1.33}footer{border-top:.25mm solid #555;margin-top:3mm;padding-top:2mm;font-size:8pt}.tiles{display:flex;direction:ltr;flex-wrap:wrap;align-items:flex-start;gap:4mm 7mm;margin:4mm 0 2mm}.tile{display:flex;flex-direction:column;align-items:flex-start}.tile p{margin:1mm 0;font-size:9.5pt}.sample{display:grid;grid-template-columns:69mm 1fr;gap:3mm;border-top:.25mm solid #333;padding-top:3mm;margin-top:3mm}.sample svg{display:block}.solution-copy p{font-size:9pt}.notes{font-size:9pt}'''
def render(lang, data):
    title,sub,head,tap,ent,out,r1,r2,r3,p2,cut,names,key,caption,printnote=data
    direction='rtl' if lang=='ar' else 'ltr'
    labels=[ent,tap,out]
    keys=' · '.join(f'<bdi>{i+1}</bdi> {E(t)}' for i,t in enumerate(labels))
    tiles=''.join(f'<div class="tile">{tile(shape,i)}<p dir="{direction}"><bdi>{chr(65+i)}</bdi> · {E(t)}</p></div>'
             for i,(shape,t) in enumerate(zip(SHAPES,names.split('|'))))
    steps=''.join(f'<li>{E(x)}</li>' for x in (r1,r2,r3))
    return f'''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style>
<section><header><p class="tag">AWESOME-A4 · 1/2</p><h1>{E(title)}</h1><p>{E(sub)}</p></header>
<h2>{E(head)}</h2><p class="notes">{E(printnote)}</p><ol>{steps}</ol>
<div class="board">{board(lang,labels)}</div>
<footer>Awesome-A4 · CC0 1.0</footer></section>
<section><header><p class="tag">AWESOME-A4 · 2/2</p><h1>{E(p2)}</h1><p>{E(cut)}</p></header>
<div class="tiles">{tiles}</div>
<div class="sample">{board(lang,labels,True)}<div class="solution-copy"><h2>{E(key)}</h2><p>{E(caption)}</p><p>{keys}</p></div></div>
<footer>Awesome-A4 · CC0 1.0</footer></section></html>'''
if __name__=='__main__':
    for lang,data in L.items():
        d=ROOT/'editions'/lang
        d.mkdir(parents=True,exist_ok=True)
        (d/'source.html').write_text(render(lang,data),encoding='utf8')
    print(f'{len(L)} languages; {len(route)-1} route steps; access {access}')
