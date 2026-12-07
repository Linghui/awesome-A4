import json,re
from pathlib import Path
from html import escape
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:22pt;line-height:1.1}header{margin-bottom:3mm;border-bottom:.25mm solid;padding-bottom:3mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.heads,.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}.heads{gap:2mm;margin:5mm 0 4mm}.label{text-align:center;border:.35mm solid #333;border-radius:2mm;padding:2.5mm 1mm}.cards{border-top:.25mm dashed #555;border-inline-start:.25mm dashed #555}.card{min-height:43mm;padding:3mm;border-bottom:.25mm dashed #555;border-inline-end:.25mm dashed #555}.badge{display:inline-grid;place-items:center;width:6mm;height:6mm;border:.3mm solid #111;border-radius:50%;margin-bottom:1mm;font:700 11pt Arial,sans-serif}.key{border-top:.25mm solid #555;margin-top:4mm;padding-top:2mm}footer{margin-top:3mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.53}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k])
        return re.sub(r'[A-F]',lambda m:f'<bdi>{m.group()}</bdi>',s) if l=='ar' and k in ('setup','key') else s
    h=''.join(f'<p class="label">{e(k)}</p>' for k in ('igneous','sedimentary','metamorphic'))
    cards=''.join(f'<div class="card"><bdi class="badge">{k.upper()}</bdi><p>{e(k)}</p></div>' for k in 'abcdef')
    out=P/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p>{e('setup')}</p><div class="heads">{h}</div><div class="cards">{cards}</div><p class="key small">{e('key')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
