// เปิดแอพได้ทันทีแม้ไม่มีเน็ต เวอร์ชันเปลี่ยนเองทุกครั้งที่รัน node build.mjs
const V='jod-717bec3ff8a6',F=["/api.js","/app.css","/app.js","/config.js","/fonts/anuphan-latin-400-normal.woff2","/fonts/anuphan-latin-500-normal.woff2","/fonts/anuphan-latin-600-normal.woff2","/fonts/anuphan-thai-400-normal.woff2","/fonts/anuphan-thai-500-normal.woff2","/fonts/anuphan-thai-600-normal.woff2","/fonts/icons.woff2","/icon-180.png","/icon-192.png","/icon-512.png","/icons.css","/","/manifest.webmanifest"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('jod-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(e.request.mode==='navigate'?'/':u.pathname)).then(r=>r||fetch(e.request)))});
