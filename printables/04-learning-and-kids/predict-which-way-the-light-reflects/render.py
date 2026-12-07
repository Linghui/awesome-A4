from pathlib import Path
from html import escape
import json,math,re
D=Path(__file__).resolve().parent
Q=((30,-1,60,30),(55,1,55,35))  # incident angle, incoming source side, outgoing A, outgoing B
P=(83,80)
normal=(0.,-1.)
mirror=(1.,0.)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def unit(angle,side):
    a=math.radians(angle)
    return side*math.sin(a),-math.cos(a)
def pos(angle,side,r):
    u=unit(angle,side);return tuple(a+x*r for a,x in zip(P,u))
def point(x):return ' '.join(f'{v:.2f}' for v in x)
def measured(d):return math.degrees(math.acos(dot(normal,d)))
KEY=[]
assert dot(normal,mirror)==0
for incident,side,a,b in Q:
    incoming=tuple(-x for x in unit(incident,side))
    reflected=tuple(x-2*dot(incoming,normal)*n for x,n in zip(incoming,normal))
    options=[unit(k,-side) for k in (a,b)]
    equal=[math.isclose(d[0],reflected[0],abs_tol=1e-10) and math.isclose(d[1],reflected[1],abs_tol=1e-10) for d in options]
    assert sum(equal)==1 and math.isclose(measured(reflected),incident,abs_tol=1e-9)
    assert math.isclose(90-measured(options[equal.index(False)]),incident,abs_tol=1e-9)
    KEY.append("AB"[equal.index(True)])
assert KEY==['B','A']

def chart(i):
    incident,side,a,b=Q[i];sx,sy=P
    source=pos(incident,side,59);mid=pos(incident,side,30);arcend=pos(incident,side,25)
    ax,ay=pos(incident/2,side,36);ax+=side*.4
    opts=[]
    for tag,ang in zip('AB',(a,b)):
        x,y=pos(ang,-side,57);tx=x-side*5.5
        opts.append(f'<path class="out" d="M{point(P)} L{point((x,y))}" marker-end="url(#out-{i})"/><text class="option" x="{tx:.2f}" y="{y-2:.2f}">{tag}</text>')
    alt=(f'{i+1}. {incident}° · {("↘" if side==-1 else "↙")} · A | B')
    return f"""<svg viewBox="0 0 166 91" role="img" aria-label="{alt}">
<defs><marker id="in-{i}" markerWidth="4.5" markerHeight="4.5" refX="3.9" refY="2.25" orient="auto"><path d="M0 0L4.5 2.25 0 4.5Z" fill="#222"/></marker>
<marker id="out-{i}" markerWidth="5" markerHeight="4.5" refX="4.4" refY="2.25" orient="auto"><path d="M0 0L4.6 2.25 0 4.5Z" fill="white" stroke="#222" stroke-width=".8"/></marker></defs>
<path class="mirror" d="M9 80H157"/><path class="normal" d="M83 7V80"/><path class="angle" d="M83 73H90V80"/>
<path class="angle" d="M83 55 A25 25 0 0 {1 if side>0 else 0} {point(arcend)}"/>
<text class="degree" x="{ax:.2f}" y="{ay:.2f}">{incident}°</text>
<path class="incoming" d="M{point(source)} L{point(mid)} L{point(P)}" marker-mid="url(#in-{i})"/>
{''.join(opts)}<circle cx="83" cy="80" r="2.2" fill="#222"/></svg>"""
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.36 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.9mm}.guide{border-block:1px solid #666;padding:2.4mm 0;margin:3mm 0}.guide p,.rules p,.pair{font-size:10pt}.rules{display:grid;grid-template-columns:1fr 1fr;gap:2.8mm;margin:2.5mm 0}.rules p{border:1px solid #777;padding:2mm 2.5mm}.charts{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}.chart{padding:1.5mm 2mm;border:1px solid #999;text-align:center}.chart h2{font-size:12pt}.chart svg{width:100%;display:block;direction:ltr}.chart figcaption{font-size:9.5pt}.mirror{stroke:#222;stroke-width:2.1}.normal{stroke:#666;stroke-dasharray:2.2 2.5;stroke-width:.85}.angle{fill:none;stroke:#777;stroke-width:.7}.incoming{stroke:#222;stroke-width:1.45;fill:none}.out{stroke:#222;stroke-width:1.3;stroke-dasharray:4 2.6;fill:none}.option,.degree{text-anchor:middle;dominant-baseline:central;font:bold 8px Arial,sans-serif;fill:#222;direction:ltr}.degree{font-size:7.1px}.ask{font-size:11pt;font-weight:620;margin:2mm 0 1.5mm}.answer{border:1.2px dashed;margin-top:3mm;padding:2.1mm 3mm}.answer h2{font-size:11pt;margin-bottom:1mm}.answer p{font-size:9.5pt;margin-bottom:1.1mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] .ask{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    fmt=lambda k:re.sub(r'[0-9]{1,2}°|(?<![A-Za-z0-9])[AB](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    charts=''.join(f'<figure class="chart"><h2><bdi>{i+1}</bdi></h2>{chart(i)}<figcaption>{e("figures")}</figcaption></figure>' for i in range(2))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<section class="guide"><p>{fmt('guide')}</p></section><section class="rules"><p>{e('normal')}</p><p>{e('rule')}</p></section>
<section class="charts">{charts}</section>
<p class="ask">{fmt('ask')}</p><p class="pair">{e('pair')}</p>
<section class="answer"><h2>{e('answer')}</h2><p>{fmt('one')}</p><p>{fmt('two')}</p><p>{e('trick')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
