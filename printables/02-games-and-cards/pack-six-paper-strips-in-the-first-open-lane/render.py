from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json
seq=[4,4,6,6,6,4]
def fit(xs):
 rows=[]
 for x in xs:
  for r in rows:
   if sum(r)+x<=10:r.append(x);break
  else:rows.append([x])
 return rows
assert fit(seq)==[[4,4],[6,4],[6],[6]]
assert fit(sorted(seq,reverse=True))==[[6,4],[6,4],[6,4]] and sum(seq)==30
def parts():
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 68" dir="ltr" aria-hidden="true"><g fill="none" stroke="#222" stroke-width=".51">']
 for i in range(4):
  y=8+i*15
  p.append(f'<rect x="8" y="{y}" width="80" height="8"/>')
  p.append('<path d="'+''.join(f'M{8+8*j} {y}v8 ' for j in range(1,10))+'"/>')
 for i,n in enumerate([4,4,4,6,6,6]):
  y=4+i*10;x=102
  p.append(f'<rect x="{x}" y="{y}" width="{8*n}" height="8" stroke-dasharray="1.3 .65"/>')
  p.append('<path d="'+''.join(f'M{x+8*j} {y+.6}v6.8 ' for j in range(1,n))+'" stroke="#999" stroke-width=".32"/>')
  p.append(f'<text x="{x+4}" y="{y+5.8}" text-anchor="middle" font-size="4.8" fill="#222" stroke="none">{n}</text>')
 s=''.join(p)+'</g></svg>';ET.fromstring(s);return s
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.4pt/1.40 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.09;margin:0 0 4mm}p{margin:3mm 0}.part{direction:ltr;margin:5mm 0}.part svg{display:block;width:100%;height:auto;font-family:"Noto Sans",sans-serif}.heads{display:flex;text-align:center;font-weight:600}.heads span:first-child{width:56%}.heads span:last-child{width:44%}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,h,i=map(escape,ls)
 if l=='ar': b=b.replace('4، 4، 6، 6، 6، 4','<bdi dir="ltr">4, 4, 6, 6, 6, 4</bdi>')
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="part"><div class="heads"><span dir="{dr}">{h}</span><span dir="{dr}">{i}</span></div>{parts()}</div><p>{c}</p><p class="check">{d}</p></html>'
 q=Path('editions')/l;q.mkdir(parents=True,exist_ok=True);(q/'source.html').write_text(out)
