from pathlib import Path
from fractions import Fraction
p=Path(__file__).parent
vals=(60,66)
assert vals[1]-vals[0]==6 and Fraction(vals[1]-vals[0],vals[0])==Fraction(1,10)
assert Fraction(vals[1]-54,vals[0]-54)==2
def chart(base):
 top=72
 def y(v):return 143-(v-base)*113/(top-base)
 ticks=[0,18,36,54,72] if base==0 else [54,60,66,72]
 z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 206 169" dir="ltr" stroke="#444">']
 for v in ticks:
  a=y(v)
  z.append(f'<path d="M33 {a:.1f}h156" stroke="#b3b3b3" stroke-width=".7"/><text x="28" y="{a+3.4:.1f}" stroke="none" fill="#222" text-anchor="end" font-size="10">{v}</text>')
 for i,v in enumerate(vals):
  x=60+62*i;a=y(v)
  z.append(f'<rect x="{x}" y="{a:.1f}" width="32" height="{143-a:.1f}" fill="#dedede"/><text x="{x+16}" y="{a-5:.1f}" stroke="none" fill="#202020" text-anchor="middle" font-size="10">{v}</text><text x="{x+16}" y="158" stroke="none" fill="#171717" text-anchor="middle" font-size="10">{i+1}</text>')
 z.append('<path d="M33 30v113h156" fill="none" stroke="#222"/>')
 return ''.join(z)+'</svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.5pt/1.43 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}h2{font-size:12pt;margin:0}p{margin:0 0 4mm}.sub{font-size:11pt}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;direction:ltr;margin:4mm 0}.pair section{border:1px solid #aaa;border-radius:2mm;padding:3mm}svg{width:100%;display:block}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:6mm}'

import json
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,h1,h2,play,key,ans,replay=v
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] :is(h1,h2,strong){{font-weight:400}}.pair h2{{direction:{dr}}}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="pair"><section><h2>{h1}</h2>{chart(0)}</section><section><h2>{h2}</h2>{chart(54)}</section></div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''')
