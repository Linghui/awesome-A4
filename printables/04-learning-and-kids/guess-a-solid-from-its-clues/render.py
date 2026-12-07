import json
from itertools import pairwise
from math import dist
from html import escape as h
from pathlib import Path

root=Path(__file__).resolve().parent
def box(x,y,z):
    return ([(i*x,j*y,k*z) for k in (0,1) for j,i in ((0,0),(0,1),(1,1),(1,0))],
            [(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
def pv(x,y,z):return x+.62*y,.12*x-.37*y-1.10*z
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def dot(p,q):return sum(a*b for a,b in zip(p,q))
def cross(p,q):return (p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0])
def centroid(V):return tuple(sum(a)/len(a) for a in zip(*V))

models=[
    box(1.58,.82,.63), # A
    ([(0,0,0),(1,0,0),(0,1,0),(.27,.29,1)],[(0,1,2),(0,3,1),(0,2,3),(1,3,2)]), # B
    box(1,1,1), # C
    ([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(.5,.5,1.16)],[(0,1,2,3),(0,1,4),(1,2,4),(2,3,4),(3,0,4)]), # D
    ([(0,0,0),(1,0,0),(.46,0,.92),(0,1.1,0),(1,1.1,0),(.46,1.1,.92)],[(0,1,2),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]), # E
]
assert [len(faces) for _,faces in models]==[6,4,6,5,5]
def draw(V,F):
    edges={};mid=centroid(V);direction=(.62,-1,(.12*.62+.37)/1.10)
    for face in F:
        a,b,c,*_=coords=[V[i] for i in face]
        assert all(dist(a,p)>0 for p in (b,c))
        n=cross(sub(b,a),sub(c,a))
        facing=dot(n,sub(centroid(coords),mid))*dot(n,direction)>0
        for i,j in pairwise((*face,face[0])):
            edge=tuple(sorted((i,j)));edges[edge]=edges.get(edge,False) or facing
    xy=[pv(*v) for v in V];box=centroid([(min(x for x,y in xy),min(y for x,y in xy)),(max(x for x,y in xy),max(y for x,y in xy))])
    factor=min(108/(max(x for x,y in xy)-min(x for x,y in xy)),73/(max(y for x,y in xy)-min(y for x,y in xy)))
    P=[(65+(x-box[0])*factor,44+(y-box[1])*factor) for x,y in xy]
    lines={}
    for visible in [False,True]:
        lines[visible]=''.join(f'M{P[i][0]:.2f} {P[i][1]:.2f}L{P[j][0]:.2f} {P[j][1]:.2f}' for (i,j),a in edges.items() if a==visible)
    return f'<svg viewBox="0 0 130 88" aria-hidden="true"><path d="{lines[False]}" stroke="#696969" stroke-dasharray="3 3"/><path d="{lines[True]}" stroke="#242424"/></svg>'
visual=''.join(f'<figure>{draw(*model)}<figcaption><bdi>{label}</bdi></figcaption></figure>' for label,model in zip('ABCDE',models,strict=True))
answers='DCEBA'
assert sorted(answers)==list('ABCDE')
for file in sorted((root/'translations').glob('*.json')):
    l=file.stem;t=json.loads(file.read_text(encoding='utf-8'))
    clues=''.join(f'<li><bdi>{i:02}</bdi><span>{h(clue)}</span></li>' for i,(clue,_) in enumerate(t['clues'],1))
    key=''.join(f'<li><bdi>{i:02} → {label}</bdi><span>{h(reason)}</span></li>' for i,(label,(_,reason)) in enumerate(zip(answers,t['clues'],strict=True),1))
    html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{h(t['title'])}</title>
<style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#222;background:white}}
main{{position:relative;width:210mm;height:296.5mm;padding:12mm;font:11pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}
h1{{font-size:22pt;line-height:1.2;margin:2mm 0 1mm}}p{{margin:1mm 0}}.tag{{font-size:8pt;color:#484848}}
h2{{font-size:13pt;margin:4mm 0 2mm}}figure{{margin:0;padding:1mm 1mm 2mm;text-align:center;border:1px solid #777;border-radius:1mm}}
.cards{{margin-top:5mm;display:grid;grid-template-columns:repeat(5,1fr);gap:2mm}}svg{{display:block;width:100%;aspect-ratio:130/88;stroke-width:1.8;fill:none;stroke-linecap:round;stroke-linejoin:round}}
figcaption{{font-size:11pt;font-weight:700}}
ol{{list-style:none;margin:0;padding:0}}li{{display:flex;gap:2mm;align-items:baseline}}
.clues li{{min-height:11mm;border-block-end:1px solid #aaa;padding:2mm 0}}
bdi{{color:#373737;white-space:nowrap}}
.fold{{margin:5mm 0 2mm;border-top:1px dashed #666;padding-top:1mm;font-size:8pt;color:#454545}}
aside li{{margin-bottom:1.5mm;font-size:10pt}}
html:lang(zh) h1,html:lang(zh) h2,html:lang(zh) strong{{font-weight:400}}
footer{{position:absolute;inset-inline:12mm;bottom:12mm;font-size:8pt;color:#494949}}
</style><main><p class="tag"><bdi>AwesomeA4</bdi> · {h(t['instructions'])}</p><h1>{h(t['title'])}</h1><p><strong>{h(t['summary'])}</strong></p><p>{h(t['play'])}</p>
<div class="cards">{visual}</div>
<h2>{h(t['heading'])}</h2><ol class="clues">{clues}</ol>
<p class="fold">{h(t['fold'])}</p><aside><h2>{h(t['key'])}</h2><ol>{key}</ol></aside><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
    dest=root/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(html,encoding='utf-8')
