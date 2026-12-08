from html import escape
from pathlib import Path
import json
R=Path(__file__).resolve().parent
CARDS=R.name.startswith('win-a-round')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;font:11pt/1.34 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.13}header{border-bottom:.27mm solid #555;padding-bottom:2mm;margin-bottom:2.5mm}header p{margin-top:1mm}h2{font-size:11pt;margin-top:2.2mm}.spec,footer{font-size:9pt}.example{padding:2mm 3mm 2.6mm;border:.24mm solid #777;margin-top:2.5mm}.example h2{margin-top:0}.tiles{margin:2mm auto;display:grid;direction:ltr;justify-content:center}.cards{grid-template-columns:repeat(5,32mm)}.tokens{grid-template-columns:repeat(7,22mm)}.tile{height:25mm;border:.24mm dashed #444;border-right:0;display:grid;place-items:center}.cards .tile{height:27mm;grid-template-rows:1fr 10mm}.cards .tile:nth-child(5n),.tokens .tile:last-child{border-right:.24mm dashed #444}.cards .tile:nth-child(n+6){border-top:0}.tile strong{font:700 26pt/1 Arial,'Noto Sans Arabic',sans-serif}.tile svg{margin-bottom:1mm}.rtl{font:10.5pt/1.51 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2.5mm}"""
def symbol(i,large=False):
    art=['<circle cx="8" cy="8" r="4.0"/>','<path d="M8 3 L13 12 H3 Z"/>','<path d="M8 2.5 L13.5 8 L8 13.5 L2.5 8 Z"/>'][i]
    size='13mm' if large else '9mm'
    return f'<svg width="{size}" height="{size}" viewBox="0 0 16 16" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g fill="none" stroke="#161616" stroke-width=".75" stroke-linejoin="round">{art}</g></svg>'
def grid(lang):
    if not CARDS: return '<div class="tiles tokens" dir="ltr">'+('<div class="tile">'+symbol(0,True)+'</div>')*7+'</div>'
    digs='١٢٣٤٥' if lang=='ar' else '12345'
    return '<div class="tiles cards" dir="ltr">'+''.join(f'<div class="tile"><strong>{d}</strong>{symbol(i)}</div>' for i in range(3) for d in digs)+'</div>'
for f in sorted((R/'translations').glob('*.json')):
    lang=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang);direction='rtl' if lang=='ar' else 'ltr'
    t=json.loads(f.read_text(encoding='utf8'))
    def e(k):return escape(t[k])
    def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
    p=R/'editions'/lang;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{direction}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{direction}">
    <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
    {block('setup')}{block('play')}{block('end')}<section class="example">{block('example')}</section>{block('replay')}
    <h2>{e('cut')}</h2>{grid(lang)}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
    </main></html>''',encoding='utf8')
