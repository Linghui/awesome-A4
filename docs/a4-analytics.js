(() => {
  "use strict";
  const root="/awesome-A4/";
  if (location.origin!=="https://linghui.github.io" || !location.pathname.startsWith(root) ||
      navigator.globalPrivacyControl || navigator.doNotTrack==="1" || window.doNotTrack==="1") return;
  const endpoint="https://awesome-a4-stats.ahui0204.chatgpt.site/api/event";
  const langs=new Set(["zh","en","fr","sw","es","ar","pt","ne","ha","am","bn","ur"]);
  const clean=s=>{
    const l=String(s||"").toLowerCase().split("-")[0];
    return langs.has(l)?l:"unknown";
  };
  const current=()=>clean(document.getElementById("locale")?.value || document.documentElement.lang);
  const safe=(kind,lang)=>{
    try {
      fetch(endpoint,{method:"POST",credentials:"omit",keepalive:true,referrerPolicy:"no-referrer",
        headers:{"Content-Type":"text/plain;charset=UTF-8"},body:JSON.stringify({kind,lang})}).catch(()=>{});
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
    if(target.origin!==location.origin || !target.pathname.startsWith(root+"printables/") || !target.pathname.endsWith("/printable.pdf"))return;
    safe("download",clean(target.pathname.match(/\/editions\/([a-z-]+)\/printable\.pdf$/i)?.[1] || current()));
  }
  document.addEventListener("click",download,true);
  document.addEventListener("auxclick",download,true);
})();
