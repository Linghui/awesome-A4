const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const source=fs.readFileSync(require('node:path').join(__dirname,'../docs/gallery.js'),'utf8');
const cut=(a,b)=>source.slice(source.indexOf(a),source.indexOf(b,source.indexOf(a)));
const selection=cut('const canonical =','const categoryText =');
const chrome=cut('function msgChrome()','const fold =');
const change=cut("selector.addEventListener('change'","sort.addEventListener('change'");
const all=['zh','en','fr','sw','es','ar','pt','ne','ha','am','bn','ur','ta','te','jv','mr','gu','kn','hi','as','mai','th','km','si','vi','uk','or','ml','mg','sn','fil','id','ceb','om','so','zu','universal'];
function exercise({url='',saved={},prefs=['en'],expected,normalized,manual,available=all}){
 const state={};const key='awesome-a4.locale.v2';
 const stored=Object.fromEntries(Object.entries(saved).map(([k,v])=>[k==='ui'?key+'.ui':key,v]));
 const address=new URL('https://example.test/awesome-A4/'+url);
 const selector={options:[],value:'',setAttribute(){},replaceChildren(...options){this.options=options;this.value=options.find(o=>o.selected)?.value},addEventListener(type,cb){this.change=cb}};
 const db={documentElement:{},title:'',querySelectorAll(){return[]}};
 const stub={setAttribute(){},replaceChildren(){}};
 const nav={languages:prefs};
 const opts=function(label,value,selected){this.textContent=label;this.value=value;this.selected=selected}
 const locals={chrome:Object.fromEntries(all.map(code=>[code,{siteTitle:code,language:'Language',sortLabel:'Sort'}]))};
 const context={choices:available,URL,location:{href:address.href},history:{state:{original:42},replaceState(v,x,u){assert.equal(v.original,42);state.url=u.href}},storage:{get:k=>stored[k],put:(k,v)=>stored[k]=v},localeKey:key,navigator:nav,document:db,Option:opts,locales:locals,base:s=>s.split('-')[0],pilotCodes:new Set(),manifest:null,catalog:null,discovery:null,selector,sort:stub,search:{},order:'editorial',category:'all',$:id=>id==='categories'?stub:null,catalogueLabel:null,catalogueHelp:null,catalogueLanguages:null,englishTextCatalogue:[],window:{},shardMarker:null,retry:null,buildCats(){},paint(){},switchLanguage(){}};
 vm.createContext(context);
 vm.runInContext(selection+chrome+change+'\nmsgChrome();',context);
 assert.equal(selector.value,expected,JSON.stringify({url,saved,prefs}));
 const script={zh:'zh-Hans',ha:'ha-Latn',jv:'jv-Latn',mai:'mai-Deva',zu:'zu-Latn'};
 const effective=expected==='universal'?(saved.ui||'en'):expected;
 assert.equal(db.documentElement.lang,script[effective]||effective);
 if(normalized) {const u=new URL(state.url); assert.equal(u.searchParams.get('lang'),normalized);assert.equal(u.hash,address.hash);assert.equal(u.searchParams.get('keep'),address.searchParams.get('keep'))}
 else assert.equal(state.url,undefined);
 const labels=Object.fromEntries(selector.options.map(o=>[o.value,o]));
 if(labels.zh)assert.equal(labels.zh.textContent,'简体中文'); if(labels.ha)assert.equal(labels.ha.textContent,'Hausa (Boko)'); if(labels.jv)assert.equal(labels.jv.textContent,'Basa Jawa (Latin)');
 if(manual){selector.value=manual;selector.change();assert.equal(db.documentElement.lang,script[manual]||manual);assert.equal(new URL(state.url).searchParams.get('lang'),manual);assert.equal(stored[key],manual)}
}
const cases=[
 {prefs:['ha-Arab-NG','fr-FR'],expected:'fr'}, {prefs:['jv-Java-ID','id-ID'],expected:'id'},
 {prefs:['zh-Hant-TW','en-US'],expected:'en'}, {prefs:['zh-TW','en'],expected:'en'},
 {prefs:['ha-SD','en'],expected:'en'}, {prefs:['ha-NG','en'],expected:'ha'},
 {prefs:['jv-ID','en'],expected:'jv'}, {prefs:['zh-CN','en'],expected:'zh'},
 {prefs:['zh-Hans-SG','en'],expected:'zh'}, {prefs:['ha-Latn-NG','fr'],expected:'ha'},
 {prefs:['jv-Latn-ID','en'],expected:'jv'}, {prefs:['ory-IN','en'],expected:'or'},
 {prefs:['or-Orya-IN','en'],expected:'or'}, {prefs:['or-Latn-IN','en'],expected:'en'},
 {prefs:['en--US','fr'],expected:'fr'}, {prefs:['zh_XX','en'],expected:'en'},
 {url:'?lang=ha',saved:{main:'fr'},prefs:['en'],expected:'ha'},
 {url:'?lang=HA-Latn-NG',saved:{main:'fr'},prefs:['en'],expected:'ha'},
 {url:'?lang=ha-Arab-NG&keep=1#anchor',saved:{main:'jv'},prefs:['en'],expected:'jv',normalized:'jv'},
 {url:'?lang=zh-Hant-TW&keep=1#x',prefs:['zh-Hant','fr'],expected:'fr',normalized:'fr'},
 {url:'?lang=jv-Java-ID',prefs:['jv-Java','ha-Arab'],expected:'en',normalized:'en'},
 {url:'?lang=ory-IN',saved:{main:'zh'},prefs:['en'],expected:'or'},
 {saved:{main:'zh'},prefs:['zh-Hant-TW'],expected:'zh'},
 {saved:{main:'ha-Arab-NG',ui:'fr'},prefs:['en'],expected:'fr'},
 {url:'?lang=universal',saved:{ui:'zh'},prefs:['fr'],expected:'universal',manual:'ha'},
 {url:'?lang=bogus--x',saved:{main:'fr'},prefs:['ha'],expected:'fr'},
 {url:'?lang=ha-Latn-NG',prefs:['zh-CN'],available:['en','zh','fr'],expected:'zh'},
 {url:'?lang=ha-Arab-NG',saved:{main:'ha'},prefs:['en'],expected:'ha',normalized:'ha'},
 {prefs:['zu-ZA','en'],expected:'zu'}, {prefs:['zu-Latn-ZA','en'],expected:'zu'},
 {prefs:['zu-Cyrl-ZA','fr'],expected:'fr'}, {prefs:['zu-Arab','en'],expected:'en'},
 {url:'?lang=zu-Latn-ZA',saved:{main:'fr'},expected:'zu',manual:'en'},
 {url:'?lang=zu-Arab-ZA&keep=1#anchor',prefs:['fr'],expected:'fr',normalized:'fr'},
 {url:'?lang=zu-Cyrl',prefs:['zu-Cyrl','ha-Arab'],expected:'en',normalized:'en'},
 {url:'?lang=zu-Latn',prefs:['fr'],available:['en','fr'],expected:'fr'},
 {url:'?lang=en',expected:'en',manual:'zu'},
 ...all.filter(x=>x!=='universal').map(x=>({url:'?lang='+x,saved:{main:'fr'},expected:x,manual:'jv'}))
];
for(const c of cases)exercise(c);
console.log('PASS',cases.length,'script selection, explicit URL, saved preferences, DOM label/lang, manual navigation cases');
