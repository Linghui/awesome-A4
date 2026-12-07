"""Generate the seven localized A4 HTML worksheets."""
from html import escape
from pathlib import Path
from collections import Counter
from itertools import combinations
import json

root = Path(__file__).resolve().parent
G1 = ('AB','BC','CD','DA','AE','EB')
G2 = ('AB','BD','DC','CA','AE','CF')
G3 = G2 + ('EF',)
WIN = 'ABCDAEB'
FIX = 'ABDCAEFC'

def edge(line):
    return frozenset(line)

def all_trails(lines):
    edges = frozenset(map(edge, lines))
    def walk(path, left):
        if not left:
            yield path
        for e in left:
            if path[-1] in e:
                yield from walk(path + next(iter(e - {path[-1]})), left - {e})
    return {p for v in ''.join(lines) for p in walk(v, edges)}

def odd(lines):
    return ''.join(sorted(v for v,n in Counter(''.join(lines)).items() if n % 2))

assert WIN in all_trails(G1) and odd(G1) == 'AB'
assert not all_trails(G2) and odd(G2) == 'ACEF'
assert FIX in all_trails(G3) and odd(G3) == 'AC'

def diagram(lines, points):
    svg = '<svg viewBox="0 0 130 108" aria-hidden="true" dir="ltr">'
    for a,b in lines:
        x,y,_,_ = points[a]
        X,Y,_,_ = points[b]
        svg += f'<path d="M{x} {y}L{X} {Y}" />'
    for label,(x,y,dx,dy) in points.items():
        svg += f'<circle cx="{x}" cy="{y}" r="3.1"/><text x="{x+dx}" y="{y+dy}">{label}</text>'
    return svg + '</svg>'

g1 = diagram(G1, dict(A=(27,46,-20,4), B=(103,46,9,4), C=(103,95,9,5), D=(27,95,-20,5), E=(65,12,-4,-4)))
p2 = dict(A=(27,46,-20,4), B=(27,95,-20,5), C=(103,46,9,4),
          D=(103,95,9,5), E=(27,12,-4,-4), F=(103,12,-4,-4))
g2 = diagram(G2, p2)

def turn(a,b,c):
    x,y,*_ = p2[a]
    X,Y,*_ = p2[b]
    u,v,*_ = p2[c]
    return (X-x)*(v-y)-(Y-y)*(u-x)

def drawable(a,b):
    if edge(a+b) in set(map(edge,G2)):
        return False
    for c in p2.keys() - {a,b}:
        if not turn(a,b,c) and all(min(p2[a][i],p2[b][i]) <= p2[c][i] <= max(p2[a][i],p2[b][i]) for i in (0,1)):
            return False
    return all(turn(a,b,c)*turn(a,b,d) >= 0 or turn(c,d,a)*turn(c,d,b) >= 0 for c,d in G2)

assert {a+b for a,b in combinations(p2,2) if drawable(a,b) and all_trails(G2+(a+b,))} == {'AF','CE','EF'}


CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;color:#171717;font:14pt/1.36 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
main{width:210mm;padding:12mm 13mm}
h1,h2,p{margin:0}
h1{font-size:26pt;line-height:1.16;margin:5mm 0 3mm}
h2{font-size:15pt;line-height:1.2;margin-bottom:2.5mm}
header .rule{margin-top:1.5mm;font-size:11pt}header{padding-bottom:5mm;border-bottom:1px solid #333}
small{font-size:9.5pt;letter-spacing:.035em}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin:6mm 0}
.card{border:1px solid #555;border-radius:2mm;padding:4mm;display:flex;flex-direction:column;min-height:101mm}
.card p,.fix p{font-size:12pt}
svg{width:100%;height:54mm;display:block;margin:auto 0}
svg path{fill:none;stroke:#333;stroke-width:1.8;stroke-linecap:round}
svg text{font:bold 10px sans-serif;fill:#111;direction:ltr}
svg circle{fill:#111}
.line{margin-top:4mm;height:6mm;border-bottom:1px solid #777}
.choice{display:flex;justify-content:space-around;font-weight:bold}
.fix{border-block:1px solid #777;padding:4.5mm 0}
.fix .write{display:flex;align-items:baseline;gap:3mm;margin-top:3mm;font-size:11pt}
.fix .line{flex:1;margin:0}
.key{margin-top:7mm;border:1px dashed #666;padding:4mm;font-size:10.75pt}
.key p + p{margin-top:1.5mm}
.key .why{border-top:1px solid #999;margin-top:3mm;padding-top:2.5mm}
.code{font-weight:bold;white-space:nowrap;unicode-bidi:isolate}
'''
for f in sorted((root/'translations').glob('*.json')):
    lang = f.stem
    d = {k:escape(v) for k,v in json.loads(f.read_text()).items()}
    d.update(lang=lang,dir='rtl' if lang == 'ar' else 'ltr',g1=g1,g2=g2,css=CSS,
             win='–'.join(WIN),fix='–'.join(FIX),odd=', '.join(odd(G2)))
    p=root/'editions'/lang/'source.html'; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('''<!doctype html>
<html lang="{lang}" dir="{dir}"><meta charset="utf-8"><title>{title}</title><style>{css}</style>
<main>
<header><small>AwesomeA4 · {print}</small><h1>{title}</h1><p>{summary}</p><p class="rule">{rule}</p></header>
<div class="grid">
<section class="card"><h2>{h1}</h2><p>{p1}</p>{g1}<div class="line"></div></section>
<section class="card"><h2>{h2}</h2><p>{p2}</p>{g2}<div class="choice"><span>{yes}</span><span>{no}</span></div></section>
</div>
<section class="fix"><h2>{h3}</h2><p>{p3}</p><div class="write"><span>{start}</span><div class="line"></div></div></section>
<section class="key"><h2>{key}</h2>
<p>{k1} <bdi class="code" dir="ltr">{win}</bdi></p>
<p>{k2} <bdi class="code" dir="ltr">{odd}</bdi></p>
<p>{k3} <bdi class="code" dir="ltr">{fix}</bdi></p>
<p class="why">{why}</p></section>
</main></html>'''.format(**d))
