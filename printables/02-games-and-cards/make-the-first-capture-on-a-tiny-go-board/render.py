from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
N=5
PTS={(x,y) for x in range(N) for y in range(N)}
def adj(p):
    x,y=p
    return {(x+1,y),(x-1,y),(x,y+1),(x,y-1)} & PTS
def reach(p,b):
    g={p}; stack=[p]
    while stack:
        for q in adj(stack.pop()):
            if q not in g and b.get(q)==b[p]:
                g.add(q);stack.append(q)
    return g
def liberty(g,b):
    return set.union(*(adj(p) for p in g))-set(b)
def turn(b,p,c):
    assert p in PTS and p not in b
    a={**b,p:c}
    gone=set()
    for q in adj(p):
        if q in a and a[q]!=c:
            g=reach(q,a)
            if not liberty(g,a): gone|=g
    for q in gone: del a[q]
    if not liberty(reach(p,a),a): return None
    return a,gone
example={(2,2):'s',(2,1):'c',(1,2):'c',(2,3):'c'}
assert liberty(reach((2,2),example),example)=={(3,2)}
assert turn(example,(3,2),'c')[1]=={(2,2)}
assert reach((1,1),{(1,1):'c',(2,2):'c'})=={(1,1)}
assert turn({(0,1):'s',(1,0):'s'},(0,0),'c') is None
assert turn({(1,0):'s',(1,1):'c',(2,0):'c',(0,1):'s'},(0,0),'c')[1]=={(1,0)}
assert turn({(0,0):'s',(0,1):'s',(1,0):'c',(0,2):'c'},(1,1),'c')[1]=={(0,0),(0,1)}
def mark(c,x,y,r=7):
    s='fill="white" stroke="#222" stroke-width="2"'
    if c=='s': return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" {s}/>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" {s}/>'
def svg(board=None):
    p=lambda x:13+27*x
    start=p(0);end=p(4)
    lines=''.join(f'M{start} {p(i)}H{end} M{p(i)} {start}V{end} ' for i in range(N))
    marks=''.join(mark(k,p(x),p(y)) for (x,y),k in (board or {}).items())
    if board:
        a=p(3);b=p(2)
        marks+=f'<rect x="{a-8}" y="{b-8}" width="16" height="16" fill="white"/><path d="M{a-5} {b-5}l10 10 m0 -10l-10 10" stroke="#111" stroke-width="1.7"/>'
    return f'<svg viewBox="0 0 134 134" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="{lines}" fill="none" stroke="#333" stroke-width="1"/>{marks}</svg>'
def tokens():
    return '<div class="tokens" dir="ltr">'+''.join(f'<svg viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{mark(k,10,10,5)}</svg>' for k in ['c']*6+['s']*6)+'</div>'
path=((1,0),(0,0),(2,1),(1,1),(1,2),(4,4),(0,1))
position={}
for i,move in enumerate(path):
    position,captured=turn(position,move,'cs'[i%2])
    assert captured==({(0,0),(1,1)} if i==6 else set())
TOKEN_MM=12
assert TOKEN_MM < 67*27/134
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.13}h2{font-size:10.6pt;margin-bottom:1.1mm}header{border-bottom:.35mm solid #444;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1.6mm}.small,footer{font-size:9pt}.play{display:grid;grid-template-columns:1fr 1fr;align-items:start;gap:5mm}.board{border:.3mm solid #666;padding:2mm;text-align:center;border-radius:2mm}.board svg{display:block;width:100%;height:67mm}.example{display:grid;grid-template-columns:32mm 1fr;gap:2.5mm;align-items:center;border-bottom:.28mm dashed #777;padding-bottom:2mm;margin-bottom:2mm}.example svg{display:block;width:32mm;height:32mm}.token-h{margin-top:2mm}.tokens{display:grid;grid-template-columns:repeat(6,12mm);justify-content:center;gap:.6mm}.tokens svg{display:block;width:12mm;height:12mm;border:.2mm dashed #888}.rules{display:grid;grid-template-columns:1fr 1fr;gap:2.8mm 5mm;border-top:.35mm solid #444;margin-top:3mm;padding-top:3mm}.rules article{break-inside:avoid}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text())
    assert len(v)==15
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return s.replace('A4','<bdi dir="ltr">A4</bdi>').replace('×','<bdi dir="ltr">×</bdi>') if l=='ar' else s
    rules=''.join(f'<article><h2>{e(i)}</h2><p>{e(i+1)}</p></article>' for i in (3,5,7,9))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section class="play"><div class="board"><h2>{e(13)}</h2>{svg()}</div><div><div class="example">{svg(example)}<div><h2>{e(11)}</h2><p>{e(12)}</p></div></div><h2 class="token-h">{e(14)}</h2>{tokens()}</div></section><section class="rules">{rules}</section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['scrap paper or scissors'],ink_friendly=True,tags=['board-game','go','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
