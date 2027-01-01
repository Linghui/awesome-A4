// Deterministic virtual-time tests: never call the production analytics or URLs.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'../docs/gallery.js'),'utf8');
const snippet=src.slice(src.indexOf('function fetchShard('),src.indexOf('async function switchLanguage('));
async function simulate({delay,ok=true,invalid=false,retry=false,noAbort=false}) {
 let now=0, t=0, calls=[],aborted=0,result=null, timers=[];
 function setTimeout(fn,ms) { const x={id:++t,at:now+ms,fn};timers.push(x);return x.id; }
 function clearTimeout(id){timers=timers.filter(x=>x.id!==id);}
 class AbortController {constructor(){this.signal={aborted:false};}abort(){aborted++;this.signal.aborted=true;}}
 const context={setTimeout,clearTimeout,AbortController:noAbort?undefined:AbortController,fetch:(url,opts)=>{calls.push([url,opts]);return new Promise(resolve=>setTimeout(()=>resolve({ok,json:()=>invalid?Promise.reject(Error('invalid JSON')):Promise.resolve({items:[1]})}),delay));}};
 vm.runInNewContext(snippet+'\nthis.run=fetchShard;',context);
 const settle=context.run('zh',retry).then(x=>result={ok:true,x},e=>result={ok:false,message:e.message});
 while(timers.length&&result===null) { timers.sort((a,b)=>a.at-b.at); const e=timers.shift();now=e.at;e.fn();for(let i=0;i<15;i++)await Promise.resolve(); }
 await settle;return {result,aborted,now,calls,timers};
}
(async()=>{for(const delay of [100,12000,20000,44000]){let r=await simulate({delay});assert(r.result.ok);assert.equal(r.now,delay);assert.equal(r.aborted,0);assert.equal(r.timers.length,0);}
 let r=await simulate({delay:50000});assert(!r.result.ok);assert.equal(r.result.message,'gallery request timed out');assert.equal(r.aborted,1);assert.equal(r.now,45000);assert(r.calls[0][0]==='gallery-data-v1/zh.json');
 r=await simulate({delay:100,ok:false});assert(!r.result.ok);assert.equal(r.result.message,'missing locale');assert.equal(r.now,100);
 r=await simulate({delay:100,invalid:true});assert(!r.result.ok);assert.equal(r.result.message,'invalid JSON');
 r=await simulate({delay:12000,retry:true});assert(r.result.ok);assert.equal(r.calls[0][1].cache,'reload');
 r=await simulate({delay:50000,noAbort:true});assert(!r.result.ok);assert.equal(r.aborted,0);assert.equal(r.now,45000);
 console.log('PASS 9 scenarios: 12–44s success; bounded 45s timeout, abort/no AbortController, errors and retry; no production traffic');})().catch(e=>{console.error(e);process.exit(1)});
