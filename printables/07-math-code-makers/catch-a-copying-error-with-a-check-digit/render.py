from pathlib import Path
from html import escape
import json,re
d=Path(__file__).resolve().parent
langs=['en','zh','es','fr','sw','pt','ar'];lines=[piece for locale in langs for piece in (locale,*json.loads((d/'translations'/f'{locale}.json').read_text()))];assert len(lines)==12*len(langs)
i18n={}
def check(a):return sum(i*j for i,j in zip(a,(1,3,1,3)))%10
assert [check(t) for t in ((2,4,1,3),(2,1,4,3),(2,7,1,3),(7,2,1,3))]==[4,8,3,3]
def e(s):return re.sub(r'(\d(?:[،,、] ?\d){2,})',r'<bdi dir="ltr">\1</bdi>',escape(s))
for z in range(0,len(lines),12):
 l,*s=lines[z:z+12]
 i18n[l]=dict(title=s[0],summary=s[1],instructions=s[2])
 dr='rtl' if l=='ar' else 'ltr'
 nums=''.join(f'<span><b>{a}</b><small>×{b}</small></span>' for a,b in zip((2,4,1,3),(1,3,1,3)))
 page=f"""<!doctype html><html lang="{l}" dir="{dr}"><meta charset="utf-8"><title>{e(s[0])}</title><style>
 @page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#111;font:11.3pt/1.43 'Noto Sans',sans-serif}}html[lang=zh] body{{font-family:'Noto Sans CJK SC',sans-serif}}html[lang=ar] body{{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}}main{{width:210mm;padding:17mm 15mm}}html[lang=ar] main{{padding-top:20mm}}h1,h2,p{{margin:0}}h1{{font-size:22pt;line-height:1.25}}h2{{font-size:13pt}}header p{{margin-top:2mm}}header{{border-bottom:.3mm solid;padding-bottom:3mm;margin-bottom:4mm}}section{{margin-top:5mm}}.cards{{margin:3mm 0;text-align:center;display:flex;justify-content:center;gap:2.5mm;align-items:center}}.cards span{{border:.35mm solid #555;width:16mm;padding:.5mm 0;display:flex;flex-direction:column}}.cards b{{font-size:17pt}}.cards small{{font-size:11pt}}.sum{{text-align:center;font-size:14pt}}footer{{margin-top:9mm;border-top:.3mm dashed #888;padding-top:3mm}}.credit{{font-size:9pt;margin-top:3mm}}</style>
 <main><header><h1>{e(s[0])}</h1><p>{e(s[1])}</p><p>{e(s[2])}</p></header><p>{e(s[3])}</p><div class="cards" dir="ltr">{nums}</div><p class="sum" dir="ltr">2 + 12 + 1 + 9 = 24</p><p>{e(s[4])}</p><section><p>{e(s[5])}</p></section>
 <section><h2>{e(s[6])}</h2><p>{e(s[7])}</p></section><section><h2>{e(s[8])}</h2><p>{e(s[9])}</p></section>
 <footer><p>{e(s[10])}</p><p class="credit">AwesomeA4 · CC0 1.0</p></footer></main></html>"""
 dest=d/'editions'/l;dest.mkdir(parents=True,exist_ok=True);(dest/'source.html').write_text(page)
assert set(i18n)==set(langs)
m=dict(id=d.name,category='07-math-code-makers',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',ink_friendly=True,languages=langs,tags=['reusable','arithmetic','error detection'],created_at='2026-12-09',i18n=i18n)
for l,t in i18n.items():m.update({k+'_'+l:v for k,v in t.items()})
m['tools_needed']=[]
(d/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
