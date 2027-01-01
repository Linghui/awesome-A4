(() => {
  "use strict";
  const root="/awesome-A4/";
  if (location.origin!=="https://linghui.github.io" || !location.pathname.startsWith(root) ||
      navigator.globalPrivacyControl || navigator.doNotTrack==="1" || window.doNotTrack==="1") return;
  const endpoint="https://awesome-a4-stats.ahui0204.chatgpt.site/api/event";
  const langs=new Set(["zh","en","fr","sw","es","ar","pt","ne","ha","am","bn","ur","ta","te","jv","mr","gu","kn","hi","as","mai","th","vi","uk","km","si","or","ml","mg","sn","fil","id","ceb","om","so","zu"]);
  const translatedPdf = /^\/awesome-A4\/language-pilots\/(ne|ha|am|bn|ur|ta|te|jv|mr|gu|kn|hi|as|mai|th|vi|uk|km|si|or|ml|mg|sn|fil|id|ceb|om|so|zu)\/assets\/([a-z0-9]+(?:-[a-z0-9]+)*)\.pdf$/;
  const mainPdf = /^\/awesome-A4\/printables\/[a-z0-9-]+\/([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)(?:\/editions\/(zh|en|fr|sw|es|ar|pt|universal))?\/printable\.pdf$/;
  const clean=s=>{
    const l=String(s||"").toLowerCase().split("-")[0];
    return langs.has(l)?l:"unknown";
  };
  const current=()=>clean(document.getElementById("locale")?.value || document.documentElement.lang);
  const safe=event=>{
    try {
      fetch(endpoint,{method:"POST",credentials:"omit",keepalive:true,referrerPolicy:"no-referrer",
        headers:{"Content-Type":"text/plain;charset=UTF-8"},body:JSON.stringify(event)}).catch(()=>{});
    } catch {}
  };
  let sent=false;
  function visit(){
    if(sent || document.visibilityState==="hidden" || document.prerendering) return;
    sent=true;
    safe({kind:"page",lang:current()});
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",visit,{once:true});
  else visit();
  document.addEventListener("visibilitychange",visit);
  document.addEventListener("prerenderingchange",visit,{once:true});
  function download(e){
    if(e.type==="auxclick"?e.button!==1:e.button!==0)return;
    const link=e.target?.closest?.("a[href]");
    if(!link || link.getAttribute("aria-disabled")==="true")return;
    let target;
    try { target=new URL(link.href,location.href); } catch { return; }
    if(target.origin!==location.origin)return;
    // File paths identify the actual edition even on a different UI locale.
    // No query strings, fragments, referrers or page titles enter the payload.
    const pilot = translatedPdf.exec(target.pathname);
    const main = mainPdf.exec(target.pathname);
    if(!pilot && !main)return;
    const work = pilot ? pilot[2] : main[1];
    const lang = pilot ? pilot[1] : (main[2] || "universal");
    if(work.length <= 110)safe({kind:"download",lang,work});
  }
  document.addEventListener("click",download,true);
  document.addEventListener("auxclick",download,true);
})();
