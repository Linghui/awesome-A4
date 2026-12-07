from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.3pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding:0 0 3mm;margin:0 0 4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.row{text-align:center;margin:5mm 0}.columns{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:1mm 0}.rock{border:.25mm solid #888;padding:2mm 0}.rock svg{display:block;margin:auto}.rock figcaption{font-weight:600}.prompt{margin:2.6mm 0}.key{border-top:.25mm dashed #777;margin-top:4mm;padding-top:2mm}.rtl{font:10.8pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] figcaption{font-weight:400}footer{margin-top:4mm}"""
# Top to bottom; columns need not be aligned across locations.
A=[(14,'dots'),(12,'stripe'),(11,'empty'),(9,'marker'),(18,'dashes')]
B=[(8,'stripe'),(9,'dashes'),(22,'marker'),(11,'dots'),(14,'empty')]
def rock(data,name,d):
    allsvg=[]
    y=8
    for h,k in data:
        allsvg.append(f'<rect x="9" y="{y}" width="51" height="{h}" fill="white" stroke="#333" stroke-width=".52"/>')
        if k=='marker':
            c=y+h/2
            for x in (21,35,49):
                allsvg.append(f'<path d="M{x+3} {c}a3 3 0 1 1-3-3a2.1 2.1 0 1 1-2.1 2.1a1.1 1.1 0 1 1 1.1 1.1" stroke="#111" fill="none" stroke-width=".55"/>')
        elif k=='stripe':
            for yy in range(y+2,y+h-1,2):
                allsvg.append(f'<path d="M10 {yy}H59" stroke="#666" stroke-width=".24"/>')
        elif k in ('dots','dashes'):
            for j,yy in enumerate(range(y+3,y+h-1,4)):
                for xx in range(14+3*(j%2),59,13):
                    if k=='dots': allsvg.append(f'<circle cx="{xx}" cy="{yy}" r=".42" fill="#666"/>')
                    else: allsvg.append(f'<path d="M{xx} {yy}h1.7" stroke="#666" stroke-width=".28"/>')
        y+=h
    return f'<figure class="rock" dir="{d}"><figcaption>{name}</figcaption><svg width="68mm" height="77mm" aria-hidden="true" viewBox="0 0 68 77" xmlns="http://www.w3.org/2000/svg">{"".join(allsvg)}</svg></figure>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><div class="row"><p>{e('top')} <bdi>↑</bdi></p><div class="columns">{rock(A,e('left'),d)}{rock(B,e('right'),d)}</div></div>
<p class="prompt">{e('q1')}</p><p class="prompt">{e('q2')}</p><p class="prompt">{e('q3')}</p>
<p class="key">{e('key')}</p><p class="small">{e('note')}</p><footer><bdi>AwesomeA4 · USGS · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
