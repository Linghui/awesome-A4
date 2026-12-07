from pathlib import Path
from html import escape
import json
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:12mm 15mm}h1,p,figure{margin:0}h1{font-size:23pt;line-height:1.12}header{border-bottom:.25mm solid;padding-bottom:2.5mm;margin-bottom:3mm}header p,.rule{margin-top:1.6mm}.small,footer,figcaption{font-size:10pt}.guide{text-align:center;margin:3mm 0 4mm}.guide svg{width:68mm;height:66mm;display:block;margin:auto}.sets{direction:ltr;display:grid;grid-template-columns:1fr 1fr;gap:4mm}.set{text-align:center}.tiles{margin-top:1mm;display:grid;grid-template-columns:repeat(3,1fr);border-top:.25mm dashed #555;border-left:.25mm dashed #555}.tile{height:27mm;display:grid;grid-template-columns:1fr 1fr;place-items:center;border-right:.25mm dashed #555;border-bottom:.25mm dashed #555;padding:1mm}.tile b{font:700 17pt/1 Arial,sans-serif}.tile svg{width:11mm;height:15mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.52}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
SYMS={
1:'<path d="m2 12 10-9 10 9Z"/>',
2:'<path d="m3 12 15-8v16Z"/>',
3:'<path d="m21 12-15-8v16Z"/>',
4:'<path d="M12 2q-9 5 0 10t0 10"/>',
5:'<path d="M12 12 3 6v12l9-6 9 6V6Z"/>',
6:'<path d="m12 2 9 10-9 10-9-10Z M3 12h18M12 2v20"/>'
}
def piece(n,x,y,s=.7):
    return f'<g transform="translate({x} {y}) scale({s})"><rect width="29" height="24" rx="1" fill="white" stroke="#555" stroke-width=".55"/><g transform="translate(1 3) scale(.72)" fill="none" stroke="#111" stroke-width="1.6">{SYMS[n]}</g><text x="21" y="14" font-size="8" fill="#111" text-anchor="middle">{n}</text></g>'
pic='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 68 66" font-family="Arial" direction="ltr">'+''.join(piece(n,x,y) for n,x,y in ((1,24,0),(2,3,16),(6,24,16),(3,45,16),(4,24,32),(5,24,48)))+'</svg>'
def tile(n):
    return f'<div class="tile"><b>{n}</b><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8" stroke-linecap="round">{SYMS[n]}</svg></div>'
deck=''.join(tile(n) for n in range(1,7))
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());di='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def holder(k):return f'<figure class="set"><figcaption dir="{di}">{e(k)}</figcaption><div class="tiles">{deck}</div></figure>'
    p=P/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{tag}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{di}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('setup')}</p><p class="rule">{e('move')}</p><p class="rule">{e('finish')}</p>
<p class="rule">{e('example')}</p><figure class="guide">{pic}<figcaption>{e('guide')}</figcaption></figure>
<div class="sets">{holder('seta')}{holder('setb')}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf-8')
