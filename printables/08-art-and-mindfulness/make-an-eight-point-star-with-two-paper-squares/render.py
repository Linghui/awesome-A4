from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.figs{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:5mm 0}.figs figure{border:.25mm solid #777;text-align:center;padding:2mm}.figs svg{display:block;margin:1mm auto;max-width:100%;height:auto}.line{margin:2.7mm 0}.key{border-top:.25mm dashed #888;padding-top:2mm;margin:3mm 0}.cut{margin:3mm 0;text-align:center}.cut svg{display:block;margin:1mm auto}.rtl{font:10.7pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
def panel(id,rot):
    return f'''<figure><figcaption><bdi>{id} · {rot}°</bdi></figcaption>
<svg viewBox="0 0 46 46" width="46mm" height="46mm" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<rect x="10" y="10" width="26" height="26" fill="white" stroke="#222" stroke-width=".8"/>
<rect x="10" y="10" width="26" height="26" fill="none" stroke="#666" stroke-width=".61" stroke-dasharray="2.3 1.35" transform="rotate({rot} 23 23)"/>
<path d="M21.4 23h3.2m-1.6-1.6v3.2" stroke="#222" stroke-width=".38"/></svg></figure>'''
cutfig="""<svg width="40mm" height="39mm" viewBox="0 0 40 39" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="7" y="6" width="26" height="26" fill="none" stroke="#333" stroke-width=".45" stroke-dasharray="2.1 1.2"/><path d="M18.4 19h3.2m-1.6-1.6v3.2" stroke="#222" stroke-width=".38"/></svg>"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    pi=''.join(panel(k,v) for k,v in (('A',0),('B',45),('C',90)))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><div class="figs">{pi}</div><p class="line">{e('first')}</p><p class="line">{e('second')}</p><p class="line">{e('third')}</p>
<p class="key">{e('check')}</p><figure class="cut"><figcaption>{e('cut')}</figcaption>{cutfig}</figure><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
