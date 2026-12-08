from pathlib import Path
from fractions import Fraction
p=Path(__file__).parent
L=(12,8,6)
freq=[Fraction(1,l) for l in L]
assert freq[2]==2*freq[0] and freq==sorted(freq)
def sketch():
 z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 290 165" dir="ltr">']
 for i,(length,name) in enumerate(zip(L,'ABC')):
  x=47;y=29+50*i; end=x+15*length
  z.append(f'<text x="20" y="{y+4}" font-size="14">{name}</text><path d="M{x} {y}H{end}" stroke="#252525" stroke-width="1.65"/><path d="M{x} {y-7}v14M{end} {y-7}v14" stroke="#222" stroke-width="2"/>')
  z.append(f'<path d="M{x} {y}Q{(x+end)/2} {y-23} {end} {y}" stroke="#777" stroke-dasharray="3 3" fill="none"/><text x="{(x+end)/2}" y="{y+18}" font-size="11" text-anchor="middle">{length}</text>')
 return ''.join(z)+'</svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.5pt/1.4 "Noto Sans",sans-serif}h1{font-size:24pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 4mm}.sub{font-size:11pt}.pic{border:1px solid #999;border-radius:2mm;padding:2mm 4mm;margin:4mm 0}.pic svg{display:block;width:100%;max-height:78mm}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:5mm}'
import json
from html import escape
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem
 title,sub,intro,play,key,ans,replay=map(escape,json.loads(f.read_text()))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc); dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 fonts='html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}{fonts}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="pic">{sketch()}</div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''',encoding='utf-8')
