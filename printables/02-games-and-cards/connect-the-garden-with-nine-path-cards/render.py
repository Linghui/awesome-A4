from pathlib import Path
from html import escape as e
import json
R=Path(__file__).resolve().parent
CARDS=('start','end','straight','straight','straight','bend','bend','bend','bend')
PATHS={'start':'M50 50H100','end':'M0 50H50','straight':'M0 50H100','bend':'M0 50H34Q50 50 50 66V100'}
CSS='''@page{size:A4;margin:10mm}*{box-sizing:border-box}html{font:10.5pt/1.36 'Noto Sans',sans-serif;color:#161616}:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}:lang(zh) h1,:lang(zh) b{font-weight:400}:lang(ar){font-family:'Noto Sans Arabic',sans-serif}body,h1,p,figure{margin:0}main{max-width:190mm;margin:auto}header{padding:2.2mm 0;border-block:2px solid #222;margin:0 0 2.9mm}h1{font-size:21pt;line-height:1.19}header p{margin-top:1.2mm}.rules p+p{margin-top:1.3mm}.example{display:flex;gap:2.5mm;align-items:center;border-top:1px solid #666;padding-top:1.4mm;margin-top:2mm}.example svg{flex:none;width:26mm;height:13mm}.example figcaption{font-size:9.6pt}.cut{text-align:center;margin:2mm 0 .8mm}.cards{display:table;direction:ltr;margin:0 auto;border-collapse:collapse}.row{display:table-row}.card{display:table-cell;position:relative;width:36mm;height:36mm;background:white;border:1px dashed #555}.card svg{display:block;width:100%;height:100%;position:absolute;inset:0;overflow:visible}.label{position:absolute;inset:64% 1mm auto;text-align:center;font-size:9pt;line-height:1.15;direction:inherit}footer{text-align:center;margin-top:1.5mm;font-size:8pt}@media screen and (max-width:530px){main{padding:2mm}.card{width:min(36mm,28vw);height:min(36mm,28vw)}}'''
def card(k,t,l):
    endpoint=k in ('start','end')
    marker=('<circle cx="50" cy="50" r="9" fill="#fff" stroke="#191919" stroke-width="2.8"/>' if k=='start' else '<rect x="42" y="42" width="16" height="16" rx="1" fill="white" stroke="#191919" stroke-width="2.8"/>') if endpoint else ''
    label=f'<div class="label" dir="{"rtl" if l=="ar" else "ltr"}">{e(t[k])}</div>' if endpoint else ''
    return f'<div class="card" data-kind="{k}"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{PATHS[k]}" fill="none" stroke="#191919" stroke-width="3.2"/>{marker}</svg>{label}</div>'
def page(t,l):
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    rows=''.join('<div class="row">'+''.join(card(k,t,l) for k in CARDS[n:n+3])+'</div>' for n in (0,3,6))
    eg='<svg viewBox="0 0 100 50" aria-hidden="true"><path d="M0 25h71q4 0 4 5v20" fill="none" stroke="#111" stroke-width="2.3"/><path d="M.5.5h99v49h-99zM50 0v50" fill="none" stroke="#666" stroke-width="1" stroke-dasharray="2 2"/></svg>'
    return f'''<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t['title'])}</title><style>{CSS}</style><main><header><h1>{e(t['title'])}</h1><p>{e(t['summary'])}</p></header><section class="rules"><p>{e(t['instructions'])}</p><p>{e(t['turn'])}</p><p>{e(t['win'])}</p><p>{e(t['replay'])}</p></section><figure class="example">{eg}<figcaption>{e(t['example'])}</figcaption></figure><p class="cut">{e(t['cut'])}</p><div class="cards">{rows}</div><footer><bdi>CC0 1.0</bdi></footer></main></html>'''
if __name__=='__main__':
    for f in (R/'translations').glob('*.json'):
        out=R/'editions'/f.stem; out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
