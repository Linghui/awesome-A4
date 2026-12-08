import json
from html import escape
from pathlib import Path
p=Path(__file__).resolve().parent
L={f.stem:json.loads(f.read_text()) for f in sorted((p/'translations').glob('*.json'))}
def panel(k,label,flat):
 mark='<path d="M43 51h61l24 23H68z M48 55h55" />' if flat else '<path d="M82 48l13 3 10 7 4 14-9 13-14 5-16-4-9-12 4-15z M65 59l16 6 14-14 M81 65l5 25 M81 65l19 20 M61 74l20-9 28 7"/>'
 return f'''<figure><svg dir="ltr" viewBox="0 0 164 154" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><g stroke="#161616" stroke-width="2" fill="none"><path d="M12 45H152 M12 138H152" stroke="#777" stroke-dasharray="4 4"/>{mark}<path d="M84 97v27m-6-6 6 6 6-6"/></g></svg><figcaption><bdi>{k}</bdi> · {escape(label)}</figcaption></figure>'''
for l,(h,sub,intro,a,b,q,ans,option) in L.items():
 loc={'pt':'pt-BR','zh':'zh-Hans'}.get(l,l); dr='rtl' if l=='ar' else 'ltr'

 out=p/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{escape(h)}</title><style>@page{{size:A4;margin:15mm}}body{{margin:0;color:#171717;font:13pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}h1{{font-size:26pt;font-weight:400;margin:0 0 2mm}}p{{margin:0 0 5mm}}.sub{{font-size:11pt}}.row{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6mm;margin:4mm 0 7mm}}figure{{margin:0;min-width:0;text-align:center;border-bottom:.25mm solid #888}}svg{{width:48mm;max-width:100%;display:block;margin:auto}}footer{{border-top:.25mm dashed #777;padding-top:4mm;margin-top:7mm}}</style>
<h1>{escape(h)}</h1><p class="sub">{escape(sub)}</p><p>{escape(intro)}</p><div class="row">{panel('A',a,True)}{panel('B',b,False)}</div><p>{escape(q)}</p><footer><p>{escape(ans)}</p><p>{escape(option)}</p></footer></html>''')
