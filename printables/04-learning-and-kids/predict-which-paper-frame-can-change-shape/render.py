from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:16mm 15mm}h1,figure,p{margin:0}h1{font-size:21pt;line-height:1.16}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}.panels{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:5mm 0;direction:ltr}figure{border:.25mm solid #777;border-radius:2mm;padding:1mm;text-align:center;min-width:0}figcaption{font-size:9.5pt;min-height:11mm}svg{max-width:100%;display:block;margin:auto}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
def diagram(idx):
 # All members have length 5. Tilted side is the 3–4–5 diagonal.
 pts=[(6,42),(31,42),(46,22),(21,22)] if idx=='B' else [(6,42),(31,42),(31,17),(6,17)]
 lines=' '.join(f'{x},{y}' for x,y in pts+[pts[0]])
 brace='<path d="M6 42L31 17" stroke="#333" stroke-width="1.4" stroke-dasharray="2.4 1"/>' if idx=='C' else ''
 joints=''.join(f'<circle cx="{x}" cy="{y}" r="1.65" fill="#fff" stroke="#333" stroke-width=".65"/>' for x,y in pts)
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="52mm" height="53mm" viewBox="0 0 52 53" aria-hidden="true"><text x="26" y="8" text-anchor="middle" font-size="5" font-family="Arial">{idx}</text><polyline points="{lines}" fill="none" stroke="#333" stroke-width="1.35"/>{brace}{joints}</svg>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 figs=''.join(f'<figure>{diagram(i)}<figcaption dir="{d}">{e(k)}</figcaption></figure>' for i,k in zip('ABC',('square','tilted','brace')))
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('read')}</p><div class="panels">{figs}</div><p>{e('ask')}</p><section><p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
