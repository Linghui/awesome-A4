from pathlib import Path
from html import escape as e
import json,re
R=Path(__file__).resolve().parent
ART={
'bat':'<path d="M70 42C58 24 44 24 17 21Q31 35 24 52Q38 44 46 61Q52 52 67 65L80 76L93 65Q108 52 114 61Q122 44 136 52Q129 35 143 21C116 24 102 24 90 42L88 28L80 35L72 28Z"/><circle cx="76" cy="45" r="1.6" fill="#222"/><circle cx="84" cy="45" r="1.6" fill="#222"/>',
'sport':'<path d="M41 73L80 35Q95 16 106 12Q127 12 122 28Q118 35 101 45L54 77L49 83L37 79Z"/><path d="M49 65l8 8M54 61l8 8"/><circle cx="110" cy="65" r="10"/><path d="M104 57q9 6 10 15"/>',
'flower':'<path d="M81 51v33M81 71Q69 58 58 63Q62 77 81 75M82 66Q94 52 104 56Q100 72 82 72"/><path d="M74 36Q57 18 68 14Q74 10 80 22Q90 9 97 17Q103 24 89 36Q107 33 105 43Q101 52 89 47Q89 59 80 57Q72 58 73 46Q57 50 55 42Q56 34 74 36Z"/><circle cx="81" cy="39" r="6"/>',
'coins':'<ellipse cx="67" cy="46" rx="24" ry="9"/><path d="M43 46v24c0 12 48 12 48 0V46M43 54c0 12 48 12 48 0M43 62c0 12 48 12 48 0"/><circle cx="109" cy="54" r="16"/><circle cx="109" cy="54" r="12"/><path d="M109 48v13"/>',
'avocado':'<path d="M62 26C68 7 90 7 98 25C101 42 119 52 117 68C112 94 49 94 44 68C43 52 59 44 62 26Z"/><path d="M66 28C72 12 88 13 94 28C97 43 112 55 111 66C108 87 54 87 50 66C49 56 64 41 66 28Z"/><circle cx="80" cy="61" r="14"/>',
'lawyer':'<circle cx="77" cy="28" r="15"/><path d="M46 74V64Q46 48 68 45L77 56L86 45Q101 47 104 57M62 49l15 22 14-24M77 56v18"/><rect x="95" y="59" width="37" height="23" rx="3"/><path d="M105 59v-7h17v7M95 68h37"/>',
'bench':'<path d="M31 66h98v8H31zM42 74v10M118 74v10M39 66V31h82v35M39 44h82M39 56h82"/><path d="M51 32v34M109 32v34"/>',
'bank':'<path d="M36 39L80 13L124 39ZM41 74h78v7H41zM48 43v26M64 43v26M96 43v26M112 43v26M75 68V50h10v18"/><circle cx="80" cy="30" r="5"/>',
'mango':'<path d="M90 22C119 25 124 44 113 63C104 81 74 86 56 76C40 64 49 46 65 39C72 35 75 24 90 22Z"/><path d="M88 25q8-13 21-12M100 16q8 13 25 10q-9-13-25-10M56 67q4 8 17 9"/>',
'sleeve':'<path d="M38 34L60 23Q80 42 100 23L123 34L137 55L119 66L109 57V82H51V57L41 66L23 55Z"/><path d="M100 23L109 57M123 34L137 55L119 66L109 57Z" fill="#ddd"/><path d="M116 57l13-8"/>',
'crab':'<path d="M54 60q0-15 26-15t26 15q0 13-26 13T54 60ZM63 47l-4-14M96 47l5-14M55 60L40 53L35 36M106 60l15-7 4-17M56 64L45 67l-5 8M63 70l-6 7v5M104 64l11 3 5 8M97 70l6 7v5"/><circle cx="59" cy="32" r="3"/><circle cx="101" cy="32" r="3"/><path d="M35 38q-17-8-12-19l10 8 6-12q9 13-4 23M125 38q17-8 12-19l-10 8-6-12q-9 13 4 23"/>',
'sit':'<circle cx="78" cy="25" r="10"/><path d="M60 54H98v8H60zM60 54V36H51v45M96 62v19M77 36L72 56H95l7 20h12M76 40l9 10h11"/>',
'eye':'<path d="M28 50Q80 1 132 50Q80 99 28 50Z"/><circle cx="80" cy="50" r="17"/><circle cx="80" cy="50" r="8" fill="#222"/><path d="M46 36l-9-10M58 30l-5-13M100 30l5-13M114 36l9-10"/>',
'spring':'<path d="M22 70Q42 64 46 47Q55 7 86 26Q92 30 94 47L109 70M22 71Q45 69 60 78Q83 90 108 75L139 69M75 50Q70 41 61 47Q55 52 61 56Q83 54 94 69Q106 76 127 62M80 53q12-3 17 5M110 72q10-1 16-7"/><path d="M57 41l9-4 10 3M56 66l8-4M104 82l11-3"/>'}
CSS='''@page{size:A4;margin:10mm}*{box-sizing:border-box}html{font:12pt/1.48 'Noto Sans',sans-serif;color:#171717}:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}:lang(zh) h1,:lang(zh) strong{font-weight:400}:lang(ar){font-family:'Noto Sans Arabic',sans-serif}body,h1,h2,p,figure{margin:0}main{max-width:190mm;margin:auto}header{padding:4mm 0;border-block:2px solid #222;margin:0 0 4mm}h1{font-size:25pt;line-height:1.25}header p{margin-top:2mm}.task{margin:2mm 0 4mm}.panels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm}.panels figure{border:1px solid #555;padding:3mm;text-align:center}.tag{display:inline-block;border:1px solid #555;border-radius:50%;min-width:7mm;font-weight:bold}.panels svg{display:block;width:100%;height:41mm;margin:.5mm auto}.word{border-bottom:2px solid #333;font-weight:bold}.answer{margin:4mm 0;padding:3mm;border:1px dashed #777}.answer h2{font-size:13pt;margin-bottom:1.4mm}.answer p+p{margin-top:1.4mm}.replay{margin-top:4mm}.replay p+p{margin-top:2mm}footer{margin-top:4mm;padding-top:2mm;border-top:1px solid #777;font-size:9pt} @media screen and (max-width:530px){main{padding:3mm}.panels svg{height:25mm}h1{font-size:19pt}}'''
def page(t,l):
    diagrams=[]
    for i,letter in enumerate('AB',1):
        art=t[f'art{i}']; assert re.search(r'(?<!\w)'+re.escape(t['word'])+r'(?!\w)',t[f's{i}']) or l=='zh'
        sentence=e(t[f's{i}']).replace(e(t['word']),f'<span class="word">{e(t["word"])}</span>',1)
        diagrams.append(f'<figure><bdi class="tag">{letter}</bdi><svg viewBox="0 0 160 94" role="img" aria-label="{e(t[f"img{i}"])}" data-art="{art}"><g fill="none" stroke="#222" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ART[art]}</g></svg><figcaption>{sentence}</figcaption></figure>')
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    return f'''<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t['title'])}</title><style>{CSS}</style><main><header><h1>{e(t['title'])}</h1><p>{e(t['summary'])}</p></header><p class="task">{e(t['task'])}</p><div class="panels">{''.join(diagrams)}</div><section class="answer"><h2>{e(t['check'])}</h2><p><bdi>A</bdi> · {e(t['a1'])}</p><p><bdi>B</bdi> · {e(t['a2'])}</p></section><section class="replay"><p>{e(t['replay'])}</p><p>{e(t['instructions'])}</p></section><footer><bdi>CC0 1.0</bdi></footer></main></html>'''
if __name__=='__main__':
    for f in sorted((R/'translations').glob('*.json')):
        out=R/'editions'/f.stem;out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
