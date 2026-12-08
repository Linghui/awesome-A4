from html import escape
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.31 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,h2,figure{margin:0}h1{font-size:22pt;line-height:1.15}header{border-bottom:.27mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.tracks{margin:3mm 0}.track{display:grid;direction:ltr;margin:1mm 0 2.4mm}.slot{height:22mm;border:.25mm solid #555;border-inline-end:0;display:grid;}.slot.edge{border-inline-end:.25mm solid #555}.track small{text-align:center;font-size:9.2pt;line-height:4.6mm;padding-top:.7mm}.cue{white-space:nowrap}.tiles{display:grid;direction:ltr;grid-template-columns:repeat(6,25mm);justify-content:center;margin:1mm 0 3mm}.tile{height:22mm;border:.24mm dashed #444;border-inline-end:0;display:grid;place-items:center}.tile:last-child{border-inline-end:.24mm dashed #444}.routes{border:.24mm solid #777;padding:2mm 3mm;margin-top:2mm}.solution{direction:ltr;text-align:start;margin:.7mm 0;font-size:10pt}.rtl{font:10.5pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2mm}"""
ROUTES={5:[(2,3),(4,2),(5,4),(3,5),(1,3),(2,1),(4,2),(3,4)],7:[(3,4),(5,3),(6,5),(4,6),(2,4),(1,2),(3,1),(5,3),(7,5),(6,7),(4,6),(2,4),(3,2),(5,3),(4,5)]}
def number(x,lang):
    v=str(x)
    return v.translate(str.maketrans("0123456789","٠١٢٣٤٥٦٧٨٩")) if lang=="ar" else v
def track(size,lang):
    return f'<div class="track" dir="ltr" style="grid-template-columns:repeat({size},1fr)">' + '<div class="slot"></div>'*(size-1) + '<div class="slot edge"></div>' + ''.join(f'<small>{number(i,lang)}</small>' for i in range(1,size+1)) + '</div>'
def token(forward):
    arrow='<path d="M9 8l4 3.5-4 3.5" />' if forward else '<path d="M13 8l-4 3.5 4 3.5" />'
    return f'<div class="tile"><svg xmlns="http://www.w3.org/2000/svg" width="19mm" height="17mm" viewBox="0 0 22 19" aria-hidden="true"><g fill="white" stroke="#111" stroke-width=".65" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11C3 8 4.5 6 6 5.8C6 2 10 2 11 5C12 2 16 2 16 5.8C17.5 6 19 8 19 11C19 15 16 17 11 17S3 15 3 11Z"/>{arrow}<circle cx="8.8" cy="5.2" r=".45" fill="#111"/><circle cx="13.2" cy="5.2" r=".45" fill="#111"/></g></svg></div>'
def route(seq,lang):
    return ' · '.join(f'<bdi class="cue" dir="ltr">{number(a,lang)}→{number(b,lang)}</bdi>' for a,b in seq)
for path in sorted((ROOT/'translations').glob('*.json')):
    lang=path.stem
    locale={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang)
    rtl='rtl' if lang=='ar' else 'ltr'
    t=json.loads(path.read_text(encoding='utf8'))
    def e(k): return escape(t[k])
    def block(k): return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
    dest=ROOT/'editions'/lang
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'source.html').write_text(f'''<!doctype html><html lang="{locale}" dir="{rtl}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{rtl}">
    <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
    {block('prep')}
    <figure class="tracks"><figcaption>{e('short')}</figcaption>{track(5,lang)}<figcaption>{e('long')}</figcaption>{track(7,lang)}</figure>
    {block('move')}{block('example')}{block('goal')}
    <h2>{e('cut')}</h2><div class="tiles">{token(True)*3+token(False)*3}</div>
    <div class="routes">{block('check')}<p class="solution" dir="ltr">{route(ROUTES[5],lang)}</p><p class="solution" dir="ltr">{route(ROUTES[7],lang)}</p></div>
    <footer><bdi>AwesomeA4 · CC0 1.0 · NRICH / Frogs</bdi></footer></main></html>''',encoding='utf8')
