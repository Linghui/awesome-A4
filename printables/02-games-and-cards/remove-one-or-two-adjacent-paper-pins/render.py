from html import escape
from pathlib import Path
import json
R=Path(__file__).resolve().parent
BRIDGE=R.name.startswith('bridge-')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10.3pt/1.29 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:12mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.12}header{border-bottom:.26mm solid #555;padding-bottom:2mm;margin-bottom:2.5mm}header p{margin-top:.95mm}h2{font-size:10.8pt;margin-top:1.9mm}.spec,footer{font-size:9pt}.solution{border:.24mm solid #777;padding:2mm 3mm;margin-top:2.6mm}.solution h2{margin-top:0}figure{margin:2mm auto;direction:ltr;text-align:center}svg{display:block;margin:auto}.track{display:grid;direction:ltr;grid-template-columns:repeat(8,20mm);justify-content:center;margin:2.5mm auto}.track .slot{height:20mm;border:.27mm solid #555;border-right:0}.track .edge{border-right:.27mm solid #555}.track small{text-align:center;padding-top:1mm}.tiles{display:grid;direction:ltr;grid-template-columns:repeat(8,19mm);justify-content:center;padding:1mm 0 2.5mm}.tile{border:.24mm dashed #444;border-right:0;height:17mm;display:grid;place-items:center}.tile:last-child{border-right:.24mm dashed #444}.rtl{font:10.3pt/1.46 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:1.8mm}"""
COORDS=[(138,10),(30,29),(65,29),(30,49),(138,49),(65,68),(138,68)]
LINKS=[(0,4,1),(1,2,1),(1,3,1),(3,4,1),(4,6,1),(5,6,2)]
def digits(lang):
    return '٠١٢٣٤٥٦٧٨٩' if lang=='ar' else '0123456789'
def islands(lang,sol=False):
    g=[]
    if sol:
        for i,j,n in LINKS:
            (x,y),(X,Y)=COORDS[i],COORDS[j]
            for off in ([-1.45,1.45] if n==2 else [0]):
                dx=off if x==X else 0;dy=off if y==Y else 0
                g.append(f'<path d="M{x+dx} {y+dy}L{X+dx} {Y+dy}" stroke="#111" stroke-width=".72"/>')
    for i,((x,y),n) in enumerate(zip(COORDS,[1,2,1,2,3,2,3])):
        g.append(f'<circle cx="{x}" cy="{y}" r="6" fill="white" stroke="#111" stroke-width=".60"/><text x="{x}" y="{y+1.8}" font-size="5.6" font-weight="bold" text-anchor="middle">{digits(lang)[n]}</text><text x="{x+8}" y="{y-4.5}" font-size="4.0">{chr(65+i)}</text>')
    w,h=(98,47) if sol else (159,77)
    return f'<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="5 0 155 77" font-family="Arial, Noto Sans Arabic, sans-serif" aria-hidden="true">{"".join(g)}</svg></figure>'
def pin_track(lang):
    return '<div class="track" dir="ltr">'+'<div class="slot"></div>'*7+'<div class="slot edge"></div>'+''.join(f'<small>{n}</small>' for n in digits(lang)[1:9])+'</div>'
def pin_cut():
    v='<div class="tile"><svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="12mm" viewBox="0 0 12 12" aria-hidden="true"><path d="M6 1.3C7.7 1.3 8 3 7 4C7 5.4 8.8 6 8.8 8C8.8 11 3.2 11 3.2 8C3.2 6 5 5.4 5 4C4 3 4.3 1.3 6 1.3Z M4.3 7H7.7" stroke="#151515" stroke-width=".54" fill="none"/></svg></div>'
    return f'<div class="tiles" dir="ltr">{v*8}</div>'
for f in sorted((R/'translations').glob('*.json')):
    l=f.stem; loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
    t=json.loads(f.read_text(encoding='utf8'))
    def e(k):return escape(t[k])
    def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
    layout=block('setup')+islands(l)+block('play')+block('example')+f'<div class="solution">{block("check")}{islands(l,True)}</div>'+block('replay') if BRIDGE else block('setup')+pin_track(l)+block('play')+block('example')+f'<div class="solution">{block("check")}</div>'+block('replay')+f'<h2>{e("cut")}</h2>'+pin_cut()
    p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
    <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
    {layout}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
