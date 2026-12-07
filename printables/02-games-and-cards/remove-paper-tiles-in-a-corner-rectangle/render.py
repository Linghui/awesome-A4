from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:10.5pt/1.31 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 14mm}h1,p,figure{margin:0}h1{font-size:21pt;line-height:1.13}header{border-bottom:.25mm solid #777;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.9mm}.small,footer{font-size:9.1pt}.line{margin:1.7mm 0}.board svg{display:block;margin:1mm auto}.sample{border:.25mm solid #777;padding:1.5mm 2mm;margin:2mm 0 3mm}.tiles{direction:ltr;display:grid;grid-template-columns:repeat(6,21mm);margin:1mm auto;justify-content:center}.tile{height:21mm;border-right:.25mm dashed #444;border-bottom:.25mm dashed #444;position:relative}.tile:nth-child(-n+6){border-top:.25mm dashed #444}.tile:nth-child(6n+1){border-left:.25mm dashed #444}.tile:after{content:'';width:7mm;height:7mm;border:.25mm solid #555;border-radius:100%;position:absolute;left:7mm;top:7mm}.rtl{font:10.5pt/1.53 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:2mm}"""
def board():
    def lab(x,y,t):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-size="4.9">{t}</text>'
    s=''
    for c in range(4):s+=lab(25+24*c,8,chr(65+c))
    for r in range(3):
        s+=lab(7,26+24*r,r+1)
        for c in range(4):
            x=13+24*c;y=12+24*r
            s+=f'<rect x="{x}" y="{y}" width="24" height="24" fill="white" stroke="#333" stroke-width=".42"/>'
            if c==0 and r==0:
                s+=f'<path d="M{x+9} {y+12}v-2a3 3 0 0 1 6 0v2m-8 0h10v7h-10Z" fill="none" stroke="#111" stroke-width=".85"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="112mm" height="86mm" viewBox="0 0 112 86" direction="ltr" aria-hidden="true">{s}</svg>'
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p class="line">{e('setup')}</p><figure class="board">{board()}</figure>
<p class="line">{e('move')}</p><p class="line">{e('end')}</p><p class="small sample">{e('example')}</p>
<p class="small">{e('cut')}</p><div class="tiles" aria-hidden="true">{'<div class="tile"></div>'*11}</div><footer>{e('credit')}<br><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>''',encoding='utf-8')
