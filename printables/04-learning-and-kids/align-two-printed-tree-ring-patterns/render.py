from pathlib import Path
from html import escape
import re,json
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:12pt/1.48 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.12}header{border-bottom:.25mm solid;margin-bottom:4mm;padding-bottom:3mm}header p{margin-top:1mm}.small,footer{font-size:10pt}.rule{margin-bottom:3mm}.drawing{margin:4mm 0 8mm}.drawing svg{display:block;max-width:100%;height:auto;margin-inline:auto}.title{margin-bottom:1mm}.section+.section{margin-top:4mm}.sets{margin:6mm 0 4mm;display:grid;grid-template-columns:118mm 1fr;gap:4mm;direction:ltr}.section{border-bottom:.2mm solid #aaa;padding-bottom:2mm}.sets .section{border:0;margin:0}.guide{margin-top:3mm;padding-top:3mm;border-top:.25mm solid #333}.rtl{font:11.4pt/1.56 'Noto Sans Arabic',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
def strip(widths,main=False):
    u=16;xmax=len(widths)*u;y=6 if main else 1;h=18;w=xmax+2
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {y+h+1}" width="{w}mm" height="{y+h+1}mm" direction="ltr" font-family="Arial" font-size="3.5">']
    out.append(f'<rect x="1" y="{y}" width="{xmax}" height="{h}" fill="none" stroke="#333" stroke-width=".38"'+('' if main else ' stroke-dasharray="1.55 1"')+'/>')
    for i,v in enumerate(widths):
        x=1+i*u;c=x+u/2
        if i:out.append(f'<path d="M{x} {y}v{h}" stroke="#888" stroke-width=".2"/>')
        if main:out.append(f'<text x="{c}" y="4" text-anchor="middle">{i+1}</text>')
        out.append(f'<rect x="{c-v}" y="{y+3}" width="{2*v}" height="8" fill="#e2e2e2" stroke="#333" stroke-width=".35"/><text x="{c}" y="{y+15.5}" text-anchor="middle">{v}</text>')
    return ''.join(out)+'</svg>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):
        s=escape(t[k]);return re.sub(r'[A-C]',lambda m:f'<bdi>{m.group()}</bdi>',s) if l=='ar' and k in ('setup','move','key') else s
    def label(k,arr,main=False):return f'<div class="section" dir="{d}"><p class="title"><bdi>{k.upper()}</bdi> · {e(k)}</p>{strip(arr,main)}</div>'
    a=label('a',[2,5,1,4,2,3,5,2,4,1],True)
    bc=label('b',[4,2,3,5,2,4])+label('c',[2])
    out=P/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(f'''<!doctype html><html lang="{tag}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('setup')}</p><p class="rule">{e('move')}</p><p class="small">{e('unit')}</p>
<div class="drawing">{a}<div class="sets">{bc}</div></div><p class="guide">{e('key')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
