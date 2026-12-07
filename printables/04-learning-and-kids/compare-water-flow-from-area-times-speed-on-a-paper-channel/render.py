from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.4 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p{margin:0}h1{font-size:21pt;line-height:1.14}header{border-bottom:.25mm solid;padding-bottom:2mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.3pt}.cards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:5mm 0;align-items:stretch}.card{border:.25mm solid #555;padding:3mm;text-align:center}.card svg{display:block;max-width:100%;height:auto;margin:1mm auto}.calc,.guess,.check{margin:3mm 0}.check{border-top:.25mm dashed;padding-top:2.5mm}.rtl{font:11pt/1.6 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
def shape(id,w,d):
    w,d=w*20,d*20
    x=6;y=19
    path=[]
    for offs in range(3,int(w),3):
        a=min(d,w-offs)
        path.append(f"M{x+offs} {y+d}l{a} {-a}")
    for offs in range(3,int(d),3):
        a=min(d-offs,w)
        path.append(f"M{x} {y+d-offs}l{a} {-a}")
    return f'''<svg width="76mm" height="36mm" viewBox="0 0 76 36" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" direction="ltr">
<text x="1" y="10" font-size="6" font-family="Arial">{id}</text>
<rect x="{x}" y="{y}" width="{w}" height="{d}" fill="white" stroke="#111" stroke-width=".50"/><path d="{' '.join(path)}" stroke="#777" stroke-width=".30"/>
</svg>'''
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr'
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def card(id,w,deep,speed):
        def fmt(s):return s.replace(".",",") if l in {"fr","es","pt"} else s
        return f"""<div class="card">{shape(id,int(w),float(deep))}
<p>{e('width')} <bdi>{w} m</bdi> · {e('depth')} <bdi>{fmt(deep)} m</bdi></p>
<p>{e('speed')} <bdi>{fmt(speed)} m/s</bdi></p></div>"""
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('look')}</p><div class="cards">{card('A','2','0.50','0.40')}{card('B','3','0.25','0.60')}</div>
<p class="guess">{e('guess')}</p><p class="calc">{e('make')}</p>
<p class="check" dir="ltr"><bdi>{e('check')}</bdi></p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · USGS · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
