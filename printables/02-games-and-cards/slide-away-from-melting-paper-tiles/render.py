import json
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
board="ABCDCDABBADCDCBA"
symbol={'A':'<circle cx="0" cy="0" r="4.5"/>','B':'<path d="M0-5 5 4H-5Z"/>','C':'<rect x="-4.2" y="-4.2" width="8.4" height="8.4" rx=".35"/>','D':'<path d="M0-5 5 0 0 5-5 0Z"/>'}
def glyph(c,x,y,s=1):
 return f'<g fill="none" stroke="#202020" stroke-width="0.75" stroke-linejoin="round" transform="translate({x} {y}) scale({s})">{symbol[c]}</g>'
def rect(x,y,size,extra=''):
 return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="none" stroke="#555" stroke-width=".38" {extra}/>'
def svg(x,y,h,body):
 return f'<svg viewBox="0 0 {x} {y}" height="{h}mm" aria-hidden="true" direction="ltr" display="block" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def text(x,y,s,size=3.8):
 return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="#202020">{s}</text>'
start=[]
for i,c in enumerate(board):
 x=14+(i%4)*10;y=9+(i//4)*10
 start.extend([rect(x,y,10),glyph(c,x+5,y+5,0.57)])
 if i==6:start.append(text(x+8,y+9,'X',2.4))
for n in range(4):
 start.extend([text(19+10*n,6,str(n+1)),text(9,16+10*n,str(n+1))])
start.extend([text(4,16,'●',3.4),text(58,46,'□',3.4)])
tiles=[]
for i,c in enumerate(board):
 x=1+(i%8)*21;y=1+(i//8)*21
 tiles.extend([rect(x,y,21,'stroke-dasharray="1.6 1.1"'),glyph(c,x+10.5,y+10.5)])
for x,c in ((1,'●'),(20,'□')):
 tiles.extend([rect(x,47,17,'stroke-dasharray="1.6 1.1"'),text(x+8.5,58,c,7)])
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:10.1pt/1.26 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11.5mm 13mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.17}h2{font-size:12pt}.sub{margin-top:1mm}.tiny{font-size:8.7pt}.sep{padding-bottom:2.3mm;border-bottom:.28mm solid #707070;margin-bottom:2.6mm}.setup{display:grid;grid-template-columns:1fr 61mm;gap:2mm;align-items:center;margin:2mm 0}.rules{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:2.5mm 0}.rule{border:.25mm solid #aaa;padding:2.5mm}.caption{margin:2mm 0 .9mm}svg{display:block;max-width:100%;margin:auto}footer{border-top:.25mm solid #aaa;margin-top:2.5mm;padding-top:1.4mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}.rtl .setup{grid-template-columns:1fr 61mm}[lang=zh] h1{font-weight:600}bdi{unicode-bidi:isolate}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem; d=json.loads(f.read_text()); lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 e=lambda k:escape(d[k])
 rule=lambda head,body:f"<section class='rule'><h2>{e(head)}</h2><p>{e(body)}</p></section>"
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset=utf-8><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if l=='ar' else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><div class="setup"><section><h2>{e('setuphead')}</h2><p>{e('setup')}</p><p class="tiny caption">{e('map')}</p></section>{svg(61,50,49,''.join(start))}</div><div class="rules">{rule('turnhead','turn')}{rule('examplehead','example')}</div>{rule('endhead','end')}<p class="caption tiny">{e('cut')}</p>{svg(170,65,66,''.join(tiles))}<footer class="tiny">{e('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
