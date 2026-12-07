"""Generate the offline A4 pencil sheet in each locale; uses only stdlib."""
from html import escape as h
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
HOLE={(2,2),(2,3),(2,4),(3,2),(3,3),(3,4),(4,2),(4,3),(4,4)}
PATCH_A=('2,2:hv 2,3:hv 2,4:hv 3,2:hv 3,3:h 3,4:hv 4,2:hv 4,3:hv 4,4:hv')
PATCH_B=('2,2:hv 2,3:hv 2,4:hv 3,2:hv 3,3:hv 3,4:hv 4,2:hv 4,3:hv 4,4:hv')
NEW=HOLE-{(2,2),(4,4)}

def parse(spec):
    result={}
    for tok in spec.split():
        place,marks=tok.split(':')
        cell=tuple(map(int,place.split(',')))
        assert cell in HOLE and cell not in result and set(marks)<=set('hv')
        result[cell]=marks
    return result

def gaps(spec):
    return {(r,c) for r,c in HOLE if set(spec.get((r,c),''))!=set('hv')}

def diagram(holes,marks,large=False):
    # Thin grids print well in black ink; dashed square borders mark missing material.
    out=[]
    def line(x1,y1,x2,y2):
        return f'<path d="M{x1} {y1}L{x2} {y2}"/>'
    for r in range(1,6):
        for c in range(1,6):
            x=12+25*(c-1);y=12+25*(r-1)
            dash=' stroke-dasharray="2 2"' if (r,c) in holes else ''
            out.append(f'<rect x="{x+1}" y="{y+1}" width="23" height="23" stroke-width=".65"{dash}/>')
            for m in marks.get((r,c),''):
                if m=='h':out.append(line(x+3,y+12.5,x+22,y+12.5))
                else:out.append(line(x+12.5,y+3,x+12.5,y+22))
    for i in range(5):
        out.append(f'<text x="{24.5+25*i}" y="9">{i+1}</text>')
        out.append(f'<text x="6" y="{29+25*i}">{i+1}</text>')
    return '<svg viewBox="0 0 140 140" class="'+('large' if large else 'small')+'" aria-hidden="true">'+''.join(out)+'</svg>'

a,b=parse(PATCH_A),parse(PATCH_B)
assert gaps(a)=={(3,3)} and not gaps(b) and len(NEW)==7
STYLE="""
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#171717}
main{padding:12mm;position:relative;width:210mm;height:297mm;overflow:hidden;font:11.5pt/1.35 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
h1{font-size:25pt;line-height:1.16;margin:0 0 2mm}
h2{font-size:13pt;margin:0 0 1mm}
p{margin:0 0 2.5mm}
.print{font-size:9.5pt;color:#333;margin:1.7mm 0 4mm}
section{margin:4mm 0}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2mm 0 1mm}
figure{margin:0;text-align:center}
figcaption{font-weight:700}
svg{direction:ltr;display:block;margin:1mm auto;fill:none;stroke:#111;stroke-width:1.8}
svg text{fill:#222;stroke:none;font:8px "Noto Sans",sans-serif;text-anchor:middle}
svg.small{width:57mm}
svg.large{width:76mm}
.new-grid{display:grid;grid-template-columns:76mm 1fr;gap:4mm;align-items:center}
.write{border-bottom:.5pt solid #666;height:9mm;margin-bottom:2mm}
.answer{font-size:10pt;border-top:1px solid #555;padding-top:2mm}
footer{position:absolute;inset-inline:12mm;bottom:12mm;border-top:1px solid #555;padding-top:1.8mm;font-size:9pt;color:#444}
"""
for f in sorted((ROOT/'translations').glob('*.json')):
    lang=f.stem;t={k:h(v) for k,v in json.loads(f.read_text(encoding='utf-8')).items()}
    tag='pt-BR' if lang=='pt' else lang; dr='rtl' if lang=='ar' else 'ltr'
    d=ROOT/'editions'/lang;d.mkdir(parents=True,exist_ok=True)
    (d/'source.html').write_text(f"""<!doctype html>
<html lang="{tag}" dir="{dr}"><head><meta charset="UTF-8"><title>{t['title']}</title><style>{STYLE}</style></head>
<body><main>
<h1>{t['title']}</h1><p>{t['intro']}</p><p class="print">{t['print']}</p>
<section><h2>{t['compare']}</h2><p>{t['rule']}</p>
<div class="compare">
<figure><figcaption>{t['a']}</figcaption>{diagram(HOLE,a)}</figure>
<figure><figcaption>{t['b']}</figcaption>{diagram(HOLE,b)}</figure></div>
<p>{t['question']}</p><div class="write"></div></section>
<section><h2>{t['make']}</h2><div class="new-grid">
<figure>{diagram(NEW,{},True)}</figure><div>
<p>{t['draw']}</p><p>{t['check']}</p><div class="write"></div></div></div></section>
<p class="answer"><strong>{t['answer_tag']}</strong> {t['answer']}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></body></html>""",encoding='utf-8')
