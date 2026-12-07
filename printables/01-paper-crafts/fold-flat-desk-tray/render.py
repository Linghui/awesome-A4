#!/usr/bin/env python3
import json
from html import escape
from pathlib import Path
HERE=Path(__file__).resolve().parent
LANG=('en','zh','es','fr','sw','pt','ar')
A='M10 30V12H17L18 7H22L23 12H35V5H145V12H157L158 7H162L163 12H170V30V94V112H163L162 117H158L157 112H145V119H35V112H23L22 117H18L17 112H10V94Z'
CUT='M35 12V30M145 12V30M35 94V112M145 94V112'
SLOT='M54 11V19M126 11V19M54 105V113M126 105V113'
FOLD='M35 30H145M35 94H145M35 30V94M145 30V94M10 30H35M145 30H170M10 94H35M145 94H170'
assert 23>19>18 and 6<8 and 145-35==110 and 94-30==64 and 30-5==25
def draw(v):
    return f'''<svg viewBox="0 0 180 133" role="img" aria-label="{escape(v['net'])}" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="#171717" stroke-width=".40" stroke-linecap="round" stroke-linejoin="round"><path d="{A}"/><path d="{CUT}"/><path d="{SLOT}" stroke-width=".68"/><path d="{FOLD}" stroke-dasharray="2.1 1.35"/><path d="M80 130H100m-20-1.25v2.5m20-2.5v2.5"/></g>
<g fill="#161616" text-anchor="middle" font-size="4.2"><text x="90" y="62">{escape(v['base'])}</text><text x="90" y="72">{escape(v['size'])}</text><text x="90" y="126.9">{escape(v['ruler'])}</text></g>
<g font-size="3.8" font-weight="700" text-anchor="middle"><text x="20" y="23">A</text><text x="160" y="23">B</text><text x="20" y="105">C</text><text x="160" y="105">D</text><text x="60" y="16.5">A</text><text x="120" y="16.5">B</text><text x="60" y="110.5">C</text><text x="120" y="110.5">D</text></g></svg>'''
def html(lang,v):
    e=escape
    lines=''.join(f'<li>{e(x)}</li>' for x in v['steps'])
    css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;padding:12mm 15mm;font-family:"Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif;color:#141414;font-size:10.3pt;line-height:1.34}header{padding-bottom:3mm;border-bottom:.3mm solid #111}h1{font-size:23pt;line-height:1.15;margin:0 0 1.4mm}p{margin:0 0 2mm}h2{font-size:12pt;margin:3mm 0 1mm}svg{width:180mm;height:133mm;display:block;direction:ltr}ol{padding-inline-start:6mm;margin:1mm 0 3mm}li{padding-inline-start:1mm;margin-bottom:1.7mm}.key{display:flex;gap:6mm;margin:2.5mm 0 1mm}.key i{display:inline-block;width:11mm;height:1mm;margin-inline-end:1.4mm;border-top:.5mm solid}.key .dash{border-top-style:dashed}footer{color:#353535;border-top:.2mm solid #8a8a8a;padding-top:2mm;font-size:8pt}'''
    return f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(v['title'])}</title><style>{css}</style><main><header><h1>{e(v['title'])}</h1><p>{e(v['summary'])}</p></header><div class="key"><span><i></i>{e(v['cut'])}</span><span><i class="dash"></i>{e(v['fold'])}</span></div>{draw(v)}<h2>{e(v['heading'])}</h2><ol>{lines}</ol><p>{e(v['finish'])}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
def main():
    v={k:json.loads((HERE/'translations'/f'{k}.json').read_text(encoding='utf-8')) for k in LANG}
    assert all(len(d['steps'])==4 and set(d)==set(v['en']) for d in v.values())
    i18n={k:{'title':d['title'],'summary':d['summary'],'instructions':d['print']} for k,d in v.items()}
    meta=dict(id=HERE.name,category='01-paper-crafts',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['scissors'],ink_friendly=True,tags=['paper-craft','folding','organization','tray'],languages=list(LANG),created_at='2026-12-07',i18n=i18n)
    for lang in ('en','zh'):
        for f in ('title','summary','instructions'):meta[f+'_'+lang]=i18n[lang][f]
    (HERE/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    for lang,d in v.items():
        out=HERE/'editions'/lang/'source.html'
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(html(lang,d),encoding='utf-8')
if __name__=='__main__':main()
