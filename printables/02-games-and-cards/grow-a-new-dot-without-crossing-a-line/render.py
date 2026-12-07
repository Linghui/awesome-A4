import json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
def svg(w,h,parts):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" xmlns="http://www.w3.org/2000/svg" direction="ltr" aria-hidden="true">{parts}</svg>'
def pic(step):
    s='<g transform="translate(5 7)"><path d="M12 20C12 5 40 5 41 20C40 34 12 34 12 20" stroke="#333" stroke-width=".58" fill="none"/>'
    if step==2: s+='<path d="M12 20C1 -3 52 -3 41 20" stroke="#333" stroke-width=".68" stroke-dasharray="1.3 .8" fill="none"/><circle cx="26.5" cy="2.75" r="1.7" fill="black"/><text x="26.5" y="-.2" text-anchor="middle" font-size="4">R</text>'
    for x,l,dx in ((12,'P',-4.5),(41,'Q',5)):
        s+=f'<circle cx="{x}" cy="20" r="1.7" fill="black"/><text x="{x+dx}" y="24" text-anchor="middle" font-size="4">{l}</text>'
    return svg(58,43,s+'</g>')
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11.1pt/1.3 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif} main{width:210mm;padding:12mm 13mm}
h1,h2,p,figure{margin:0}h1{font-size:20.5pt}h2{font-size:12pt;margin-bottom:.7mm}header,footer{border-bottom:.25mm solid #666;margin-bottom:2mm;padding-bottom:2mm}.summary{margin:1mm 0}.small,footer{font-size:9pt}
.layout{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.examples{display:grid;grid-template-columns:1fr 1fr;margin:2mm auto;max-width:131mm}figcaption{text-align:center;font-size:9pt}.rules section+section{margin-top:2.2mm}.example{border:.3mm solid #888;padding:2.5mm;margin:2mm 0}.cut{margin:2mm 0 1mm} svg{display:block;margin:auto;max-width:100%}
footer{margin-top:2mm;border-bottom:none;border-top:.25mm solid #aaa;padding-top:1.4mm}.rtl{font:11pt/1.37 'Noto Sans Arabic','Noto Sans',sans-serif}bdi{unicode-bidi:isolate}
html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (root/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def val(k):
  s=escape(t[k]);return re.sub(r'[A-D][1-4]–[A-D][1-4]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def block(h,b,cl=''):return f'<section class="{cl}"><h2>{val(h)}</h2><p>{val(b)}</p></section>'
 body=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{val('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{val('title')}</h1><p class="summary">{val('summary')}</p><p class="small">{val('instructions')}</p></header>
{block('setuphead','setup')}
<div class="layout">{block('movehead','move')}{block('limithead','limit')}</div>
<div class="example">{block('examplehead','example')}<div class="examples" dir="ltr"><figure>{pic(1)}<figcaption dir="{d}">{val('pic1')}</figcaption></figure><figure>{pic(2)}<figcaption dir="{d}">{val('pic2')}</figcaption></figure></div></div>{block('replayhead','replay')}<footer>{val('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(body,encoding='utf-8')
