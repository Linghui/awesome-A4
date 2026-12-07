from pathlib import Path
from html import escape
from collections import deque
import json
D=Path(__file__).resolve().parent
BOARDS=(('......','..#...','..b.G.','.b..G.','.p#...'),('......','..#G..','..b...','.b..G.','.p#...'))
MOVES=(('←',-1,0),('↑',0,-1),('→',1,0),('↓',0,1))
def search(board):
    valid={(x,y):v for y,row in enumerate(board) for x,v in enumerate(row) if v!='#'}
    p,= (k for k,v in valid.items() if v=='p')
    boxes=frozenset(k for k,v in valid.items() if v=='b')
    goals=frozenset(k for k,v in valid.items() if v=='G')
    assert len(boxes)==len(goals)==2
    seen={(p,boxes)};q=deque([(p,boxes,'')])
    while q:
        p,b,route=q.popleft()
        if b==goals:return route
        for key,x,y in MOVES:
            n=(p[0]+x,p[1]+y)
            if n not in valid:continue
            new=b
            if n in b:
                to=(n[0]+x,n[1]+y)
                if to not in valid or to in b:continue
                new=b-{n}|{to}
            if (n,new) not in seen:
                seen.add((n,new));q.append((n,new,route+key))
    raise ValueError('no route')
ANS=tuple(map(search,BOARDS))
assert all(len(s)==10 for s in ANS)
def icon(v,x,y):
    if v=='p':return f'<circle cx="{x}" cy="{y-1.8}" r="1.15" fill="#333"/><path d="M{x-2.5} {y+2.3}a2.5 2.8 0 0 1 5 0Z" fill="#333"/>'
    if v=='b':return f'<rect x="{x-2.6}" y="{y-2.6}" width="5.2" height="5.2" fill="none" stroke="#333" stroke-width=".56"/><path d="M{x-2.5} {y+2.5}l5 -5" stroke="#333" stroke-width=".56"/>'
    if v=='G':return f'<circle cx="{x}" cy="{y}" r="2.65" fill="none" stroke="#333" stroke-width=".65"/>'
    if v=='#':return f'<path d="M{x-3} {y}l3 -3m-3 6l6 -6m-3 6l3 -3" stroke="#555" stroke-width=".55"/>'
    return ''
def board(i):
    s=14
    cells=''
    for y,row in enumerate(BOARDS[i]):
        for x,v in enumerate(row):
            u,w=2+x*s,2+y*s
            cells+=f'<rect x="{u}" y="{w}" width="{s}" height="{s}" fill="{"#eee" if v=="#" else "#fff"}" stroke="#555" stroke-width=".28"/>'+icon(v,u+s/2,w+s/2)
    return f'<svg class="board" viewBox="0 0 88 74" aria-hidden="true">{cells}</svg>'
def cuts():
    return '<svg class="cuts" viewBox="0 0 42 16" aria-hidden="true">'+''.join(f'<rect x="{2+i*14}" y="2" width="11" height="11" stroke="#333" fill="none" stroke-width=".35" stroke-dasharray="1.2 .7"/>'+icon(v,7.5+i*14,7.5) for i,v in enumerate('pbb'))+'</svg>'
def arrows(route):
    out=[]
    for i,key in enumerate(route):
        _,x,y=next(m for m in MOVES if m[0]==key)
        u=4+8*i
        a,b=u+2*x,8+2*y
        out.append(f'<text x="{u}" y="3">{i+1}</text><path d="M{u-2*x} {8-2*y}L{a} {b}m{-x+y} {-y-x}l{x-y} {y+x}l{-x-y} {-y+x}" stroke="#222" stroke-width=".45" fill="none"/>')
    return f'<svg class="route" viewBox="0 0 80 11" aria-hidden="true">{"".join(out)}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#222;background:white;font:10.4pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:11.5mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:22pt;line-height:1.22}.lead{font-size:12pt;margin-top:.8mm}.print{font-size:9pt;margin-top:.75mm}.guide{border-block:1px solid #888;padding:2mm 0;margin:2mm 0}.guide p+p{margin-top:1mm}.example{border-inline-start:1mm solid #777;padding-inline-start:2mm}.legend{display:flex;justify-content:space-evenly;gap:1mm;font-size:9.5pt;margin:1mm 0}.legend span{display:flex;gap:.9mm;align-items:center}.legend svg{width:8mm;direction:ltr}.grid{display:grid;direction:ltr;grid-template-columns:1fr 1fr;gap:2mm}.grid figure{text-align:center}.grid figcaption{font:700 11pt Arial,sans-serif}.board{width:88mm;max-width:100%;display:block;margin:auto;direction:ltr}.pcs{border-block:1px solid #888;padding:1mm 1.5mm;display:flex;gap:2mm;align-items:center;margin:1mm 0 2mm}.cuts{width:42mm;direction:ltr}.answer{border:1px dashed #666;padding:1.5mm 2mm}.answer h2{font-size:11pt}.answer p{font-size:9pt}.route{width:100%;direction:ltr}.route text{font:2.8px Arial,sans-serif;text-anchor:middle;fill:#222}footer{margin-top:1.8mm;font-size:8pt}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True);dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    def figs(key):
        return ''.join(f'<figure><figcaption>{n}</figcaption>{arrows(ANS[i]) if key else board(i)}</figure>' for i,n in enumerate(('A','B')))
    legend=''.join(f'<span><svg viewBox="0 0 8 8" aria-hidden="true">{icon(v,4,4)}</svg>{e(k)}</span>' for v,k in [('p','start'),('b','crate'),('G','ring'),('#','wall')])
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide"><p>{e('prep')}</p><p>{e('rules')}</p><p class="example">{e('example')}</p><p>{e('goal')}</p></section>
<div class="legend">{legend}</div><div class="grid">{figs(False)}</div><div class="pcs">{e('cut')}: {cuts()}</div>
<section class="answer"><h2>{e('key')}</h2><p>{e('order')}</p><div class="grid">{figs(True)}</div></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
print(ANS)
