(() => {
  const menus = "details.page-share";
  const hosts = {
    x: ["https://twitter.com/intent/tweet", (url, text) => ({url, text})],
    whatsapp: ["https://api.whatsapp.com/send", (url, title) => ({text: title + "\n" + url})],
    facebook: ["https://www.facebook.com/sharer/sharer.php", url => ({u:url})],
    linkedin: ["https://www.linkedin.com/sharing/share-offsite/", url => ({url})],
    telegram: ["https://t.me/share/url", (url, text) => ({url, text})],
    email: ["mailto:", (url, subject) => ({subject, body:url})],
  };
  const supported = details => {
    try {
      const url = new URL(details.dataset.shareUrl);
      return url.origin === location.origin && /^https?:$/.test(url.protocol) ? url.href : null;
    } catch { return null; }
  };
  function refresh(details) {
    const url = supported(details);
    if (!url) return;
    const title = details.dataset.shareTitle || document.title;
    details.querySelectorAll("a[data-platform]").forEach(a => {
      const entry = hosts[a.dataset.platform];
      if (!entry) return;
      const query = Object.entries(entry[1](url, title)).map(([k,v]) => k+"="+encodeURIComponent(v)).join("&");
      a.setAttribute("href", entry[0]+"?"+query);
    });
    const copy = details.querySelector("[data-copy-link]");
    if (copy) copy.hidden = false;
    const native = details.querySelector("[data-native-share]");
    if (native) native.hidden = !navigator.share;
  }
  window.A4PageShare = {refresh};
  function init() {
    document.querySelectorAll(menus).forEach(refresh);
    document.addEventListener("toggle", event => {
      const menu = event.target;
      if (!(menu instanceof HTMLDetailsElement) || !menu.matches(".page-tool") || !menu.open) return;
      document.querySelectorAll("details.page-tool[open]").forEach(other => { if(other !== menu) other.open = false; });
      if (menu.matches(menus)) refresh(menu);
    }, true);
    document.addEventListener("keydown", event => {
      const menu = event.target.closest?.("details.page-tool[open]");
      if (event.key === "Escape" && menu) { menu.open = false; menu.querySelector("summary").focus(); }
    });
    document.addEventListener("click", async event => {
      const menu = event.target.closest?.(menus);
      if (!event.target.closest?.("details.page-tool")) {
        document.querySelectorAll("details.page-tool[open]").forEach(other => { other.open = false; });
      }
      if (!menu) return;
      refresh(menu);
      const copy = event.target.closest("[data-copy-link]");
      const native = event.target.closest("[data-native-share]");
      const url = supported(menu);
      if (!url || (!copy && !native)) return;
      const status = menu.querySelector("[data-share-status]");
      if (native) {
        try { await navigator.share({url, title:menu.dataset.shareTitle || document.title}); } catch {}
        return;
      }
      try {
        await navigator.clipboard.writeText(url);
        if (status) status.textContent = copy.dataset.copied || "";
      } catch {
        const label = copy.dataset.copyManual || copy.dataset.copyLabel || copy.textContent;
        const input = document.createElement("input");
        input.readOnly=true; input.value=url; input.className="page-manual-link"; input.setAttribute("aria-label",label);
        if (status) { status.textContent=label; status.appendChild(input); }
        else { copy.after(input); }
        input.focus(); input.select();
      }
    });
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init,{once:true});else init();
})();
