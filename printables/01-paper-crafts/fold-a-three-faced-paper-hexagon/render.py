"""Exact triangular lattice prototype. No physical test or release."""
from collections import defaultdict,Counter
# Vertices are integer coordinates in bases (1,0) and (1/2,sqrt(3)/2).
T={}
for i in range(5):
    T[2*i+1]=((i,0),(i+1,0),(i,1))
    T[2*i+2]=((i,1),(i+1,1),(i+1,0))
def reflect(p,a,b):
    x,y=(p[i]-a[i] for i in (0,1)); dx,dy=(b[i]-a[i] for i in (0,1))
    units=(2*dx+dy)*x+(dx+2*dy)*y
    return a[0]+units*dx-x,a[1]+units*dy-y
def fold(t,pivot,move):
    a,b=set(t[pivot])&set(t[pivot+1])
    return {k: tuple(reflect(p,a,b) for p in z) if k in move else z for k,z in t.items()}
def stacks(t):
    grouped=defaultdict(list)
    for k,z in t.items(): grouped[tuple(sorted(z))].append(k)
    return sorted(grouped.values())
one=fold(T,4,set(range(1,5)))
two=fold(one,7,{8,9,10})
three=fold(two,1,{1})
assert stacks(one)==[[1],[2],[3],[4,5],[6],[7],[8],[9],[10]]
assert stacks(two)==[[1],[2,10],[3],[4,5],[6],[7,8],[9]]
assert stacks(three)==[[1,2,10],[3],[4,5],[6],[7,8],[9]]
assert all(len(set(a)&set(b))<=3 for a in three.values() for b in three.values())
axial=lambda t:tuple((sum(x for x,y in t),sum(y for x,y in t)))
centers={axial(t) for t in three.values()};assert len(centers)==6
vertices=set(three[1])|set(three[6])|set(three[3])|set(three[4])|set(three[8])|set(three[9])
common=set.intersection(*[set(t) for t in three.values()])
assert len(vertices)==7 and len(common)==1

from pathlib import Path
from math import sqrt,pi,cos,sin
from html import escape
import json,re
D=Path(__file__).resolve().parent
def edge(a,b):return tuple(sorted((a,b)))
def polygon_edges(t):return [edge(t[i],t[(i+1)%3]) for i in range(3)]
edges=Counter(e for t in T.values() for e in polygon_edges(t))
assert set(edges.values())=={1,2}
assert sum(n==1 for n in edges.values())==12 and sum(n==2 for n in edges.values())==9
folds={edge(*tuple(set(T[i])&set(T[i+1]))):i for i in (1,4,7)}
xy=lambda p:(10+42*(p[0]+p[1]/2),8+42*p[1]*sqrt(3)/2)
def line(a,b,n):
    pa,pb=xy(a),xy(b)
    width=.6 if n==1 else (.46 if edge(a,b) in folds else .29)
    dash='' if n==1 else (' stroke-dasharray="2 1.25"' if edge(a,b) in folds else ' stroke-dasharray=".65 1.45"')
    return f'<path d="M{pa[0]:.4f} {pa[1]:.4f} L{pb[0]:.4f} {pb[1]:.4f}" stroke="#171717" stroke-width="{width}"{dash}/>'
geom=''.join(line(*e,n) for e,n in edges.items())
for i,p in T.items():
    xx,yy=zip(*map(xy,p));x=sum(xx)/3;y=sum(yy)/3
    geom+=f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="middle" dominant-baseline="central" font-size="4.3" font-family="sans-serif">{i}</text>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="251mm" height="44mm" viewBox="0 4 251 44" role="img">{geom}</svg>'

def panel(t,slugs,w=100,h=55):
    tri_groups=stacks(t)
    xs=[x+y/2 for z in t.values() for x,y in z];ys=[-y*sqrt(3)/2 for z in t.values() for x,y in z]
    xmin,xmax=min(xs),max(xs);ymin,ymax=min(ys),max(ys)
    unit=min((w-10)/(xmax-xmin),(h-11)/(ymax-ymin))
    xy=lambda a,b:(5+unit*(a+b/2-xmin),5.5+unit*(-b*sqrt(3)/2-ymin))
    parts=[]
    for g in tri_groups:
        z=t[g[0]]
        pts=[xy(x,y) for x,y in z];xc=sum(a for a,b in pts)/3;yc=sum(b for a,b in pts)/3
        fill='#f0f0f0' if len(g)>1 else 'white'
        parts.append(f'<polygon points="{" ".join(f"{a:.3f},{b:.3f}" for a,b in pts)}" fill="{fill}" stroke="#171717" stroke-width=".55"/>')
        s=slugs.get(tuple(g),str(g[0]));parts.append(f'<text x="{xc:.3f}" y="{yc:.3f}">{s}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" aria-hidden="true"><g font-size="4" text-anchor="middle" dominant-baseline="central" style="font-family:sans-serif">{"".join(parts)}</g></svg>'
A=panel(one,{(4,5):'5/4'})
B=panel(two,{(4,5):'5/4',(7,8):'8/7',(2,10):'10/2'})
C=panel(three,{(4,5):'5/4',(7,8):'8/7',(1,2,10):'2/10/1'})
# Example grip positions. Dot pair = hold two corners; hollow arrow = tuck third.
ring=[(24+16*cos(i*pi/3-pi/2),20+16*sin(i*pi/3-pi/2)) for i in range(6)]
outline=" ".join(f"{x:.2f},{y:.2f}" for x,y in ring)
radials="".join(f'<path d="M24 20L{x:.2f} {y:.2f}"/>' for x,y in ring)
flex=f'<svg viewBox="3 0 42 40" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g fill="none" stroke="#171717" stroke-width=".65"><polygon points="{outline}"/>{radials}<path d="M8 29L15 25 M15 25L11 25 M15 25L13 29"/><circle cx="{ring[0][0]:.2f}" cy="{ring[0][1]:.2f}" r="2"/><circle cx="{ring[2][0]:.2f}" cy="{ring[2][1]:.2f}" r="2"/></g></svg>'
CSS="""@page{size:A4 landscape;margin:0}*{box-sizing:border-box}body{margin:0;font:10.2pt/1.36 'Noto Sans',sans-serif;color:#161616}main{width:297mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.18}h2{font-size:13.5pt;line-height:1.18;margin-bottom:1mm}header p{margin-top:1.35mm}.small,footer{font-size:9pt}.cut{margin-top:3mm;padding-top:2mm;border-top:.27mm solid #555}.strip{direction:ltr;text-align:center}.strip svg{display:block;margin:0 auto;max-width:100%}.panels{display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm;margin-top:1.5mm}.panels article{border:.27mm solid #777;border-radius:2mm;padding:2.2mm;display:flex;flex-direction:column}.panels svg{display:block;width:78%;height:22mm;margin:auto auto 0}.memo{margin-top:1.6mm}.open{border-top:.3mm dashed #555;padding-top:2.3mm;margin-top:2.7mm;display:grid;grid-template-columns:1fr 28mm;gap:3mm;align-items:center}.open svg{width:27mm;height:24mm;margin:auto;direction:ltr}footer{border-top:.22mm solid #777;margin-top:2.8mm;padding-top:1.6mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:16mm}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.43}"""
L=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in L:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==14
    side='rtl' if l=='ar' else 'ltr'
    def e(i):
        x=escape(v[i])
        return re.sub('A4|[0-9]+(?:[–/][0-9]+)?',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',x) if side=='rtl' else x
    panels=''.join(f'<article dir="{side}"><h2>{e(i)}</h2><p>{e(i+1)}</p>{g}</article>' for i,g in ((5,A),(7,B),(9,C)))
    path=D/'editions'/l;path.mkdir(parents=True,exist_ok=True)
    (path/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{side}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{CSS}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section class="cut"><h2>{e(3)}</h2><p>{e(4)}</p><div class="strip">{svg}</div></section><div class="panels" dir="ltr">{panels}</div><p class="small memo">{e(11)}</p><section class="open"><div><h2>{e(12)}</h2><p>{e(13)}</p></div>{flex}</section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='01-paper-crafts',license='CC0-1.0',pages=1,orientation='landscape',print_mode='single-sided',tools_needed=['scissors','glue','pencil'],ink_friendly=True,tags=['paper craft','geometry','reusable'],created_at='2026-12-09',languages=L,i18n=i18n)
for l,v in i18n.items():
    for k,x in v.items():meta[k+'_'+l]=x
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
