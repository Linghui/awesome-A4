import json
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
points=(2,5,1,4,3)
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.5pt/1.27 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:12mm 14mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.13}h2{font-size:12pt}.sub{margin:1mm 0}.tiny{font-size:8.6pt}.sep{padding-bottom:2.2mm;border-bottom:.3mm solid #666;margin-bottom:2.6mm}.section{margin-top:2.6mm}.rules{display:grid;grid-template-columns:1.35fr 1fr;gap:3mm;margin-top:3mm}.card{border:.25mm solid #aaa;padding:2.3mm}.row{margin:1.8mm auto 2mm;display:grid;grid-template-columns:repeat(5,1fr);max-width:155mm;gap:2mm}.point{border:.3mm solid #444;text-align:center;padding:.9mm}.point small{display:block;color:#333;font-size:8.6pt}.point b{font-size:15pt}svg{display:block;max-width:100%;margin:auto}footer{border-top:.25mm solid #999;margin-top:2.8mm;padding-top:1.6mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
def rect(x,y):
 return f'<rect x="{x}" y="{y}" width="32" height="34" fill="none" stroke="#555" stroke-width=".43" stroke-dasharray="1.8 1.05"/>'
def card(x,y,team,n):
 icon=(f'<circle cx="{x+5.6}" cy="{y+6}" r="1.65"/>' if team=='a' else f'<rect x="{x+4}" y="{y+4.4}" width="3.2" height="3.2" fill="none" stroke="#161616" stroke-width=".55"/>')
 return f'<g data-team="{team}" data-n="{n}">{rect(x,y)}{icon}<text x="{x+16}" y="{y+23}" text-anchor="middle" font-size="15" font-weight="700">{n}</text></g>'
cards=''.join(card(2+i*32,1+j*37,t,i+1) for j,t in enumerate(('a','b')) for i in range(5))
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem; d=json.loads(f.read_text()); locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l); rtl=l=='ar'; esc=lambda k:escape(d[k]); out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def c(h,k):return f'<section class="card"><h2>{esc(h)}</h2><p>{esc(k)}</p></section>'
 row=''.join(f'<div class="point"><small>{i+1}</small><b>{n}</b></div>' for i,n in enumerate(points))
 s=f'''<!doctype html><html lang="{locale}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{esc('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{esc('title')}</h1><p class="sub">{esc('summary')}</p><p class="tiny">{esc('instructions')}</p></header><section><h2>{esc('setuphead')}</h2><p>{esc('setup')}</p></section><section class="section"><h2>{esc('points')}</h2><div class="row">{row}</div></section><div class="rules">{c('turnhead','turn')}{c('examplehead','example')}</div><div class="section">{c('endhead','end')}</div><p class="section tiny">{esc('cut')}</p><svg viewBox="0 0 164 74" width="171mm" height="78mm" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{cards}</svg><footer class="tiny">{esc('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(s,encoding='utf-8')
