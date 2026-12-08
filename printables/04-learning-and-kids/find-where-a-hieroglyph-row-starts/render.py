from html import escape
from pathlib import Path
import json
R=Path(__file__).resolve().parent
BIRDS=R.name.startswith('find-where')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;font:11pt/1.32 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:22pt;line-height:1.13}header{border-bottom:.27mm solid #555;padding-bottom:2mm;margin-bottom:2.8mm}header p{margin-top:1.2mm}h2{font-size:11pt;margin-top:2.2mm}.spec,footer{font-size:9pt}.answer{padding:2mm 3mm 2.5mm;border:.24mm solid #777;margin-top:2.5mm}.answer h2{margin-top:0}figure{direction:ltr;margin:3mm 0}.rtl{font:10.5pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2.5mm}"""
def label(c,y):
    return f'<text x="9" y="{y}" font-family="Arial" font-weight="bold" font-size="6" fill="#151515" stroke="none">{c}</text>'
def bird(x,y,faces_right):
    # Base geometry faces left (the beak is at x=-17, the tail at x=22).
    flip=-1 if faces_right else 1
    return f"""<g transform="translate({x} {y}) scale({flip} 1)">
    <path d="M-17 -3l5 -1.6q2.7 -6.6 8.4 -2.1q3 2.5 1.8 6.7q7 -1 11.3 2.4l11.7 -5.3l-5.2 7.8q-3.6 4.2 -12 4h-6q-9.5 -1.4 -9.8 -11.5Z"/>
    <path d="M3 8v4.2m6 -4v4.2M.5 12.2h4.7m2 0H12M0 2.7q5 3 10 1.5"/><circle cx="-8.7" cy="-4.9" r=".47" fill="#222" stroke="none"/></g>"""
def marks(x,y,k):
    forms=['<rect x="-6" y="-6" width="12" height="12" rx="1.4"/><path d="M-3 0H3M0-3V3"/>','<circle cx="0" cy="0" r="6.2"/><circle cx="0" cy="0" r="2.3"/>','<path d="M0 -8L7 0L0 8L-7 0Z M0 -3L2.7 0L0 3L-2.7 0Z"/>']
    return f'<g transform="translate({x} {y})">{forms[k]}</g>'
def examples():
    if BIRDS:
        ys=[14,40,66];rows=[[marks(53,14,0),bird(94,13,False),marks(135,14,1)],[marks(53,40,1),bird(94,39,True),marks(135,40,2)],[marks(53,66,2),marks(94,66,0),marks(135,66,1)]]
        body=''.join(label(c,y+2)+f'<rect x="24" y="{y-11}" width="139" height="23" rx="2.2" stroke="#888" stroke-width=".28"/>'+''.join(row) for c,y,row in zip('ABC',ys,rows))
        h=80
    else:
        # Joins x=45 and x=137 define all three 92-mm intervals.
        body=label('A',19)+label('B',43)+'''<path d="M45 17H137 M34 11L45 17L34 23 M148 11L137 17L148 23
        M45 41H137 M56 35L45 41L56 47 M126 35L137 41L126 47"/>
        <rect x="29" y="62" width="124" height="17" rx=".7" stroke="#777" stroke-width=".28" stroke-dasharray="1.3 1.3"/>
        <path d="M45 65V75 M137 65V75 M37 70H145" stroke-width=".34"/>'''
        h=83
    return f'<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="180mm" height="{h}mm" viewBox="0 0 180 {h}" aria-hidden="true"><g fill="none" stroke="#151515" stroke-linecap="round" stroke-linejoin="round" stroke-width=".72">{body}</g></svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
    lang=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang);d='rtl' if lang=='ar' else 'ltr'
    t=json.loads(f.read_text(encoding='utf8'))
    def e(k):return escape(t[k])
    def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
    p=R/'editions'/lang;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
    <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
    {block('start')}{examples()}{block('play')}<section class="answer">{block('check')}</section>{block('replay')}
    <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
