from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
S=((1,4),(1,3,5))
G=[tuple(b-a for a,b in zip(s+ (7,),s[1:]+(7,))) for s in S]
assert G==[(3,3),(2,2,2)] and all(sum(g)==6 for g in G)
X=tuple(range(10,111,20));assert len(X)==6 and len({b-a for a,b in zip(X,X[1:])})==1
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.43 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}p,h1,h2,ol{margin:0}h1{font-size:23pt;line-height:1.25}h2{font-size:12.5pt}.sub{font-size:13pt}.spec,footer{font-size:9pt}header{border-bottom:.38mm solid #444;margin-bottom:2.5mm;padding-bottom:2.4mm}.in p+p{margin-top:1.7mm}.ticks{margin:3.1mm 0}.tickrow{border:.24mm solid #777;padding:2mm 3mm;margin-top:3mm}.tickrow svg{display:block;height:26mm;width:148mm;max-width:100%;margin:1mm auto}.qa{padding-inline-start:5.3mm}.qa li+li{margin-top:1.4mm}.fold{border-top:.34mm dashed #444;margin:5mm 0 1.9mm;padding-top:1.2mm;text-align:center;font-size:9pt}.reuse{margin-top:1.8mm}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
def row(marks):
 dots=''.join(f'<circle cx="{x}" cy="9" r="1.42" fill="#181818"/>'+
    (f'<rect x="{x-4}" y="5" width="8" height="8" rx=".7" fill="none" stroke="#222" stroke-width=".65"/>' if i in marks else '')+
    f'<text x="{x}" y="19" text-anchor="middle" font-size="3.5" font-family="sans-serif" fill="#171717">{i}</text>'
    for i,x in enumerate(X,1))
 return f'<svg viewBox="0 0 120 22" xmlns="http://www.w3.org/2000/svg" role="presentation" direction="ltr"><path d="M5 9H115" fill="none" stroke="#999" stroke-width=".22" stroke-dasharray=".55 2.1"/>{dots}</svg>'
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 def isolate(s):
  return re.sub(r'(?<![A-Za-z0-9])([AB]|A4|[1-6])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 panels=''.join(f'<section class="tickrow"><h2>{isolate(t[k])}</h2>{row(S[i])}</section>' for i,k in enumerate('ab'))
 questions=''.join(f'<li>{t[k]}</li>' for k in ('qa','qb','qc'))
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{isolate(t['instructions'])}</p></header>
<div class="in"><p>{isolate(t['start'])}</p><p>{t['mark']}</p><p>{t['play']}</p></div><div class="ticks">{panels}</div>
<ol class="qa">{questions}</ol><p class="fold">{t['fold']}</p><p>{isolate(t['key'])}</p><p class="reuse">{t['reuse']}</p>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
