from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.box{margin:4mm 0 5mm}.box figcaption{font-weight:600}.packet{border:.35mm solid #333;min-height:48mm;padding:3mm 4mm;display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-items:center;margin-top:1mm}.slot{border:.25mm dashed #777;padding:2mm 3mm;min-height:29mm}.slot strong{display:block}.slot span{display:block}.line{margin:2.5mm 0}.key{border-top:.25mm dashed #888;padding-top:2mm;margin:3mm 0}.rtl{font:10.7pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] strong,html[lang=zh-Hans] figcaption{font-weight:400}footer{margin-top:3mm}"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def slot(tag,k,i,j):
        return f'<div class="slot"><strong>{e(tag)}</strong><span>{e(k+str(i))}</span><span>{e(k+str(j))}</span></div>'
    def envelope(k, reverse, i,j):
        a=slot('from','r',i,j); b=slot('to','s',i,j)
        return f'<figure class="box"><figcaption>{e(k)}</figcaption><div class="packet">{(b+a) if reverse else (a+b)}</div></figure>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p>{envelope('a',False,1,2)}{envelope('b',True,3,4)}
<p class="line">{e('play')}</p><p class="line">{e('ask')}</p><p class="key">{e('key')}</p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
