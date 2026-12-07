from pathlib import Path
from html import escape
import json
from math import isclose
D=Path(__file__).resolve().parent
CRESTS=(2,4,6)
TRACKED_X=4
WIDTH=2
def pulse(x,peak): return max(0.,1-abs(x-peak)/WIDTH)
def vertices(peak):
    return tuple((x,pulse(x,peak)) for x in sorted({0,peak-WIDTH,peak,peak+WIDTH,8}))
def interpolate(v,x):
    for (a,u),(b,w) in zip(v,v[1:]):
        if a<=x<=b:return u+(w-u)*(x-a)/(b-a)
    raise AssertionError("point off the chart")
assert [pulse(TRACKED_X,p) for p in CRESTS]==[0,1,0]
assert [c2-c1 for c1,c2 in zip(CRESTS,CRESTS[1:])]==[2,2]
for p in CRESTS:
    v=vertices(p)
    assert max(v,key=lambda item:item[1])==(p,1.)
    assert isclose(interpolate(v,TRACKED_X),pulse(TRACKED_X,p),abs_tol=0.0001)
def xy(x,y):return (14+19*x,25-16*y)
def diagram(n,p):
    x,y=xy(TRACKED_X,pulse(TRACKED_X,p))
    coords=' '.join(f'{i:g},{j:g}' for i,j in (xy(x,y) for x,y in vertices(p)))
    marks=''.join(f'<path class="tick" d="M{xy(k,0)[0]} 28V30"/><text class="number" x="{xy(k,0)[0]}" y="35">{k}</text>' for k in range(9))
    return f"""<svg viewBox="0 0 180 38" role="img" aria-label="{n} · ↑ {p} · ○ {TRACKED_X}"><path class="baseline" d="M9 25H171"/><path class="guide" d="M{x} 3V30"/>
<polyline class="wave" points="{coords}"/><circle class="tracked" cx="{x}" cy="{y}" r="2.1"/>{marks}</svg>"""
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.36 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.8mm}.guide-copy{border-block:1px solid #666;padding:2.2mm 0;margin:3mm 0 2mm}.guide-copy p,.pair{font-size:10pt}.guide-copy p+p{margin-top:1mm}.legend{display:flex;flex-wrap:wrap;gap:1mm 6mm;font-size:9.2pt;margin:2mm 0}.legend bdi{font-weight:700}.snap{display:grid;grid-template-columns:8mm 1fr;align-items:center;border:1px solid #999;padding:.65mm 1.25mm;margin:1.2mm 0;direction:ltr}.snap figcaption{font:700 11pt Arial;text-align:center}.snap svg{display:block;width:100%;direction:ltr}.wave,.baseline,.guide,.tick{fill:none;stroke:#222}.wave{stroke-width:1.7;stroke-linejoin:round}.baseline{stroke:#676767;stroke-dasharray:3 2;stroke-width:.6}.guide{stroke:#676767;stroke-dasharray:.55 1.75;stroke-width:.75}.tick{stroke:#777;stroke-width:.65}.tracked{fill:white;stroke:#222;stroke-width:1.05}.number{font:5px Arial,sans-serif;text-anchor:middle;fill:#222}.ask{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin:2.5mm 0 1.5mm}.ask p{border:1px solid #999;padding:1.45mm 2mm;font-size:10pt}.answer{border:1.2px dashed;margin-top:2.5mm;padding:2mm 3mm}.answer h2{font-size:11pt;margin-bottom:.6mm}.answer p{font-size:9.5pt;margin-top:.65mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    snapshots=''.join(f'<figure class="snap"><figcaption><bdi>{i}</bdi></figcaption>{diagram(i,c)}</figure>' for i,c in enumerate(CRESTS,1))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide-copy"><p>{e('intro')}</p><p>{e('how')}</p></section>
<div class="legend"><p><bdi dir="ltr">→</bdi> {e('path')}</p><p><bdi dir="ltr">– –</bdi> {e('baseline')}</p><p><bdi dir="ltr">⋮</bdi> {e('fixed')}</p></div>
<section>{snapshots}</section><section class="ask"><p><bdi>1.</bdi> {e('question1')}</p><p><bdi>2.</bdi> {e('question2')}</p></section>
<p class="pair">{e('pair')}</p><section class="answer"><h2>{e('answer')}</h2><p><bdi>1.</bdi> {e('one')}</p><p><bdi>2.</bdi> {e('two')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
