from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.1pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding:0 0 3mm;margin:0 0 4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.plot{position:relative;border:.25mm solid #666;margin:4mm 0;height:76mm;direction:ltr;text-align:center}.plot svg{position:absolute;inset:0;margin:auto}.tag{position:absolute;font-size:10pt;max-width:44mm}.surface{left:6mm;top:5mm}.bottom{left:6mm;bottom:5mm}.down{right:calc(50% + 12mm);top:34mm}.up{left:calc(50% + 12mm);top:34mm}.quiz{border-top:.25mm solid #aaa;padding-top:3mm;margin-top:3mm}.quiz p{margin-bottom:2mm}.key{border-top:.25mm dashed #777;margin-top:4mm;padding-top:2mm}.rtl{font:10.8pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
svg="""<svg width="170mm" height="75mm" viewBox="0 0 170 75" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<path d="M8 14H162 M8 61H162" stroke="#333" stroke-width=".65"/>
<rect x="71" y="9" width="28" height="10" rx="2" fill="white" stroke="#333" stroke-width=".56"/>
<path d="M81 20V49L85 61m-6.3-21 2.3 4 2.3-4" fill="none" stroke="#111" stroke-width=".72"/>
<path d="M85 61L89 49V20" fill="none" stroke="#111" stroke-width=".72" stroke-dasharray="2.4 1.2"/>
<path d="M86.7 36L89 32l2.3 4" fill="none" stroke="#111" stroke-width=".72"/>
<circle cx="85" cy="61" r="1.25" fill="#333"/>
</svg>"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    tags=''.join(f'<span class="tag {k}" dir="{d}">{e(k)}</span>' for k in ('surface','bottom','down','up'))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><div class="plot">{svg}{tags}</div><p>{e('turn')}</p>
<div class="quiz"><p>{e('q1')}</p><p>{e('q2')}</p></div>
<p class="key" dir="ltr"><bdi>{e('answer')}</bdi></p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · NOAA · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
