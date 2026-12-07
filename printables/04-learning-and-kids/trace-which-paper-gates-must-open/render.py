from pathlib import Path
from html import escape
from itertools import product
import json,re
D=Path(__file__).resolve().parent
SERIES=(('S','M','A'),('M','F','B'))
PARALLEL=(('S','J',None),('J','K','A'),('J','K','B'),('K','F',None))
STATES=list(product([False,True],repeat=2))
def path_count(edges,state,node='S'):
    if node=='F':return 1
    return sum(path_count(edges,state,dst) for src,dst,g in edges if src==node and (g is None or state[g]))
counts=[(path_count(SERIES,dict(zip('AB',s))),path_count(PARALLEL,dict(zip('AB',s)))) for s in STATES]
assert counts==[(0,0),(0,1),(0,1),(1,2)]
assert all((bool(c[0]),bool(c[1]))==(a and b,a or b) for (a,b),c in zip(STATES,counts))
# Display one-open states A-first.
DISPLAY=(0,2,1,3)
def art(par):
    def arrow(d):return f'<path d="{d}" marker-end="url(#arrow-{int(par)})"/>'
    def gate(x,y,k):return f'<rect class="gate" x="{x-8}" y="{y-7}" width="16" height="14" rx="1.6"/><text class="letter" x="{x}" y="{y}">{k}</text>'
    if par:
        p=''.join(arrow(d) for d in (
            'M13 42H36L47 20H71','M88 20H111L124 42H144',
            'M13 42H36L47 64H71','M88 64H111L124 42H144'))
        boxes=gate(80,20,'A')+gate(80,64,'B')+'<circle cx="36" cy="42" r="1.7" fill="#222"/><circle cx="124" cy="42" r="1.7" fill="#222"/>'
        alt="A ↗ · ↘ B"
    else:
        p=''.join(arrow(d) for d in ('M13 42H46','M64 42H91','M109 42H144'))
        boxes=gate(55,42,'A')+gate(100,42,'B')
        alt="A → B"
    return f"""<svg viewBox="0 3 158 77" role="img" aria-label="{alt}"><defs><marker id="arrow-{int(par)}" markerWidth="4" markerHeight="4" refX="3.5" refY="2" orient="auto"><path d="M0 0L4 2 0 4Z" fill="#222"/></marker></defs>
<g class="path">{p}</g>{boxes}<circle cx="10" cy="42" r="2.6" fill="#222"/><circle cx="148" cy="42" r="3.1" fill="#fff" stroke="#222" stroke-width="1.4"/></svg>"""
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#222;font:11pt/1.38 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,p,figure,table{margin:0}h1{font-size:23pt;line-height:1.2}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:.85mm}.setup{border-block:1px solid #666;margin:3mm 0 2mm;padding:2.2mm 0;font-size:10.5pt}.diagrams{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin:2mm 0 2.6mm}.diagram{border:1px solid #777;padding:1.6mm 1.5mm;text-align:center}.diagram h2{font-size:11pt}.diagram svg{width:100%;display:block;direction:ltr}.path{stroke:#222;stroke-width:1.15;fill:none;stroke-linecap:round;stroke-linejoin:round}.gate{fill:white;stroke:#222;stroke-width:1.0}.letter{font:700 8px Arial,sans-serif;fill:#222;dominant-baseline:central;text-anchor:middle}.points{display:flex;justify-content:space-between;direction:ltr;font-size:9pt;padding:.7mm 1.6mm}.how,.pair{font-size:10pt;margin:1.3mm 0}.state-title{font-size:11pt;margin:2mm 0 .8mm}.states{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2mm}.states p{border:1px solid #999;padding:1.2mm;font-size:10pt;text-align:center}.answer{border:1.2px dashed;padding:2.3mm 3mm;margin-top:2.5mm}.answer h2{font-size:11.6pt;margin-bottom:1mm}.answer p{font-size:9.5pt;margin-top:1mm}.answer table{border-collapse:collapse;width:100%;font-size:9.5pt;text-align:center}.answer th,.answer td{border:1px solid #999;padding:.55mm .6mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] th{font-weight:400}html[dir=rtl] main{padding-top:11.5mm}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    fmt=lambda k:re.sub(r'(?<![A-Za-z0-9])[AB](?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',e(k))
    labels=('neither','onlyb','onlya','both')
    def diagram(key,par):
        return f'<figure class="diagram"><h2>{e(key)}</h2>{art(par)}<figcaption class="points"><bdi dir="auto">{e("start")}</bdi><bdi dir="auto">{e("finish")}</bdi></figcaption></figure>'
    ls=''.join(f'<p>{fmt(labels[i])}</p>' for i in DISPLAY)
    rows=''.join(f'<tr><th scope="row">{fmt(labels[i])}</th><td>{e("yes" if counts[i][0] else "no")}</td><td>{e("yes" if counts[i][1] else "no")}</td></tr>' for i in DISPLAY)
    (out/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="setup">{fmt('setup')}</p><section class="diagrams">{diagram('top',False)}{diagram('branch',True)}</section>
<p class="how">{e('how')}</p><h2 class="state-title">{e('states')}</h2><div class="states">{ls}</div><p class="pair">{e('pair')}</p>
<section class="answer"><h2>{e('key')}</h2><table><thead><tr><th scope="col">{e('states')}</th><th scope="col">{e('top')}</th><th scope="col">{e('branch')}</th></tr></thead><tbody>{rows}</tbody></table><p>{fmt('tests')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
