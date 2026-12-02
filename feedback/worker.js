// Design Director feedback v1; no third-party runtime dependencies.
const CARDS=["web","ui-ux","pdf","presentation","graphic","branding","typography","motion","video","3d","game","audio","data-viz","game-animation","game-environment","game-feel","game-art","game-unity","game-audio","logo","web-scroll","web-react","procedural-art","foundation","visual-perception","color-theory","composition-theory","visual-semiotics","design-history","packaging","industrial","spatial","design-research","writing","illustration","ip-merch","chinese-type","photography-film","print-editorial","brand-strategy","game-level","none"];
const CODES=["route","missing","conflict","access","license","tool","visual","function","cost","other"];
function valid(d){
  if(!d||typeof d!=="object"||Array.isArray(d))return false;
  const keys=["v","id","k","c","r","q","o","a","n","t","z","u","f"];
  if(Object.keys(d).some(k=>!keys.includes(k)))return false;
  if(d.v!==1||typeof d.id!=="string"||!/^[a-f0-9]{16,32}$/.test(d.id)||typeof d.k!=="string"||!(/^[a-f0-9]{7,40}$|^v\d{1,3}\.\d{1,3}(?:\.\d{1,3})?$/.test(d.k)))return false;
  if(!CARDS.includes(d.c)||!["P","F","N"].includes(d.q)||!["ok","partial","fail"].includes(d.o))return false;
  if(!Array.isArray(d.r)||d.r.length>3||new Set(d.r).size!==d.r.length||d.r.some(x=>typeof x!=="string"||!/^[a-z0-9][a-z0-9-]{0,63}$/.test(x)))return false;
  if("a"in d&&!["codex","claude","antigravity","chatgpt","cursor","other"].includes(d.a))return false;
  for(const [key,max,min] of [["n",100,0],["t",86400,0],["z",10000000,0],["u",5,1]])if(key in d&&(!Number.isInteger(d[key])||d[key]<min||d[key]>max))return false;
  if("f"in d&&(!Array.isArray(d.f)||d.f.length>2||new Set(d.f).size!==d.f.length||d.f.some(x=>!CODES.includes(x))))return false;
  return true;
}
function summarize(rows){
  const groups=new Map();
  for(const row of rows){
    const d=JSON.parse(row.body);
    for(const [kind,key] of [["card",d.c],...d.r.map(r=>["resource",r])]){
      const tag=JSON.stringify([kind,key,d.k,d.a||"unknown",d.c]);
      let g=groups.get(tag);
      if(!g){g={kind,key,k:d.k,a:d.a||"unknown",c:d.c,n:0,q:[0,0,0],o:[0,0,0],retry:[0,0],seconds:[0,0],tokens:[0,0],user:[0,0],f:{}};groups.set(tag,g)}
      g.n++;g.q[["P","F","N"].indexOf(d.q)]++;g.o[["ok","partial","fail"].indexOf(d.o)]++;
      for(const [src,dst] of [["n","retry"],["t","seconds"],["z","tokens"],["u","user"]])if(src in d){g[dst][0]+=d[src];g[dst][1]++}
      for(const f of d.f||[])g.f[f]=(g.f[f]||0)+1;
    }
  }
  return [...groups.values()];
}
const json=(x,status=200)=>new Response(JSON.stringify(x),{status,headers:{"content-type":"application/json","cache-control":"no-store"}});
async function bounded(req){
  if(!req.body)throw Error("body");
  const reader=req.body.getReader();let bytes=0;const chunks=[];
  try{for(;;){const {value,done}=await reader.read();if(done)break;bytes+=value.byteLength;if(bytes>512){await reader.cancel();throw Error("size")}chunks.push(value)}}
  finally{reader.releaseLock()}
  const buf=new Uint8Array(bytes);let pos=0;for(const c of chunks){buf.set(c,pos);pos+=c.length}
  return JSON.parse(new TextDecoder("utf-8",{fatal:true}).decode(buf));
}
export default {async fetch(req,env){
  const url=new URL(req.url);
  try{
    if(req.method==="POST"&&url.pathname==="/v1/feedback"){
      if(env.FEEDBACK_ENABLED!=="1")return json({error:"disabled"},503);
      if(!(req.headers.get("content-type")||"").toLowerCase().startsWith("application/json"))return json({error:"type"},415);
      let d;try{d=await bounded(req)}catch{return json({error:"invalid body"},400)}
      if(!valid(d))return json({error:"schema"},400);
      const body=JSON.stringify(d);
      if(new TextEncoder().encode(body).length>512)return json({error:"size"},400);
      await env.DB.prepare("INSERT OR IGNORE INTO feedback(event_id,body,day) VALUES (?,?,date('now'))").bind(d.id,body).run();
      return json({ok:1});
    }
    if(req.method==="GET"&&url.pathname==="/v1/summary"){
      if(!env.FEEDBACK_READ_KEY||req.headers.get("authorization")!=="Bearer "+env.FEEDBACK_READ_KEY)return json({error:"unauthorized"},401);
      const raw=url.searchParams.get("after")||"0";
      if(!/^\d{1,15}$/.test(raw))return json({error:"cursor"},400);
      const after=Number(raw);
      const {results}=await env.DB.prepare("SELECT seq,body FROM feedback WHERE seq>? ORDER BY seq LIMIT 201").bind(after).all();
      const rows=results.slice(0,200);
      return json({v:1,next:rows.length?rows[rows.length-1].seq:after,more:results.length>200,n:rows.length,groups:summarize(rows)});
    }
    return json({error:"not found"},404);
  }catch{return json({error:"unavailable"},503)}
}};
