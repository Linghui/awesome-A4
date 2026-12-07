import json
from pathlib import Path
from html import escape
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11pt/1.43 Arial,'Noto Sans',sans-serif;color:#111}main{width:210mm;padding:13mm 15mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.15}header{border-bottom:.25mm solid;margin-bottom:3mm;padding-bottom:3mm}header p{margin-top:1.2mm}.small,footer{font-size:9.5pt}section p{margin:2.2mm 0}.example{border-inline-start:.6mm solid #333;padding-inline-start:2.5mm}.cards{margin-top:4mm;display:grid;grid-template-columns:repeat(5,1fr);direction:ltr;border-top:.25mm dashed #555;border-inline-start:.25mm dashed #555}.card{height:39mm;border-bottom:.25mm dashed #555;border-inline-end:.25mm dashed #555;display:grid;place-content:center;place-items:center;gap:1.5mm;font:700 25pt/1 Arial,sans-serif}.card svg{width:10mm;height:10mm}footer{margin-top:3mm}.rtl{font-family:'Noto Sans Arabic',Arial,sans-serif;line-height:1.52}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
def card(rank,suit):
    face='<circle cx="10" cy="10" r="7"/>' if suit==0 else '<path d="M10 2 18 17H2Z"/>'
    return f'<div class="card"><span>{rank}</span><svg viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="#111" stroke-width="1.75">{face}</svg></div>'
for p in (P/'translations').glob('*.json'):
    l=p.stem;t=json.loads(p.read_text());direction='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    cards=''.join(card(n,s) for s in range(2) for n in range(5,10))
    dest=P/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(f'''<!doctype html><html lang="{tag}" dir="{direction}"><meta charset="utf-8">
<title>{e('title')}</title><style>{CSS}</style><main class="{direction}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<section><p>{e('setup')}</p><p>{e('move')}</p><p class="example">{e('example')}</p><p>{e('finish')}</p></section>
<div class="cards">{cards}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
