from pathlib import Path
from html import escape
import json,math
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.1pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.13}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.model{margin:4mm 0;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.panel{border:.25mm solid #777;text-align:center;padding:2mm 1mm}.panel svg{display:block;margin:1mm auto}.key{border-top:.25mm dashed #777;padding-top:2.5mm;margin:4mm 0}.line{margin:2.5mm 0}.rtl{font:10.7pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
def svg(n,denser=False):
    x0,y0=22,8
    x=x0+n*math.sin(math.radians(10));y=y0+n*math.cos(math.radians(10))
    dot=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.4" fill="white" stroke="#222" stroke-width=".65"/>'
    if denser:dot+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.5" fill="#555"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="45mm" height="63mm" viewBox="0 0 45 63" aria-hidden="true"><path d="M14 7H30" stroke="#222" stroke-width=".65"/><path d="M{x0} {y0}v{n}" stroke="#999" stroke-width=".37" stroke-dasharray="1.7 1.15"/><path d="M{x0} {y0}L{x:.2f} {y:.2f}" stroke="#333" stroke-width=".73"/><circle cx="{x0}" cy="{y0}" r="1.1" fill="#222"/>{dot}</svg>'''
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def card(label,num,length,mass):
        s=length.replace('.',',') if l in {'fr','es','pt'} else length
        return f'<figure class="panel"><figcaption><bdi>{label}</bdi></figcaption>{svg(num,mass==200)}<p>{e("length")} <bdi>{s} m</bdi></p><p>{e("mass")} <bdi>{mass} g</bdi></p></figure>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><div class="model">{card('A',12,'0.25',100)}{card('B',12,'0.25',200)}{card('C',48,'1',100)}</div>
<p class="line">{e('task')}</p><p class="line">{e('task2')}</p><p class="small">{e('hint')}</p><p class="key">{e('answer')}</p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
