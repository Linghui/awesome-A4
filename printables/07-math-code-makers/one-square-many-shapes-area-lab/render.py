"""One-sheet square-grid area lab; all coordinate calculations are exact."""
from fractions import Fraction
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
LANGS = ("en", "zh", "fr", "es", "sw", "pt", "ar")
SHAPES = {
    "A": ((0,1),(4,1),(4,3),(0,3)),
    "B": ((0,0),(4,0),(4,1),(2,1),(2,3),(0,3)),
    "C": ((2,0),(4,2),(2,4),(0,2)),
    "D": ((0,0),(3,0),(3,2),(2,3),(0,3)),
}
def area(vertices):
    if len(vertices)<3:
        return Fraction(0)
    return abs(sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(vertices,vertices[1:]+vertices[:1])))/Fraction(2)

def triangle_clip(poly, axis, bound, sign):
    result=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        left=(a[axis]-bound)*sign>=0
        right=(b[axis]-bound)*sign>=0
        if left:
            result.append(a)
        if left!=right:
            t=Fraction(bound-a[axis],b[axis]-a[axis])
            result.append(tuple(i+t*(j-i) for i,j in zip(a,b)))
    return result

def cell_parts(vertices):
    # Signed sum of triangles about origin handles the concave outline.
    parts=[]
    for x in range(4):
        for y in range(4):
            n=Fraction(0)
            for a,b in zip(vertices,vertices[1:]+vertices[:1]):
                sign=a[0]*b[1]-a[1]*b[0]
                if not sign:
                    continue
                p=[(0,0),a,b]
                for axis,edge,side in [(0,x,1),(0,x+1,-1),(1,y,1),(1,y+1,-1)]:
                    p=triangle_clip(p,axis,edge,side)
                n+=area(p)*(1 if sign>0 else -1)
            parts.append(n)
    assert all(n in (0,Fraction(1,2),1) for n in parts)
    assert sum(parts)==area(vertices)
    return parts.count(1),parts.count(Fraction(1,2))

results={k:cell_parts(vertices) for k,vertices in SHAPES.items()}
assert results=={"A":(8,0),"B":(8,0),"C":(4,8),"D":(8,1)}

CSS="""
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;color:#171717;background:white;font:11pt/1.38 "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif}
main{width:210mm;padding:11mm 14mm}
h1,h2,p,figure{margin:0}
header{border-bottom:.27mm solid #444;padding-bottom:3mm}
header small{font-size:9pt}
h1{font-size:24pt;line-height:1.1;margin:1.2mm 0}
h2{font-size:13pt;margin-bottom:.7mm}
.lead{margin:3mm 0}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
figure{border:.2mm solid #777;border-radius:1.5mm;padding:1.5mm 3mm;display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:3mm}
figcaption{font-size:10pt}
figcaption b{display:block;margin-bottom:1mm;font-size:14pt}
svg{width:39mm;height:39mm;display:block}
section{margin-top:4mm}
.lines{height:7mm;border-bottom:.2mm solid #777}
.draw{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6mm;align-items:center}
.draw svg{width:45mm;height:45mm}
.key{border:.25mm dashed #555;padding:2.5mm 3mm;font-size:10pt}
.key strong{font-size:11pt}
footer{margin-top:2mm;font-size:8.5pt}
[dir=rtl] body{line-height:1.34}
"""
def svg(vertices=None):
    grid=" ".join(f"M{i} 0v{4} M0 {i}h{4}" for i in range(5))
    line=(f'<polygon points="{" ".join(f"{x},{y}" for x,y in vertices)}" fill="none" stroke="#111" stroke-width=".075" stroke-linejoin="round"/>' if vertices else "")
    return f'<svg viewBox="-.17 -.17 4.34 4.34" aria-hidden="true"><path d="{grid}" fill="none" stroke="#aaa" stroke-width=".028"/>{line}</svg>'

for lang in LANGS:
    t={k:escape(v) for k,v in json.loads((ROOT/"translations"/f"{lang}.json").read_text(encoding="utf-8")).items()}
    groups=[]
    for k,vertices in SHAPES.items():
        groups.append(f'<figure>{svg(vertices)}<figcaption><b><bdi>{k}</bdi></b>{t["full"]} ___<br>{t["halves"]} ___<br>{t["area"]} ___</figcaption></figure>')
    path=ROOT/"editions"/lang/"source.html"
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8">
<title>{t["title"]}</title><style>{CSS}</style><main>
<header><small><bdi>AwesomeA4</bdi> · {t["instructions"]}</small><h1>{t["title"]}</h1><p>{t["summary"]}</p></header>
<p class="lead">{t["count"]}</p>
<div class="cards">{"".join(groups)}</div>
<section><h2>{t["compare"]}</h2><p>{t["question"]}</p><div class="lines"></div><div class="lines"></div></section>
<section class="draw"><div><h2>{t["draw"]}</h2><p>{t["task"]}</p><div class="lines"></div><div class="lines"></div></div>{svg()}</section>
<section class="key"><strong>{t["key"]}</strong><p>{t["answer"]}</p><p><bdi dir="ltr">A: 8 + 0 × ½ = 8 &nbsp;·&nbsp; B: 8 + 0 × ½ = 8 &nbsp;·&nbsp; C: 4 + 8 × ½ = 8 &nbsp;·&nbsp; D: 8 + 1 × ½ = 8½</bdi></p></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>''',encoding="utf-8")
