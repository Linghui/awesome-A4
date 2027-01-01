"""Add reviewed crawlable details for existing Tamil and Indonesian four-box story worksheets.

Only staged Pages files are planned; existing PDFs and unrelated routes are
unchanged. All paths and byte/summary identities fail closed before writes.
"""
import hashlib
import json
import re
from html import escape as h
from xml.etree import ElementTree as ET
from PIL import Image
from stage_partial_details import require, one, path, CORE, LIC, NS, UP
from build_discovery import document, ORIGIN, _PilotLinks
from page_tools import NATIVE, GLOBE
from stage_partial_gallery_locales import pilot_items

WORK = "one-story-four-windows"
CATEGORY = "08-art-and-mindfulness"
# Same existing Tamil and Indonesian PDFs. Only page guide, metadata and navigation are new.
TARGETS = {
    "ta": ("தமிழ்", "மொழி", "PDF-ஐப் பதிவிறக்கவும்", "பிற தமிழ் அச்சுப் பொருட்கள்", "முன்னோட்டத்தைப் பெரிதாகப் பார்க்கவும்",
           "நான்கு படங்களில் கதையை மீண்டும் சொல்லும் பயிற்சி — இலவச A4 PDF", "AI உதவியுடன் மொழிபெயர்க்கப்பட்டது; தமிழைத் தாய்மொழியாகக் கொண்ட ஒருவரால் இன்னும் சரிபார்க்கப்படவில்லை.",
           "3c166ebccd9761846d5b72760d2b44806a4f4fc74188e428460456256a418db4", "6bef4a4fc098888d6c57fa822bff7a8e0d7662980e6843deb031731baf92df5b"),
    "id": ("Bahasa Indonesia", "Bahasa", "Unduh PDF", "Lembar cetak lain dalam bahasa Indonesia", "Perbesar pratinjau",
           "Menceritakan Kembali Kisah dalam Empat Gambar – Lembar A4 Gratis",
           "Diterjemahkan dengan bantuan AI; belum ditinjau oleh penutur asli bahasa Indonesia.",
           "feb7121475f41a02f71739e87b3065b28aab26da276ab2e59e3d1b1b4829de07", "dcab3987acde68738d9c690dd846ce57a4971cca6894dcbf9002301fc73e607b"),
}
GUIDE = {"ta": ("பயன்படுத்துவது எப்படி", (
    "உண்மையில் நடந்த ஒரு சாதாரண நிகழ்வைத் தேர்ந்தெடுக்கவும். தனிப்பட்ட அல்லது பகிர விரும்பாத அனுபவங்களைச் சொல்ல வேண்டியதில்லை.",
    "தொடக்கம், மாற்றம், ஒருவர் செய்த செயல், முடிவு ஆகியவற்றை நான்கு பெட்டிகளில் வரையவும். சொற்களை எழுத வேண்டாம்.",
    "உங்கள் படங்களைப் பார்த்துக் கதையைச் சொல்லுமாறு ஒரு நண்பரிடம் கேளுங்கள். இருவரின் கதைகளையும் ஒப்பிடுங்கள். பேச விரும்பாவிட்டால் உங்கள் முறையைத் தவிர்க்கலாம்.",
)), "id": ("Cara menggunakan", (
    "Pilih peristiwa sehari-hari yang benar-benar terjadi, seperti berjalan-jalan atau bermain. Tidak perlu mengungkap informasi pribadi atau pengalaman yang tidak ingin dibagikan.",
    "Gambarkan awal, perubahan, tindakan seseorang, dan akhir peristiwa dalam empat kotak. Gunakan gambar saja, tanpa kata-kata.",
    "Mintalah teman menceritakan kembali peristiwa itu berdasarkan gambarmu, lalu bandingkan kedua cerita. Siapa pun boleh melewati giliran jika tidak ingin bercerita.",
))}
ROW_COPY = {
    "ta": ("ஒரு கதை, நான்கு படங்கள்", "A4 · உண்மை அளவு · ஒரு பக்கம்"),
    "id": ("Satu cerita, empat gambar", "A4 · Ukuran sebenarnya · Satu halaman"),
}
ROUTES = {k: f"works/{WORK}/{k}/" for k in (*CORE, *TARGETS)}

def check_row(row, locale):
    prefix = f"language-gallery/{locale}/{WORK}/"
    require(row["id"] == WORK and row["lang"] == locale and row["category"] == CATEGORY
            and row["pages"] == 1 and row["orientation"] == "portrait", "Wrong story identity")
    require(row["pdf"] == f"language-pilots/{locale}/assets/{WORK}.pdf"
            and row["preview"] == prefix + "thumb.webp"
            and row["preview_pages"] == [prefix + "page-01.webp"], "Wrong story asset path")
    require(row["title"].strip() and row["summary"].strip() and row["instructions"].strip()
            and (row["title"], row["instructions"]) == ROW_COPY[locale]
            and "work" not in row and hashlib.sha256(row["summary"].encode()).hexdigest() == TARGETS[locale][-1],
            "Unreviewed or linked story row")

def link(k, current):
    name = TARGETS[k][0] if k in TARGETS else NATIVE[k]
    if k == current:
        return f'<span class="page-current" lang="{k}" dir="auto" aria-current="page">{h(name)}</span>'
    return f'<a href="{UP+ROUTES[k]}" lang="{k}" dir="auto">{h(name)}</a>'

def detail(locale, row, tracker):
    name, label, download, back, preview, title, disclosure, _, _ = TARGETS[locale]
    route = ROUTES[locale]; exact = ORIGIN+route; hd = row["preview_pages"][0]
    menu = (f'<details class="page-tool page-lang"><summary>{GLOBE}<span>{h(label)} · '
            f'<bdi lang="{locale}">{h(name)}</bdi></span></summary><nav class="page-tool-panel" '
            f'aria-label="{h(label)}">' + ''.join(link(k,locale) for k in ROUTES) + '</nav></details>')
    guide = "<section><h2>" + h(GUIDE[locale][0]) + "</h2><ol>" + "".join(f"<li>{h(step)}</li>" for step in GUIDE[locale][1]) + "</ol></section>"
    body = f"""<header class="discovery-bar"><a class="brand" href="{UP}?lang={locale}">awesome-A4</a><a class="quiet" href="{UP}language-pilots/{locale}/">{h(back)}</a><div class="page-tool-group">{menu}</div></header>
<article><h1>{h(title)}</h1><p class="discovery-lead">{h(row['summary'])}</p><ul class="discovery-facts"><li>{h(row['instructions'])}</li></ul>
<div class="discovery-actions"><a class="primary" href="{UP+row['pdf']}" download>{h(download)} · <bdi>{row['pdf_kb']:.0f} KiB</bdi></a></div>
<figure class="discovery-preview"><a href="{UP+hd}"><img width="311" height="440" src="{UP+row['preview']}" alt="{h(row['title'])}" loading="lazy" decoding="async"></a><figcaption><a href="{UP+hd}">{h(preview)}</a></figcaption></figure>
{guide}<p class="discovery-credits">{h(disclosure)} · <a rel="license" href="{LIC}">CC0 1.0</a></p></article>"""
    j = {"@context":"https://schema.org","@type":"CreativeWork","name":title,"description":row["summary"],
         "url":exact,"inLanguage":locale,"isAccessibleForFree":True,"license":LIC,
         "encoding":{"@type":"MediaObject","contentUrl":ORIGIN+row["pdf"],"encodingFormat":"application/pdf"},"image":ORIGIN+hd}
    return one(document(locale,route,title,row["summary"],body,ROUTES,UP,image=hd,structured=j),"a4-analytics.js?v=11",tracker)

def validate_dir(text, locale, row):
    parsed = _PilotLinks(text)
    require(parsed.lang == ("id-Latn" if locale=="id" else locale) and not parsed.noindex and parsed.canonicals == [ORIGIN+f"language-pilots/{locale}/"],"Wrong or hidden story directory")
    chunks = [m for m in re.finditer(r"<article>(.*?)</article>",text,re.S) if f'href="assets/{WORK}.pdf"' in m.group()]
    require(len(chunks)==1,"Missing/duplicate story directory article")
    m=chunks[0]; anchor=f'<h2>{h(row["title"])}</h2>'
    update=one(m.group(),anchor,f'<h2><a href="../../{ROUTES[locale]}">{h(row["title"])}</a></h2>')
    return text[:m.start()]+update+text[m.end():]

def link_core(page, locale):
    parsed=_PilotLinks(page)
    require(parsed.lang==locale and not parsed.noindex and parsed.canonicals==[ORIGIN+ROUTES[locale]],"Wrong or hidden core story page")
    old=re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">',page)
    require(len(old)==len(CORE) and set(old)=={(k,ORIGIN+ROUTES[k]) for k in CORE},"Core story alternates changed")
    anchor='<meta property="og:type" content="website">'
    page=one(page,anchor,''.join(f'<link rel="alternate" hreflang="{k}" href="{ORIGIN+ROUTES[k]}">\n' for k in TARGETS)+anchor)
    anchor='</nav></details><details class="page-tool page-share"'
    return one(page,anchor,''.join(link(k,locale) for k in TARGETS)+anchor)

def extend(site, earlier):
    """Return a validated combined plan for the existing atomic staging runner."""
    require(site.name=="_site","Only operate on staged Pages artifact")
    catalog=json.loads(path(site,"catalog.json").read_text(encoding="utf-8"))
    w=[x for x in catalog["items"] if x["id"]==WORK]
    require(len(w)==1 and w[0].get("license")=="CC0-1.0" and w[0].get("category")==CATEGORY and w[0].get("pages")==1 and w[0].get("orientation")=="portrait","Missing/changed original paper story")
    changes=dict(earlier); touched=set()
    def pending(f): return changes[f] if f in changes else f.read_bytes()
    def put(f,b):
        require(f not in touched,"Duplicate story output")
        touched.add(f);changes[f]=b
    home=path(site,"index.html").read_text(encoding="utf-8")
    tracker,=re.findall(r'src="(a4-analytics\.js\?v=[1-9][0-9]*)"',home)
    sitemap=path(site,"sitemap.xml"); root=ET.fromstring(pending(sitemap))
    require(root.tag==f"{{{NS}}}urlset","Wrong story sitemap")
    urls=[e.text for e in root.findall(f"./{{{NS}}}url/{{{NS}}}loc")]
    require(len(urls)==len(set(urls)) and all(ORIGIN+ROUTES[k] in urls for k in CORE),"Missing original story routes")
    for locale in TARGETS:
        shard=path(site,f"gallery-data-v1/{locale}.json");data=json.loads(pending(shard))
        require(data["schema"]==1 and data["locale"]==locale and data["universal"] is False,"Wrong story shard")
        rows=[r for r in data["items"] if r["id"]==WORK]
        require(len(rows)==1,"Missing/duplicate story row");row=rows[0];check_row(row,locale)
        directory=path(site,f"language-pilots/{locale}/index.html")
        legacy=[r for r in pilot_items(site,locale) if r["id"]==WORK]
        require(len(legacy)==1 and (row["title"],row["summary"])==(legacy[0]["h2"],legacy[0]["p"]),"Bridge directory/shard mismatch")
        b=path(site,row["pdf"]).read_bytes()
        require(b[:5]==b"%PDF-" and hashlib.sha256(b).hexdigest()==TARGETS[locale][-2] and abs(row["pdf_kb"]-round(len(b)/1024,2))<.0051,"Reviewed story PDF changed")
        for rel,sz in ((row["preview"],(311,440)),(row["preview_pages"][0],(1241 if locale=="id" else 1240,1754))):
            with Image.open(path(site,rel)) as im:
                require(im.format=="WEBP" and im.size==sz,"Wrong story preview size/format");im.load()
        out=site/ROUTES[locale]/"index.html"
        require(out.resolve().is_relative_to(site) and not out.parent.exists() and not out.parent.is_symlink() and not out.parent.parent.is_symlink() and out not in changes and ORIGIN+ROUTES[locale] not in urls,"Unexpected story detail")
        put(out,detail(locale,row,tracker).encode());row["work"]=ROUTES[locale]
        put(shard,json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode())
        put(directory,validate_dir(pending(directory).decode(),locale,row).encode());urls.append(ORIGIN+ROUTES[locale])
    for locale in CORE:
        f=path(site,ROUTES[locale]+"index.html");require(f not in changes,"Core story already in earlier plan");put(f,link_core(f.read_text(encoding="utf-8"),locale).encode())
    ET.register_namespace("",NS)
    for locale in TARGETS: ET.SubElement(ET.SubElement(root,f"{{{NS}}}url"),f"{{{NS}}}loc").text=ORIGIN+ROUTES[locale]
    put(sitemap,ET.tostring(root,encoding="utf-8",xml_declaration=True))
    expected={site/ROUTES[l]/"index.html" for l in ROUTES}|{site/f"gallery-data-v1/{l}.json" for l in TARGETS}|{site/f"language-pilots/{l}/index.html" for l in TARGETS}|{sitemap}
    require(touched==expected and len(touched)==14 and (not earlier or set(earlier)&touched=={sitemap}),"Unexpected story paths or overlap")
    return changes
