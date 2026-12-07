from pathlib import Path
from html import escape
import json

R = Path(__file__).resolve().parent
CSS = """@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:12pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:4mm;margin-bottom:5mm}header p{margin-top:1mm}.small,footer{font-size:9.7pt}.diagram{margin:8mm 0;font-size:12.5pt;font-weight:600;text-align:center}.label{border:.25mm dashed #555;padding:5mm 2mm;margin:2mm 0}.stack{border:.35mm solid #111;padding:3.7mm 1mm}.glaze{border-top:.85mm double;border-bottom:.85mm double}.glaze span{background:#fff;padding:0 2mm}.cards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0 7mm}.cards div{border:.32mm dashed;padding:5mm 1mm;text-align:center}.answer{border-top:.25mm dotted;padding-top:2mm}footer{margin-top:5mm}.rtl{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:'Noto Sans CJK SC',Arial,sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] .diagram{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
    lang=f.stem
    t=json.loads(f.read_text())
    def e(key): return escape(t[key])
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang)
    d='rtl' if lang=='ar' else 'ltr'
    out=R/'editions'/lang
    out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f"""<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('set')}</p><div class="diagram"><p class="small">{e('left')}</p><p class="label">{e('above')}</p><p class="stack glaze"><span>{e('glaze')}</span></p><p class="label">{e('below')}</p><p class="stack">{e('body')}</p></div>
<p>{e('task')}</p><div class="cards"><div>{e('one')}</div><div>{e('two')}</div></div><p class="answer">{e('check')}</p><footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>""", encoding='utf-8')
