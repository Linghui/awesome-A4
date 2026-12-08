from pathlib import Path
from html import escape
import re,json
def trace(top):
 p=(0,4);d=(1,0);path=[p];m={(3,4):'/',(3,1):top}
 while True:
  p=tuple(a+b for a,b in zip(p,d));path.append(p)
  if p[0] in (0,7):
   return path
  if p in m:
   x,y=d;d=(-y,-x) if m[p]=='/' else (y,x)
assert trace('\\')[-1]==(0,1)
assert trace('/')[-1]==(7,1)
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 154 98" dir="ltr" aria-hidden="true"><g transform="translate(19 14)">']
for x in range(8):parts.append(f'<path d="M{16*x} 0v80" stroke="#bbb" stroke-width=".38" stroke-dasharray="1 1.1"/>')
for y in range(6):parts.append(f'<path d="M0 {16*y}h112" stroke="#bbb" stroke-width=".38" stroke-dasharray="1 1.1"/>')
parts.append('<path d="M0 64h29m-4-3 4 3-4 3" fill="none" stroke="#222" stroke-width="1.2"/>')
parts.append('<path d="M43 69l10-10 M43 11l10 10" stroke="#111" stroke-width="2"/>')
parts.append('<path d="M0 16v1m112-1v1" stroke="#111" stroke-width="4"/><text style="direction:ltr;unicode-bidi:isolate" x="-4" y="18" text-anchor="end" font-size="6">P</text><text style="direction:ltr;unicode-bidi:isolate" x="117" y="18" font-size="6">Q</text>')
board=''.join(parts)+'</g></svg>'
style='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.35 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;margin:0}p{margin:3mm 0}svg{width:153mm;display:block;margin:4mm auto}.check{border-top:1px dashed #777;padding-top:3mm}'''

style+='''html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,intro,moves,question,answer,replay=map(escape,json.loads(f.read_text()))
 if lc=='ar':
  isolate=lambda s: re.sub(r'\b[PQ]\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s)
  question,answer=map(isolate,(question,answer))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{style}</style><h1>{title}</h1><p>{intro}</p><p>{moves}</p>{board}<p>{question}</p><p class="check">{answer}</p><p>{replay}</p></html>''')
