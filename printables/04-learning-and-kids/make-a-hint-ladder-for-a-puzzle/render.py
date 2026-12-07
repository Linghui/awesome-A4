from pathlib import Path
from html import escape
from itertools import permutations
import json
D=Path(__file__).resolve().parent
icons=dict(circle='<circle cx="12" cy="12" r="8"/>',square='<rect x="4" y="4" width="16" height="16"/>',star='<path d="M12 2l2.8 6 6.7.8-5 4.6 1.4 6.6-5.9-3.4-5.9 3.4 1.4-6.6-5-4.6 6.7-.8z"/>',triangle='<path d="M12 3L21 20H3Z"/>')
allp=list(permutations(icons))
notice=[p for p in allp if p[-1]=='triangle']
try_it=[p for p in notice if p.index('star')==p.index('square')+1]
deduce=[p for p in try_it if p[0]!='circle' and p[-1]!='circle']
assert (len(allp),len(notice),len(try_it),len(deduce))==(24,6,2,1)
def icon(s):
 return f'<svg role="presentation" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g fill="none" stroke="#222" stroke-width="1.6" stroke-linejoin="round">{icons[s]}</g></svg>'
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.6}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.28}h2{font-size:13pt}.summary{font-size:13pt}.spec{font-size:9pt}header{padding-bottom:2mm;border-bottom:.4mm solid #333;margin-bottom:3mm}.equip{margin:2mm 0}.icons,.boxes{display:flex;align-items:center;gap:4mm}.icons{justify-content:center;margin:2mm 0 3mm}.icons svg,.box svg{display:block;width:9mm;height:9mm}.boxes{justify-content:center;margin:3mm 0}.box{position:relative;display:flex;justify-content:center;align-items:center;width:31mm;height:15mm;border:.28mm solid #444;padding:1.5mm}.box span{font-size:8pt;position:absolute;inset-block-start:.4mm;inset-inline-start:1mm}.rules{margin:1.5mm 0 0;padding-inline-start:6mm}.tip{border-inline-start:.65mm solid #555;padding-inline-start:2mm;margin:4mm 0}.write p{min-height:13mm;padding-top:2mm;border-bottom:.22mm solid #777}.hints{border-top:.32mm dashed #444;margin-top:6mm;padding-top:2mm}.reveal{font-size:9pt;margin-bottom:1mm}.step{display:flex;gap:2mm;align-items:baseline;padding:1.5mm 0;border-bottom:.22mm solid #888}.step bdi{font-weight:600;flex:none}.key{margin-top:3mm}.key .boxes{margin:2mm 0}.check,footer{font-size:9pt}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] bdi{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 def n(i):return str(i).translate(str.maketrans("01234","٠١٢٣٤")) if l=='ar' else str(i)
 def row(order):
  return '<div class="boxes">'+''.join(f'<div class="box"><span>{n(i)}</span>{icon(s) if s else ""}</div>' for i,s in enumerate(order,1))+'</div>'
 shown=''.join(icon(i) for i in ('circle','square','star','triangle'))
 q=''.join(f'<li>{t[f"r{i}"]}</li>' for i in range(1,4))
 h=''.join(f'<div class="step"><bdi>{n(i)}.</bdi><p>{t[f"h{i}"]}</p></div>' for i in range(1,4))
 b=D/'editions'/l;b.mkdir(parents=True,exist_ok=True)
 (b/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<p class="equip">{t['task']}</p><div class="icons">{shown}</div><ul class="rules">{q}</ul>{row([None]*4)}
<p class="tip">{t['tip']}</p><section class="write"><h2>{t['own']}</h2><p>{t['observe']}</p><p>{t['action']}</p><p>{t['almost']}</p></section>
<section class="hints"><p class="reveal">{t['reveal']}</p>{h}<section class="key"><h2>{t['answer']}</h2>{row(deduce[0])}<p class="check">{t['check']}</p></section></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
