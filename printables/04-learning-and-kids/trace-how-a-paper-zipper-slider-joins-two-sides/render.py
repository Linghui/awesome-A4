from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:12pt/1.5 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.12}header{border-bottom:.28mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p,.rule{margin-top:2mm}.small,footer,figcaption{font-size:10pt}.diagram{display:grid;grid-template-columns:28mm minmax(0,108mm) 28mm;gap:2mm;align-items:center;justify-content:center;direction:ltr;margin:5mm 0}.diagram svg{width:103mm;height:auto;display:block;margin:auto}.diaglabels{display:grid;grid-template-rows:repeat(3,1fr);height:95mm;align-items:center;text-align:center}.actions{display:grid;gap:6mm;font-size:10pt;text-align:center}.actions b{display:block;font-size:19pt;line-height:1}.caption{border:.25mm solid #777;border-radius:1.6mm;padding:1.3mm}.key{border-top:.25mm solid #333;margin-top:5mm;padding-top:3mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.52}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
def drawing():
    edges=[]
    for i in range(5):
        y=9+i*5
        for x,sg,f in [(27,1,'white'),(69,-1,'#ddd')]:
            edges.append(f'<rect x="{x if sg==1 else x-9}" y="{y}" width="9" height="3.1" rx="1" fill="{f}" stroke="#222" stroke-width=".55"/>')
    for i in range(5):
        y=62+i*5
        edges.append(f'<rect x="44" y="{y}" width="6.7" height="2.2" rx=".6" fill="white" stroke="#222" stroke-width=".55"/><rect x="45.4" y="{y+2.5}" width="6.6" height="2.2" rx=".6" fill="#ddd" stroke="#222" stroke-width=".55"/>')
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 95" direction="ltr" font-family="Arial" font-size="5" aria-hidden="true">
<path d="M14 5h13v26l17 25v33H14z" fill="#f4f4f4" stroke="#444" stroke-width=".5"/>
<path d="M82 5H69v26L52 56v33h30z" fill="#f4f4f4" stroke="#444" stroke-width=".5"/>
<path d="M26 30H70L54 56v6H42v-6z" fill="#f8f8f8" stroke="#111" stroke-width="1"/>
<path d="M48 49 39 32h18z" fill="#ccc" stroke="#222" stroke-width=".75"/>
<path d="M31 33 45 54v6M65 33 51 54v6" fill="none" stroke="#555" stroke-width=".65" stroke-dasharray="1.5 1"/>
'''+''.join(edges)+'''<g fill="white" stroke="#222" stroke-width=".5">
<circle cx="8" cy="13" r="3.5"/><circle cx="8" cy="45" r="3.5"/><circle cx="8" cy="80" r="3.5"/></g>
<g fill="#111" text-anchor="middle"><text x="8" y="14.7">A</text><text x="8" y="46.7">B</text><text x="8" y="81.7">C</text></g>
</svg>'''
for f in (P/'translations').glob('*.json'):
    loc=f.stem;t=json.loads(f.read_text());d='rtl' if loc=='ar' else 'ltr';lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc)
    def e(k):
        s=escape(t[k]);return re.sub(r'[ABC]',lambda m:f'<bdi dir="ltr">{m.group()}</bdi>',s) if loc=='ar' and k not in ('print','title','summary') else s
    labels=''.join(f'<p class="caption" dir="{d}">{e(k)}</p>' for k in 'abc')
    p=P/'editions'/loc/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{lang}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('model')}</p><p class="rule">{e('move')}</p>
<figure class="diagram"><figcaption class="diaglabels">{labels}</figcaption>{drawing()}
<div class="actions" dir="{d}"><p class="caption"><b>↑</b>{e('close')}</p><p class="caption"><b>↓</b>{e('open')}</p></div></figure>
<p class="rule">{e('task')}</p><p class="key">{e('key')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
