from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.43 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.15}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1mm}.small,footer{font-size:9.5pt}.sheet{margin:4mm 0;text-align:center}.sheet svg{display:block;margin:auto}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:1mm 0 4mm;align-items:end;text-align:center}.row svg{display:block;margin:auto}.line{margin:2.6mm 0}.key{border-top:.25mm dashed #888;padding-top:2mm;margin:3mm 0}.rtl{font:10.7pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
UNIT=7
def grid(w,h,damage=False):
    lines=''.join(f'M{x*UNIT+2} 2v{h*UNIT}' for x in range(1,w))+''.join(f'M2 {y*UNIT+2}h{w*UNIT}' for y in range(1,h))
    box=f'<rect x="2" y="2" width="{w*UNIT}" height="{h*UNIT}" fill="white" stroke="#333" stroke-width=".55"{"" if damage else " stroke-dasharray=\"2 1.1\""} />'
    slashes=''
    if damage:
        # Only the middle 4 × 2 cells are damaged, so the printed scale still
        # allows placing a 6 × 4 patch while seeing the original grid edges.
        for i in range(1,5):
            for j in range(1,3):
                x=2+i*UNIT;y=2+j*UNIT
                slashes+=f'<path d="M{x+1} {y+6}l5 -5m-2 5 2 -2m-5 0 2 -2" fill="none" stroke="#555" stroke-width=".36"/>'
    W=w*UNIT+4;H=h*UNIT+4
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}" aria-hidden="true">{box}<path d="{lines}" stroke="#999" stroke-width=".29"/>{slashes}</svg>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def opt(label,w,h):return f'<figure><figcaption><bdi>{label} · {w} × {h}</bdi></figcaption>{grid(w,h)}</figure>'
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('intro')}</p><figure class="sheet"><figcaption>{e('label')}</figcaption>{grid(8,6,True)}</figure><p class="line">{e('task')}</p>
<p class="small">{e('cut')}</p><div class="row">{opt('A',5,4)}{opt('B',6,4)}{opt('C',6,3)}</div>
<p class="line">{e('change')}</p><p class="key">{e('answer')}</p><p class="small">{e('note')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
