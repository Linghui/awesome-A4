from pathlib import Path
from html import escape
import json
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:12pt/1.5 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,p,figure{margin:0}h1{font-size:24pt;line-height:1.15}header{border-bottom:.3mm solid;padding-bottom:4mm;margin-bottom:5mm}header p{margin-top:1.5mm}.small,footer{font-size:10pt}.panels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm;margin:6mm 0}.panel{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2mm}.panel svg{display:block;width:100%;height:auto}figcaption{font-size:11pt;margin:2mm 0}.note{margin:4mm 0}.box{margin:5mm 0;border-top:.3mm solid #555;padding-top:4mm}.rtl{font:11.6pt/1.56 'Noto Sans Arabic',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}"""
palm='<path d="M40 60c0-6-4-12-11-16l-12-7c-3-3 0-7 4-5l9 4-4-19c-1-5 5-7 7-2l5 14-2-20c0-5 6-5 7-1l3 21 1-19c0-5 6-5 7 0l1 20 4-13c1-4 6-3 6 1l-1 17c0 8-2 16-7 25z" fill="#f3f3f3" stroke="#222" stroke-width="1.5"/>'
circle='<circle cx="47" cy="39" r="11" fill="white" stroke="#333" stroke-width="1.4"/><path d="m47 33 5 10H42z" fill="none" stroke="#333" stroke-width="1.2"/>'
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k])
    def box(k,s):return f'<figure class="panel"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 84 65" aria-hidden="true">{s}</svg><figcaption>{e(k)}</figcaption></figure>'
    panels=box('tube',circle)+box('palm',palm)+box('both',palm+circle)
    out=P/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(f'''<!doctype html><html lang="{tag}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p>{e('diagram')}</p><div class="panels">{panels}</div><p class="note">{e('setup')}</p><p class="box">{e('compare')}</p>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
