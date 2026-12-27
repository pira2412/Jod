// node build.mjs : สร้าง sw.js ใหม่ให้ทุกเครื่องได้เวอร์ชันล่าสุด รันทุกครั้งก่อน push
import{readdirSync,readFileSync,writeFileSync,statSync}from'fs';import{createHash}from'crypto';
const walk=d=>readdirSync(d).flatMap(f=>statSync(`${d}/${f}`).isDirectory()?walk(`${d}/${f}`):[`${d}/${f}`]);
const F=walk('public').filter(f=>!f.endsWith('sw.js')).sort(),h=createHash('sha256');F.forEach(f=>h.update(f).update(readFileSync(f)));
const u=F.map(f=>f.replace('public','')).map(f=>f==='/index.html'?'/':f),v=h.digest('hex').slice(0,12);
writeFileSync('public/sw.js',readFileSync('sw.template.js','utf8').replace('__VERSION__',v).replace('__FILES__',JSON.stringify(u)));console.log(v,u.length,'files');
