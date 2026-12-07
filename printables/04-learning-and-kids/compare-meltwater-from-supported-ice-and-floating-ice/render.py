from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def cup(floating):
 x,y=(28,29) if floating else (28,2)
 extras='' if floating else '<path d="M15 20H35 M40 20H61 M18 20L13 27 M58 20L64 27 M37.5 21V29 M35.5 27L37.5 29L39.5 27" fill="none" stroke="#333" stroke-width=".6" stroke-linecap="round"/>'
 lines='<path d="M8 24L12 62H62L66 24" fill="none" stroke="#151515" stroke-width=".75" stroke-linecap="round" stroke-linejoin="round"/><path d="M9 31H65" stroke="#444" stroke-width=".5" stroke-dasharray="2.1 1.5"/>'
 ice=f'<rect x="{x}" y="{y}" width="18" height="18" fill="#fff" stroke="#222" stroke-width=".66"/><path d="M{x+3} {y+15}L{x+15} {y+3} M{x+9} {y+15}L{x+15} {y+9}" fill="none" stroke="#555" stroke-width=".36"/>'
 if floating: lines='<path d="M8 24L12 62H62L66 24" fill="none" stroke="#151515" stroke-width=".75" stroke-linecap="round" stroke-linejoin="round"/><path d="M9 31H27 M47 31H65" stroke="#444" stroke-width=".5" stroke-dasharray="2.1 1.5"/>'
 return f'<svg width="74mm" height="66mm" viewBox="0 0 74 66" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{lines}{ice}{extras}</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.6pt/1.33 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.65mm}header{border-bottom:.26mm solid #777; padding-bottom:2.2mm;margin-bottom:2.5mm}.sub{margin:1mm 0}.small,footer{font-size:9.3pt}.rules,.cups{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2.4mm 0}.rules section,.cups figure{border:.24mm solid #777;padding:2.4mm}.cups figcaption{text-align:center;font-weight:bold;font-size:11.5pt}.cups svg{display:block;max-width:100%;margin:auto}.level{text-align:center}.level i{display:inline-block;border-top:.4mm dashed #555;width:13mm;margin-inline-end:2mm;vertical-align:middle}.answer{margin:3mm 0 1.6mm}.note{border-inline-start:.6mm solid #666;padding-inline:2mm}footer{border-top:.24mm solid #777;margin-top:2mm;padding-top:.8mm}.rtl{font:10.6pt/1.39 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] .cups figcaption{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def plot(letter,k):
  return f'<figure><figcaption><bdi>{letter}</bdi> · {e(k)}</figcaption>{cup(letter=="A")}</figure>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{locale}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}</div>
<div class="cups">{plot('A','float')}{plot('B','support')}</div><p class="level small"><i></i>{e('level')}</p>
<div class="answer">{sect('check','answer')}</div><p class="note small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
