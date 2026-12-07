#!/usr/bin/env python3
import json
from html import escape
from pathlib import Path

HERE=Path(__file__).resolve().parent
LANG=('en','zh','es','fr','sw','pt','ar')
TRI='M8 49H92L50 7Z'
FLAP='M29 28H71L50 49Z'

def diagrams():
    paths=[
        '<path d="M27 6H73V52H27Z"/><path class="dash" d="M27 52L73 6"/><path class="arrow" d="M32 11Q62 14 68 46"/>',
        f'<path d="{TRI}"/><path class="dash" d="M29 28L50 49L71 28"/><path class="arrow" d="M11 44Q17 11 45 10"/><path class="arrow" d="M89 44Q83 11 55 10"/>',
        f'<path d="{TRI}"/><path class="dash" d="M29 28H71"/><path class="arrow" d="M50 12V44"/>',
        f'<path d="{TRI}"/><path d="{FLAP}"/><path class="arrow" d="M13 43Q23 13 46 14"/><path class="arrow" d="M87 43Q77 13 54 14"/><path class="dash arrow" d="M50 16V35"/>',
        '<path d="M23 9H71V51H23Z" stroke="#777"/><path d="M47 9H71V33Z" fill="#eee"/><path class="arrow" d="M92 10L72 24"/>'
    ]
    return [f'<svg viewBox="0 0 100 57" aria-hidden="true"><defs><marker id="a{i}" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path fill="#111" stroke="none" d="M0 0L5 2.5L0 5Z"/></marker></defs><g stroke="#111" stroke-width="1.5" stroke-linejoin="round" fill="none" style="--m:url(#a{i})">{p}</g></svg>' for i,p in enumerate(paths)]

def html(lang,v):
    e=escape
    cards=''.join(f'<li>{d}<p>{e(x)}</p></li>' for d,x in zip(diagrams(),v['steps']))
    nets='<svg viewBox="0 0 174 79" class="net" aria-hidden="true"><g stroke="#111" stroke-width=".28" fill="none"><path d="M8 1H80V73H8Z M94 1H166V73H94Z"/><path stroke-dasharray="1.5 1" d="M8 73L80 1 M94 73L166 1"/><path d="M77 77H97 M77 76V78 M97 76V78"/></g></svg>'
    css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;padding:11mm 15mm;color:#111;font:10pt/1.39 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}
h1{font-size:23pt;line-height:1.2;margin:0 0 1.5mm}h2{font-size:13pt;margin:4mm 0 1mm}p{margin:0 0 2mm}header{border-bottom:.3mm solid #111;padding-bottom:2mm}small{font-size:9pt}.net{width:174mm;height:79mm;display:block;margin:auto}ol{display:grid;grid-template-columns:repeat(3,1fr);gap:2.3mm 3mm;margin:2mm 0 3mm;padding:0;list-style:none;counter-reset:step}
li{counter-increment:step;position:relative;border:.2mm solid #aaa;border-radius:2mm;padding:2mm 2.4mm 1mm;break-inside:avoid;font-size:9pt;line-height:1.37}li::before{content:counter(step);font-weight:700;position:absolute;inset-inline-start:2.3mm;top:1.4mm}li svg{display:block;width:32mm;height:18mm;margin:0 auto 1mm;direction:ltr}.dash{stroke-dasharray:4 3}.arrow{marker-end:var(--m)}
footer{border-top:.25mm solid #aaa;padding-top:2mm;font-size:8pt}'''
    return f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(v['title'])}</title><style>{css}</style><main><header><h1>{e(v['title'])}</h1><p>{e(v['summary'])}</p></header><h2>{e(v['cut_title'])}</h2><p>{e(v['print'])} {e(v['key'])}</p>{nets}<p style="text-align:center"><small>{e(v['ruler'])}</small></p><h2>{e(v['fold_title'])}</h2><ol>{cards}</ol><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''

def main():
    v={k:json.loads((HERE/'translations'/f'{k}.json').read_text(encoding='utf-8')) for k in LANG}
    assert all(len(d['steps'])==5 and set(d)==set(v['en']) for d in v.values())
    i18n={k:{'title':d['title'],'summary':d['summary'],'instructions':d['print']+' '+d['key']} for k,d in v.items()}
    meta=dict(id=HERE.name,category='01-paper-crafts',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['scissors'],ink_friendly=True,tags=['paper-craft','origami','reading','bookmark'],languages=list(LANG),created_at='2026-12-07',i18n=i18n)
    for lang in ('en','zh'):
        for f in ('title','summary','instructions'):meta[f+'_'+lang]=i18n[lang][f]
    (HERE/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    for lang,d in v.items():
        out=HERE/'editions'/lang/'source.html'
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(html(lang,d),encoding='utf-8')
if __name__=='__main__':main()
