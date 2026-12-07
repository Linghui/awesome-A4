from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
n=19
C='○'; X='×'
seed={(1,1):C,(1,2):X,(2,1):X,(2,2):C}
def icon(x,y,a,sz=4):
 return f'<circle cx="{x}" cy="{y}" r="{sz}" fill="none" stroke="#202020" stroke-width=".9"/>' if a==C else f'<path d="M{x-sz} {y-sz}l{2*sz} {2*sz}m0 {-2*sz}l{-2*sz} {2*sz}" fill="none" stroke="#202020" stroke-width="1.1"/>'
board='<rect x="54" y="12" width="76" height="76" fill="none" stroke="#262626" stroke-width=".85"/>'
for i,l in enumerate("ABCD"):
 x=54+n*i;y=12+n*i
 board+=f'<text x="{x+n/2}" y="8" font-size="4.4" text-anchor="middle">{l}</text><text x="49" y="{y+n/2+1.6}" font-size="4.4" text-anchor="middle">{i+1}</text>'
 if i:board+=f'<path d="M{x} 12v76M54 {y}h76" stroke="#222" stroke-width=".65"/>'
board+=''.join(f'<g data-seed="{chr(65+c)}{r+1}:{a}">'+icon(54+n*(c+.5),12+n*(r+.5),a)+'</g>' for (r,c),a in seed.items())
pieces=''
for i in range(16):
 x=17+i%4*39;y=3+i//4*18
 pieces+=f'<g data-piece="{i+1}"><rect x="{x}" y="{y}" width="32" height="16" fill="none" stroke="#444" stroke-width=".6" stroke-dasharray="1.5 1.1"/><path d="M{x+16} {y+1}v14" stroke="#4a4a4a" stroke-width=".5"/>{icon(x+8,y+8,C,3.4)}{icon(x+24,y+8,X,3.4)}</g>'
def svg(s,h,k=""):return f'<svg viewBox="0 0 184 {h}" class="art {k}" font-family="sans-serif" direction="ltr" aria-hidden="true">{s}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:9.8pt/1.33 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.19}h2{font-size:10.8pt}header{border-bottom:.35mm solid #222;padding-bottom:1.7mm;margin-bottom:2mm}.print,footer{font-size:8.5pt}section{margin:1.35mm 0}.art{width:184mm;height:auto;display:block}.board{width:170mm;margin-inline:auto}.cut{border-top:.25mm solid #777;padding-top:1.15mm}.key{font-size:9.1pt;margin-top:.8mm}footer{margin-top:.8mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.40}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 r=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('instructions')}</p></header>{r}{svg(board,91,'board')}<p class="cut">{e('cut')}</p>{svg(pieces,76)}<p class="key">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
