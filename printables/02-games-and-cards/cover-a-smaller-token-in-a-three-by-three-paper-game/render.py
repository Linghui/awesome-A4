from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10.6pt/1.39 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,figure,p{margin:0}h1{font-size:20pt;line-height:1.15}h2{font-size:10.8pt}header{margin-bottom:3mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:.8mm}.spec,footer{font-size:9.4pt}p+p{margin-top:1.5mm}figure{text-align:center;margin:2mm auto}.example{display:flex;align-items:center;gap:3mm;margin:2.5mm 0;padding:1mm 3mm;border:.25mm solid #777}.example svg{flex:none}.rtl{font:10.6pt/1.48 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}"""
def svg(w,h,out):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true">{out}</svg>'
def board():
 return svg(79,79,''.join(f'<path d="M1 {p}H78 M{p} 1V78" stroke="#373737" stroke-width=".38"/>' for p in (1,26.67,52.33,78)))
def shape(x,y,r,tri,cut):
 outline=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#333" stroke-width=".34"'+(' stroke-dasharray="1.6 1"' if cut else '')+'/>'
 a=r*.48
 icon=f'<path d="M{x} {y-a}L{x+a} {y+a*.8}H{x-a}Z" fill="#202020"/>' if tri else f'<circle cx="{x}" cy="{y}" r="{a}" fill="none" stroke="#222" stroke-width="1.15"/>'
 return outline+icon
def cuts():
 return svg(157,24,''.join(shape(9+i*19.5,12,6.6 if i%4<2 else 9,i>=4,True) for i in range(8)))
def example():
 return svg(38,17,shape(7,8.5,5.4,False,False)+'<path d="M16 8h5m-1.7-1.7L21 8l-1.7 1.7" stroke="#333" stroke-width=".55" fill="none"/>'+shape(30,8.5,7,True,False))
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('setup')}</p>{f'<figure dir="ltr">{board()}</figure>'}<p>{e('turn')}</p><p>{e('end')}</p><div class="example">{example()}<p>{e('example')}</p></div><h2>{e('cuts')}</h2><figure dir="ltr">{cuts()}</figure><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
