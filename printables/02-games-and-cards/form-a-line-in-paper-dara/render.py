import json,re
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent
rows=(".AABAB",".ABBAB","..A.AB","B.BABA","BABAAB")
assert sum(x.count("A") for x in rows)==sum(x.count("B") for x in rows)==12
def label(x,y,s,size=4.3):
 return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700">{s}</text>'
def mark(x,y,c,scale):
 v=(f'<circle cx="0" cy="0" r="3" fill="#252525"/>' if c=="A" else '<path d="M-3 1.6l4.6-4.6m-3.2 6 4.6-4.6m-2.45 4.55 2.45-2.45" stroke="#222" stroke-width=".8" fill="none"/>')
 return f'<g transform="translate({x} {y}) scale({scale})">{v}</g>'
def svg(w,h,body):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" direction="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
def board(unit,show):
 x0=8 if not show else 6;y0=x0
 s=[]
 for i,a in enumerate("ABCDEF"): s.append(label(x0+(i+.5)*unit,y0-2,a,3.2 if show else 4.3))
 for r in range(5):s.append(label(x0-3,y0+(r+.58)*unit,r+1,3.2 if show else 4.3))
 for r in range(5):
  for c in range(6):
   x=x0+c*unit;y=y0+r*unit
   s.append(f'<rect x="{x}" y="{y}" width="{unit}" height="{unit}" fill="none" stroke="#555" stroke-width=".41"/>')
   if show and rows[r][c]!='.':s.append(mark(x+unit/2,y+unit/2,rows[r][c],.68))
 return svg(x0+6*unit+.8,y0+5*unit+.8,''.join(s))
def tokens():
 buff=[]
 for i in range(24):
  x=1+(i%12)*14;y=1+(i//12)*14
  buff.append(f'<rect x="{x}" y="{y}" width="12.8" height="12.8" fill="none" stroke="#555" stroke-width=".44" stroke-dasharray="1.6 1.05"/>')
  buff.append(mark(x+6.4,y+6.4,"A" if i<12 else "B",1))
 return svg(169,29,''.join(buff))
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10pt/1.22 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11mm 12.5mm}h1,h2,p,figure{margin:0}h1{font-size:20pt;line-height:1.16}h2{font-size:11.8pt}.sub{margin:1mm 0}.tiny{font-size:8.5pt}.sep{padding-bottom:2mm;border-bottom:.28mm solid #666;margin-bottom:2.1mm}.maps{display:flex;gap:3mm;justify-content:space-between;align-items:flex-start;margin-top:2.5mm}.maps figcaption{margin-bottom:.6mm;text-align:center}.short{max-width:63mm}.short p{margin-top:1.5mm}.rules{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm;margin:2.2mm 0}.rule{border:.25mm solid #aaa;padding:2mm}.caption{margin:1.8mm 0 .8mm}svg{display:block;max-width:100%;margin:auto}footer{border-top:.25mm solid #aaa;margin-top:2mm;padding-top:1.2mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());rtl=l=='ar'
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);o=root/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 def e(k):
  s=escape(t[k]);return re.sub(r'[A-F][1-5]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if rtl else s
 def c(h,k):return f'<section class="rule"><h2>{e(h)}</h2><p>{e(k)}</p></section>'
 source=f'''<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('setuphead')}</h2><p>{e('setup')}</p><div class="maps"><figure><figcaption class="tiny">{e('board')}</figcaption>{board(17,False)}</figure><div class="short"><figure><figcaption class="tiny">{e('opening')}</figcaption>{board(9,True)}</figure><section><h2>{e('examplehead')}</h2><p>{e('example')}</p></section></div></div><div class="rules">{c('turnhead','turn')}{c('takehead','take')}</div>{c('endhead','end')}<p class="caption tiny">{e('cut')}</p>{tokens()}<footer class="tiny">{e('credit')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (o/'source.html').write_text(source,encoding='utf-8')
