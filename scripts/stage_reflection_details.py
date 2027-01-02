"""Add six reviewed reading-reflection details to the pending staged Pages plan."""
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from html import escape as h
from PIL import Image
# Imported only after the bingo plan is prepared. Reuse its exact validation and
# canonical constants, without changing the previous work-specific code/bytes.
from stage_partial_details import require, one, path, CORE, LIC, NS, UP
from build_discovery import document, ORIGIN, _PilotLinks
from page_tools import NATIVE, GLOBE
from stage_partial_gallery_locales import pilot_items

WORK = "paper-reading-reflection-cards"
CATEGORY = "05-productivity-templates"
TARGETS = {
    "vi": ("vi", "Tiếng Việt", "Ngôn ngữ", "Tải PDF", "Kéo và bút", "aa61b3016d53118116844aa183d01e39aefbb6aa310d54aa5bceeb0f8f9fe69e"),
    "zu": ("zu-Latn", "isiZulu", "Ulimi", "Landa i-PDF", "Isikele nepeni", "2b60d21ee2ef0bc718e625e5c579e268311595d7634bfaa1c62af0cdae511b52"),
    "xh": ("xh-Latn", "isiXhosa", "Ulwimi", "Khuphela i-PDF", "Isikere nepeni", "a85bd4d35f6a209a4cfedc7f7bb7660682a63a0cb06ddc5d15e950164d4d3574"),
    "mg": ("mg-Latn", "Malagasy", "Fiteny", "Ampidino ny PDF", "Hety sy penina", "d6c7110b20a1330aaadb37980c2a27ac7f344bafeb75cf5f180452664abb600f"),
    "so": ("so-Latn", "Af-Soomaali", "Luqad", "Soo dejiso PDF", "Maqas iyo qalin", "ea4ee11feed27cdae270d5b0b7c0c66175ea635a6514e282cfaea4ce03f637cb"),
    "af": ("af-Latn", "Afrikaans", "Taal", "Laai die PDF af", "Skêr en pen", "e34a801e66f6714e795b71c1ebeb21e2276bce559ae72cc99e7b279d96281cda"),
}
ROUTES = {k:f"works/{WORK}/{k}/" for k in (*CORE,*TARGETS)}
# All additional languages have valid ISO 639-1 Google hreflang codes.
ALTS = ROUTES

def check_row(row, locale):
    prefix = f"language-gallery/{locale}/{WORK}/"
    require(row["id"] == WORK and row["lang"] == locale and row["category"] == CATEGORY
            and row["pages"] == 1 and row["orientation"] == "portrait", "Wrong reflection identity")
    require(row["pdf"] == f"language-pilots/{locale}/assets/{WORK}.pdf"
            and row["preview"] == prefix + "thumb.webp"
            and row["preview_pages"] == [prefix + "page-01.webp"], "Wrong reflection asset route")
    require(row["title"].strip() and row["summary"].strip()
            and "work" not in row, "Invalid reflection row / already linked")
    if locale == "af":
        require(row["title"] == "Dink 'n bietjie nadat jy gelees het"
                and row["summary"] == "Kies 'n kaartjie. Skryf of teken. Deel net as jy wil. · Druk een A4-vel op werklike grootte, enkelsydig in swart en wit. Knip langs die strepieslyne en kies 'n kaartjie nadat jy gelees het."
                and row["instructions"] == "A4 · werklike grootte · een bladsy", "Unreviewed Afrikaans reflection row")
    if locale == "vi":
        require(row["title"] == "Thẻ suy ngẫm sau khi đọc"
                and row["summary"] == "Cắt rời bốn thẻ để ghi lại một chi tiết, một từ mới, một câu hỏi hoặc một liên hệ từ bài đọc."
                and row["instructions"] == "A4 · Kích thước thật · Một trang", "Unreviewed Vietnamese reflection row")

def language_link(k, current):
    label, tag = (TARGETS[k][1], TARGETS[k][0]) if k in TARGETS else (NATIVE[k], k)
    if k == current:
        return f'<span class="page-current" lang="{tag}" dir="auto" aria-current="page">{h(label)}</span>'
    return f'<a href="{UP + ROUTES[k]}" lang="{tag}" dir="auto">{h(label)}</a>'

def validate_dir(text, locale):
    parsed = _PilotLinks(text)
    require(parsed.lang == {"mg":"mg","so":"so-Latn","zu":"zu-Latn","xh":"xh-Latn","vi":"vi","af":"af-Latn"}[locale] and not parsed.noindex
            and parsed.canonicals == [ORIGIN + f"language-pilots/{locale}/"], "Wrong/not public reflection directory")
    chunks = list(re.finditer(r"<article>(.*?)</article>", text, re.S))
    target = [m for m in chunks if f'href="assets/{WORK}.pdf"' in m.group()]
    require(len(target) == 1, "Missing/duplicate reflection directory article")
    m = target[0]
    updated = re.sub(r"<h2>([^<]+)</h2>",
                     lambda x:f'<h2><a href="../../{ROUTES[locale]}">{x[1]}</a></h2>', m.group())
    require(updated != m.group() and updated.count(f'href="../../{ROUTES[locale]}"') == 1,
            "Unexpected reflection heading")
    return text[:m.start()] + updated + text[m.end():]

def detail(locale, row, copy, tracker):
    tag, native, langlabel, download, tools, _ = TARGETS[locale]
    fields = {"lang","name","how","preview","back","lead","instructions","example","label","cards","disclosure"}
    require(set(copy) == fields and copy["lang"] == tag and copy["name"] == native
            and all(isinstance(copy[k],str) and copy[k].strip() for k in fields-{"cards"})
            and len(copy["cards"]) == 4
            and all(isinstance(x,list) and len(x)==2 and all(isinstance(v,str) and v.strip() for v in x)
                    for x in copy["cards"]), "Wrong reflection copy")
    route = ROUTES[locale]
    exact = ORIGIN + route
    hd = row["preview_pages"][0]
    menu = (f'<details class="page-tool page-lang"><summary>{GLOBE}<span>{h(langlabel)} · '
            f'<bdi lang="{tag}">{h(native)}</bdi></span></summary><nav class="page-tool-panel" '
            f'aria-label="{h(langlabel)}">' + ''.join(language_link(k,locale) for k in ROUTES)
            + '</nav></details>')
    cards = "".join(f'<li><strong>{h(heading)}</strong><p>{h(prompt)}</p></li>' for heading,prompt in copy["cards"])
    body = f"""<header class="discovery-bar"><a class="brand" href="{UP}?lang={locale}">awesome-A4</a><a class="quiet" href="{UP}language-pilots/{locale}/">{h(copy['back'])}</a><div class="page-tool-group">{menu}</div></header>
<article><h1>{h(row['title'])}</h1><p class="discovery-lead">{h(row['summary'])}</p><ul class="discovery-facts"><li>{h(row['instructions'])}</li><li>{h(tools)}</li></ul>
<div class="discovery-actions"><a class="primary" href="{UP+row['pdf']}" download>{h(download)} · <bdi>{row['pdf_kb']:.0f} KiB</bdi></a></div>
<figure class="discovery-preview"><a href="{UP+hd}"><img width="311" height="440" src="{UP+row['preview']}" alt="{h(row['title'])}" loading="lazy" decoding="async"></a><figcaption><a href="{UP+hd}">{h(copy['preview'])}</a></figcaption></figure>
<section><h2>{h(copy['how'])}</h2><p>{h(copy['instructions'])}</p><p>{h(copy['lead'])}</p><ol>{cards}</ol><p>{h(copy['label'])}</p><p>{h(copy['example'])}</p></section>
<p class="discovery-credits">{h(copy['disclosure'])} · <a rel="license" href="{LIC}">CC0 1.0</a></p></article>"""
    j = {"@context":"https://schema.org","@type":"CreativeWork","name":row["title"],
         "description":row["summary"],"url":exact,"inLanguage":tag,"isAccessibleForFree":True,
         "license":LIC,"encoding":{"@type":"MediaObject","contentUrl":ORIGIN+row["pdf"],
         "encodingFormat":"application/pdf"},"image":ORIGIN+hd}
    result=document(tag,route,row["title"],row["summary"],body,ALTS,UP,image=hd,structured=j)
    return one(result,"a4-analytics.js?v=11",tracker)

def link_core(page, locale):
    parsed = _PilotLinks(page)
    require(parsed.lang == locale and parsed.canonicals == [ORIGIN+ROUTES[locale]]
            and not parsed.noindex, "Wrong original reflection core")
    current = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">',page)
    require(len(current)==len(CORE) and set(current)=={(k,ORIGIN+ROUTES[k]) for k in CORE},
            "Original reflection alternate set changed")
    anchor='<meta property="og:type" content="website">'
    extras="".join(f'<link rel="alternate" hreflang="{k}" href="{ORIGIN+ROUTES[k]}">\n' for k in TARGETS)
    page=one(page,anchor,extras+anchor)
    anchor='</nav></details><details class="page-tool page-share"'
    return one(page,anchor,''.join(language_link(k,locale) for k in TARGETS)+anchor)

def extend(site, bingo_changes, *, copies=None):
    """Return a combined, validated plan; no writes or mutations of input plan."""
    require(site.name=="_site", "Only operate on disposable staged Pages artifact")
    if copies is None:
        copies=json.loads((Path(__file__).parent/"reflection_detail_copy.json").read_text(encoding="utf-8"))
    require(set(copies)==set(TARGETS),"Wrong reflection reviewed copy set")
    catalog=json.loads(path(site,"catalog.json").read_text(encoding="utf-8"))
    works=[r for r in catalog["items"] if r["id"]==WORK]
    require(len(works)==1 and works[0].get("license")=="CC0-1.0"
            and works[0]["category"]==CATEGORY and works[0]["pages"]==1
            and works[0]["orientation"]=="portrait", "Missing/changed reflection original")
    changes=dict(bingo_changes)
    touched=set()
    def pending(f):
        return changes[f] if f in changes else f.read_bytes()
    def put(f,b):
        require(f not in touched,"Duplicate reflection output")
        touched.add(f)
        changes[f]=b
    home=path(site,"index.html").read_text(encoding="utf-8")
    tracker,=re.findall(r'src="(a4-analytics\.js\?v=[1-9][0-9]*)"',home)
    sitemap=path(site,"sitemap.xml")
    root=ET.fromstring(pending(sitemap))
    require(root.tag==f"{{{NS}}}urlset","Unexpected sitemap")
    urls=[e.text for e in root.findall(f"./{{{NS}}}url/{{{NS}}}loc")]
    require(len(urls)==len(set(urls)) and all(ORIGIN+ROUTES[k] in urls for k in CORE),"Bad original reflection sitemap")
    for locale in TARGETS:
        shard=path(site,f"gallery-data-v1/{locale}.json")
        data=json.loads(pending(shard))
        require(data["schema"]==1 and data["locale"]==locale and data["universal"] is False,"Wrong reflection shard")
        matches=[r for r in data["items"] if r["id"]==WORK]
        require(len(matches)==1,"Missing/duplicate reflection row")
        row=matches[0]
        check_row(row,locale)
        legacy=[r for r in pilot_items(site,locale) if r["id"]==WORK]
        require(len(legacy)==1 and (row["title"],row["summary"])==(legacy[0]["h2"],legacy[0]["p"]),"Reflection directory/shard mismatch")
        b=path(site,row["pdf"]).read_bytes()
        require(b[:5]==b"%PDF-" and hashlib.sha256(b).hexdigest()==TARGETS[locale][-1]
                and abs(row["pdf_kb"]-round(len(b)/1024,2))<.0051,"Reviewed reflection PDF changed")
        for rel,sz in ((row["preview"],(311,440)),(row["preview_pages"][0],(1240,1754))):
            with Image.open(path(site,rel)) as im:
                require(im.format=="WEBP" and im.size==sz,"Wrong reflection preview size/format")
                im.load()
        out=site/ROUTES[locale]/"index.html"
        require(out.resolve().is_relative_to(site) and not out.parent.exists()
                and not out.parent.is_symlink() and not out.parent.parent.is_symlink()
                and out not in changes and ORIGIN+ROUTES[locale] not in urls,"Unexpected existing reflection detail")
        put(out,detail(locale,row,copies[locale],tracker).encode())
        row["work"]=ROUTES[locale]
        put(shard,json.dumps(data,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode())
        directory=path(site,f"language-pilots/{locale}/index.html")
        put(directory,validate_dir(pending(directory).decode(),locale).encode())
        urls.append(ORIGIN+ROUTES[locale])
    for locale in CORE:
        p=path(site,ROUTES[locale]+"index.html")
        require(p not in changes,"Reflection core already changed by another work")
        put(p,link_core(p.read_text(encoding="utf-8"),locale).encode())
    ET.register_namespace("",NS)
    for k in TARGETS:
        ET.SubElement(ET.SubElement(root,f"{{{NS}}}url"),f"{{{NS}}}loc").text=ORIGIN+ROUTES[k]
    put(sitemap,ET.tostring(root,encoding="utf-8",xml_declaration=True))
    expected={site/ROUTES[k]/"index.html" for k in ROUTES} | {site/f"gallery-data-v1/{k}.json" for k in TARGETS} | {site/f"language-pilots/{k}/index.html" for k in TARGETS} | {sitemap}
    require(touched==expected and len(touched)==26,"Unexpected reflection plan")
    # The only overlap with bingo's plan is the Somali shard/directory and
    # sitemap. Preserve its already-planned alterations through pending reads.
    overlap=set(bingo_changes)&touched
    require(not bingo_changes or overlap=={site/"gallery-data-v1/so.json",site/"language-pilots/so/index.html",sitemap},
            "Unexpected overlap with existing bingo plan")
    require(len(changes)==len(set(bingo_changes)|expected),"Unexpected combined plan")
    return changes
