"""Generate one editable black-and-white A4 teaching board per language."""
import json, re
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parent
SYMBOLS={'A':'<circle r="4" fill="black"/>','B':'<path d="M0 -4.6L4.7 3.6H-4.7Z" fill="none" stroke="black" stroke-width="1.05"/>'}
def svg(w,h,s):
    return f'<svg aria-hidden="true" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" xmlns="http://www.w3.org/2000/svg" direction="ltr">{s}</svg>'
def cell(x,y,v,sz=1):
    return f'<g transform="translate({x} {y}) scale({sz})">{SYMBOLS[v]}</g>'
def board():
    import math
    pts=[(46,45)]+[(round(46+35*math.sin(k*math.pi/4),2),round(45-35*math.cos(k*math.pi/4),2)) for k in range(8)]
    edges=[(0,i) for i in range(1,9)]+[(i,1 if i==8 else i+1) for i in range(1,9)]
    s=''.join(f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}" stroke="#333" stroke-width=".55"/>' for i,j in edges)
    for i,(x,y) in enumerate(pts):
        s+=f'<circle cx="{x}" cy="{y}" r="6" fill="white" stroke="#333" stroke-width=".55"/><text x="{x}" y="{y+1.8}" text-anchor="middle" fill="#171717" font-size="4.9">{i}</text>'
    return svg(92,90,s)
def tokens():
    s=''
    for i in range(8):
        x=1+i*22; v='A' if i<4 else 'B'
        s+=f'<rect x="{x}" y="1" width="19" height="19" fill="white" stroke="#555" stroke-width=".45" stroke-dasharray="1.5 1"/>'+cell(x+9.5,9.7,v)
        s+=f'<text x="{x+9.5}" y="16.6" text-anchor="middle" fill="#171717" font-size="3.7">{v}</text>'
    return svg(175,21,s)
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11.4pt/1.32 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif;color:#171717}
main{width:210mm;padding:11mm 13mm}h1,h2,p,figure{margin:0}h1{font-size:19pt;line-height:1.17}h2{font-size:12pt;line-height:1.18;margin-bottom:.7mm}
header,.ending{border-bottom:.26mm solid #666;padding-bottom:2mm;margin-bottom:2.4mm}.small,footer{font-size:9pt}.summary{margin:1mm 0}
.split{display:grid;grid-template-columns:1fr 1.05fr;gap:3mm;margin:2mm 0}.rules{display:grid;gap:2mm;align-content:start}.box{border:.26mm solid #999;padding:2mm}
svg{display:block;max-width:100%;margin:auto}.example{margin:2mm 0}.cut{margin:2mm 0 1mm}footer{border-top:.26mm solid #777;padding-top:1.5mm;margin-top:2mm}
.rtl{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;font-size:11.1pt;line-height:1.37}bdi{unicode-bidi:isolate}"""
for f in (ROOT/'translations').glob('*.json'):
    lang=f.stem;t=json.loads(f.read_text());direction='rtl' if lang=='ar' else 'ltr'
    edition=ROOT/'editions'/lang;edition.mkdir(parents=True,exist_ok=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang)
    def k(id):
        v=escape(t[id])
        if lang=='ar':
            v=re.sub(r'(?:[AB] )?[0-9]→[0-9]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',v)
        return v
    def rule(head,body,cls='box'):
        return f'<section class="{cls}"><h2>{k(head)}</h2><p>{k(body)}</p></section>'
    doc=f'''<!doctype html><html lang="{loc}" dir="{direction}"><meta charset="utf-8"><title>{k('title')}</title><style>{CSS}</style><main class="{direction}">
<header><h1>{k('title')}</h1><p class="summary">{k('summary')}</p><p class="small">{k('instructions')}</p></header>
{rule('setuphead','setup','setup')}<div class="split"><figure>{board()}</figure><div class="rules">{rule('movehead','move')}{rule('takehead','take')}</div></div>
{rule('examplehead','example','example')}{rule('endhead','end','ending')}<p class="small cut">{k('cut')}</p>{tokens()}<footer>{k('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
    (edition/'source.html').write_text(doc,encoding='utf-8')
