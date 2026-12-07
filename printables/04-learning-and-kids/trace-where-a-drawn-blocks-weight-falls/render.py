from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
BLOCK=(24,126,22,62)
CONTACTS=((60,89),(92,121))
CX=(BLOCK[0]+BLOCK[1])/2
CY=(BLOCK[2]+BLOCK[3])/2
Y=BLOCK[3]
assert CX==75 and CY==42 and Y==62
# Weight-line normal in SVG coordinates is (0,+1). The top of each support
# is exactly level, and its whole segment lies under the block.
for lo,hi in CONTACTS:
    assert BLOCK[0]<lo<hi<BLOCK[1]
    assert hi-lo==29 and CX not in (lo,hi)
LAND=tuple(lo<CX<hi for lo,hi in CONTACTS)
assert LAND==(True,False)
assert CX<CONTACTS[1][0]

def art(i,key):
    a,b=CONTACTS[i]
    suffix=f'{i}-key' if key else f'{i}-main'
    lines=[]
    for c in range(a+Y+4,b+Y+15,4):
        x0=max(a,c-Y-15);x1=min(b,c-Y)
        if x0<x1:lines.append(f'M{x0} {c-x0} L{x1} {c-x1}')
    hatch=' '.join(lines)
    arrow=f'<path class="weight" d="M{CX} {CY+3} V{Y-1}" marker-end="url(#arrow-{suffix})"/><circle cx="{CX}" cy="{Y}" r="1.85" fill="#fff" stroke="#222" stroke-width=".8"/>' if key else ''
    return f"""<svg viewBox="0 10 150 73" aria-hidden="true">
<defs><marker id="arrow-{suffix}" markerWidth="4" markerHeight="4" refX="3.7" refY="2" orient="auto"><path d="M0 0L4 2 0 4Z" fill="#222"/></marker></defs>
<path class="level" d="M8 {Y}H142"/><rect class="block" x="{BLOCK[0]}" y="{BLOCK[2]}" width="{BLOCK[1]-BLOCK[0]}" height="{Y-BLOCK[2]}"/>
<rect class="support" x="{a}" y="{Y}" width="{b-a}" height="15" fill="#fff"/><path d="{hatch}" fill="none" stroke="#aaa" stroke-width=".52"/><path class="contact" d="M{a} {Y}H{b}"/>
<circle class="centre" cx="{CX}" cy="{CY}" r="2.2"/>{arrow}</svg>"""

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.38 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.85mm}.guide{border-block:1px solid #666;margin:3mm 0 2mm;padding:2.3mm 0;font-size:10.5pt}.legend{display:flex;align-items:center;gap:2mm;font-size:9.5pt;margin:1mm 0}.legend-shape{width:8mm;border-top:2px solid #222}.views,.keys{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.views{margin-bottom:2.2mm}.diagram{border:1px solid #888;padding:1.2mm 2mm;text-align:center}.diagram figcaption{font:700 11pt Arial,sans-serif}.diagram svg{width:100%;display:block;direction:ltr}.level{stroke:#777;stroke-dasharray:3 2;stroke-width:.65}.block{fill:white;stroke:#333;stroke-width:1.2}.support{stroke:#555;stroke-width:.7}.contact{stroke:#111;stroke-width:2.8}.centre{fill:#111}.weight{stroke:#222;stroke-width:1.1;stroke-dasharray:2 1.4;fill:none}.trace,.ask,.pair,.scope{font-size:10pt;margin:1.25mm 0}.ask{padding:1.4mm 2mm;border:1px solid #999}.scope{font-size:9.5pt}.answer{border:1.2px dashed;padding:2.1mm 3mm;margin-top:2.45mm}.answer h2{font-size:11.5pt;margin-bottom:1mm}.answer p{font-size:9.5pt;margin-top:.7mm}.keys .diagram{border:none;padding:0;display:grid;grid-template-columns:1fr 30mm;gap:1.2mm;align-items:center;text-align:start}.keys figcaption{font:9.7pt/1.35 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}.keys svg{width:30mm;margin-inline:auto}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True);dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    fmt=lambda k:re.sub(r'(?<![A-Za-z0-9])[AB](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    main=''.join(f'<figure class="diagram"><figcaption><bdi>{"AB"[i]}</bdi></figcaption>{art(i,False)}</figure>' for i in range(2))
    keys=''.join(f'<figure class="diagram"><figcaption>{fmt("ab"[i])}</figcaption>{art(i,True)}</figure>' for i in range(2))
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="guide">{e('setup')}</p><p class="legend"><span class="legend-shape" aria-hidden="true"></span>{e('contact')}</p>
<section class="views">{main}</section><p class="trace">{e('trace')}</p><p class="ask">{e('ask')}</p><p class="pair">{e('pair')}</p><p class="scope">{e('scope')}</p>
<section class="answer"><h2>{e('key')}</h2><div class="keys">{keys}</div><p>{e('why')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
