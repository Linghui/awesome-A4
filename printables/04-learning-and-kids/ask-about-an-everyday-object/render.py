from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
icon='''<svg viewBox="0 0 45 40" role="presentation" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width="1.3" stroke-linejoin="round"><ellipse cx="22.5" cy="9" rx="16" ry="4.5"/><path d="M6.5 9v5c0 2.5 7 4.5 16 4.5s16-2 16-4.5V9M8 17v14c0 2.5 6.5 4.5 14.5 4.5S37 33.5 37 31V17"/></g></svg>'''
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.25}h2{font-size:12.5pt}.summary{font-size:13pt}.spec,footer{font-size:9pt}header{padding-bottom:2mm;border-bottom:.38mm solid #333;margin-bottom:3mm}.privacy{padding:1.5mm 2mm;margin:2mm 0;border-inline-start:.65mm solid #555}.prompts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4mm;margin:3mm 0}.prompts section{border:.26mm solid #555;padding:2mm 3mm}.echo{margin:3mm 0}.notes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4mm;margin:2mm 0 3.5mm}.frame{border:.27mm solid #555;height:39mm;padding:2mm 3mm;font-size:10pt}.sample{border-top:.34mm solid #444;padding:2.5mm 0;margin-top:4mm}.sample svg{display:block;width:20mm;height:18mm;float:inline-end;margin:0 2mm 1mm 2mm}.sample p+p{margin-top:1mm}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p>{t['start']}</p><p class="privacy">{t['privacy']}</p>
<div class="prompts"><section><h2>{t['q1']}</h2><p>{t['a1']}</p></section><section><h2>{t['q2']}</h2><p>{t['a2']}</p></section></div>
<section class="echo"><h2>{t['echo']}</h2><p>{t['echoHelp']}</p></section>
<div class="notes"><div class="frame">{t['fact']}</div><div class="frame">{t['memory']}</div></div>
<section class="sample">{icon}<h2>{t['sample']}</h2><p>{t['ask']}</p><p>{t['factEx']}</p><p>{t['memEx']}</p><p>{t['echoEx']}</p></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
