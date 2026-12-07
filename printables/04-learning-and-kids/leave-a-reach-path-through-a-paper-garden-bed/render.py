from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.15pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.14}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.models{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.bed{border:.25mm solid #777;text-align:center;padding:2mm}.bed svg{display:block;margin:1mm auto;max-width:100%;height:auto}.bed figcaption{font-weight:600}.key{border-top:.25mm dashed #777;padding-top:2mm;margin:3mm 0}.line{margin:2.5mm 0}.codes{display:flex;justify-content:center;flex-wrap:wrap;gap:5mm}.codes span{font-size:9.5pt}.swatch{display:inline-block;width:3.7mm;height:2.7mm;border:.25mm solid #555;vertical-align:middle;margin-inline-end:1mm}.interior{border-style:dashed}.side{border-style:double}.stop{background:#222}.rtl{font:10.8pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] figcaption{font-weight:400}footer{margin-top:4mm}"""
def plot(mode):
    x0,y0,u=15,10,9
    sts=[]
    for x in (x0-7,x0+6*u+1):
        sts.append(f'<rect x="{x}" y="{y0}" width="6" height="{5*u}" fill="white" stroke="#444" stroke-width=".55"/><path d="M{x+1.1} {y0}v{5*u}m3.8 0v{-5*u}" stroke="#444" stroke-width=".25"/>')
    if mode:
        for c in (2,3):
            x=x0+c*u
            sts.append(f'<rect x="{x}" y="{y0}" width="{u}" height="{5*u}" fill="#eee"/>')
    for j in range(6):
        x=x0+j*u
        sts.append(f'<text x="{x+u/2}" y="6.5" text-anchor="middle">{j+1}</text>')
        for i in range(5):
            y=y0+i*u
            if mode and j in (2,3):
                edges=f'M{x} {y}v{u}M{x+u} {y}v{u}'
                if i:edges+=f'M{x} {y}h{u}'
                sts.append(f'<path d="{edges}" fill="none" stroke="#666" stroke-dasharray="1.45 1.15" stroke-width=".35"/>')
            else:sts.append(f'<rect x="{x}" y="{y}" width="{u}" height="{u}" fill="white" stroke="#333" stroke-width=".35"/><circle cx="{x+u/2}" cy="{y+u/2}" r=".58" fill="#444"/>')
    for y in (y0,y0+5*u):
        segments=((0,2),(4,2)) if mode else ((0,6),)
        for left,length in segments:
            sts.append(f'<path d="M{x0+left*u} {y}h{length*u}" stroke="#222" stroke-width="1.2"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 84 58" width="84mm" height="58mm" font-size="3.2" font-family="Arial" direction="ltr" aria-hidden="true">{"".join(sts)}</svg>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def bed(k,b):return f'<figure class="bed"><figcaption>{e(k)}</figcaption>{plot(b)}</figure>'
    def chip(k,c):return f'<span><i class="swatch {c}"></i>{e(k)}</span>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('model')}</p><div class="models">{bed('a',False)}{bed('b',True)}</div>
<p class="codes">{chip('side','side')}{chip('path','interior')}{chip('wall','stop')}</p>
<p class="line">{e('task')}</p><p class="line">{e('ask')}</p><p class="key">{e('check')} {e('extra')}</p>
<p class="small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
