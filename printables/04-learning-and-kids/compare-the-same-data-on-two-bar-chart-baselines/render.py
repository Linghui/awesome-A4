from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm 15mm}h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.16}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.5pt}.charts{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:4mm auto;direction:ltr}figure{border:.25mm solid #777;border-radius:2mm;padding:2mm;text-align:center;min-width:0}figcaption{font-size:9.3pt;min-height:9mm}figcaption:first-line{font-weight:500}svg{max-width:100%;display:block;margin:auto}p+p{margin-top:2mm}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] figcaption:first-line{font-weight:400}"""
def chart(low,l):
 def n(v):
  return str(v).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(v)
 x,y,d=11,74,5.5
 z=[]
 for v in range(low,11):
  h=y-(v-low)*d
  if v>low:z.append(f'<path d="M{x} {h}H68" stroke="#bbb" stroke-width=".22"/>')
  z.append(f'<text x="8.4" y="{h+1.1}" text-anchor="end">{n(v)}</text>')
 for k,v in enumerate((9,10)):
  x0=20+25*k; top=y-(v-low)*d
  z.append(f'<rect x="{x0}" y="{top}" width="12" height="{y-top}" fill="#ddd" stroke="#333" stroke-width=".45"/><text x="{x0+6}" y="{top-1.1}" text-anchor="middle">{n(v)}</text><text x="{x0+6}" y="81" text-anchor="middle">{"AB"[k]}</text>')
 z.append(f'<path d="M{x} {y-(10-low)*d}V{y}H68" fill="none" stroke="#333" stroke-width=".5"/>')
 return '<svg xmlns="http://www.w3.org/2000/svg" width="71mm" height="84mm" viewBox="0 0 71 84" direction="ltr" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="3.8" aria-hidden="true">'+''.join(z)+'</svg>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k): return escape(t[k])
 figs=''.join(f'<figure><figcaption dir="{d}">{e(k)} · {e("unit")}</figcaption>{chart(n,l)}</figure>' for k,n in [('zero',0),('misleading',8)])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('read')}</p><div class="charts">{figs}</div><p>{e('compare')}</p><section><p>{e('check')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
