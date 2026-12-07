import json,re
from pathlib import Path
from html import escape
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:12pt/1.5 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.1}header{padding-bottom:3mm;border-bottom:.3mm solid #333;margin-bottom:4mm}header p{margin-top:1.2mm}.small,footer{font-size:10pt}.heading{font-size:13pt;margin:5mm 0 2mm}.panel{border:.28mm solid #555;border-radius:2mm;padding:2mm}.panel svg{display:block;width:33mm;height:26mm;margin:0 auto}.panel p{text-align:center}.formula{direction:ltr;display:grid;grid-template-columns:1fr 5mm 1fr 5mm 1fr;align-items:center;gap:1mm;margin-bottom:4mm}.op{text-align:center;font-weight:600}.measure{font:700 14pt Arial,sans-serif}.groups{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.group{padding:3mm;border:.25mm solid #444;border-radius:2mm}.group h3{margin:0 0 2mm}.readouts{display:grid;grid-template-columns:1fr 1fr;gap:1mm}.readouts svg{width:26mm}.net{margin-top:2mm;border-top:.25mm dotted #666;padding-top:1mm}.note{margin-top:4mm}.key{margin-top:4mm;padding-top:3mm;border-top:.25mm solid #333}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:3mm}"""
def scale(fill):
    visible='<path d="M9 6h18l-1.5 7h-15z" fill="white"/>'+('<path d="M10 8.5l3-5 3 3.2 3-5 4 4 2 2.5v3H11z" fill="#ccc"/>' if fill else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 25" stroke="#222" stroke-width="1" aria-hidden="true">{visible}<path d="M4 14h28l2 9H2z" fill="#eee"/><rect x="13" y="16.5" width="10" height="3.6" fill="white"/></svg>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k])
        return re.sub(r'[AB]',lambda m:f'<bdi>{m.group()}</bdi>',s) if l=='ar' and k=='key' else s
    def tile(k,v):
        return f'<div class="panel" dir="{d}">{scale(k=="gross")}<p>{e(k)}</p><p class="measure"><bdi dir="ltr">{v} g</bdi></p></div>'
    def grp(k,total,empty):
        return f'<section class="group"><h3><bdi>{k}</bdi></h3><div class="readouts">{tile("gross",total)}{tile("empty",empty)}</div><p class="net">{e("net")}: <bdi>_____ g</bdi></p></section>'
    formula='<div class="formula">'+tile('gross',245)+'<div class="op">−</div>'+tile('empty',75)+'<div class="op">=</div>'+tile('net',170)+'</div>'
    # The net tile shows the contents alone, not a further empty tub.
    formula=formula.replace(scale(False)+f'<p>{e("net")}</p>',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 25" aria-hidden="true"><path d="m5 19 6-9 6 4 5-7 9 12Z" fill="#ccc" stroke="#222" stroke-width="1"/></svg><p>{e("net")}</p>')
    p=P/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p>{e('intro')}</p><h2 class="heading">{e('example')}</h2>{formula}
<h2 class="heading">{e('compare')}</h2><div class="groups">{grp('A',450,120)}{grp('B',420,80)}</div>
<p class="note">{e('question')}</p><p class="key">{e('key')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
