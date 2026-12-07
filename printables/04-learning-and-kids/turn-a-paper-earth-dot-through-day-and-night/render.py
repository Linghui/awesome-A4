import json,re
from html import escape
from pathlib import Path
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.5pt/1.44 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.12}header{border-bottom:.3mm solid;padding-bottom:3mm;margin-bottom:3mm}header p,.rule{margin-top:1.5mm}.small,footer,figcaption{font-size:9.8pt}.figs{display:flex;justify-content:center;align-items:center;gap:5mm;direction:ltr;margin:5mm 0}.diagram svg,.disk svg{display:block;margin:auto}.disk{width:54mm}.diagram{text-align:center}.disk figcaption{text-align:center;margin-top:2mm}.symbols{display:flex;justify-content:center;gap:3mm 5mm;flex-wrap:wrap}.symbols span{display:inline-flex;gap:1mm;align-items:center}.sample{display:inline-block;width:7mm;height:3mm;border:.25mm solid #333}.shade{position:relative;overflow:hidden}.shade:after{content:"///";font:8px/2.6mm Arial,sans-serif;letter-spacing:1px;position:absolute;inset:0;text-align:center}.key{border-top:.25mm solid #444;margin-top:4mm;padding-top:2.5mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.53}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
board='''<svg xmlns="http://www.w3.org/2000/svg" width="102mm" height="82mm" viewBox="0 0 102 82" font-family="Arial" font-size="5" direction="ltr">
<defs><clipPath id="night"><path d="M40 8a33 33 0 0 0 0 66Z"/></clipPath><marker id="arrow" markerWidth="7" markerHeight="6" refX="6" refY="3" orient="auto"><path d="M0 0 6 3 0 6" fill="none" stroke="#222" stroke-width="1"/></marker></defs>
<circle cx="40" cy="41" r="33" stroke="#222" stroke-width=".65" fill="white"/>
<path d="NIGHT_LINES" stroke="#777" stroke-width=".34" fill="none" clip-path="url(#night)"/>
<path d="M40 8v66" stroke="#555" stroke-width=".45"/>
<circle cx="40" cy="41" r="24" fill="none" stroke="#333" stroke-dasharray="1.2 .8" stroke-width=".42"/>
<path d="M63.8 36.8A24.2 24.2 0 0 0 47.8 18.1" fill="none" stroke="#111" stroke-width=".55" marker-end="url(#arrow)"/>
<path d="M35.8 17.2A24.2 24.2 0 0 0 17 33.2" fill="none" stroke="#111" stroke-width=".55" marker-end="url(#arrow)"/>
<path d="M16.2 45.2A24.2 24.2 0 0 0 32.2 63.9" fill="none" stroke="#111" stroke-width=".55" marker-end="url(#arrow)"/>
<path d="M44.2 64.8A24.2 24.2 0 0 0 63 48.8" fill="none" stroke="#111" stroke-width=".55" marker-end="url(#arrow)"/>
<path d="M36 41h8M40 37v8" stroke="#222" stroke-width=".4"/>
<g fill="white" stroke="#111" stroke-width=".5"><circle cx="64" cy="41" r="2"/><circle cx="40" cy="17" r="2"/><circle cx="16" cy="41" r="2"/><circle cx="40" cy="65" r="2"/></g>
<g text-anchor="middle" fill="#111" stroke="white" stroke-width="1.25" paint-order="stroke"><text x="68" y="43">A</text><text x="40" y="12.8">B</text><text x="10.6" y="43">C</text><text x="40" y="72.5">D</text></g>
<g stroke="#222" stroke-width=".65" marker-end="url(#arrow)"><path d="M100 28H77"/><path d="M100 41H77"/><path d="M100 54H77"/></g></svg>'''.replace("NIGHT_LINES"," ".join(f"M{x} 0l80 82" for x in range(-80,41,4)))
disk='''<svg xmlns="http://www.w3.org/2000/svg" width="52mm" height="52mm" viewBox="0 0 52 52" aria-hidden="true">
<circle cx="26" cy="26" r="24" fill="white" stroke="#222" stroke-width=".55" stroke-dasharray="1.2 .7"/>
<path d="M22 26h8M26 22v8" fill="none" stroke="#111" stroke-width=".5"/><circle cx="48" cy="26" r="1.6" fill="#111"/></svg>'''
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());dr='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k]);return re.sub(r'[A-D]',lambda m:f'<bdi>{m.group()}</bdi>',s) if l=='ar' and k in ('play','key') else s
    o=P/'editions'/l/'source.html';o.parent.mkdir(parents=True,exist_ok=True)
    o.write_text(f'''<!doctype html><html lang="{tag}" dir="{dr}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{dr}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('scope')}</p><p class="rule">{e('play')}</p>
<div class="figs"><figure class="diagram">{board}<figcaption class="symbols" dir="{dr}"><span>← {e('sun')}</span><span><i class="sample shade"></i>{e('dark')}</span></figcaption></figure>
<figure class="disk">{disk}<figcaption dir="{dr}">{e('cut')}</figcaption></figure></div>
<p>{e('ask')}</p><p class="key">{e('key')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
