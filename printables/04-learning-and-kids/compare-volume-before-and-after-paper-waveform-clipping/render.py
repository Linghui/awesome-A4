from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.3pt/1.44 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:22pt;line-height:1.12}header{border-bottom:.28mm solid #333;padding-bottom:3mm;margin-bottom:3mm}header p,.rule{margin-top:1.5mm}.small,figcaption,footer{font-size:10pt}.charts{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:5mm 0;direction:ltr}.plot{border:.28mm solid #555;border-radius:2mm;padding:1.5mm;min-width:0;text-align:center}.plot svg{display:block;width:100%;height:auto}.key{border-top:.3mm solid #444;padding-top:2mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.52}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
DATA=[0,2,6,4,0,-2,-6,-4,0]
def limit(v):return max(-4,min(4,v))
graphs=(('input',DATA),('clip',[limit(v) for v in DATA]),('a',[limit(v/2) for v in DATA]),('b',[limit(v)/2 for v in DATA]))
assert graphs[2][1]==[0,1,3,2,0,-1,-3,-2,0]
assert graphs[3][1]==[0,1,2,2,0,-1,-2,-2,0]
def graph(ys):
    base=[];zero=25;scale=3.2
    for y in range(-6,7,2):
        v=zero-y*scale
        stroke='#555' if abs(y)==4 else '#777' if y==0 else '#bbb';dn=' stroke-dasharray="1.5 1.5"' if abs(y)==4 else ''
        base.append(f'<path d="M15 {v}H83" stroke="{stroke}" stroke-width=".35"{dn}/><text x="12" y="{v+1.1}" text-anchor="end">{y:+d}</text>')
    xy=[(17+8*i,zero-v*scale) for i,v in enumerate(ys)]
    pts=' '.join(f'{x:.2f},{y:.2f}' for x,y in xy)
    dots=''.join(f'<circle cx="{x}" cy="{y:.2f}" r=".9" fill="#111"/>' for x,y in xy)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 86 49" direction="ltr" font-size="3.25" font-family="Arial" aria-hidden="true">'+''.join(base)+f'<polyline points="{pts}" fill="none" stroke="#111" stroke-width="1.1" stroke-linejoin="round"/>{dots}</svg>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());dr='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k]);return re.sub(r'[-−+]?\d+(?:،\s*[-−+]?\d+)*|(?<![A-Z])[AB](?![A-Z])',lambda m:f'<bdi dir="ltr">{m.group()}</bdi>',s) if l=='ar' and k!='print' else s
    panels=''.join(f'<figure class="plot">{graph(ys)}<figcaption dir="{dr}">{e(k)}</figcaption></figure>' for k,ys in graphs)
    o=P/'editions'/l/'source.html';o.parent.mkdir(parents=True,exist_ok=True)
    o.write_text(f'''<!doctype html><html lang="{tag}" dir="{dr}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{dr}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('model')}</p><p class="rule">{e('ask')}</p><div class="charts">{panels}</div>
<p class="key">{e('key')}</p><p class="rule">{e('extra')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
