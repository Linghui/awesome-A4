from pathlib import Path
from html import escape
import json
P=Path(__file__).resolve().parent
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:10.7pt/1.38 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:12mm 15mm}h1,p,figure{margin:0}h1{font-size:22pt;line-height:1.1}header{border-bottom:.25mm solid;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1mm}.print,.key,footer,figcaption{font-size:9.5pt}.rule{margin-bottom:2.2mm}.tables{display:flex;justify-content:center;align-items:center;gap:6mm;margin:2mm 0;direction:ltr}.tables svg{display:block}.tables figure{text-align:center;margin:2mm 0}.tokens{display:grid;grid-template-columns:repeat(3,52mm);width:156mm;margin:3mm auto 0;direction:ltr;border-left:.25mm dashed #333;border-top:.25mm dashed #333}.piece{height:26mm;border-right:.25mm dashed #333;border-bottom:.25mm dashed #333;display:grid;grid-template-columns:1fr 1fr;place-items:center}.piece span{height:100%;width:100%;display:grid;place-items:center}.piece span+span{border-left:.2mm dotted #777}.piece svg{width:11mm;height:11mm}.rtl{font-family:'Noto Sans Arabic',Arial,sans-serif;line-height:1.47}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:2mm}"""
def symbol(x,y,on,scale=1):
    f='<circle r="4.4"/><path d="M0-8v2m0 12v2m-8-8h2m12 0h2m-13.6-5.6 1.4 1.4m8.4 8.4 1.4 1.4m-11.2 0 1.4-1.4m8.4-8.4 1.4-1.4"/>' if on else '<circle r="4.4"/>'
    return f'<g transform="translate({x} {y}) scale({scale})" stroke="#111" fill="none" stroke-width="1">{f}</g>'
def grid(pattern=None):
    u=26 if pattern is None else 10; w=3*u+7
    out=[f'<svg viewBox="0 0 {w} {w}" xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{w}mm" font-family="Arial" font-size="{4 if pattern is None else 3}">']
    for j in range(3):
        y=7+j*u
        out.append(f'<text x="1" y="{y+u/2+1}">{j+1}</text><text x="{7+j*u+u/2}" y="4.5" text-anchor="middle">{"ABC"[j]}</text>')
        for i in range(3):
            x=7+i*u
            out.append(f'<rect x="{x}" y="{y}" width="{u}" height="{u}" fill="none" stroke="#333" stroke-width=".26"/>')
            if pattern:out.append(symbol(x+u/2,y+u/2,pattern[3*j+i]=='1',.45))
    return ''.join(out)+'</svg>'
def side(on):
    return '<span><svg viewBox="-10 -10 20 20" xmlns="http://www.w3.org/2000/svg">'+symbol(0,0,on)+'</svg></span>'
pieces='<div class="tokens">'+9*('<div class="piece">'+side(False)+side(True)+'</div>')+'</div>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    qa=e('key')
    if l=='ar':
        for token in ('A1','A2','B1','C3'):qa=qa.replace(token,f'<bdi>{token}</bdi>')
    o=P/'editions'/l/'source.html';o.parent.mkdir(parents=True,exist_ok=True)
    o.write_text(f'''<!doctype html><html lang="{tag}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{style}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="rule">{e('setup')}</p><p class="rule">{e('move')}</p><p class="rule">{e('finish')}</p>
<div class="tables">{grid()}<div><figure>{grid('110101011')}<figcaption dir="{d}">{e('a')}</figcaption></figure><figure>{grid('011101111')}<figcaption dir="{d}">{e('b')}</figcaption></figure></div></div>
<p class="key">{qa}</p>{pieces}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
