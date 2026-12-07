from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.13}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.models{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4.5mm 0}.model{border:.25mm solid #777;padding:2mm}.model svg{display:block;margin:1.5mm auto;max-width:100%;height:auto}.model figcaption{font-weight:600;text-align:center;margin:1mm 0 2mm}.key{border-top:.25mm dashed #777;padding-top:2.5mm;margin:4mm 0}.rtl{font:10.7pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] figcaption{font-weight:400}footer{margin-top:4mm}"""
def chart(r):
    frame='<path d="M5 21H27V34H51V21H73V46H5Z" fill="white" stroke="#444" stroke-width=".65"/><path d="M7 43h64m-64-3h64" stroke="#aaa" stroke-width=".4"/>'
    ink='<path d="M5.5 20H26.6M51.4 20H72.5" stroke="#111" stroke-width="1.45"/>' if r else '<path d="M27.7 33H50.3" stroke="#111" stroke-width="1.45"/>'
    sheet='<path d="M4 19H74" stroke="#444" stroke-dasharray="2.3 1.15" stroke-width=".52" fill="none"/>' if r else '<path d="M4 19H25Q27.9 19 28 22V29.2Q28 32 30 32H48Q50 32 50 29.2V22Q50.1 19 53 19H74" stroke="#444" stroke-dasharray="2.3 1.15" stroke-width=".52" fill="none"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="78mm" height="48mm" viewBox="0 0 78 48" aria-hidden="true">{frame}{ink}{sheet}</svg>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def panel(k,q,mode):return f'<figure class="model"><figcaption>{e(k)}</figcaption>{chart(mode)}<p>{e(q)}</p></figure>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><div class="models">{panel('relief','one',True)}{panel('intaglio','two',False)}</div>
<p class="key">{e('check')}</p><p class="small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
