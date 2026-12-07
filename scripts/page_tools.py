"""Shared, progressively enhanced navigation for static localized pages."""
from html import escape as h
from urllib.parse import urlencode, quote

NATIVE = dict(en="English", zh="中文", fr="Français", es="Español",
              sw="Kiswahili", pt="Português", ar="العربية")
# Language, share, copy, copied, native share, email, manual copy.
LABELS = {
    "en": ("Language", "Share", "Copy link", "Link copied", "More apps…", "Email", "Select and copy this link"),
    "zh": ("语言", "分享", "复制链接", "已复制链接", "更多应用…", "电子邮件", "请选中并复制此链接"),
    "fr": ("Langue", "Partager", "Copier le lien", "Lien copié", "Autres applis…", "E-mail", "Sélectionnez et copiez ce lien"),
    "es": ("Idioma", "Compartir", "Copiar enlace", "Enlace copiado", "Más aplicaciones…", "Correo", "Selecciona y copia este enlace"),
    "sw": ("Lugha", "Shiriki", "Nakili kiungo", "Kiungo kimenakiliwa", "Programu zaidi…", "Barua pepe", "Chagua na unakili kiungo hiki"),
    "pt": ("Idioma", "Compartilhar", "Copiar link", "Link copiado", "Mais apps…", "E-mail", "Selecione e copie este link"),
    "ar": ("اللغة", "مشاركة", "نسخ الرابط", "تم نسخ الرابط", "تطبيقات أخرى…", "البريد الإلكتروني", "حدّد هذا الرابط وانسخه"),
}
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg>'
SHARE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16V3m-4 4 4-4 4 4M8 11H5v9h14v-9h-3"/></svg>'
X_PROFILE = "https://x.com/a44world"

def language_menu(links, lang, up):
    if len(links) < 2:
        return ""
    label = LABELS[lang][0]
    items = "".join(
        f'<span class="page-current" lang="{k}" dir="auto" aria-current="page">{h(NATIVE[k])}</span>'
        if k == lang else
        f'<a href="{h(up+path)}" lang="{k}" hreflang="{k}" dir="auto">{h(NATIVE[k])}</a>'
        for k, path in links.items())
    return (f'<details class="page-tool page-lang"><summary>{GLOBE}<span>{h(label)} · '
            f'<bdi lang="{lang}">{h(NATIVE[lang])}</bdi></span></summary>'
            f'<nav class="page-tool-panel" aria-label="{h(label)}">{items}</nav></details>')

def share_menu(lang, url, title):
    _, share, copy, copied, native, email, manual = LABELS[lang]
    platforms = [
        ("x", "X", "https://twitter.com/intent/tweet", {"url":url,"text":title}),
        ("whatsapp", "WhatsApp", "https://api.whatsapp.com/send", {"text":title+"\n"+url}),
        ("facebook", "Facebook", "https://www.facebook.com/sharer/sharer.php", {"u":url}),
        ("linkedin", "LinkedIn", "https://www.linkedin.com/sharing/share-offsite/", {"url":url}),
        ("telegram", "Telegram", "https://t.me/share/url", {"url":url,"text":title}),
        ("email", email, "mailto:", {"subject":title,"body":url}),
    ]
    links = "".join(
        f'<a data-platform="{key}" href="{h(host + "?" + urlencode(params,quote_via=quote))}"'
        + (' target="_blank" rel="noopener noreferrer"' if key!="email" else "")
        + f'>{h(name)}</a>' for key,name,host,params in platforms)
    return (f'<details class="page-tool page-share" data-share-url="{h(url)}" data-share-title="{h(title)}">'
            f'<summary>{SHARE}<span>{h(share)}</span></summary><div class="page-tool-panel">'
            f'{links}<button type="button" data-copy-link data-copied="{h(copied)}" data-copy-label="{h(copy)}" '
            f'data-copy-manual="{h(manual)}" hidden>{h(copy)}</button>'
            f'<button type="button" data-native-share hidden>{h(native)}</button>'
            f'<span data-share-status role="status"></span></div></details>')

def page_tools(links, lang, up, url, title, include_profile=True):
    profile = (f'<a class="page-profile" href="{X_PROFILE}" target="_blank" rel="noopener noreferrer" '
               'aria-label="X · @a44world"><bdi>@a44world</bdi></a>') if include_profile else ""
    return ('<div class="page-tool-group">' + profile
            + language_menu(links,lang,up) + share_menu(lang,url,title) + '</div>')
