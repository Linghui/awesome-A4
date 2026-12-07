from pathlib import Path
from html import escape
import json
R=Path(__file__).parent
def doc(k):
 g=['<circle cx="14" cy="17" r="4.4"/>','<rect x="9.4" y="12.4" width="9.2" height="9.2"/>','<path d="M14 11.4L19.5 22H8.5Z"/>'][k]
 return f'<svg viewBox="0 0 28 33" width="24mm" height="28.3mm" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width=".65" stroke-linejoin="round"><path d="M3 1.5H19L25 8V31.5H3Z M19 1.5V8H25"/>{g}</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.31 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.65mm}header{border-bottom:.29mm solid #444;padding-bottom:2mm;margin-bottom:3mm}.subtitle{margin:1mm 0}.small,footer{font-size:9.5pt}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.rules section{border:.24mm solid #777;padding:2.2mm}.line,.legend{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;gap:2mm;margin:2mm 0}.line svg,.legend svg{display:block;margin:auto}.legend figcaption{font-weight:bold;font-size:9pt}.legend svg{width:15mm;height:18mm}.rows{border-top:.25mm solid #777;margin-top:2mm}.kit{display:grid;grid-template-columns:34mm 1fr;align-items:center;gap:2mm;border-bottom:.25mm solid #777;padding:1.5mm 0}.kit span{font-size:11pt;font-weight:700}.kit .line{margin:0}.kit svg{width:19mm;height:22mm}.kit.reserve .line{display:flex;justify-content:flex-start;margin-inline-start:11mm}.answer{margin:3mm 0 1mm}.transfer{border-left:.7mm solid #444;padding-inline:2mm;margin-top:2mm}footer{border-top:.23mm solid #666;margin-top:2mm;padding-top:.8mm}.rtl{font:10.5pt/1.39 'Noto Sans Arabic','Noto Sans',sans-serif}html[dir=rtl] .transfer{border-left:0;border-right:.7mm solid #444}html[lang=zh-Hans] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] figcaption{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 def e(k):return escape(t[k])
 def section(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def kit(i,seq):
  label=e('spare') if i==0 else e('kit')+' <bdi>'+str(i)+'</bdi>'
  cl='kit reserve' if i==0 else 'kit'
  return f'<div class="{cl}"><span>{label}</span><div class="line">'+''.join(doc(k) for k in seq)+'</div></div>'
 legend=''.join(f'<figure>{doc(i)}<figcaption>{e("legend"+str(i))}</figcaption></figure>' for i in range(3))
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="subtitle">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{section('s1','p1')}{section('s2','p2')}{section('s3','p3')}</div><div class="legend">{legend}</div>
<div class="rows">{kit(1,[0,1,2])}{kit(2,[0,1,1])}{kit(3,[0,1,2])}{kit(0,[2])}</div>
<div class="answer">{section('ans','answer')}</div><p class="transfer">{e('transfer')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
