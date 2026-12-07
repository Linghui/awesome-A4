from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.46 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.1}header{border-bottom:.25mm solid #333;padding-bottom:3mm;margin-bottom:3mm}header p,.rule{margin-top:1.3mm}.small,footer,figcaption{font-size:10pt}.example{margin:3mm 0;border:.3mm solid #444;border-radius:2mm;padding:3mm}.scores{display:flex;justify-content:center;gap:4mm;margin-top:3mm}.scores span{border:.25mm solid #555;border-radius:2mm;padding:1.5mm 3mm;text-align:center}.sets{direction:ltr;display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:5mm 0 2mm}.set{text-align:center}.tiles{margin-top:1mm;display:grid;grid-template-columns:repeat(4,1fr);border-top:.25mm dashed #444;border-left:.25mm dashed #444}.digit{height:31mm;display:grid;place-items:center;border-right:.25mm dashed #444;border-bottom:.25mm dashed #444;font:700 24pt Arial,sans-serif}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm;border-top:.25mm solid #777;padding-top:2mm}"""
digits=''.join(f'<span class="digit">{n}</span>' for n in range(1,5))
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k]);return re.sub(r'(?<!\d)(?:[1-4] ){2}[1-4](?!\d)',lambda m:f'<bdi dir="ltr">{m.group()}</bdi>',s) if k=='example' and l=='ar' else s
    def set_(k):return f'<figure class="set"><figcaption dir="{d}">{e(k)}</figcaption><div class="tiles">{digits}</div></figure>'
    o=P/'editions'/l/'source.html';o.parent.mkdir(parents=True,exist_ok=True)
    o.write_text(f'''<!doctype html><html lang="{tag}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('setup')}</p><p class="rule">{e('feedback')}</p>
<div class="example"><p>{e('example')}</p><div class="scores"><span>{e('right')}: 1</span><span>{e('elsewhere')}: 1</span></div></div>
<p>{e('end')}</p><div class="sets">{set_('secret')}{set_('guess')}</div><p class="small">{e('nocut')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
