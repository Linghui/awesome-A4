from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11.7pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:14mm}h1,p{margin:0}h1{font-size:21.5pt;line-height:1.13}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:.9mm}.small,footer{font-size:9.8pt}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:5mm 0}.card{border:.3mm solid #555;padding:3mm 1.4mm;text-align:center;line-height:1.35}.card strong{font-size:22pt;display:block;font-variant-numeric:tabular-nums}.time{font-size:10pt}.prompts,.answers{padding-inline-start:7mm}.prompts li,.answers li{margin-bottom:1.8mm}.answers{border-top:.25mm dashed;padding-top:2mm;list-style:decimal}.rtl{font:11.4pt/1.55 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
for f in (R/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr'; loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def card(label,place,start,end,chance):
        pc='٪' if l=='ar' else (' %' if l in {'fr','es'} else '%')
        time=f'{start}:00–{end}:00'
        return f'<div class="card"><p>{e(label)}</p><p>{e(place)}</p><p class="time"><bdi>{time}</bdi></p><strong><bdi>{chance}{pc}</bdi></strong></div>'
    ans=''.join(f'<li>{e("key"+str(i))}</li>' for i in range(1,4))
    ask=''.join(f'<li>{e("ask"+str(i))}</li>' for i in range(1,4))
    out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
<header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<p>{e('context')}</p><div class="cards">{card('first','park',14,18,40)}{card('second','yard',14,18,70)}{card('third','park',18,22,10)}</div>
<p>{e('directions')}</p><ol class="prompts">{ask}</ol><p class="small">{e('note')}</p><ol class="answers">{ans}</ol>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
