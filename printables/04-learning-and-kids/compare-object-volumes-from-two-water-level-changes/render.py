from pathlib import Path
import json,re
from html import escape
ROOT=Path(__file__).resolve().parent
def svg(w,h,s):
 return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{s}</svg>'
def figure(i):
    steps=[(40,60),(65,80)][i]
    t=''
    for j,v in enumerate(steps):
        x=j*36; y=62-(v-35)*.94
        t+=f'<g transform="translate({x},0)"><path d="M4 {y}H25V65H4Z" fill="#e9e9e9"/><path d="M4 9.3V65H25V9.3M4 {y}H25" fill="none" stroke="#444" stroke-width=".53"/>'
        for level in range(35,91,5):
            h=62-(level-35)*.94
            tick=4 if level in steps or level%10==0 else 2.3
            t+=f'<path d="M25 {h}h{tick}" fill="none" stroke="#444" stroke-width=".34"/>'
            if level in steps or level in (40,90):
                t+=f'<text x="30" y="{h+1.4}" font-size="3.1" fill="#222">{level}</text>'
        t+='<text x="30" y="7" font-size="3.4" fill="#222">mL</text>'
        if j:
            width,height=(12,13) if i==0 else (10,11)
            t+=f'<rect x="{(29-width)/2}" y="{64-height}" rx="2" width="{width}" height="{height}" fill="white" stroke="#373737" stroke-width=".55"/>'
        t+='</g>'
    return svg(72,69,t)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:10.7pt/1.28 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif;color:#191919}main{width:210mm;padding:11mm 13mm}
h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.15}h2{font-size:12pt;margin-bottom:.6mm}.small,footer{font-size:9pt}header{border-bottom:.26mm solid #777;padding-bottom:2.1mm;margin-bottom:2.6mm}.sub{margin:1mm 0}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}.panels figure{border:.25mm solid #777;padding:2mm}.panels figcaption{font-size:9pt;text-align:center;margin-top:.7mm}.answer{border:.3mm dashed #888;margin:3mm 0;padding:2.5mm}.question{margin:2.3mm 0}.rules section+section{margin-top:2mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;border:.26mm solid #888;padding:2.5mm}.pair figcaption{font-size:9pt;margin:0 0 1mm;text-align:center}svg{display:block;margin:auto;max-width:100%}footer{border-top:.23mm solid #aaa;margin-top:2mm;padding-top:1mm}
.rtl{font:10.55pt/1.34 'Noto Sans Arabic','Noto Sans',sans-serif} html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (ROOT/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);di='rtl' if l=='ar' else 'ltr'
 out=ROOT/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def e(k):
  a=escape(t[k]); return re.sub(r"(?:12 ÷ [26] = [26]|60 − 40|80 − 65)",lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',a) if l=="ar" else a
 def part(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 doc=f'''<!doctype html><html lang="{loc}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{di}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
{part('setuphead','setup')}
<div class="panels"><figure>{figure(0)}<figcaption>{e('a')}</figcaption></figure><figure>{figure(1)}<figcaption>{e('b')}</figcaption></figure></div>
<div class="question">{part('qhead','q')}</div><div class="answer">{part('answerhead','answer')}</div>{part('replayhead','replay')}
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(doc,encoding='utf-8')
