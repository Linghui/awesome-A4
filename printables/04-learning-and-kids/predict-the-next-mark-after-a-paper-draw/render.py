from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}.panels{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:5mm 0;direction:ltr}figure{border:.25mm solid #777;border-radius:2mm;padding:2mm 1mm;text-align:center;min-width:0}figcaption{font-size:10.5pt}svg{display:block;margin:auto;max-width:100%}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.51 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
def pool(idx,c,t):
 s=[f'<text x="39" y="8" font-family="Arial" font-size="5.1" text-anchor="middle">{idx}</text>']
 for i in range(c+t):
  x=39+(i-(c+t-1)/2)*13
  if i<c:s.append(f'<circle cx="{x}" cy="22" r="4.25" fill="white" stroke="#252525" stroke-width=".8"/>')
  else:s.append(f'<path d="M{x} 17.05l4.7 8.2h-9.4Z" fill="#303030"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" width="78mm" height="31mm" viewBox="0 0 78 31" aria-hidden="true">'+''.join(s)+'</svg>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 fig=''.join(f'<figure>{pool(i,c,2)}<figcaption dir="{d}">{e(k)}</figcaption></figure>' for i,c,k in [('A',3,'returned'),('B',2,'held')])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('setup')}</p><div class="panels">{fig}</div><p>{e('ask')}</p><section><p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
