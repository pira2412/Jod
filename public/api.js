// คุยกับ Supabase โดยตรงผ่าน REST: ล็อกอิน และเรียกฟังก์ชันในฐานข้อมูล
window.JodApi=(()=>{
const C=window.JOD_CONFIG,K='jod-auth';
let s=null;try{s=JSON.parse(localStorage.getItem(K))}catch{}
const keep=v=>{s=v;v?localStorage.setItem(K,JSON.stringify(v)):localStorage.removeItem(K)};
const err=(code,msg)=>Object.assign(new Error(msg||code),{code});
async function call(path,body,token,method){
 let r;const ac=new AbortController(),t=setTimeout(()=>ac.abort(),20000);
 try{r=await fetch(C.url+path,{method:method||(body?'POST':'GET'),signal:ac.signal,headers:{apikey:C.key,'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})},body:body?JSON.stringify(body):undefined})}
 catch{throw err('offline')}finally{clearTimeout(t)}
 const x=await r.text();let j=null;try{j=x?JSON.parse(x):null}catch{}
 if(!r.ok)throw Object.assign(err(j?.error_code||j?.code||'http_'+r.status,j?.msg||j?.message||j?.error_description),{status:r.status});
 return j}
const take=j=>{keep({at:j.access_token,rt:j.refresh_token,exp:Date.now()+(j.expires_in||3600)*1000,user:{id:j.user.id,email:j.user.email,name:j.user.user_metadata?.name||j.user.user_metadata?.full_name||''}});return s};
async function refresh(){
 const old=s?.rt,go=async()=>{
  try{const l=JSON.parse(localStorage.getItem(K));if(l?.rt&&l.rt!==old){s=l;return s.at}}catch{} // แท็บอื่นต่ออายุให้แล้ว
  try{return take(await call('/auth/v1/token?grant_type=refresh_token',{refresh_token:old})).at}
  catch(e){if(e.status>=400&&e.status<500&&e.status!==429){keep(null);throw err('signed_out')}throw e}};
 return navigator.locks?navigator.locks.request('jod-refresh',go):go()}
async function token(){if(!s)throw err('signed_out');return s.exp-Date.now()<60000?refresh():s.at}
return{
 get session(){return s},reload(){try{s=JSON.parse(localStorage.getItem(K))}catch{s=null}},
 settings:()=>call('/auth/v1/settings'),
 async signIn(email,password){return take(await call('/auth/v1/token?grant_type=password',{email,password}))},
 async signUp(email,password,name){const j=await call('/auth/v1/signup?redirect_to='+encodeURIComponent(location.origin+'/'),{email,password,data:{name}});return j.access_token?take(j):null},
 recover:email=>call('/auth/v1/recover?redirect_to='+encodeURIComponent(location.origin+'/'),{email}),
 async setPassword(password){return call('/auth/v1/user',{password},await token(),'PUT')},
 google(){location.href=C.url+'/auth/v1/authorize?provider=google&redirect_to='+encodeURIComponent(location.origin+'/')},
 // กลับมาจาก Google หรือจากลิงก์ในอีเมล: โทเคนอยู่หลัง #
 async fromHash(){const h=new URLSearchParams(location.hash.slice(1));if(!h.has('access_token')&&!h.has('error'))return null;history.replaceState(null,'',location.pathname+location.search);
  if(h.has('error'))throw err(h.get('error_code')||'link_error');
  const u=await call('/auth/v1/user',null,h.get('access_token'));take({access_token:h.get('access_token'),refresh_token:h.get('refresh_token'),expires_in:+h.get('expires_in'),user:u});return h.get('type')||'login'},
 async signOut(){const t=s?.at;keep(null);if(t)call('/auth/v1/logout?scope=local',{},t).catch(()=>{})},
 async rpc(fn,a={}){const p='/rest/v1/rpc/'+fn;try{return await call(p,a,await token())}catch(e){if(e.status!==401)throw e;return call(p,a,await refresh())}},
};
})();
