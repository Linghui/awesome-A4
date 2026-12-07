from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#111;font:11pt/1.45 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,p,figure{margin:0}h1{font-size:22pt;line-height:1.13}header{border-bottom:.25mm solid #333;padding-bottom:3mm;margin-bottom:3mm}header p,.note{margin-top:1.4mm}.small,figcaption,footer{font-size:10pt}.tables{display:flex;align-items:end;justify-content:center;gap:4mm;direction:ltr;margin:5mm 0}.tables figure{text-align:center}.tables svg{display:block;margin:1mm auto}.pieces{margin:4mm auto 0;width:120mm;display:grid;grid-template-columns:repeat(4,1fr);direction:ltr;gap:1mm}.strip{height:16.5mm;width:28.5mm;border:.3mm dashed #555;display:grid;place-items:center}.strip svg{width:12mm;height:12mm}.rtl{font-family:'Noto Sans Arabic',sans-serif;line-height:1.55}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1{font-weight:400}footer{margin-top:4mm}"""
CIRC='<circle cx="10" cy="10" r="6.8"/>'
TRI='<path d="m10 2 8 15H2Z"/>'
PAT=('011','100','01')
def sym(v):return TRI if v=='1' else CIRC
def mat(small):
    w,h=(14,9) if small else (29,17);top=7;floor=top+3*h;length=3*w+4
    s=[]
    for i,st in enumerate(PAT):
        x=i*w+2;s.append(f'<text x="{x+w/2}" y="4.5" text-anchor="middle">{"ABC"[i]}</text>')
        for j in range(3):
            y=floor-(j+1)*h
            if small and j>=len(st):continue
            s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#777" stroke-width=".28"/>')
            if small:
                s.append(f'<g transform="translate({x+w/2-3.4},{y+h/2-3.4}) scale(.34)" stroke="#222" fill="none" stroke-width="1.8">{sym(st[j])}</g>')
    s.append(f'<path d="M1 {floor}h{length-2}" stroke="#111" stroke-width="1"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Arial" font-size="4" width="{length}mm" height="{floor+2}mm" viewBox="0 0 {length} {floor+2}">{"".join(s)}</svg>'
strip=lambda c:f'<div class="strip"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" stroke="#111" stroke-width="1.7" fill="none">{sym(c)}</svg></div>'
tiles=''.join(strip(c) for c in '00001111')
for f in (P/'translations').glob('*.json'):
    l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';tag={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    def e(k):return escape(t[k]).replace('(A)','(<bdi>A</bdi>)') if k=='example' and l=='ar' else escape(t[k])
    p=P/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(f'''<!doctype html><html lang="{tag}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style>
<main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="small">{e('print')}</p></header>
<p class="note">{e('setup')}</p><p class="note">{e('move')}</p><p class="note">{e('end')}</p>
<div class="tables"><figure>{mat(True)}<figcaption dir="{d}">{e('guide')}</figcaption></figure><figure>{mat(False)}<figcaption dir="{d}">{e('mat')} · {e('ground')}</figcaption></figure></div>
<p class="note">{e('example')}</p><div class="pieces">{tiles}</div><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
