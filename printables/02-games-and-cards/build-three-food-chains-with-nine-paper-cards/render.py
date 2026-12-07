from pathlib import Path
from html import escape
import json
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.36 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.1}header{border-bottom:.25mm solid;padding-bottom:3mm;margin-bottom:3mm}header p,.rule{margin-top:1.4mm}.small,footer{font-size:9.4pt}.strips{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:4mm 0 3mm}.strip{border:.25mm solid #555;border-radius:1mm;text-align:center;padding:1.5mm}.arrows{display:flex;align-items:center;justify-content:center;gap:1mm;font-size:10pt}.arrows i{border:.25mm solid #555;width:6mm;height:5mm}.cards{display:grid;grid-template-columns:repeat(3,1fr);border-top:.25mm dashed #555;border-inline-start:.25mm dashed #555;margin:4mm 0}.card{min-height:34mm;border-bottom:.25mm dashed #555;border-inline-end:.25mm dashed #555;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:2mm;gap:1mm}.card svg{width:19mm;height:17mm}.key{border-top:.25mm solid #444;padding-top:2mm}.rtl{font-family:'Noto Sans Arabic',Arial,sans-serif;line-height:1.5}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:3mm}"""
ICON={
'a1':'<path d="M15 25V5m0 7-5-4m5 10-6-4m6-2 5-4m-5 10 6-4"/>',
'a2':'<ellipse cx="13" cy="16" rx="8" ry="5"/><circle cx="21.5" cy="14" r="4"/><circle cx="20" cy="9.8" r="2.2"/><path d="M5 16c-6 1-5 7 0 6"/><circle cx="23" cy="13" r=".4"/>',
'a3':'<path d="m7 7 5 2h6l5-2v13q-8 9-16 0z"/><circle cx="12" cy="14" r="2"/><circle cx="18" cy="14" r="2"/><path d="m14 18 1 2 1-2"/>',
'b1':'<path d="M5 21C7 7 15 4 25 5c-1 11-8 20-20 16m0 4L20 10"/>',
'b2':'<path d="M4 22h22"/><circle cx="8" cy="17" r="4"/><circle cx="15" cy="16" r="5"/><circle cx="23" cy="14" r="5"/><path d="m20 10-1-4m6 3 2-3"/><circle cx="24" cy="13" r=".5"/>',
'b3':'<path d="M6 19q-3-12 8-11 5 0 7 4l6 2-6 2q-1 9-10 6L4 25z"/><path d="M10 15q6-3 8 2l-4 3"/><circle cx="19" cy="13" r=".55"/>',
'c1':'<ellipse cx="10" cy="13" rx="4" ry="7" transform="rotate(30 10 13)"/><ellipse cx="21" cy="16" rx="4.5" ry="7.5" transform="rotate(-24 21 16)"/><path d="m8 9 4 8m7-5 5 7"/>',
'c2':'<ellipse cx="14" cy="16" rx="5" ry="8"/><path d="M12 8 8 3m8 5 4-5M9 13l-5-2m5 5-5 1m6 3-3 3m12-10 5-2m-5 5 5 1m-6 3 3 3"/>',
'c3':'<path d="M6 15q10-13 18 0-8 13-18 0Zm0 0-5-6v12z"/><circle cx="19" cy="14" r="1"/>'
}
ORDER=('b2','c1','a3','c2','a1','b3','a2','c3','b1')
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());di='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    arr='←' if di=='rtl' else '→'
    h=''.join(f'<div class="strip"><p>{e(k)}</p><div class="arrows"><i></i>{arr}<i></i>{arr}<i></i></div></div>' for k in ('field','garden','pond'))
    cards=''.join(f'<div class="card"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 30" fill="none" stroke="#111" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg><p>{e(k)}</p></div>' for k in ORDER)
    p=P/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{tag}" dir="{di}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{di}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="rule">{e('setup')}</p><p class="rule">{e('move')}</p><div class="strips">{h}</div>
<div class="cards">{cards}</div><p class="key">{e('key')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
