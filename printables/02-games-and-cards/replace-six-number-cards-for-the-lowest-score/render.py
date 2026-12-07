from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:10.65pt/1.32 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:12mm 14mm}h1,p{margin:0}h1{font-size:21pt;line-height:1.13}header{border-bottom:.25mm solid;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.8mm}.small,footer{font-size:9.5pt}.line{margin:.4mm 0 2.2mm}.example{border:.25mm solid #777;padding:1.8mm;margin:2mm 0 3mm}.deck{display:grid;grid-template-columns:repeat(6,1fr);direction:ltr;margin-top:1mm}.tile{height:23mm;border-right:.25mm dashed #444;border-bottom:.25mm dashed #444;position:relative;display:grid;place-items:center;font-family:Arial,sans-serif}.tile:nth-child(-n+6){border-top:.25mm dashed #444}.tile:nth-child(6n+1){border-left:.25mm dashed #444}.big{font-size:26pt}.corner{font-size:9pt;position:absolute;top:1mm;left:1.6mm}.opposite{inset:auto 1.6mm 1mm auto;transform:rotate(180deg)}.rtl{font:10.4pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text()); d='rtl' if l=='ar' else 'ltr'; loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    tiles=''.join(f'<div class="tile"><span class="big">{v}</span></div>' for _ in range(4) for v in range(6))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p class="line">{e('setup')}</p><p class="line">{e('turn')}</p><p class="line">{e('end')}</p><p class="small example">{e('example')}</p>
<p class="small">{e('cut')}</p><div class="deck" dir="ltr">{tiles}</div>
<footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
