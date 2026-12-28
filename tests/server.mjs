// เซิร์ฟเวอร์ทดสอบ: เลียนแบบ Supabase Auth + RPC บน Postgres ในเครื่อง และเสิร์ฟ public/ ด้วย header จริง
import http from'http';import{readFile}from'fs/promises';import{randomUUID}from'crypto';import{createRequire}from'module';
const pg=createRequire(process.cwd()+'/')('pg'),db=new pg.Pool({database:process.argv[2]||'e2e'}),root=new URL('../public',import.meta.url).pathname;
const at=new Map(),rt=new Map(),T={js:'text/javascript',css:'text/css',html:'text/html; charset=utf-8',png:'image/png',woff2:'font/woff2',webmanifest:'application/manifest+json'};
const H=JSON.parse(await readFile(new URL('../vercel.json',import.meta.url))).headers[0].headers.map(h=>[h.key,h.value.replace(/https:\/\/\S+supabase\.co/,'')]);
const sess=u=>{const a=randomUUID(),r=randomUUID();at.set(a,u.id);rt.set(r,u);return{access_token:a,refresh_token:r,expires_in:3600,user:{id:u.id,email:u.email,user_metadata:{name:u.name}}}},names={};
http.createServer(async(q,s)=>{const u=new URL(q.url,'http://x'),J=(c,o)=>{s.writeHead(c,{'content-type':'application/json'});s.end(JSON.stringify(o??null))};
 let b='';for await(const c of q)b+=c;const B=b?JSON.parse(b):{};
 try{
 if(u.pathname==='/auth/v1/settings')return J(200,{external:{google:false,email:true},mailer_autoconfirm:true});
 if(u.pathname==='/auth/v1/signup'){const r=await db.query('insert into auth.users(email,pw) values($1,$2) on conflict do nothing returning id,email',[B.email,B.password]);if(!r.rows[0])return J(422,{error_code:'user_already_exists'});names[r.rows[0].id]=B.data?.name;return J(200,sess({...r.rows[0],name:B.data?.name}))}
 if(u.pathname==='/auth/v1/token'){if(u.searchParams.get('grant_type')==='refresh_token'){const x=rt.get(B.refresh_token);rt.delete(B.refresh_token);return x?J(200,sess(x)):J(400,{error_code:'refresh_token_not_found'})}
  const r=await db.query('select id,email from auth.users where email=$1 and pw=$2',[B.email,B.password]);return r.rows[0]?J(200,sess({...r.rows[0],name:names[r.rows[0].id]})):J(400,{error_code:'invalid_credentials'})}
 if(u.pathname==='/auth/v1/user'&&q.method==='PUT'){const id=at.get((q.headers.authorization||'').slice(7));if(!id)return J(401,{});await db.query('update auth.users set pw=$1 where id=$2',[B.password,id]);return J(200,{id})}
 if(u.pathname==='/auth/v1/logout')return J(204);
 if(u.pathname==='/test/expire'){at.clear();return J(200)}
 if(u.pathname.startsWith('/rest/v1/rpc/')){const id=at.get((q.headers.authorization||'').slice(7));if(!id)return J(401,{code:'PGRST301'});const fn=u.pathname.slice(13).replace(/\W/g,''),k=Object.keys(B),c=await db.connect();
  try{await c.query('begin');await c.query('set local role authenticated');await c.query("select set_config('request.uid',$1,true)",[id]);const r=await c.query(`select to_jsonb(public.${fn}(${k.map((x,i)=>`${x.replace(/\W/g,'')}=>$${i+1}`)})) r`,k.map(x=>typeof B[x]==='object'&&B[x]?JSON.stringify(B[x]):B[x]));await c.query('commit');return J(200,r.rows[0].r)}
  catch(e){await c.query('rollback');console.log(fn,e.message);return J(400,{code:e.code,message:e.message})}finally{c.release()}}
 const p=u.pathname==='/'?'/index.html':u.pathname;let f=await readFile(root+p);if(p==='/config.js')f="window.JOD_CONFIG={url:location.origin,key:'t'}";
 s.writeHead(200,{'content-type':T[p.split('.').pop()]||'text/plain',...Object.fromEntries(H)});s.end(f)}catch(e){J(404,{message:e.message})}
}).listen(8123,()=>console.log('up'));
