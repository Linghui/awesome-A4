import json
from pathlib import Path
from html import escape
P=Path(__file__).resolve().parent
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11.3pt/1.26 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;min-height:297mm;padding:11mm 13mm}h1,h2,h3,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt}h3{font-size:12.3pt;line-height:1.17}.sub{margin-top:1mm}.tiny{font-size:8.5pt}.sep{padding-bottom:2.1mm;border-bottom:.28mm solid #666;margin-bottom:2.5mm}.cards{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;margin:2.8mm 0}.c{border:.27mm solid #888;padding:2.1mm}.c>p{margin:.9mm 0}.letter,.label{display:inline-block;font-weight:bold}.label{margin-inline-end:1mm}.key{display:grid;grid-template-columns:1fr 1fr;gap:1.1mm 3mm;margin:1mm 0;font-size:10pt;line-height:1.27}.answers{border-top:.3mm solid #777;padding-top:1.3mm}footer{border-top:.22mm solid #999;margin-top:1.8mm;padding-top:1.4mm}.rtl{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}bdi{unicode-bidi:isolate}'''
for f in sorted((P/'translations').glob('*.json')):
 l=f.stem; d=json.loads(f.read_text());rtl=l=='ar'; lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 e=lambda k:escape(d[k]); o=P/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 cards=[]
 for i,(h,q,a,b) in enumerate(d['cards'],1):
  cards.append(f'<section class="c" data-card="{i}"><h3><span class="label"><bdi>{i}</bdi></span>{escape(h)}</h3><p>{escape(q)}</p><div><bdi class="letter">A</bdi> {escape(a)}</div><div><bdi class="letter">B</bdi> {escape(b)}</div></section>')
 answers=[]
 for i,(a,line) in enumerate(zip('ABBAAA',d['key']),1):
  prefix,sep,reason=line.partition(' · ')
  assert sep and prefix==f'{i} {a}'
  answers.append(f'<p><bdi class="letter">{prefix}</bdi> · {escape(reason)}</p>')
 (o/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{'rtl' if rtl else 'ltr'}"><header class="sep"><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="tiny">{e('instructions')}</p></header><h2>{e('playhead')}</h2><p>{e('play')}</p><div class="cards">{''.join(cards)}</div><section class="answers"><h2>{e('keyhead')}</h2><div class="key">{''.join(answers)}</div></section><footer class="tiny">{e('source')} <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
