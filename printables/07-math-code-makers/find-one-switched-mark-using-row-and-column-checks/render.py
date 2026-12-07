from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding:0 0 3mm;margin:0 0 4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:5mm 0}.board{text-align:center;border:.25mm solid #777;padding:2mm 0}.board svg{display:block;max-width:100%;height:auto;margin:auto}.board figcaption{font-weight:600}.prompt{margin:3mm 0}.key{border-top:.25mm dashed #777;margin-top:4mm;padding-top:2mm}.rtl{font:10.8pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] figcaption{font-weight:400}footer{margin-top:4mm}"""
START=((1,0,1,0),(0,1,1,0),(1,1,0,0),(0,0,0,0))
def flips(coords):
    return tuple(tuple((1-v if (r,c) in coords else v) for c,v in enumerate(row,1)) for r,row in enumerate(START,1))
def figure(n,g):
    p='<rect x="8" y="8" width="38" height="38" fill="white" stroke="#999" stroke-width=".35"/>'
    for i in range(4):
        p+=f'<text x="{12.75+i*9.5}" y="5" text-anchor="middle">{i+1}</text><text x="4" y="{14+i*9.5}" text-anchor="middle">{i+1}</text>'
        if i<3:
            k=17.5+i*9.5
            p+=f'<path d="M{k} 8V46 M8 {k}H46" stroke="#aaa" stroke-width=".32"/>'
        for j,v in enumerate(g[i]):
            fill='black' if v else 'white'
            p+=f'<circle cx="{12.75+j*9.5}" cy="{12.75+i*9.5}" r="2.25" fill="{fill}" stroke="#111" stroke-width=".52"/>'
    return f'<figure class="board"><figcaption>{n}</figcaption><svg width="49mm" height="49mm" viewBox="0 0 49 49" xmlns="http://www.w3.org/2000/svg" direction="ltr" font-size="3.4" font-family="Arial" aria-hidden="true">{p}</svg></figure>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    plots=figure(e('base'),START)+figure('A',flips({(2,3)}))+figure('B',flips({(1,1),(1,2),(2,1),(2,2)}))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('guide')}</p><div class="row">{plots}</div><p class="prompt">{e('one')}</p><p class="prompt">{e('four')}</p>
<p class="small">{e('swap')}</p><p class="key">{e('check')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
