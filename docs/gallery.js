(() => {
'use strict';
const shardMarker=document.getElementById('gallery-shard-map');
let manifest=null;
if(shardMarker) {
  try {
    const map=JSON.parse(shardMarker.textContent);
    if(map.schema===1 && map.locales && typeof map.locales==='object' && !Array.isArray(map.locales)) manifest=map;
  } catch { /* leave the static links available */ }
}
let catalog=shardMarker ? null : window.AWESOME_A4_DATA;
const locales = window.A4_LOCALES;
let discovery=shardMarker ? null : window.A4_DISCOVERY;
const $ = id => document.getElementById(id);
const gallery = $('gallery'), search = $('search'), selector = $('locale'), sort = $('sort');
const cfg = typeof window.A4_LIKES_API === 'string' ? window.A4_LIKES_API.trim().replace(/\/$/, '') : '';
const likesURL = cfg ? (cfg.endsWith('/api/likes') ? cfg : cfg + '/api/likes') : '';
const storage = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  put(k,v) { try { localStorage.setItem(k,v); } catch { /* storage blocked */ } }
};
const catalogueLabel=$('text-catalogue-label'), catalogueHelp=$('text-catalogue-help'), catalogueLanguages=$('text-catalogue-languages');
const englishTextCatalogue=[catalogueLabel?.textContent,catalogueHelp?.textContent,catalogueLanguages?.getAttribute('aria-label')];
const localeKey = 'awesome-a4.locale.v2', voterKey = 'awesome-a4.voter.v2', likesKey = 'awesome-a4.liked.v2';
const base = code => code.split('-')[0];
const pilotCodes = new Set(['ne','ha','am','bn','ur','ta','te','jv','mr','gu','kn','hi','as','mai','th','km','si','vi','uk','or','ml','mg','sn','fil','id','ceb','om','so','zu','xh','af','nso']);
const configured = Object.keys(locales.chrome).filter(code=>!pilotCodes.has(code));
let items=Array.isArray(catalog?.items) ? catalog.items : [];
let categories=Array.isArray(catalog?.categories) ? catalog.categories : [];
const editionKeys=[...new Set(items.flatMap(item=>Object.keys(item.editions||{})))];
const choices=manifest
  ? [...Object.keys(manifest.locales).filter(code=>Object.hasOwn(locales.chrome,code)&&(!pilotCodes.has(code)||manifest.locales[code]?.partial===true)),...(manifest.universal?['universal']:[])]
  : [...new Set([...configured,...Object.keys(catalog?.languages||{}),...editionKeys])].filter(code=>code!=='universal'||editionKeys.includes(code));
const canonical = x => typeof x === 'string' ? choices.find(c => c.toLowerCase() === x.toLowerCase()) : undefined;
// Slugs remain stable; these are the actual scripts of the available editions.
const editionScripts = {
  zh:'Hans', ha:'Latn', jv:'Latn', ar:'Arab', ur:'Arab', am:'Ethi',
  ne:'Deva', hi:'Deva', mr:'Deva', mai:'Deva', bn:'Beng', as:'Beng',
  gu:'Gujr', kn:'Knda', ta:'Taml', te:'Telu', ml:'Mlym', or:'Orya',
  th:'Thai', km:'Khmr', si:'Sinh', uk:'Cyrl',
  en:'Latn', fr:'Latn', sw:'Latn', es:'Latn', pt:'Latn', vi:'Latn',
  mg:'Latn', sn:'Latn', fil:'Latn', id:'Latn', ceb:'Latn', om:'Latn', so:'Latn', zu:'Latn', xh:'Latn', af:'Latn', nso:'Latn'
};
const editionLanguage = code => ['zh','ha','jv','mai','zu','xh','af','nso'].includes(code) ? code+'-'+editionScripts[code] : code;
const resolveLanguage = str => {
  const exact=canonical(str);
  if(exact) return {code:exact};
  if(typeof str!=='string' || !str) return {};
  try {
    const tag=new Intl.Locale(str);
    const candidate=canonical(tag.language==='ory' ? 'or' : tag.language);
    if(!candidate) return {};
    // Reject an explicit incompatible script. For region-only tags, CLDR
    // identifies predictable script conflicts (e.g. zh-TW) without changing
    // the preference order or the site's edition slugs.
    const script=tag.script || (tag.region ? tag.maximize().script : undefined);
    if(script && editionScripts[candidate]!==script) return {unavailableScript:true};
    return {code:candidate};
  } catch { return {}; } // malformed/unsupported language tags are not aliases
};
const matched = str => resolveLanguage(str).code;
const initialURL = new URL(location.href);
const requested = resolveLanguage(initialURL.searchParams.get('lang'));
const start = requested.code || matched(storage.get(localeKey)) || matched(storage.get(localeKey + '.ui')) || navigator.languages.map(matched).find(Boolean) || 'en';
let lang = start, lastLang = start === 'universal' ? (matched(storage.get(localeKey + '.ui'))?.replace(/^universal$/,'en') || 'en') : start;
if(requested.unavailableScript) {
  // Do not leave a URL claiming an unavailable script while displaying another.
  initialURL.searchParams.set('lang',start);
  try { history.replaceState(history.state,'',initialURL); } catch { /* selector and document lang remain accurate */ }
}
const ui = () => lang === 'universal' ? lastLang : lang;
const local = () => base(ui());
const partial = () => lang!=='universal' && pilotCodes.has(local()) && manifest?.locales?.[local()]?.partial===true;
const strings = () => locales.chrome[ui()] || locales.chrome[local()] || locales.chrome.en;
const t = k => strings()[k];
const recognition = () => manifest?.locales?.[local()]?.rank || discovery?.recognition?.[local()] || discovery?.recognition?.en;
let numberLocale='', numberFormat;
const num = n => {
  if (numberLocale!==ui()) { numberLocale=ui(); numberFormat=new Intl.NumberFormat(numberLocale, numberLocale==='as' ? {numberingSystem:'beng'} : undefined); }
  return numberFormat.format(n);
};
const plural = (n,s,p) => num(n) + ' ' + t(n === 1 ? s : p);
const native = (code, configuredName) => {
  if (code==='universal') return t('universal');
  try { return new Intl.DisplayNames([code], {type:'language', fallback:'none'}).of(code) || configuredName || code; }
  catch { return configuredName || code; }
};
const categoryText = id => locales.categories[local()]?.[id] || categories.find(c=>c.id===id)?.['name_'+local()] || '';
let category = 'all', order = 'editorial', likesState = likesURL ? 'loading' : 'offline', errorMessage = '', loadSequence = 0;
let counts = Object.create(null), voteRevision = 0;
let itemIds=new Set(items.map(x=>x.id)); const busy = new Set();
let timer = 0;
let localLikes;
try {
  const saved = JSON.parse(storage.get(likesKey) || '[]');
  localLikes = new Set(Array.isArray(saved) ? saved.filter(id => typeof id === 'string' && (shardMarker || itemIds.has(id))) : []);
} catch { localLikes = new Set(); }
function makeVoter() {
  const prior = storage.get(voterKey);
  if (/^[a-f0-9-]{32,64}$/i.test(prior || '')) return prior;
  const id = crypto.randomUUID?.() || Array.from(crypto.getRandomValues(new Uint8Array(16)), b=>b.toString(16).padStart(2,'0')).join('');
  storage.put(voterKey,id);
  return id;
}
const voter = makeVoter();
function edition(item) {
  const eds = item.editions || {};
  return lang === 'universal' ? eds.universal : partial() ? eds[local()] : (eds[lang] || eds[base(lang)] || eds.universal);
}
function itemText(item) {
  const code = local(), full = ui(), legacy = locales.items[code]?.[item.id];
  const meta = item.localized?.[full] || item.localized?.[code] || item.i18n?.[full] || item.i18n?.[code] || {};
  const title = meta.title || item['title_'+full] || item['title_'+code] || legacy?.[0] || categoryText(item.category) || t('untitled');
  const summary = meta.summary || item['summary_'+full] || item['summary_'+code] || legacy?.[1] || '';
  const instructions = meta.instructions || item['instructions_'+full] || item['instructions_'+code] || '';
  return [title,summary,instructions];
}
function printablePath(path) {
  if (typeof path !== 'string' || !path.startsWith('printables/')) return null;
  const full = new URL(path, location.href);
  return full.origin === location.origin && full.pathname.startsWith(new URL('./printables/',location.href).pathname) ? full.href : null;
}
// Pilot assets are existing same-origin files. Match exact paths for the selected
// locale and item rather than permitting arbitrary URLs from a shard.
function pilotAsset(item, path, kind, page=1) {
  const code=local(), id=item?.id;
  if (!partial() || typeof id!=='string' || !/^[a-z0-9][a-z0-9-]{0,109}$/.test(id)) return null;
  const root='language-gallery/'+code+'/'+id+'/';
  const expected=kind==='pdf' ? 'language-pilots/'+code+'/assets/'+id+'.pdf' :
    kind==='thumb' ? root+'thumb.webp' : root+'page-'+String(page).padStart(2,'0')+'.webp';
  return path===expected ? new URL(expected,location.href).href : null;
}
function asset(item, path, kind) {
  return partial() ? pilotAsset(item,path,kind) : printablePath(path);
}
const previewDialog=$('image-preview'), previewBody=$('image-preview-body');
const previewPages=$('image-preview-pages'), previewClose=$('image-preview-close');
const previewDownload=$('image-preview-download'), previewZoom=$('image-preview-zoom');
const previewCount=$('image-preview-count'), previewFallback=$('image-preview-fallback');
let previewItem=null, previewLoad=null, pressedBackdrop=false;
const pageLabel=(page,total)=>t('previewPage').replace('{page}',num(page)).replace('{total}',num(total));
function setPreviewZoom(zoomed) {
  previewZoom.setAttribute('aria-pressed',String(zoomed));
  previewZoom.lastElementChild.textContent=t(zoomed?'fitPreview':'zoomPreview');
  previewZoom.firstElementChild.textContent=zoomed?'−':'＋';
  previewBody.classList.toggle('is-zoomed',zoomed);
  if (!zoomed) previewBody.scrollLeft=0;
}
function openPreview(id) {
  if (typeof previewDialog?.showModal!=='function' || !previewPages || previewDialog.open) return;
  const item=items.find(x=>x.id===id);
  if (!item) return;
  const ed=edition(item), thumb=asset(item,ed?.preview,'thumb'), href=asset(item,ed?.pdf,'pdf');
  const pilot=partial();
  if (!href || (!pilot && !new URL(href).pathname.endsWith('/printable.pdf'))) return;
  const [title]=itemText(item), pages=Number(item.pages);
  if (!Number.isSafeInteger(pages) || pages<1 || pages>1000) return;
  if (pilot && (!Array.isArray(ed.previewPages) || ed.previewPages.length!==pages
      || !ed.previewPages.every((p,i)=>pilotAsset(item,p,'page',i+1)))) return;
  $('image-preview-title').textContent=title;
  previewCount.textContent=t('hdPreview')+' · '+plural(pages,'page','pages');
  previewDownload.href=href;
  previewDownload.setAttribute('aria-label',t('download')+': '+title);
  previewItem=id;
  pressedBackdrop=false;
  const landscape=item.orientation==='landscape';
  previewBody.classList.toggle('is-landscape',landscape);
  setPreviewZoom(false);
  const load={observer:null, fallback:false, observe:null, observing:false};
  previewLoad=load;
  function showFallback(fig) {
    if (load!==previewLoad || !previewDialog.open || !thumb || load.fallback) return;
    load.fallback=true;
    fig.after(previewFallback);
    const img=document.createElement('img');
    img.alt=title;
    img.decoding='async';
    img.addEventListener('load',()=>{if(load===previewLoad && previewDialog.open) previewFallback.hidden=false;},{once:true});
    previewFallback.append(img);
    img.src=thumb;
  }
  const loaders=new Map();
  for (let number=1; number<=pages; number++) {
    const fig=document.createElement('figure');
    fig.className='image-preview-page';
    const caption=document.createElement('figcaption');
    caption.textContent=pageLabel(number,pages);
    const sheet=document.createElement('div');
    sheet.className='image-preview-sheet';
    const status=document.createElement('p');
    status.textContent=t('loadingPreview');
    status.setAttribute('role','status');
    sheet.append(status);
    fig.append(caption,sheet);
    previewPages.append(fig);
    const startPage=()=>{
      if (load!==previewLoad || !previewDialog.open || !loaders.delete(fig)) return;
      load.observer?.unobserve(fig);
      const img=document.createElement('img');
      img.alt=title+' · '+caption.textContent;
      img.decoding='async';
      img.hidden=true;
      img.addEventListener('load',()=>{
        if (load!==previewLoad || !previewDialog.open) return;
        status.hidden=true;
        img.hidden=false;
        sheet.classList.add('is-ready');
        if (number===1 && previewBody.scrollHeight<=previewBody.clientHeight) load.observe?.();
      },{once:true});
      img.addEventListener('error',()=>{
        if (load!==previewLoad || !previewDialog.open) return;
        status.textContent=t('previewError');
        sheet.classList.add('is-missing');
        img.remove();
        showFallback(fig);
        if (number===1 && previewBody.scrollHeight<=previewBody.clientHeight) load.observe?.();
      },{once:true});
      sheet.append(img);
      img.src=pilot ? pilotAsset(item,ed.previewPages[number-1],'page',number) :
        new URL('preview-pages/'+String(number).padStart(2,'0')+'.webp',href).href;
    };
    loaders.set(fig,startPage);
  }
  previewDialog.showModal();
  previewBody.scrollTop=0;
  previewBody.scrollLeft=0;
  load.observe=()=>{
    if (load!==previewLoad || load.observing || !previewDialog.open) return;
    load.observing=true;
    if (typeof IntersectionObserver==='function') {
      load.observer=new IntersectionObserver(entries=>{
        for (const entry of entries) if (entry.isIntersecting) loaders.get(entry.target)?.();
      },{root:previewBody,rootMargin:'72px 0px'});
      for (const fig of loaders.keys()) load.observer.observe(fig);
    } else for (const start of loaders.values()) start();
  };
  loaders.values().next().value?.();
}
previewBody?.addEventListener('scroll',()=>{
  if (previewBody.scrollTop>0) previewLoad?.observe?.();
},{passive:true});
previewZoom?.addEventListener('click',()=>setPreviewZoom(previewZoom.getAttribute('aria-pressed')!=='true'));
previewClose?.addEventListener('click',()=>previewDialog.close());
previewDialog?.addEventListener('pointerdown',e=>{pressedBackdrop=e.target===previewDialog;});
previewDialog?.addEventListener('click',e=>{
  if (e.target===previewDialog && pressedBackdrop) previewDialog.close();
  pressedBackdrop=false;
});
previewDialog?.addEventListener('close',()=>{
  previewLoad?.observer?.disconnect();
  previewLoad=null;
  previewPages?.replaceChildren();
  if (previewFallback) {
    previewFallback.hidden=true;
    previewFallback.querySelector('img')?.remove();
  }
  const id=previewItem;
  previewItem=null;
  const button=[...gallery.querySelectorAll('button.preview-trigger')].find(b=>b.dataset.previewId===id&&!b.hidden);
  (button||search).focus({preventScroll:true});
});
function msgChrome() {
  document.documentElement.lang = editionLanguage(ui());
  document.documentElement.dir = ['ar','fa','he','ur','ps','dv','ku','yi'].includes(local()) ? 'rtl' : 'ltr';
  const siteTitles={en:'Free Low-Ink A4 Printables',zh:'免费 A4 黑白打印作品',fr:'Imprimables A4 gratuits et sobres en encre',es:'Imprimibles A4 gratuitos de bajo consumo de tinta',sw:'Vifaa vya bure vya A4 vinavyotumia wino kidogo',pt:'Materiais A4 gratuitos e econômicos para imprimir',ar:'أنشطة A4 مجانية للطباعة بقليل من الحبر'};
  document.title = 'AwesomeA4 · ' + (strings().siteTitle||siteTitles[ui()]||siteTitles.en);
  const pilot = $('community-print-link');
  const pilotLabels={en:'Apply for the volunteer printing pilot',zh:'社区志愿打印试点申请',fr:'Candidater au projet pilote d’impression',es:'Solicitar participar en el piloto de impresión',sw:'Omba kushiriki katika jaribio la uchapishaji',pt:'Inscreva-se no projeto-piloto de impressão',ar:'التقدّم للمشاركة في مبادرة الطباعة التجريبية'};
  if (pilot) {
    const localized=Object.hasOwn(pilotLabels,ui());
    pilot.href='community-print/'+(localized?ui():'en')+'/'+(!localized&&partial()?'?from='+encodeURIComponent(local()):'');
    pilot.hreflang=localized?ui():'en';
    pilot.querySelector('span').textContent=localized?pilotLabels[ui()]:t('volunteerEnglish');
  }
  const contributorLabels={en:'Contributor programme',zh:'贡献者计划',fr:'Programme de contribution',es:'Programa de colaboración',sw:'Mpango wa wachangiaji',pt:'Programa de colaboração',ar:'برنامج المساهمين'};
  document.querySelectorAll('[data-contributor-cta]').forEach(el => {
    const l=Object.hasOwn(contributorLabels,ui())?ui():'en';
    el.href='contribute/'+l+'/';
    el.hreflang=l;
    el.textContent=partial()?t('contributorEnglish'):contributorLabels[l];
  });
  document.querySelectorAll('[data-msg]').forEach(el => { el.textContent = t(el.dataset.msg); });
  const share = $('home-share');
  if (share) {
    // Publish only the selected locale, not filter state, referrers or tracking parameters.
    const publicURL = new URL('https://linghui.github.io/awesome-A4/');
    publicURL.searchParams.set('lang', lang);
    share.dataset.shareUrl = publicURL.href;
    share.dataset.shareTitle = document.title;
    const copy = share.querySelector('[data-copy-link]');
    copy.dataset.copied = t('shareCopied');
    copy.dataset.copyLabel = t('shareCopy');
    window.A4PageShare?.refresh(share);
  }
  search.placeholder = t('searchLabel');
  selector.setAttribute('aria-label',t('language'));
  sort.setAttribute('aria-label', t('sortLabel'));
  const directory = manifest?.locales?.[local()]?.directory || discovery?.directories?.[local()];
  for (const plain of [$('plain-catalogue'), $('plain-catalogue-hero')]) {
    if (plain) {
      // Do not link to last-selected locale’s text catalogue on an untranslated target.
      plain.hidden=partial()&&!directory;
      if (directory) { plain.href=directory; plain.textContent=manifest?.locales?.[local()]?.plain || discovery?.strings?.[local()]?.[1] || plain.textContent; }
    }
  }
  const textCatalogue = ({"nso":["A4 PDF · Lenaneo le bonolo","Kgetha polelo go hwetša dilo tša A4 tše di gatišegago mahala le go taonelouta di-PDF ka data ye nnyane.","Dipolelo tše di lego lenaneong le bonolo"],"af":["A4-PDF’s · Eenvoudige lys", "Kies ’n taal om gratis A4-drukmateriaal te kry en PDF’s met min data af te laai.", "Tale in die eenvoudige lys"],"xh":["A4 PDF · Uluhlu olulula", "Khetha ulwimi ukuze ufumane izinto ze-A4 ezinokuprintwa simahla uze ukhuphele ii-PDF usebenzisa idatha encinane.", "Iilwimi ezikuluhlu olulula"],"zu":["A4 PDF · Uhlu olulula", "Khetha ulimi ukuze uthole izinto ze-A4 eziphrintwa mahhala futhi ulande ama-PDF usebenzisa idatha encane.", "Izilimi ezisohlwini olulula"],"so":["A4 PDF · Liis fudud", "Dooro luqad si aad u hesho agab A4 ah oo bilaash lagu daabacan karo oo aad PDF-yada u soo dejisato adigoo isticmaalaya xog internet oo yar.", "Luqadaha ku jira liiska fudud"],"om":["A4 PDF · Tarree salphaa", "Maxxansa A4 bilisaa argachuuf fi daataa xiqqoo fayyadamuun PDF buufachuuf afaan filadhu.", "Afaanota tarree salphaa keessaa"],"ceb":["Mga A4 PDF · Yano nga talaan", "Pilia ang pinulongan aron makakita og libreng materyal nga maimprenta sa A4 ug maka-download og PDF nga gamay ra og konsumo sa datos.", "Mga pinulongan sa yano nga talaan"],"id":["PDF A4 · Katalog sederhana", "Pilih bahasa untuk menemukan bahan cetak A4 gratis dan mengunduh PDF dengan penggunaan data yang hemat.", "Bahasa dalam katalog sederhana"],"fil":["Mga A4 PDF · Payak na talaan", "Pumili ng wika upang makahanap ng libreng materyal na mai-print sa A4 at mag-download ng PDF nang kaunti lamang ang nagagamit na data.", "Mga wika sa payak na talaan"],"sn":["A4 PDF · Runyorwa rwakareruka", "Sarudza mutauro kuti uwane zvinhu zvinodhindwa mahara paA4 uye udhawunirodhe PDF uchishandisa data shoma.", "Mitauro iri murunyorwa rwakareruka"],"mg":["A4 PDF · Lisitra tsotra", "Misafidiana fiteny hahitana fitaovana A4 maimaim-poana sy hisintonana PDF mitsitsy angona.", "Fitenin’ny lisitra tsotra"],"ml":["A4 PDF · ലളിത പട്ടിക", "സൗജന്യ A4 താളുകൾ കണ്ടെത്താനും കുറഞ്ഞ ഡാറ്റയിൽ ഡൗൺലോഡ് ചെയ്യാനും ഭാഷ തിരഞ്ഞെടുക്കുക.", "ലളിത പട്ടികയുടെ ഭാഷകൾ"],"or":["A4 PDF · ସରଳ ତାଲିକା", "ମାଗଣା A4 ସାମଗ୍ରୀ ଖୋଜିବା ଓ ଅଳ୍ପ ଡାଟାରେ ଡାଉନଲୋଡ୍ କରିବା ପାଇଁ ଭାଷା ବାଛନ୍ତୁ।", "ସରଳ ତାଲିକାର ଭାଷାଗୁଡ଼ିକ"],"uk":["PDF A4 · Текстовий каталог","Виберіть мову, щоб знайти безкоштовні матеріали A4 та завантажити PDF для друку.","Мови каталогу"],"vi":["PDF A4 · Danh mục ít tốn dữ liệu","Chọn ngôn ngữ để tìm tài liệu A4 miễn phí và tải PDF để in.","Ngôn ngữ trong danh mục"],"th":["PDF ขนาด A4 · รายการแบบประหยัดข้อมูล","เลือกภาษาเพื่อดูสื่อ A4 ฟรีและดาวน์โหลด PDF สำหรับพิมพ์","ภาษาที่มีในรายการ"],"km":["PDF ទំហំ A4 · បញ្ជីសន្សំទិន្នន័យ","ជ្រើសភាសា ដើម្បីរកឯកសារ A4 ឥតគិតថ្លៃ និងទាញយក PDF សម្រាប់បោះពុម្ព។","ភាសាដែលមានក្នុងបញ្ជី"],"si":["A4 PDF · අඩු දත්ත ලැයිස්තුව","භාෂාවක් තෝරා නොමිලේ A4 ද්‍රව්‍ය බලන්න සහ මුද්‍රණයට PDF බාගන්න.","ලැයිස්තුවේ ඇති භාෂා"]})[local()] || englishTextCatalogue;
  if(catalogueLabel) catalogueLabel.textContent=textCatalogue[0];
  if(catalogueHelp) catalogueHelp.textContent=textCatalogue[1];
  if(catalogueLanguages) catalogueLanguages.setAttribute('aria-label',textCatalogue[2]);
  $('categories').setAttribute('aria-label',t('categories'));
  selector.replaceChildren(...choices.map(code=> {
    const declared=manifest?.locales?.[code]?.native;
    const scriptLabel=({zh:'简体中文',ha:'Hausa (Boko)',jv:'Basa Jawa (Latin)'})[code];
    const o=new Option(scriptLabel||(pilotCodes.has(code)&&declared)||native(code,declared || catalog?.languages?.[code]?.native),code,code===lang,code===lang);
    o.lang = editionLanguage(code === 'universal' ? ui() : code);
    o.dir='auto';
    return o;
  }));
  sort.replaceChildren(...['editorial','latest','popular'].map(value=>new Option(t(value),value,order===value,order===value)));
}
const fold = s => {
  const value = String(s || '').toLocaleLowerCase(ui());
  // Vowel signs and other marks are part of the spelling in these scripts.
  if (local() === 'ne' || local() === 'bn' || local() === 'am' || local() === 'ur' || local() === 'km' || local() === 'si' || local() === 'uk' || local() === 'or' || local() === 'ml') return value.normalize('NFC');
  const folded=value.normalize('NFD').replace(/\p{M}/gu,'');
  return local() === 'vi' ? folded.replace(/[đĐ]/g,m=>m==='đ'?'d':'D') : folded;
};
function buildCats() {
  const active = new Set(items.filter(edition).map(i=>i.category));
  const nav = $('categories');
  nav.replaceChildren(...[['all',t('all')], ...categories.filter(c=>active.has(c.id)).map(c=>[c.id, categoryText(c.id)]).filter(([,name])=>name)].map(([id,label])=> {
    const b=document.createElement('button'); b.type='button'; b.dataset.category=id; b.textContent=label; b.setAttribute('aria-pressed',String(id===category)); return b;
  }));
}
// Editorial recommendations are published site values, not votes. IDs give
// existing and newly added works a stable 11–19 editorial starting value.
function editorialScore(item) {
  let hash = 2166136261;
  for (let i=0; i<item.id.length; i++) hash = Math.imul(hash ^ item.id.charCodeAt(i), 16777619);
  const baseline = 11 + (hash >>> 0) % 9;
  const category = Object.hasOwn(editorialUseBonuses, item.category) ? editorialUseBonuses[item.category] : 0;
  const pick = Object.hasOwn(editorialPickBonuses, item.id) ? editorialPickBonuses[item.id] : 0;
  // Short playable or teachable formats are easy to print and use in groups.
  const lightweight = category ? (item.pages === 1 ? 3 : item.pages === 2 ? 1 : 0) : 0;
  return baseline + category + lightweight + pick;
}
const editorialUseBonuses = Object.freeze({
  '02-games-and-cards': 5, '04-learning-and-kids': 4, '01-paper-crafts': 2
});
// Explicit bonuses for editor-curated family and classroom activities.
// These reflect use cases, not audience activity or inferred engagement.
const editorialPickBonuses = Object.freeze({
  'family-paper-symbol-bingo': 18,
  'draw-what-i-describe-family-cards': 18,
  'family-story-twist-relay': 17,
  'visual-turn-taking-cards-for-a-group': 16,
  'family-silent-action-cards': 15,
  'find-evidence-in-a-short-story': 14,
  'family-spot-four-scene-differences': 13,
  'match-domino-cards-at-the-open-ends': 12,
  'connect-opposite-sides-on-a-pocket-hex-board': 11,
  'sweep-the-table-with-sixteen-number-cards': 10,
  'family-secret-message-symbol-key': 10
});
const interpolateCount = (key,count) => t(key).replace('{n}', num(count));
function chooseList() {
  const positions=new Map(items.map((item,i)=>[item,i]));
  const newer=(a,b)=>(b.created_at||'').localeCompare(a.created_at||'') || positions.get(b)-positions.get(a);
  const scores=order==='editorial' ? new Map(items.map(item=>[item,editorialScore(item)])) : null;
  const query = fold(search.value).trim().split(/\s+/).filter(Boolean);
  return items.filter(item=> {
    const ed=edition(item);
    if (!ed || (category!=='all' && item.category!==category) || !asset(item,ed.pdf,'pdf')) return false;
    if (!query.length) return true;
    const pool = fold(itemText(item).join(' ')+' '+categoryText(item.category));
    return query.every(n=>pool.includes(n));
  }).sort((a,b)=>{
    if(order==='editorial') return scores.get(b)-scores.get(a) || newer(a,b);
    if(order==='popular'&&likesState==='ready') {
      const countDiff = (counts[b.id] || 0) - (counts[a.id] || 0);
      if(countDiff) return countDiff;
    }
    return newer(a,b);
  });
}
function paintStatus() {
  const status=$('likes-status');
  if (loading) return;
  const selectedHasEditions=lang==='universal'||items.some(item=>item.editions?.[lang]||item.editions?.[base(lang)]);
  const msg=errorMessage ? t(errorMessage) : likesState === 'offline' ? t('unavailable') : (!selectedHasEditions && items.length ? t('limited') : '');
  status.textContent=msg;
  status.hidden=!msg;
}
const PAGE_SIZE=16;
const moreButton=$('gallery-more'), pagingStatus=$('gallery-progress');
const pagingLabels=Object.freeze({
  en:['Load more','Showing {shown} of {total}'], zh:['加载更多','已显示 {shown} / {total} 件'],
  es:['Cargar más','{shown} de {total} actividades visibles'], fr:['Charger plus','{shown} activités affichées sur {total}'],
  sw:['Pakia zaidi','Inaonyesha {shown} kati ya {total}'], pt:['Carregar mais','Exibindo {shown} de {total}'],
  ar:['عرض المزيد','عرض {shown} من أصل {total}'], ne:['थप देखाउनुहोस्','{total} मध्ये {shown} देखाइएका छन्'],
  ha:['Nuna ƙari','Ana nuna {shown} cikin {total}'], am:['ተጨማሪ አሳይ','ከ{total} ውስጥ {shown} ታይተዋል'],
  bn:['আরও দেখুন','{total}টির মধ্যে {shown}টি দেখানো হচ্ছে'], ur:['مزید دکھائیں','{total} میں سے {shown} دکھائے جا رہے ہیں'],
  ta:['மேலும் காட்டு','{total} இல் {shown} காட்டப்படுகின்றன'], te:['మరిన్ని చూపించు','{total}లో {shown} చూపిస్తున్నాం'],
  jv:['Tampilna liyane','{shown} saka {total} karya katon'],
  mr:['आणखी दाखवा','{total} पैकी {shown} दाखवले आहेत'],
  gu:['વધુ બતાવો','{total}માંથી {shown} દેખાય છે'],
  kn:['ಇನ್ನಷ್ಟು ತೋರಿಸಿ','{total}ರಲ್ಲಿ {shown} ತೋರಿಸಲಾಗಿದೆ'],
  hi:['और दिखाएँ','{total} में से {shown} दिख रहे हैं'],
  mg:["Asehoy misimisy kokoa", "{shown} amin’ny {total} no aseho"],
  sn:["Ratidza zvimwe", "Zviri kuratidzwa {shown} pa{total}"],
  fil:["Magpakita pa", "Ipinapakita ang {shown} sa {total}"],
  id:["Tampilkan lebih banyak", "Menampilkan {shown} dari {total}"],
  ceb:["Ipakita pa", "Gipakita ang {shown} sa {total}"],
  om:["Dabalataan agarsiisi", "{total} keessaa {shown} agarsiifamaa jiru"],
  so:["Muuji kuwo kale", "{total} ka mid ah, {shown} ayaa muuqda"],
  zu:["Bonisa okwengeziwe", "Kuboniswa {shown} / {total}"],
  xh:["Bonisa ezingakumbi", "Kuboniswa {shown} / {total}"],
  af:["Wys meer", "{shown} van {total} word gewys"],
  nso:["Bontšha tše dingwe","Go bontšhwa {shown} go tšwa go {total}"]
});
let pageView=null, pageList=[], pageShown=0;
const moreObserver=typeof IntersectionObserver==='function' && moreButton
  ? new IntersectionObserver(entries=>{
      if (entries.some(entry=>entry.isIntersecting) && document.activeElement!==moreButton) appendPage();
    },{rootMargin:'200px 0px'}) : null;
function resetPages() {
  moreObserver?.disconnect();
  moreObserver?.takeRecords();
  if (moreButton) moreButton.hidden=true;
  if (pagingStatus) pagingStatus.textContent='';
  pageView=null; pageList=[]; pageShown=0;
}
function syncPager(announce) {
  if (!moreButton) return;
  const [more,status]=pagingLabels[local()] || pagingLabels.en;
  moreButton.textContent=more;
  moreButton.hidden=pageShown>=pageList.length;
  if (announce && pagingStatus) pagingStatus.textContent=status
    .replace('{shown}',num(pageShown)).replace('{total}',num(pageList.length));
  moreObserver?.disconnect();
  moreObserver?.takeRecords();
  if(!moreButton.hidden) moreObserver?.observe(moreButton);
}
function renderLike(btn,item,title) {
    const liked=localLikes.has(item.id), ready=likesState==='ready';
    btn.dataset.id=item.id; btn.dataset.title=title;
    btn.setAttribute('aria-pressed', String(liked));
    btn.setAttribute('aria-disabled', String(!ready || busy.has(item.id)));
    const editors = editorialScore(item), votes = counts[item.id] || 0;
    const showingUserLikes = order === 'popular';
    const total = ready ? BigInt(editors) + BigInt(votes) : editors;
    const scoreSummary = interpolateCount('cardScore', total);
    const editorSummary = interpolateCount('editorLikeCount', editors);
    const voteSummary = ready ? interpolateCount('userLikeCount', votes) : t(likesState==='loading'?'loadingLikes':'unavailable');
    const likeDetails = showingUserLikes ? voteSummary : scoreSummary + ' · ' + editorSummary + ' · ' + voteSummary;
    const count = btn.querySelector('.like-count');
    count.hidden = showingUserLikes && !ready;
    count.textContent = showingUserLikes ? (ready ? num(votes) : '') : scoreSummary;
    btn.setAttribute('aria-label',(liked?t('unlike'):t('like'))+': '+title+' · '+likeDetails);
    btn.title=likeDetails;
}
function renderCard(item) {
    const ed=edition(item), [title,summary,instructions]=itemText(item);
    const card=$('card-template').content.firstElementChild.cloneNode(true);
    const dl=card.querySelector('.download'), href=asset(item,ed.pdf,'pdf');

    card.querySelector('.card-category').textContent=categoryText(item.category);
    const heading=card.querySelector('.card-title'), work=discovery?.works?.[item.id]?.[local()];
    if (typeof work==='string' && /^works\/[a-zA-Z0-9_-]+\/[a-z]+\/$/.test(work)) {
      const a=document.createElement('a'); a.href=work; a.textContent=title; heading.append(a);
    } else heading.textContent=title;
    const contributor=item.contributor_credit;
    if (typeof contributor==='string' && contributor) {
      const credit=document.createElement('p');
      credit.className='work-contributor';
      const prefix=document.createElement('span'), name=document.createElement('bdi');
      prefix.textContent=recognition()?.byline || (partial()?t('contributorByline'):'Contributor');
      name.dir='auto';
      name.textContent=contributor;
      credit.append(prefix, ' ', name);
      heading.after(credit);
    }
    const detail=card.querySelector('.card-summary');
    detail.textContent=summary; detail.hidden=!summary;
    const help=card.querySelector('.print-help');
    help.hidden=!instructions;
    help.querySelector('summary').textContent=t('printHelp');
    help.querySelector('p').textContent=instructions;
    const img=card.querySelector('img');
    const universal = ed === item.editions.universal;
    const imgSrc = asset(item,ed.preview,'thumb');
    const preview=img.parentElement;
    const trigger=preview.querySelector('.preview-trigger');
    const hideImage=()=>{img.hidden=true; preview.classList.add('no-image');};
    if (trigger && previewPages && (!partial() || ed.previewPages?.length) && typeof previewDialog?.showModal==='function') {
      trigger.hidden=false;
      trigger.dataset.previewId=item.id;
      trigger.setAttribute('aria-label',t('enlargePreview')+': '+title);
      trigger.title=t('enlargePreview');
    }
    if(imgSrc) { img.addEventListener('error',hideImage,{once:true}); img.src=imgSrc; } else hideImage();
    if(universal && !imgSrc) { preview.classList.add('universal-preview'); if(['05-productivity-templates','07-math-code-makers','08-art-and-mindfulness'].includes(item.category)) preview.dataset.visual=item.category.slice(0,2); }
    card.querySelector('.page-tag').textContent=(universal ? t('universal')+' · ' : '')+plural(item.pages||1,'page','pages');
    dl.href=href; dl.download=''; dl.querySelector('span').textContent=t('download')+(ed.pdf_kb>0?' · '+num(Math.max(1,Math.round(ed.pdf_kb)))+' KiB':'');
    dl.setAttribute('aria-label',t('download')+': '+title);

    const btn=card.querySelector('.like');
    renderLike(btn,item,title);
    card.dataset.workId=item.id;
    return card;
}
function appendPage({keyboard=false,announce=true}={}) {
  if (loading || pageShown>=pageList.length) return;
  const end=Math.min(pageShown+PAGE_SIZE,pageList.length);
  const fragment=document.createDocumentFragment();
  let first;
  for(let i=pageShown;i<end;i++) {
    const card=renderCard(pageList[i]);
    first ||= card;
    fragment.append(card);
  }
  const focusWasMore=moreButton && document.activeElement===moreButton;
  gallery.append(fragment);
  pageShown=end;
  syncPager(announce);
  if(first && (keyboard || (focusWasMore && moreButton.hidden))) {
    first.tabIndex=-1;
    first.focus();
  }
}
moreButton?.addEventListener('click',e=>appendPage({keyboard:e.detail===0}));
function paint() {
  if (loading) return;
  const ranking = $('recognition-link'), rank = recognition();
  if (ranking) ranking.parentElement.hidden=partial()&&!rank;
  if (ranking && rank) {
    ranking.href=rank.path;
    ranking.textContent=rank.label;
  }

  const focus=document.activeElement;
  const focused=focus?.closest('button.like')?.dataset.id;
  const focusedPreview=focus?.closest('button.preview-trigger')?.dataset.previewId;
  const view=[lang, category, order, search.value, items];
  const changed=!pageView || view.some((value,i)=>value!==pageView[i]);
  const revision=order==='popular' ? voteRevision : 0;
  if(changed) {
    resetPages();
    pageView=[...view,revision];
    pageList=chooseList();
    gallery.replaceChildren();
    appendPage({announce:false});
    if(!pageShown) syncPager(false);
  } else if(revision!==pageView[5]) {
    const old=pageList;
    pageList=chooseList();
    pageView[5]=revision;
    // A vote may reorder "popular"; keep the number of revealed works.
    if(pageList.slice(0,pageShown).some((item,i)=>item!==old[i])) {
      const frag=document.createDocumentFragment();
      for(const item of pageList.slice(0,pageShown)) frag.append(renderCard(item));
      gallery.replaceChildren(frag);
    }
  }
  if(!changed) {
    for(let i=0;i<pageShown;i++) {
      const btn=gallery.children[i]?.querySelector('button.like');
      if(btn) renderLike(btn,pageList[i],btn.dataset.title);
    }
  }
  if(focused && !focus.isConnected) [...gallery.querySelectorAll('.like')].find(b=>b.dataset.id===focused)?.focus({preventScroll:true});
  if(focusedPreview && !focus.isConnected) [...gallery.querySelectorAll('.preview-trigger')].find(b=>b.dataset.previewId===focusedPreview&&!b.hidden)?.focus({preventScroll:true});
  const coverage=$('locale-coverage');
  if (coverage) {
    coverage.hidden=!partial()||!catalog;
    coverage.textContent=coverage.hidden?'':interpolateCount('partialCoverage',items.length);
  }

  const total=pageList.length;
  gallery.setAttribute('aria-busy','false');
  $('result-count').textContent=catalog?plural(total,'result','results'):'';
  $('empty').hidden=total>0;
  $('empty-title').textContent=catalog?t('emptyTitle'):t('loadError');
  $('empty-copy').textContent=catalog?t('emptyCopy'):'';
  $('clear').hidden=!catalog || (category==='all' && !search.value);
  paintStatus();
}
async function loadLikes(options={}) {
  if (!likesURL) { paintStatus(); return; }
  if (busy.size || !catalog || loading) return;
  const seq=++loadSequence;
  try {
    const response=await fetch(likesURL,{credentials:'omit',cache:'no-store',signal:AbortSignal.timeout(6500)});
    if(!response.ok) throw new Error('likes unavailable');
    const data=await response.json();
    if(!data.counts||typeof data.counts!=='object'||Array.isArray(data.counts)) throw new Error('invalid counts');
    if(seq!==loadSequence||busy.size||loading) return;
    counts=Object.fromEntries(Object.entries(data.counts).filter(([id,n])=>itemIds.has(id)&&Number.isSafeInteger(n)&&n>=0));
    likesState='ready'; voteRevision++;
    if(options.clean) errorMessage='';
  } catch {
    if(seq!==loadSequence||busy.size||loading) return;
    likesState='offline'; voteRevision++;
  }
  paint();
}
async function setLike(id) {
  if(!likesURL||busy.has(id)||!itemIds.has(id)) return;
  if(likesState!=='ready') { await loadLikes({clean:true}); if(likesState!=='ready') return; }
  ++loadSequence;
  busy.add(id); errorMessage=''; paint();
  const desired=!localLikes.has(id);
  try {
    const response=await fetch(likesURL,{
      method:'POST',headers:{'Content-Type':'application/json'},credentials:'omit',
      body:JSON.stringify({id,liked:desired,voter}),signal:AbortSignal.timeout(7000)
    });
    if(!response.ok) throw new Error('vote not saved');
    const data=await response.json();
    if(data.id!==id||typeof data.liked!=='boolean'||!Number.isSafeInteger(data.count)||data.count<0) throw new Error('invalid vote result');
    counts[id]=data.count; voteRevision++;
    if(data.liked) localLikes.add(id); else localLikes.delete(id);
    storage.put(likesKey,JSON.stringify([...localLikes]));
  } catch { errorMessage='tryAgain'; }
  finally { busy.delete(id); paint(); }
}
const loaded=new Map();
const pendingShards=new Map();
let currentLoad=0, loading=false;
const retry=$('gallery-retry');
function project(a) {
  if(a.schema!==1||a.locale!==local()||a.universal!==(lang==='universal')||!Array.isArray(a.categories)||!Array.isArray(a.items)) throw Error('gallery shard mismatch');
  const seen=new Set();
  const valid=a.items.filter(x=>{
    if (!partial()) return true;
    if (x?.lang!==local() || typeof x.title!=='string' || !x.title.trim() ||
        !pilotAsset(x,x.pdf,'pdf') || seen.has(x.id)) return false;
    seen.add(x.id);
    return true;
  });
  items=valid.map(x=>{
    const {lang:ed,pdf,preview,pdf_kb,title,summary,instructions,work,preview_pages:previewPages,...meta}=x;
    return {...meta,localized:{[local()]:{title,summary,instructions}},editions:{[ed]:{pdf,pdf_kb,preview,previewPages}}};
  });
  categories=a.categories.map(([id,name])=>({id,['name_'+local()]:name}));
  itemIds=new Set(items.map(x=>x.id));
  const works=Object.fromEntries(valid.filter(x=>x.work&&(!partial()||x.work==='works/'+x.id+'/'+local()+'/')).map(x=>[x.id,{[local()]:x.work}]));
  discovery={works};
  catalog={items,categories};
}
function fetchShard(key,fromRetry) {
  const abort=typeof AbortController==='function' ? new AbortController() : null;
  let timer;
  const deadline=new Promise((_,reject)=>{
    // Large language catalogues can take over ten seconds on a weak connection.
    // Keep the plain catalogue available while allowing a bounded slow download.
    timer=setTimeout(()=>{ abort?.abort(); reject(Error('gallery request timed out')); },45000);
  });
  const request=fetch('gallery-data-v1/'+key+'.json',{
    cache:fromRetry?'reload':'default',signal:abort?.signal
  }).then(r=>{
    if(!r.ok) throw Error('missing locale');
    return r.json();
  });
  return Promise.race([request,deadline]).finally(()=>clearTimeout(timer));
}
async function switchLanguage(candidate,{fromRetry=false}={}) {
  const seq=++currentLoad;
  ++loadSequence;
  lang=candidate;
  if(lang!=='universal') lastLang=lang;
  catalog=null; discovery=null; items=[]; categories=[]; itemIds=new Set();
  retry.hidden=true;
  const busyControls=[search,sort];
  busyControls.forEach(c=>c.disabled=true);
  loading=true; category='all'; search.value='';
  resetPages(); gallery.replaceChildren(); $('result-count').textContent=''; $('categories').replaceChildren();
  $('empty').hidden=true; $('likes-status').hidden=true;
  if ($('locale-coverage')) $('locale-coverage').hidden=true;
  gallery.setAttribute('aria-busy','true'); msgChrome();
  // Existing non-JS links and while-loading fallback remain direct static links.
  const rank=recognition(), ranking=$('recognition-link');
  ranking.parentElement.hidden=partial()&&!rank;
  if(rank) { ranking.href=rank.path; ranking.textContent=rank.label; }
  const locale=local(), key=locale+(lang==='universal'?'-universal':'');
  try {
    if (!loaded.has(key)) {
      if(!pendingShards.has(key)) {
        if(!manifest || !Object.hasOwn(manifest.locales,locale) || !/^[a-z]+(?:-universal)?$/.test(key)) throw Error('missing locale');
        pendingShards.set(key,fetchShard(key,fromRetry).finally(()=>pendingShards.delete(key)));
      }
      const bundle=await pendingShards.get(key);
      if(seq!==currentLoad)return;
      project(bundle);
      loaded.set(key,bundle);
    } else project(loaded.get(key));
    loading=false; busyControls.forEach(c=>c.disabled=false);
    msgChrome(); buildCats(); paint();
    if(fromRetry && document.activeElement===document.body) search.focus();
    loadLikes();
  } catch {
    if(seq!==currentLoad)return;
    loaded.delete(key);
    catalog=null; discovery=null; items=[]; categories=[]; itemIds=new Set();
    loading=false; paint(); retry.hidden=false;
    if(fromRetry && document.activeElement===document.body) retry.focus();
  }
}
selector.addEventListener('change',()=>{
  const chosen=selector.value;
  if(chosen!=='universal') lastLang=chosen;
  storage.put(localeKey,chosen); storage.put(localeKey+'.ui',lastLang);
  const url=new URL(location.href); url.searchParams.set('lang',chosen); history.replaceState(history.state,'',url);
  if(shardMarker) switchLanguage(chosen);
  else {
    lang=chosen; category='all'; search.value=''; msgChrome(); buildCats(); paint();
  }
});
retry?.addEventListener('click',()=>switchLanguage(lang,{fromRetry:true}));
sort.addEventListener('change',()=>{order=sort.value; paint();});
search.addEventListener('input',()=>{clearTimeout(timer);timer=setTimeout(paint,120);});
$('categories').addEventListener('click', e => {
  const b=e.target.closest('button[data-category]'); if(!b) return;
  category=b.dataset.category;
  $('categories').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  paint();
});
$('clear').addEventListener('click',()=>{ search.value=''; category='all'; buildCats(); paint(); search.focus(); });
gallery.addEventListener('click',e=>{
  const preview=e.target.closest('button.preview-trigger');
  if (preview) { openPreview(preview.dataset.previewId); return; }
  const b=e.target.closest('button.like');
  if(b&&!busy.has(b.dataset.id)) setLike(b.dataset.id);
});
window.addEventListener('focus',()=>loadLikes({clean:true}));
window.addEventListener('storage',e=>{
  if(e.key === likesKey) {
    try { const x=JSON.parse(e.newValue||'[]'); if(Array.isArray(x)) localLikes=new Set(x.filter(id=>itemIds.has(id))); } catch { /* ignore invalid state */ }
    loadLikes();
  }
});
if(shardMarker) switchLanguage(lang);
else { msgChrome(); buildCats(); paint(); loadLikes(); }
})();
