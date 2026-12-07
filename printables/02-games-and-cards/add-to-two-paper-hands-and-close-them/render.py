from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.2pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.board{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:5mm 0}.player{border:.28mm solid #666;padding:2mm 3mm}.player>p,.hand{font-size:10.5pt;text-align:center}.hand{margin:2mm 0}.numbers{display:grid;grid-template-columns:repeat(5,1fr);direction:ltr;text-align:center;gap:.8mm}.numbers b{display:grid;height:14mm;place-items:center;border:.25mm solid #444;font:13pt Arial,sans-serif}.numbers .closed{border:.58mm double #444}.line{margin:2.8mm 0}.sample{border:.25mm solid #777;padding:2mm;margin:3mm 0}.rtl{font:10.7pt/1.54 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    seq=''.join(f'<b class="{"closed" if x==0 else "open"}">{x}</b>' for x in range(5))
    def track(i):return f'<p class="hand">{e("hand"+str(i))}</p><div class="numbers">{seq}</div>'
    def player(i):return f'<div class="player"><p>{e("side"+i)}</p>{track(1)}{track(2)}</div>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('setup')}</p><div class="board">{player('A')}{player('B')}</div>
<p class="line">{e('move')}</p><p class="line">{e('threshold')}</p><p class="line">{e('end')}</p><p class="small sample">{e('example')}</p>
<footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
