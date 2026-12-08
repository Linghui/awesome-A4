from pathlib import Path
from html import escape
from datetime import date
import json,re
assert date(2031,4,7)<date(2031,7,4)
style='''@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:13pt/1.42 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 4mm}p{margin:4mm 0}.notes{display:flex;gap:3mm;direction:ltr;margin:5mm 0}.note{width:33.33%;text-align:center;border:.28mm solid #555;padding:3mm 1mm}.order{font-size:10.4pt}.fields{display:flex;justify-content:center;gap:1mm}.datum{font-size:15.5pt;font-weight:700;direction:ltr}html[lang=ar] .order{font-size:9.7pt}.check{border-top:1px dashed #666;padding-top:2.5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,*lb=map(escape,ls)
 if l=='ar':
  a,b,d=[re.sub(r'\b[ABC]\b',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) for s in (a,b,d)]
 # The numeric stamp is LTR in every locale, so the field labels on Arabic A/B are also fixed visually LTR.
 def title(k,s):
  if k=='C':return f'<div class="order" dir="{dr}">{s}</div>'
  return '<div class="order fields" dir="ltr">'+'<span>/</span>'.join(f'<bdi dir="{dr}">{w.strip()}</bdi>' for w in s.split('/'))+'</div>'
 z=''.join(f'<div class="note"><strong>{k}</strong>{title(k,s)}<div class="datum">04/07/2031</div></div>' for k,s in zip('ABC',lb))
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="notes">{z}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
