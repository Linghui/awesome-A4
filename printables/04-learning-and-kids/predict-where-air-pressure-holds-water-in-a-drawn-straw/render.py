import json
from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
D={f.stem:json.loads(f.read_text()) for f in sorted((p/'translations').glob('*.json'))}
def fig(letter,closed,label):
 top='<path d="M46 20 H94" stroke-width="6"/>' if closed else '<path d="M70 4 V23 M64 17l6 6 6-6" stroke-width="2"/>'
 waves=''.join(f'<path d="M58 {y} h24"/>' for y in range(48,107,6))
 return f'''<figure><svg viewBox="0 0 140 150" aria-hidden="true" dir="ltr" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="h{letter}" width="4" height="5" patternUnits="userSpaceOnUse"><path d="M0 5 L4 0" stroke="#777" stroke-width=".7"/></pattern></defs><g fill="none" stroke="#161616" stroke-linecap="round" stroke-width="2"><path d="M56 21 V117 M84 21 V117"/>{top}<rect x="57" y="48" width="26" height="65" fill="url(#h{letter})" stroke="none"/><path d="M57 48 H83"/><path d="M70 140 V122 M64 128l6-6 6 6"/></g></svg><figcaption><bdi>{letter}</bdi> · {escape(label)}</figcaption></figure>'''
for l,(title,sub,setup,ca,cb,task,ans) in D.items():
 loc={'pt':'pt-BR','zh':'zh-Hans'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'

 out=p/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{escape(title)}</title><style>@page{{size:A4;margin:15mm}}body{{margin:0;color:#171717;font:14pt/1.45 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}h1{{font-size:26pt;font-weight:400;margin:0 0 3mm}}p{{margin:0 0 6mm}}.sub{{font-size:11pt}}main{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6mm;margin:7mm 0}}figure{{min-width:0;border-bottom:1px solid #777;margin:0;padding:3mm;text-align:center}}svg{{width:38mm;max-width:100%;display:block;margin:0 auto}}footer{{margin-top:7mm;border-top:.25mm dashed #777;padding-top:4mm}}</style>
<h1>{escape(title)}</h1><p class="sub">{escape(sub)}</p><p>{escape(setup)}</p><main>{fig('A',True,ca)}{fig('B',False,cb)}</main><p>{escape(task)}</p><footer>{escape(ans)}</footer></html>''')
