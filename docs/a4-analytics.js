(() => {
  "use strict";
  const root="/awesome-A4/";
  if (location.origin!=="https://linghui.github.io" || !location.pathname.startsWith(root) ||
      navigator.globalPrivacyControl || navigator.doNotTrack==="1" || window.doNotTrack==="1") return;
  const endpoint="https://awesome-a4-stats.ahui0204.chatgpt.site/api/event";
  const langs=new Set(["zh","en","fr","sw","es","ar","pt"]);
  const translatedPdf = /^\/awesome-A4\/language-pilots\/(ne|ha|am|bn|ur|ta|te|jv|mr|gu|kn|hi|as|mai|th|vi|uk|km|si|or|ml)\/assets\/([a-z0-9]+(?:-[a-z0-9]+)*)\.pdf$/;
  const mainPdf = /^\/awesome-A4\/printables\/[a-z0-9-]+\/([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)(?:\/editions\/([a-zA-Z-]+))?\/printable\.pdf$/;
  const edition = s=>String(s||"").toLowerCase()==="universal" ? "universal" : clean(s);
  const clean=s=>{
    const l=String(s||"").toLowerCase().split("-")[0];
    return langs.has(l)?l:"unknown";
  };
  const current=()=>clean(document.getElementById("locale")?.value || document.documentElement.lang);
  const safe=(kind,lang,work)=>{
    try {
      fetch(endpoint,{method:"POST",credentials:"omit",keepalive:true,referrerPolicy:"no-referrer",
        headers:{"Content-Type":"text/plain;charset=UTF-8"},body:JSON.stringify(work?{kind,lang,work}:{kind,lang})}).catch(()=>{});
    } catch {}
  };
  let sent=false;
  function visit(){
    if(sent || document.visibilityState==="hidden" || document.prerendering) return;
    sent=true;
    safe("page",current());
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",visit,{once:true});
  else visit();
  document.addEventListener("visibilitychange",visit);
  document.addEventListener("prerenderingchange",visit,{once:true});
  function download(e){
    if(e.type==="auxclick"?e.button!==1:e.button!==0)return;
    const link=e.target?.closest?.("a[href]");
    if(!link || link.getAttribute("aria-disabled")==="true")return;
    const target=new URL(link.href,location.href);
    if(target.origin!==location.origin)return;
    const pilot = translatedPdf.exec(target.pathname);
    if(pilot){safe("download",pilot[1],pilot[2]);return;}
    const main = mainPdf.exec(target.pathname);
    if(main){safe("download",main[2]?edition(main[2]):current(),main[1]);return;}
    // Preserve aggregate coverage for legacy printable links that do not have a canonical item path.
    if(target.pathname.startsWith(root+"printables/") && target.pathname.endsWith("/printable.pdf"))safe("download",current());
  }
  document.addEventListener("click",download,true);
  document.addEventListener("auxclick",download,true);
})();
