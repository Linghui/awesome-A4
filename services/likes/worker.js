const origin = "https://linghui.github.io";
const catalogUrl = origin + "/awesome-A4/catalog.json";
const idPattern = /^[a-z0-9][a-z0-9-]{0,95}$/i;
const voterPattern = /^[A-Za-z0-9_-]{20,80}$/;
const initialIds = new Set(["classic-dart-airplane","classic-paper-games-pack","curiosity-trivia-cards","island-grid-duel","weekly-logic-pack-2026-W50","aesops-fables-mini-zine","kids-counting-and-math-kit","periodic-table-reference","cornell-and-dotgrid-pack","clean-water-and-hygiene-guide","printable-ruler-and-protractor","mandala-coloring-and-bookmarks"]);
let ids = initialIds;
let refreshAfter = 0;
let refresh;
const budgetSql = `INSERT INTO write_budget(bucket,key,used) VALUES (?, ?, 1)
 ON CONFLICT(bucket,key) DO UPDATE SET used=used+1 WHERE used < ? RETURNING used`;
const common = {
  "content-type":"application/json; charset=utf-8",
  "x-content-type-options":"nosniff",
  "cache-control":"no-store",
  "vary":"Origin",
};
function response(data, status, request) {
  const headers = {...common};
  if (request.headers.get("Origin") === origin) headers["access-control-allow-origin"] = origin;
  if (status === 429) headers["retry-after"] = "300";
  return new Response(JSON.stringify(data), {status, headers});
}
async function lookup(id) {
  if (ids.has(id)) return true;
  if (Date.now() >= refreshAfter) {
    if (!refresh) {
      refresh = (async () => {
        try {
          const r = await fetch(catalogUrl, {signal:AbortSignal.timeout(3000), headers:{Accept:"application/json"}});
          if (!r.ok) throw Error("catalog unavailable");
          const data = await r.json();
          if (!Array.isArray(data.items)) throw Error("invalid catalogue");
          ids = new Set(data.items.map(item => item?.id).filter(id => idPattern.test(id) && typeof id === "string"));
          refreshAfter = Date.now() + 120_000;
        } catch {
          refreshAfter = Date.now() + 20_000;
        } finally {
          refresh = undefined;
        }
      })();
    }
    await refresh;
  }
  return ids.has(id);
}
async function digest(input) {
  return Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(input))), x=>x.toString(16).padStart(2,"0")).join("");
}
async function boundedJson(request) {
  if (Number(request.headers.get("Content-Length") || "0") > 768 || !request.body) throw Error("body");
  const reader = request.body.getReader();
  let bytes = 0, string = "";
  const decoder = new TextDecoder("utf-8", {fatal:true});
  try {
    while (true) {
      const {done,value} = await reader.read();
      if (done) break;
      bytes += value.byteLength;
      if (bytes > 768) throw Error("body");
      string += decoder.decode(value,{stream:true});
    }
    return JSON.parse(string+decoder.decode());
  } finally { await reader.cancel().catch(()=>{}); }
}
async function budget(db, request) {
  const day = Math.floor(Date.now()/86_400_000);
  const bucket = Math.floor(Date.now()/300_000);
  // Store only a rotating salted digest for rate limiting; never retain raw addresses.
  const salt = await db.batch([
    db.prepare("INSERT OR IGNORE INTO salts(bucket,salt) VALUES (?,?)").bind(day,crypto.randomUUID()),
    db.prepare("SELECT salt FROM salts WHERE bucket=?").bind(day),
    db.prepare("DELETE FROM salts WHERE bucket<?").bind(day),
    db.prepare("DELETE FROM write_budget WHERE bucket<?").bind(bucket-2),
  ]);
  const key = await digest(salt[1].results[0].salt+":"+ (request.headers.get("CF-Connecting-IP") ?? "unknown"));
  if (!await db.prepare(budgetSql).bind(bucket,key,60).first()) return false;
  return Boolean(await db.prepare(budgetSql).bind(bucket,"global",1200).first());
}
export default {async fetch(request, env) {
  const path = new URL(request.url).pathname.replace(/\/$/,"");
  const allowed = request.headers.get("Origin") === origin;
  if (path !== "/api/likes") return response({error:"not_found"},404,request);
  if (request.method === "OPTIONS") {
    return new Response(null, {status:allowed?204:403,headers:allowed?{
      Vary:"Origin, Access-Control-Request-Method, Access-Control-Request-Headers",
      "access-control-allow-origin":origin,
      "access-control-allow-methods":"GET, POST, OPTIONS",
      "access-control-allow-headers":"Content-Type",
      "access-control-max-age":"600",
    }:{"vary":"Origin"}});
  }
  try {
    const db=env.DB;
    if (request.method === "GET") {
      const rows=await db.prepare("SELECT printable,COUNT(*) AS count FROM votes GROUP BY printable").all();
      return response({counts:Object.fromEntries(rows.results.map(r=>[r.printable,Number(r.count)]))},200,request);
    }
    if (request.method !== "POST") return response({error:"method_not_allowed"},405,request);
    if (!allowed) return response({error:"forbidden_origin"},403,request);
    if (!/^application\/json(?:\s*;|$)/i.test(request.headers.get("Content-Type") || "")) return response({error:"unsupported_content_type"},415,request);
    let data;
    try { data=await boundedJson(request); } catch { return response({error:"invalid_body"},400,request); }
    const {id,liked,voter}=data??{};
    if (typeof id !== "string" || !idPattern.test(id) || typeof liked !== "boolean" || typeof voter !== "string" || !voterPattern.test(voter)) return response({error:"invalid_vote"},400,request);
    if (!await lookup(id)) return response({error:"unknown_printable"},404,request);
    if (!await budget(db,request)) return response({error:"try_again_later"},429,request);
    const h=await digest("a4-v1:"+voter);
    const mutate=liked ? "INSERT OR IGNORE INTO votes(printable,voter_hash) VALUES (?,?)" : "DELETE FROM votes WHERE printable=? AND voter_hash=?";
    const results=await db.batch([
      db.prepare(mutate).bind(id,h),
      db.prepare("SELECT COUNT(*) AS count FROM votes WHERE printable=?").bind(id)
    ]);
    return response({id,count:Number(results[1].results[0].count),liked},200,request);
  } catch {
    return response({error:"temporarily_unavailable"},503,request);
  }
}};
