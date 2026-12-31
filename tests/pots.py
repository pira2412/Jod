# เงินเก็บแต่ละก้อน บัญชีที่ลิงก์ และการอ่านประโยค (30 ธ.ค. 2026) ใช้เซิร์ฟเวอร์เดียวกับ e2e.py
# กฎที่ต้องจริงเสมอ: ยอดทุกก้อนรวม = ยอดบัญชีเก็บ, เงินในบัญชีใช้จ่าย − ที่เบิกไว้ − ใช้ได้เดือนนี้ = คงที่, ลบรายการแล้วทุกยอดกลับที่เดิม
import os,sys
from day import ctx
from playwright.sync_api import sync_playwright as P
U='http://localhost:8123';fails=[]
SEED=r'''()=>{const m=mi(S.today),d=dt(S.today).getDate(),R=(c,v)=>S.plan[c]=S.plan[c].map(()=>v),x=(ago,name,cat,amt,acct='kb',sub)=>{if(ago<d)add({t:'x',n:S.today-ago,name,cat,amt,acct,...(sub?{sub}:{})})},sb=(c,name,b)=>{const s=addSub(cat(c),name);if(b)setSubB(cat(c),s,b);return s.id};
 S.hideSteps=1;S.acc=[{id:'kb',k:'bank',name:'กสิกร',r:'use',base:32000,chk:first(m)-1},{id:'cash',k:'bank',name:'เงินสด',r:'use',base:3000,chk:first(m)-1},{id:'ktc',k:'card',name:'บัตร KTC',lim:60000,base:0,cut:25,due:10,chk:first(m)-1},{id:'rsv',k:'bank',name:'บัญชีสำรอง',r:'res',base:10000,chk:first(m)-1},{id:'sav',k:'bank',name:'ออมสิน',r:'sav',base:60000,chk:first(m)-1},{id:'trp',k:'bank',name:'กรุงไทย',r:'sav',base:25000,chk:first(m)-1}];
 ipO('i-sal').v=ipO('i-sal').v.map(()=>45000);R('food',9000);R('cafe',2000);R('go',3000);R('hse',2000);R('shop',2000);R('fun',1500);R('fix',2000);R('efund',3000);cat('goal').name='ไปเที่ยว';cat('goal').ico='plane';cat('goal').pa='trp';R('fund',3000);
 const sn=sb('food','ขนม',1000),dr=sb('food','น้ำอัดลม'),rc=(id,name,amt,cat,day,o)=>{const r={id,name,amt,cat,acct:'kb',day,every:1,next:m,from:m,done:[],...o};S.rec.push(r);linkSub(r)};
 rc('d1','ค่าห้อง',9000,'rent',1);rc('d2','ค่าไฟ',1400,'rent',28);rc('d3','ค่าน้ำ',250,'rent',28);rc('d4','iPhone',1500,'inst',10,{k:'inst',n:7,tot:10,acct:'ktc'});rc('d5','ประกันรถ',12000,'insu',15,{every:12,next:m+5});
 add({t:'i',n:first(m),m,name:'เงินเดือน',cat:'i-sal',amt:45000,acct:'kb'});for(const r of S.rec.filter(r=>r.id==='d1'||r.id==='d4'))add(place(recE(r,m)));
 x(0,'ข้าวมันไก่','food',60,'cash');x(0,'โค้ก','food',20,'cash',dr);x(0,'กาแฟ','cafe',65);x(1,'ส้มตำ','food',120);x(1,'BTS','go',47);x(2,'ชาบู','food',459,'ktc');x(2,'ขนมปัง','food',45,'cash',sn);x(3,'กาแฟ','cafe',65);x(4,'ทิชชู่','hse',189);x(5,'น้ำมัน','go',800,'ktc');x(6,'ข้าวมันไก่','food',60,'cash');x(8,'เสื้อ','shop',590,'ktc');x(10,'ตลาด','food',640,'cash');x(12,'หนัง','fun',280);x(14,'ส้มตำ','food',110);x(16,'กาแฟ','cafe',70);x(18,'ข้าวมันไก่','food',60,'cash');
 S.ast=[{id:'g1',k:'fund',name:'RMF',val:120000,cost:105000,at:Date.now(),chk:S.today}];
 U.undo=null;U.open=Infinity;save();render();window.SEED=JSON.stringify(S)}'''
ONE=r"()=>{S.acc.find(a=>a.id==='sav').name='บัญชีออม';acc('sav').base=85000;S.acc=S.acc.filter(a=>a.id!=='trp');delete cat('goal').pa;cat('goal').op=25000;save();render()}"
HEAD=r'''()=>{const m=mi(S.today),out=[],base=JSON.stringify(S);const near=(a,b)=>typeof b==='number'?Math.abs(a-b)<.01:a===b,q=s=>document.querySelector(s);
const st=()=>({av:avM(m),keep:keepM(m),all:allB(),kb:rnd(bal(acc('kb'))),rsv:acc('rsv')?rnd(bal(acc('rsv'))):null,sav:rnd(bal(acc('sav'))),trp:acc('trp')?rnd(bal(acc('trp'))):null,fix:potB(cat('fix')),ef:potB(cat('efund')),goal:potB(cat('goal')),ov:sumM(m).ov,day:rnd(calc().day),pend:pend(m)}),b0=st();
const e=o=>add(place({n:S.today,name:'t',...o})),D=(o,sh)=>{U.d=blank(o);U.d.s=String(o.amt||'');U.sheet={k:'entry',mode:'key',...sh};render()};
const T=(nm,fn,want)=>{S=JSON.parse(base);U.sheet=null;U.undo=null;U.open=Infinity;let r={};try{r=fn()||{}}catch(x){r={ERR:x.stack.slice(0,300)}}const s={...st(),...r},w={...(FULL?b0:{}),...want},d=[];if(r.ERR)d.push(r.ERR);
 for(const k in FULL?w:{...Object.fromEntries(['av','all','kb','rsv','sav','trp','fix','ef','goal'].map(k=>[k,1])),...w}){const v=k in w?w[k]:b0[k];if(!near(s[k],v))d.push(k+': ได้ '+s[k]+' ควรได้ '+v)}out.push([nm,d.join(' | ')])};
'''
FIX=r'''T('1 โอน kb→ออม 3000 ผ่านฟอร์ม',()=>{D({t:'t',acct:'kb',to:'sav',amt:3000});X.ok();return{t:S.E.at(-1).t,cat:S.E.at(-1).cat}},{av:b0.av-3000,keep:3000,kb:b0.kb-3000,sav:88000,ef:63000,pend:5000,t:'x',cat:'efund'});
T('1b โอนเข้าก้อนไปเที่ยว',()=>{D({t:'t',acct:'kb',to:'sav',amt:3000,kc:'goal'});X.ok()},{av:b0.av-3000,keep:3000,kb:b0.kb-3000,sav:88000,goal:28000});
T('1c โอนแบบเก่าที่มีอยู่',()=>{e({t:'t',acct:'kb',to:'sav',amt:3000})},{av:b0.av-3000,keep:3000,kb:b0.kb-3000,sav:88000,ef:63000,pend:5000});
T('2 เบิกไปเที่ยว 3000',()=>{D({t:'t',acct:'sav',to:'kb',amt:3000,kc:'goal'});X.ok();return{w:wdL(cat('goal'))}},{kb:b0.kb+3000,sav:82000,goal:22000,w:3000});
T('2b เบิกแล้วใช้ 2 ครั้ง 1000+2500',()=>{D({t:'t',acct:'sav',to:'kb',amt:3000,kc:'goal'});X.ok();D({t:'x',cat:'fun',amt:1000,acct:'kb',pot:'goal'});X.ok();D({t:'x',cat:'fun',amt:2500,acct:'kb',pot:'goal'});X.ok();return{w:wdL(cat('goal')),pk:U.sheet}},{all:b0.all-3500,sav:81500,goal:21500,w:0});
T('2c เบิกสำรองแล้วใช้',()=>{D({t:'t',acct:'rsv',to:'kb',amt:3000});X.ok();D({t:'x',cat:'go',amt:3000,acct:'kb',pot:'fix'});X.ok()},{all:b0.all-3000,rsv:7000,fix:7000});
T('2d เบิกแล้วคืน',()=>{D({t:'t',acct:'sav',to:'kb',amt:3000,kc:'goal'});X.ok();X.pot('goal');X.wback();return{w:wdL(cat('goal'))}},{w:0});
T('2e ลบรายการใช้ที่มาจากเงินเบิก',()=>{D({t:'t',acct:'sav',to:'kb',amt:3000,kc:'goal'});X.ok();D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok();X.del(S.E.at(-1).id);return{w:wdL(cat('goal'))}},{kb:b0.kb+3000,sav:82000,goal:22000,w:3000});
T('3 ออมเป็นจ่ายประจำ: อยู่ที่เดียว',()=>{S.rec.push({id:'z',name:'สหกรณ์',amt:5000,cat:'efund',acct:'kb',day:1,every:1,next:m,from:m,done:[]});const a=chk().un.some(x=>x.r.id==='z');X.kin('efund');q('#k-v').value='5000';X.kok();return{a,done:S.rec.at(-1).done.length,left:keepL(m).find(x=>x.c.id==='efund').d}},{a:false,done:1,left:0,av:b0.av-5000,keep:5000,kb:b0.kb-5000,sav:90000,ef:65000,pend:5000});
T('4 จดค่าไฟเอง → ถาม → ติ๊ก',()=>{D({t:'x',cat:'rent',name:'ค่าไฟ',amt:1500,acct:'kb'});X.ok();const k=U.sheet?.k;X.same();return{k,un:chk().un.length}},{k:'same',un:1,av:b0.av-100,all:b0.all-1500,kb:b0.kb-1500});
T('4b ไม่ถามเมื่อไม่เกี่ยว',()=>{D({t:'x',cat:'food',name:'ข้าว',amt:50,acct:'kb'});X.ok();return{k:U.sheet?.k||''}},{k:'',av:b0.av-50,all:b0.all-50,kb:b0.kb-50,day:b0.day-50});
T('5 พูด นอกแผน',()=>{const r=parse('ซ่อมรถ 3000 นอกแผน');U.d=blank({});Object.assign(U.d,r);U.sheet={k:'entry',mode:'voice'};X.ok();return{p:r.pot,nm:r.name}},{p:'fix',nm:'ซ่อมรถ',all:b0.all-3000,rsv:7000,fix:7000});
T('6 จ่ายประจำในหมวดสำรอง',()=>{S.rec.push({id:'z',name:'เช็กรถ',amt:6000,cat:'fix',acct:'kb',day:1,every:12,next:m,from:m,done:[]});X.bill('z:'+m);X.bok();return{u:chk().un.some(x=>x.r.id==='z')}},{u:false,all:b0.all-6000,rsv:4000,fix:4000,pend:12000,day:7512.5});
T('7 ลบเงินฉุกเฉินที่มีเงิน → ถูกกัน',()=>{X.kdel('efund');const k=U.sheet?.k;return{k,end:cat('efund').end??null}},{k:'pmv',end:null});
T('7b ย้ายเงินไปแล้วลบได้',()=>{X.kdel('efund');X.wok();const g=potB(cat('goal'));X.kdel('efund');return{g,end:cat('efund').end,K:potK(cat('goal'))}},{g:85000,end:m,K:'goal',goal:85000,ef:0,pend:5000});
T('7c ซ่อนเดือนเดียว ยอดไม่เปลี่ยน',()=>{hide(cat('efund'),m);S.plan.efund[m]=0},{pend:5000});
T('7d เปลี่ยนประเภท',()=>{X.cat('efund');q('#c-g').value='vary';X.csave();return{k:U.sheet?.k,g:cat('efund').g}},{k:'pmv',g:'sav'});
T('8 ย้าย goal ไปใต้ efund',()=>{moveCat('goal',null,'efund',0);return{p:pots().length}},{ef:85000,goal:0,p:2});
T('8b ย้าย efund ไปใต้ goal',()=>{moveCat('efund',null,'goal',1);return{p:pots().length}},{ef:0,goal:85000,p:2});
T('8c ย้าย fix ที่ใช้ไปแล้ว ไปก้อนใหม่',()=>{S.cats.push({id:'nr',g:'res',name:'อื่น',ico:'pill'});S.plan.nr=Array(NM_).fill(0);const x=e({t:'x',cat:'go',amt:3000,acct:'kb'});setPot(x,'fix');moveCat('fix',null,'nr',1);return{nr:potB(cat('nr')),ep:x.pot}},{nr:7000,ep:'nr',fix:0,all:b0.all-3000,rsv:7000});
T('8d สามก้อนออม ย้ายก้อนหลักไปก้อนสุดท้าย',()=>{S.cats.push({id:'g3',g:'sav',name:'รถ',ico:'car',op:10000});S.plan.g3=Array(NM_).fill(0);moveCat('efund',null,'g3',0);return{g3:potB(cat('g3'))}},{g3:60000,goal:25000,ef:0});
T('9 ลบรายการแอปจดให้ = ลบคู่',()=>{const x=e({t:'x',cat:'go',amt:3000,acct:'kb'});setPot(x,'fix');X.del(S.E.find(y=>y.link===x.id).id);return{h:S.E.some(y=>y.id===x.id)}},{h:false});
T('9b แก้รายการแอปจดให้ เปิดตัวหลัก',()=>{const x=e({t:'x',cat:'go',amt:3000,acct:'kb'});setPot(x,'fix');X.edit(S.E.find(y=>y.link===x.id).id);return{o:U.d.id===x.id}},{o:true,all:b0.all-3000,rsv:7000,fix:7000});
T('10 ลบเงินเก็บหลังใช้ → เตือน → หักเดือนนี้',()=>{const a=e({t:'x',cat:'goal',amt:5000,acct:'kb'}),x=e({t:'x',cat:'fun',amt:30000,acct:'kb'});setPot(x,'goal');X.del(a.id);const k=U.sheet?.k,still=S.E.some(y=>y.id===a.id);X.del(a.id);return{k,still}},{k:'neg',still:true,all:b0.all-30000,av:b0.av-5000,sav:60000,goal:0,kb:b0.kb-5000,day:b0.day-2500});
T('12 ลงทุนไม่มีตัวเลือกไม่ผูก',()=>{D({t:'x',cat:'fund',amt:3000,acct:'kb'},{g:'inv'});const h=/ไม่ผูก/.test($('fields').innerHTML);X.ok();return{h}},{h:false,av:b0.av-3000,keep:3000,kb:b0.kb-3000,pend:5000});
T('13 ลบบัญชีมีเงิน → ถาม → โอน',()=>{X.acc('rsv');X.adel('rsv');const k=U.sheet?.k;X.aout(1);return{k,off:!!acc('rsv')?.off}},{k:'aout',off:true,rsv:0,kb:b0.kb+10000});
T('14a เก็บเงิน 5000',()=>{const r=parse('เก็บเงิน 5000');return{t:r.t,c:r.cat,a:r.acct}},{t:'x',c:'efund',a:'kb'});
T('14b ออมไปเที่ยว 2000',()=>({c:parse('ออมไปเที่ยว 2000').cat}),{c:'goal'});
T('14c กันสำรอง 1000',()=>({c:parse('กันสำรอง 1000').cat}),{c:'fix'});
T('14d ซ่อมรถ 3000 เงินสำรอง',()=>{const r=parse('ซ่อมรถ 3000 เงินสำรอง');return{c:r.cat,p:r.pot,nm:r.name}},{c:'go',p:'fix',nm:'ซ่อมรถ'});
T('14e หาหมอ 800 เงินฉุกเฉิน',()=>{const r=parse('หาหมอ 800 เงินฉุกเฉิน');return{c:r.cat,p:r.pot,nm:r.name}},{c:'hlth',p:'efund',nm:'หาหมอ'});
T('14f กาแฟ 65 / เที่ยวทะเล 500 / ออมสิน',()=>({a:parse('กาแฟ 65').cat+parse('กาแฟ 65').pot,b:parse('เที่ยวทะเล 500').cat+parse('เที่ยวทะเล 500').pot,c:parse('ออมสิน กาแฟ 60').cat}),{a:'cafe',b:'fun',c:'cafe'});
T('14g ลงทุน 3000 / ซื้อทอง 5000',()=>({a:parse('ลงทุน 3000').cat,b:parse('ซื้อทอง 5000').cat}),{a:'gold',b:'gold'});
T('14h พูดเก็บเงินแล้วบันทึก',()=>{U.d=blank({});Object.assign(U.d,parse('เก็บเงิน 5000'));U.sheet={k:'entry',mode:'voice'};X.ok()},{av:b0.av-5000,keep:5000,kb:b0.kb-5000,sav:90000,ef:65000,pend:5000});
T('15 ล็อกอยู่ ไม่โชว์ยอด',()=>{U.open=0;D({t:'x',cat:'go',amt:100,acct:'kb',pot:'fix',name:'x'});X.ok();const t=$('toast').innerText;U.open=Infinity;return{l:/เหลือ|9,900/.test(t)}},{l:false,all:b0.all-100,rsv:9900,fix:9900});
T('16 เก็บเกินบัญชี เตือนก่อน กดซ้ำได้',()=>{X.kin('efund');q('#k-v').value='70000';X.kok();const a=S.E.length;X.kok();return{one:JSON.parse(base).E.length===a,two:S.E.length===a+1}},{one:true,two:true,av:b0.av-70000,keep:70000,kb:b0.kb-70000,sav:155000,ef:130000,pend:5000,day:-23987.5});
T('ก หมวดเกิน แต่ยังใช้ได้ ไม่เกินงบ',()=>{e({t:'x',cat:'food',amt:16500,acct:'kb'});return{day:b0.day}},{av:b0.av-16500,all:b0.all-16500,kb:b0.kb-16500,ov:0});
T('ก2 ใช้เกินยอดใช้ได้ แต่ยังมีรายการที่ยังไม่จ่าย = ยังขาด ไม่ใช่เกินงบ',()=>{for(const c of['efund','fix','fund'])e({t:'x',cat:c,amt:{efund:3000,fix:2000,fund:3000}[c],acct:'kb',...(c==='fix'?{sv:1}:{})});e({t:'x',cat:'shop',amt:b0.av-8000+500,acct:'kb'});return{av:avM(m),ov:sumM(m).ov,sh:shortM(m),...Object.fromEntries(['kb','sav','rsv','fix','ef','all','day'].map(k=>[k,b0[k]]))}},{av:-500,ov:0,sh:500,keep:8000,pend:0});
T('ข ใช้ฉุกเฉิน 500 หน้าแรกบอก',()=>{const x=e({t:'x',cat:'hlth',amt:500,acct:'kb'});setPot(x,'efund');U.page='home';render();return{h:/ใช้เงินฉุกเฉิน ควรเติมคืน/.test($('main').innerText)}},{h:true,ov:500,all:b0.all-500,sav:84500,ef:59500});
T('ค เก็บเกิน ไม่ใช่เกินงบ แล้วใช้ต่ออีก 500',()=>{const x=e({t:'x',cat:'efund',amt:30000,acct:'kb'});setXk(x);const o1=sumM(m).ov;e({t:'x',cat:'shop',amt:500,acct:'kb'});return{o1,day:0}},{o1:0,ov:0,av:b0.av-30500,keep:30000,all:b0.all-500,kb:b0.kb-30500,sav:115000,ef:90000,pend:5000,day:0});
T('ง เผื่อเงินรอเก็บ',()=>{S.plan.food=S.plan.food.map(()=>30000);const a=calc().Vi;const b=pool(m);return{d:rnd(b-a),day:0}},{d:8000,day:0});
T('จ เงินพิเศษเข้าออม → รอยืนยัน',()=>{X.xtra();q('#x-v').value='1000';q('#x-c').value='efund';X.xsave();return{k:U.sheet?.k}},{k:'keep',pend:9000});
T('จ2 เข้าสำรอง → รอยืนยัน',()=>{X.xtra();q('#x-v').value='1000';q('#x-c').value='fix';X.xsave();return{k:U.sheet?.k}},{k:'keep',pend:9000});
T('ฎ เงินกู้',()=>{X.debt('');q('#w-n').value='กยศ';q('#w-v').value='10000';q('#w-p').value='1000';X.debtsave();const k=U.sheet?.k,g=q('#r-g').value===S.debt[0].id;q('#r-m').value=String(m);X.rsave();const r=S.rec.at(-1);X.bill(r.id+':'+m);X.bok();const a=debB(S.debt[0]);X.del(S.E.find(y=>y.rec===r.id).id);return{k,g,a,b:debB(S.debt[0]),av:b0.av}},{k:'rec',g:true,a:9000,b:10000});
'''
LINK=r'''T('เก็บเข้าเที่ยว → เข้ากรุงไทยเอง',()=>{X.kin('goal');const o=[...q('#k-t').options].map(x=>x.value).join();q('#k-v').value='1000';X.kok();return{o}},{o:'trp',av:b0.av-1000,kb:b0.kb-1000,trp:26000,goal:26000});
T('เก็บฉุกเฉิน → ออมสิน',()=>{X.kin('efund');const o=[...q('#k-t').options].map(x=>x.value).join();q('#k-v').value='1000';X.kok();return{o}},{o:'sav',av:b0.av-1000,kb:b0.kb-1000,sav:61000,ef:61000});
T('ใช้เงินเที่ยว → ตัดกรุงไทย',()=>{D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok()},{all:b0.all-3000,trp:22000,goal:22000});
T('จ่ายจากออมสินด้วยเงินเที่ยว → โอนกรุงไทยไปออมสิน',()=>{D({t:'x',cat:'fun',amt:3000,acct:'sav',pot:'goal'});X.ok()},{all:b0.all-3000,trp:22000,goal:22000});
T('จ่ายตรงจากกรุงไทย',()=>{D({t:'x',cat:'fun',amt:24000,acct:'trp',pot:'goal'});X.ok();return{l:S.E.filter(e=>e.link).length}},{l:0,all:b0.all-24000,trp:1000,goal:1000});
T('โอน kb→กรุงไทย เลือกก้อนให้ถูก',()=>{D({t:'t',acct:'kb',to:'trp',amt:500});const o=[...q('#d-kc').options].map(x=>x.value).join();X.ok();return{o,c:S.E.at(-1).cat}},{o:'goal',c:'goal',av:b0.av-500,kb:b0.kb-500,trp:25500,goal:25500});
T('พูด ใช้บัญชีกรุงไทยจ่าย = เงินเที่ยว',()=>{const r=parse('โรงแรม 900 กรุงไทย');return{p:r.pot,a:r.acct}},{p:'goal',a:'trp'});
T('พูด เก็บเงิน 500 กรุงไทย',()=>{const r=parse('เก็บเงิน 500 กรุงไทย');return{c:r.cat,a:r.to}},{c:'goal',a:'trp'});
T('ย้ายลิงก์เที่ยวไปออมสิน ยอดคงเดิม',()=>{setLink(cat('goal'),'sav')},{});
T('แล้วย้ายกลับ',()=>{setLink(cat('goal'),'sav');setLink(cat('goal'),'trp')},{});
T('สองก้อนบัญชีเดียวกัน: ใช้เที่ยวไม่กระทบอีกก้อน',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag'});S.plan.cz=Array(NM_).fill(0);save();setLink(cat('cz'),'trp');X.pot('cz');q('#p-v').value='5000';X.pop();D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok();return{cz:potB(cat('cz'))}},{cz:5000,all:b0.all-3000,trp:22000,goal:17000});
T('แบ่งข้ามบัญชี = จดโอน',()=>{X.pmv('efund');q('#m-v').value='2000';q('#m-p').value='goal';X.wok();return{t:S.E.at(-1).t}},{t:'t',sav:58000,trp:27000,ef:58000,goal:27000});
T('ลบเที่ยว: ย้ายเงินให้ฉุกเฉิน เงินยังอยู่กรุงไทย',()=>{X.kdel('goal');X.wok();X.kdel('goal');save();return{end:cat('goal').end}},{end:m,ef:85000,goal:0});
T('ย้ายหมวดเที่ยวไปใต้ฉุกเฉิน',()=>{moveCat('goal',null,'efund',0);save()},{ef:85000,goal:0});
T('ย้ายฉุกเฉินไปใต้เที่ยว',()=>{moveCat('efund',null,'goal',0);save()},{ef:0,goal:85000});
T('ปิดบัญชีกรุงไทย โอนไปออมสิน ก้อนคงเดิม',()=>{X.acc('trp');X.adel('trp');X.aout(1)},{sav:85000,trp:0});
T('เปลี่ยนป้ายกรุงไทยเป็นใช้จ่าย เหลือแต่ฉุกเฉิน',()=>{X.acc('trp');q('#a-role').value='use';q('#a-role').dispatchEvent(new Event('change',{bubbles:true}))},{goal:0});
T('เพิ่มหมวดใหม่ไม่ทำให้ก้อนหลักสลับ',()=>{X.cat('new:sav');q('#c-name').value='aaa';X.csave();return{n:potB(S.cats.at(-1))}},{n:0});
T('เลือกหมวดเดินทาง → KTC ถ้าใช้บ่อย',()=>{add({t:'x',n:S.today-3,name:'น้ำมัน',cat:'go',amt:1,acct:'ktc'});D({});X.dc('go');const a=U.d.acct;X.dc('food');const b=U.d.acct;return{a,b,all:b0.all}},{a:'ktc',b:'cash',av:b0.av-1});
T('แตะบัญชีเองแล้วไม่เปลี่ยน',()=>{D({});X.da('kb');X.dc('food');return{a:U.d.acct}},{a:'kb'});
T('ตั้งเองชนะที่ใช้บ่อย',()=>{cat('food').pa='ktc';D({});X.dc('food');return{a:U.d.acct,p:parse('ข้าวมันไก่ 60').acct,h:parse('ข้าวมันไก่ 60 เงินสด').acct}},{a:'ktc',p:'ktc',h:'cash'});
T('โอนจ่ายจากธนาคาร ไม่เปลี่ยนบัญชี',()=>{openPay('kb');X.dc('food');return{a:U.d.acct}},{a:'kb'});
T('แก้รายการเดิม ไม่เปลี่ยนบัญชี',()=>{const e=add({t:'x',n:S.today,name:'z',cat:'shop',amt:0.01,acct:'kb'});X.edit(e.id);X.dc('food');return{a:U.d.acct,kb:b0.kb,all:b0.all,av:b0.av}},{a:'kb'});
T('บันทึกจากหน้าหมวด',()=>{X.cat('food');q('#c-pa').value='ktc';X.csave();const a=cat('food').pa;X.cat('food');q('#c-pa').value='';X.csave();return{a,b:cat('food').pa??null}},{a:'ktc',b:null});
T('บันทึกลิงก์ก้อนจากหน้าหมวด',()=>{X.cat('goal');q('#c-pa').value='sav';X.csave();U.sheet?.k==='lnk'&&X.lnk(1);return{a:cat('goal').pa}},{a:'sav',sav:85000,trp:0});
T('เบิกแล้วใช้ ลบการเบิก → ถามก่อน แล้วหักเดือนนี้',()=>{D({t:'t',acct:'trp',to:'kb',amt:3000});X.ok();const w=S.E.at(-1).id;D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok();X.del(w);const k=U.sheet?.k;X.del(w);return{k}},{k:'neg',av:b0.av-3000,all:b0.all-3000,kb:b0.kb-3000});
T('ลดยอดเบิกต่ำกว่าที่ใช้ → ส่วนที่ขาดหักเดือนนี้',()=>{D({t:'t',acct:'trp',to:'kb',amt:3000});X.ok();const w=S.E.at(-1).id;D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok();X.edit(w);U.d.amt=1000;X.ok()},{av:b0.av-2000,all:b0.all-3000,kb:b0.kb-2000,trp:24000,goal:24000});
T('ลบการเบิกที่คืนไปบางส่วน',()=>{D({t:'t',acct:'trp',to:'kb',amt:3000});X.ok();const w=S.E.at(-1).id;D({t:'x',cat:'fun',amt:1000,acct:'kb',pot:'goal'});X.ok();U.sheet={k:'pot',c:'goal'};X.wback();X.del(w);X.del(w);return{n:S.E.some(e=>e.bk)}},{n:false,av:b0.av-1000,all:b0.all-1000,kb:b0.kb-1000});
T('ย้ายก้อนข้ามบัญชีแล้วลบ ไม่กินก้อนอื่น',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag'});S.plan.cz=Array(NM_).fill(0);save();setLink(cat('cz'),'trp');X.pmv('efund');q('#m-v').value='2000';q('#m-p').value='cz';X.wok();const e=S.E.at(-1);X.edit(e.id);U.d.amt=1500;X.ok();const a=potB(cat('cz'));X.del(e.id);return{a,cz:potB(cat('cz'))}},{a:1500,cz:0});
T('เงินถูกย้ายไปก้อนอื่นแล้ว ลบรายการเก็บไม่ได้',()=>{X.kin('goal');q('#k-v').value='1000';X.kok();const e=S.E.at(-1);X.pmv('goal');q('#m-v').value='26000';q('#m-p').value='efund';X.wok();X.del(e.id);return{h:S.E.some(y=>y.id===e.id),t:/ถูกเบิกหรือย้าย/.test($('toast').innerText)}},{h:true,t:true,av:b0.av-1000,kb:b0.kb-1000,sav:86000,trp:0,ef:86000,goal:0});
T('จ่ายจากบัญชีเก็บเกินก้อน เติมจากเดือนนี้ ไม่กินก้อนอื่น',()=>{D({t:'x',cat:'fun',amt:27000,acct:'sav',pot:'goal'});X.ok()},{av:b0.av-2000,all:b0.all-27000,kb:b0.kb-2000,trp:0,goal:0});
T('เงินที่เบิกไว้ในกสิกร ไม่ใช่เงินที่จ่ายจากออมสิน',()=>{D({t:'t',acct:'sav',to:'kb',amt:5000});X.ok();D({t:'x',cat:'fun',amt:2000,acct:'sav',pot:'efund'});X.ok();return{w:wdL(cat('efund'))}},{w:5000,all:b0.all-2000,kb:b0.kb+5000,sav:53000,ef:53000});
T('โอนระหว่างบัญชีเก็บ ไม่นับเป็นเก็บเพิ่ม',()=>{D({t:'t',acct:'sav',to:'rsv',amt:1000});X.ok();D({t:'t',acct:'rsv',to:'sav',amt:300});X.ok()},{rsv:10700,sav:59300,fix:10700,ef:59300});
T('ยืนยันเก็บจากสองเครื่อง ได้รหัสเดียวกัน',()=>{const k=JSON.stringify(S),mk=v=>{X.kin('efund');q('#k-v').value=v;X.kok();return S.E.at(-1).id},a=mk(3000),a2=mk(3000);S=JSON.parse(k);const b=mk(3000);S=JSON.parse(k);const c=mk(2000);S=JSON.parse(k);return{s:a===b,d:a!==a2&&a!==c}},{s:true,d:true});
T('ลบรายการเก็บ จำนวนงวดกลับมา',()=>{S.rec.push({id:'z',name:'ออม',amt:5000,cat:'goal',acct:'kb',day:1,every:1,n:3,next:m,from:m,done:[]});save();const r=S.rec.at(-1),a=left(r);X.kin('goal');q('#k-v').value='5000';X.kok();const b=left(r);X.del(S.E.at(-1).id);return{a,b,c:left(S.rec.at(-1))}},{a:3,b:2,c:3});
T('บัญชีปิดแล้ว ลบรายการปิดบัญชีไม่ได้',()=>{X.acc('trp');X.adel('trp');X.aout(1);const n=S.E.length;X.del(S.E.at(-1).id);return{s:S.E.length===n}},{s:true,sav:85000,trp:0});
T('โอนออกเกินที่ก้อนมี ไม่ให้โอน',()=>{D({t:'t',acct:'trp',to:'sav',amt:25500});const n=S.E.length;X.ok();return{s:S.E.length===n,t:/มีเงินไม่พอ/.test($('toast').innerText)}},{s:true,t:true});
T('ย้ายก้อนจากหน้าลบหมวดที่เปิดจากหน้าพูด',()=>{X.new('voice');X.pick(1);X.kdel('goal');X.wok();return{k:U.sheet?.k,p:U.sheet?.pick}},{k:'entry',p:1,ef:85000,goal:0});
T('ซ่อมรถ เลือกเงินซ่อมแซมให้ก่อน',()=>{const a=parse('ซ่อมรถ 3000');U.d=blank({});Object.assign(U.d,a);U.sheet={k:'entry',mode:'voice'};X.ok();return{c:a.cat,p:a.pot}},{c:'go',p:'fix',all:b0.all-3000,rsv:7000,fix:7000});
T('ซ่อมรถ พิมพ์ชื่อ แล้วเอาเงินเก็บออกเอง ไม่เลือกกลับมา',()=>{D({});const ty=v=>{q('#d-name').value=v;q('#d-name').dispatchEvent(new Event('input',{bubbles:true}))};ty('ซ่อมรถ');const a=U.d.pot;X.po();ty('ซ่อมรถยนต์');return{a,b:U.d.pot,c:U.d.cat}},{a:'fix',b:'',c:'go'});
T('ซ่อมรถ ไม่มีเงินสำรอง หรือครั้งก่อนไม่ใช้ → ไม่เลือกให้',()=>{e({t:'x',cat:'go',name:'ซ่อมรถ',amt:0.01,acct:'kb'});const a=parse('ซ่อมรถ 500').pot;S.E.pop();acc('rsv').base=0;return{a,b:parse('ซ่อมรถ 500').pot,rsv:b0.rsv,fix:0,all:b0.all-10000}},{a:'',b:'',fix:0,all:b0.all-10000});
T('รวมหมวดคนละบัญชี เงินตามไป ไม่ตกก้อนอื่น',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag',pa:'trp'});S.plan.cz=Array(NM_).fill(0);save();X.kin('cz');q('#k-v').value='2000';X.kok();X.move('cz:');U.sheet.to='efund';X.mvok();return{t:/อย่าลืมโอน/.test($('toast').innerText)}},{t:true,av:b0.av-2000,kb:b0.kb-2000,sav:62000,ef:62000});
T('เปลี่ยนบัญชีของก้อน ถามก่อน เลือกโอน = ทุกก้อนเท่าเดิม',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag',pa:'trp'});S.plan.cz=Array(NM_).fill(0);save();X.cat('goal');q('#c-pa').value='sav';X.csave();const k=U.sheet?.k;X.lnk(1);const e=S.E.at(-1),n=S.E.length;X.del(e.id);return{k,z:potB(cat('cz')),d:S.E.length===n}},{k:'lnk',z:0,d:true,sav:85000,trp:0});
T('เปลี่ยนบัญชีของก้อน เลือกว่าเงินอยู่แล้ว = ตามที่แสดง',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag',pa:'trp'});S.plan.cz=Array(NM_).fill(0);save();X.cat('goal');q('#c-pa').value='sav';X.csave();X.lnk(0);return{z:potB(cat('cz'))}},{z:25000,ef:35000});
T('ปิดบัญชี เมื่อมีบัญชีออม 3 บัญชี ทุกก้อนเท่าเดิม',()=>{S.acc.push({id:'aaa',k:'bank',name:'SCB',r:'sav',base:5000,chk:1});save();X.acc('sav');X.adel('sav');q('#o-t').value='trp';X.aout(1);return{s:rnd(bal(acc('aaa')))}},{s:5000,all:b0.all+5000,ef:65000,trp:85000,sav:0});
T('ลบบัญชี = ซ่อน รายการจากอีกเครื่องยังแก้ได้',()=>{S.acc.push({id:'nn',k:'bank',name:'ใหม่',r:'use',base:0,chk:1});save();X.adel('nn');const x=e({t:'x',cat:'food',amt:5,acct:'nn'});X.edit(x.id);return{k:U.sheet?.k,o:acc('nn')?.off}},{k:'entry',o:1,av:b0.av-5});
T('แก้รายการที่อีกเครื่องลบไปแล้ว ปิดแผ่นและบอก',()=>{const x=S.E.find(e=>e.name==='กาแฟ');X.edit(x.id);const b=S.E;S.E=S.E.filter(y=>y!==x);X.ok();const t=/ถูกลบจากอีกเครื่อง/.test($('toast').innerText),k=U.sheet?.k;S.E=b;return{t,k}},{t:true,k:undefined});
T('ปรับยอดจริงต่ำกว่าที่แบ่งไว้ บอกก้อนที่ติดลบ',()=>{S.cats.push({id:'cz',g:'sav',name:'ทีวี',ico:'tag',pa:'trp',op:8000});S.plan.cz=Array(NM_).fill(0);acc('trp').h='goal';save();X.acc('trp');q('#a-b').value='3000';X.asave();return{k:U.sheet?.k,l:U.sheet?.L.join()}},{k:'short',l:'goal',trp:3000,goal:-5000,all:b0.all-22000});
T('บิลที่จ่ายแล้วแก้เป็นรายรับ จ่ายบิลใหม่ไม่ทับ',()=>{const x=S.E.find(e=>e.rec==='d1'),v=x.amt;X.edit(x.id);X.dt('i');X.dc('i-oth');X.ok();U.sheet=null;const a=S.E.filter(e=>e.t==='i').length;X.bill('d1:'+m);X.bok();return{s:S.E.filter(e=>e.t==='i').length-a}},{s:0,av:b0.av+9000,kb:b0.kb+9000,all:b0.all+9000});
T('ลบการเบิกที่ใช้ไปเดือนก่อน บอกเดือนถูก',()=>{D({t:'t',acct:'trp',to:'kb',amt:3000});X.ok();const w=S.E.at(-1).id;D({t:'x',cat:'fun',amt:3000,acct:'kb',pot:'goal'});X.ok();const t0=S.today;S.today=first(m+1);X.del(w);const w1=U.sheet?.w;X.del(w);S.today=t0;return{w1}},{w1:'เงินของ '+mL(m),av:b0.av-3000,all:b0.all-3000,kb:b0.kb-3000});
T('จ่ายจากบัญชีเก็บเกินยอด เตือนก่อนหนึ่งครั้ง',()=>{const n=S.E.length;D({t:'x',cat:'fun',amt:27000,acct:'trp',pot:'goal'});X.ok();const a=S.E.length-n;X.ok();return{a,t:S.E.length>n}},{a:0,t:true,av:b0.av-2000,all:b0.all-27000,kb:b0.kb-2000,trp:0,goal:0});
T('ซิงก์เข้ามา ไม่ปิดแผ่นที่ยังใช้ได้ ปิดเฉพาะที่ถูกลบ',()=>{const r=[];X.ask('ip:i-sal');goneX();r.push(U.sheet?.k);X.cat('food');goneX();r.push(U.sheet?.k);X.new('key');goneX();r.push(U.sheet?.k);sheet('cat',{c:'หายไป'});goneX();r.push(U.sheet?.k||'');return{r:r.join()}},{r:'del,cat,entry,'});
const PAY=(pd,pn,day,mo=0,o={})=>{const c=S.icats.find(c=>c.id==='i-sal');if(pd)c.pd=pd;if(pn)c.pn=pn;S.E=S.E.filter(e=>e.t!=='i');for(const x of o.had||[])add({t:'i',n:first(m+x[0])+x[1]-1,m:x[2],name:'เงินเดือน',cat:'i-sal',amt:x[3]||45000,acct:'kb'});S.today=first(m+mo)+day-1;D({t:'i',cat:'i-sal',amt:o.amt||45000,name:o.name||'',acct:'kb'});return autoN(U.d)};
const P1=(nm,fn,w)=>T(nm,()=>{const t0=S.today,r=fn();S=JSON.parse(base);return{r:JSON.stringify(r)}},{r:JSON.stringify(w)});
P1('เงินออกวันที่ 1 แต่มา 30 = ของเดือนหน้า',()=>[PAY(1,0,30),PAY(1,0,28),PAY(1,0,1,1),PAY(1,0,3,1)],[1,1,0,0]);
P1('เงินออกสิ้นเดือน มาช้าวันที่ 2 = ของเดือนก่อน',()=>[PAY(31,0,2,1),PAY(31,0,28)],[-1,0]);
P1('ออก 25 ใช้เป็นเงินเดือนถัดไป',()=>[PAY(25,1,25),PAY(25,1,23),PAY(25,1,2,1)],[1,1,0]);
P1('ห่างวันปกติเกิน 10 วัน หรือโบนัส ไม่เลื่อน',()=>[PAY(1,0,15),PAY(1,0,20),PAY(1,0,30,0,{name:'โบนัส'})],[0,0,0]);
P1('ไม่ได้ตั้งวัน ดูจากครั้งก่อน',()=>[PAY(0,0,30,0,{had:[[0,1,0]]}),PAY(0,0,30,1,{had:[[0,30,1]]}),PAY(0,0,30)],[1,1,0]);
P1('งวดนั้นรับครบแล้ว เงินเพิ่มเป็นของเดือนที่เข้า จ่ายสองงวดยังเลื่อน',()=>[PAY(1,0,30,0,{had:[[0,29,1]]}),PAY(1,0,30,0,{had:[[0,29,1,20000]],amt:25000})],[0,1]);
P1('บันทึกแล้วเดือนนี้ไม่เปลี่ยน เดือนหน้านับ และแก้กลับได้',()=>{PAY(1,0,30,0,{had:[[0,1,0]]});const a=[income(m),income(m+1)];X.ok();const e=S.E.at(-1),b=[income(m)-a[0],income(m+1)-a[1]];X.edit(e.id);const k=nxM();X.dn(0);X.ok();return[b,k,income(m)-a[0],income(m+1)-a[1]]},[[0,45000],1,45000,0]);
P1('เปลี่ยนวันที่หรือเลือกเดือนเอง',()=>{PAY(1,0,30);X.dn(0);const a=nxM();X.dd(-1);return[a,nxM()]},[0,0]);
P1('เตือนรอเงินเข้า ตั้งแต่ 5 วันก่อนถึง 15 วันหลัง ของเดือนนี้เตือนจนจบเดือน จดแล้วหาย',()=>{const c=S.icats.find(c=>c.id==='i-sal');c.pd=1;const g=(mo,d)=>{S.today=first(m+mo)+d-1;return waitI().map(x=>x.t-m).join()};S.E=S.E.filter(e=>e.t!=='i');add({t:'i',n:first(m),m,name:'x',cat:'i-sal',amt:45000,acct:'kb'});const r=[g(0,20),g(0,28),g(1,10),g(1,20)];S.today=first(m)+29;X.inget('i-sal:'+(m+1));X.ok();return[...r,g(0,30),g(1,1),S.E.at(-1).m-m]},['','1','1','1','','',1]);
P1('ตั้งวันเงินออกจากหน้าแหล่งรายรับ และซิงก์ไปด้วย',()=>{X.ip('i-sal');q('#i-pd').value='25';q('#i-pn').value='1';X.ipsave();const c=S.icats.find(c=>c.id==='i-sal'),d=Sync.rows().get('icat:i-sal');return[c.pd,c.pn,d.pd,d.pn]},[25,1,25,1]);
P1('เปลี่ยนวันที่รายรับ เดือนที่เลือกไว้ไม่เลื่อนตาม',()=>{const c=S.icats.find(c=>c.id==='i-sal'),dy=n=>{const i=$('d-n');i.value=iso(n);i.dispatchEvent(new Event('change',{bubbles:true}))};c.pd=1;S.E=S.E.filter(e=>e.t!=='i');S.today=first(m+1)+1;X.inget('i-sal:'+(m+1));dy(first(m)+29);X.ok();const e=S.E.at(-1),a=e.m-m;S.today=first(m+1)+2;X.edit(e.id);dy(first(m+1)+1);X.ok();const b=S.E.find(x=>x.id===e.id).m-m;X.edit(e.id);X.dn(1);dy(first(m)+29);X.ok();return[a,b,S.E.find(x=>x.id===e.id).m-m]},[1,1,2]);
P1('แก้รายรับที่เลือกเดือนเอง เปิดแล้วบันทึก เดือนไม่เปลี่ยน',()=>{const c=S.icats.find(c=>c.id==='i-sal');c.pd=1;S.E=S.E.filter(e=>e.t!=='i');S.today=first(m)+29;const e=add({t:'i',n:S.today,m,name:'เงินเดือน',cat:'i-sal',amt:45000,acct:'kb'});X.edit(e.id);X.ok();const g=add({t:'i',n:first(m)+4,m,name:'งาน',cat:'i-free',amt:500,acct:'kb'});X.edit(g.id);X.dd(-5);X.ok();return[S.E.find(x=>x.id===e.id).m-m,S.E.find(x=>x.id===g.id).m-m]},[0,-1]);
P1('บัญชีเดียวแบ่งเป็นหลายก้อน รวมเท่ายอดบัญชี เพิ่มก้อนจากหน้าบัญชีแล้วอยู่บัญชีนั้น',()=>{S.cats.push({id:'r9',g:'res',name:'ของใช้',ico:'tag',pa:'rsv'});S.plan.r9=Array(NM_).fill(0);save();X.pmv('fix');q('#m-v').value='1000';q('#m-p').value='r9';X.wok();const a=acc('rsv'),L=inP(a);X.anew('rsv');q('#c-name').value='ซ่อมรถ';X.csave();const n=S.cats.find(c=>c.name==='ซ่อมรถ');return[L.length,rnd(sum(L,x=>x[1])-bal(a)),L.find(x=>x[0].id==='r9')[1],laO(n).id,inP(a).length,X.acc('rsv')||!!q('.ib2')]},[2,0,1000,'rsv',3,true]);
P1('ยอดที่โดนหักลงเป็นรายจ่าย รายได้ก่อนหัก ยอดบัญชีและใช้ได้เท่าเดิม เงินเข้า 30 ธ.ค. หักลงเดือนหน้า',()=>{const c=S.icats.find(c=>c.id==='i-sal');c.pd=1;S.E=S.E.filter(e=>e.t!=='i');const q=ipO('i-sal');q.v[m+1]=50000;q.sso[m+1]=750;q.pvd[m+1]=1500;save();const b0=bal(acc('kb')),a0=avM(m),p0=[P('d-sso',m+1),P('d-pvd',m+1),cat('d-pvd').g];S.today=last(m)-1;X.inget('i-sal:'+(m+1));X.ok();save();const e=S.E.find(e=>e.t==='i'),K=S.E.filter(x=>x.dk);const o=[...p0,e.amt,rnd(bal(acc('kb'))-b0),avM(m)===a0,income(m+1),K.map(x=>mi(x.n)-m).join(),spent('d-sso',m+1),savA(m+1)];X.edit(e.id);U.d.ded={sso:750};X.ok();save();o.push(S.E.filter(x=>x.dk).length,income(m+1));X.del(e.id);save();o.push(S.E.filter(x=>x.dk).length);return o},[750,1500,'inv',47750,47750,true,50000,'1,1',750,1500,1,48500,0]);
P1('จ่ายประจำขึ้นเป็นรายการย่อยของหมวดให้เอง ทั่วไปได้งบที่เหลือ ลบจ่ายประจำแล้วรายการย่อยหาย',()=>{const c=cat('insu'),r=S.rec.find(r=>r.cat==='insu');const o=[subs(c).map(s=>s.name).join(),recOf(c,subs(c)[0])===r];const f=cat('food');f.subs=[{id:'sx',name:'ขนม',b:1000,f:mK(m)}];S.plan.food[m]=9000;o.push(genB(f,m),P('food',m));U.sheet={c:'insu',s:r.sub};X.subdel();o.push(subs(c).length);X.rdel(r.id);o.push(subs(c).length);X.rec('new:mo');U.sheet.rk='mo';return o},['ประกันรถ',true,8000,9000,1,0]);
P1('เงินเดือนไม่เข้า กดข้าม = ลบแผนเฉพาะเดือนรวมยอดหัก ไม่เตือน จดรับทีหลังยังนับ',()=>{const c=S.icats.find(c=>c.id==='i-sal');c.pd=1;S.E=S.E.filter(e=>e.t!=='i');const o_=ipO('i-sal');o_.v[m]=45000;o_.sso[m]=750;S.today=first(m)+2;save();const w0=waitI().filter(x=>x.t===m).length,b0=incB(m,1),d0=P('d-sso',m);X.inget('i-sal:'+m);X.iskip();const o=[w0,b0,d0,waitI().filter(x=>x.t===m).length,incB(m,1),P('d-sso',m),o_.v[m],!!c.skip?.includes(mK(m))];add({t:'i',n:S.today,m,name:'ช้า',cat:'i-sal',amt:45000,acct:'kb'});return[...o,incB(m)]},[1,45000,750,0,0,0,0,true,45000]);
P1('เพิ่มจ่ายประจำจากหน้าหมวดและรายการย่อย ใส่หมวดชื่อให้ แล้วผูกรายการย่อยเดิม',()=>{const c=cat('util');c.subs=[{id:'sq',name:'ค่าเน็ต'}];X.rnew('util:sq');render();const o=[q('#r-c').value,q('#r-n').value];q('#r-a').value='599';X.rsave();const r=S.rec.find(r=>r.name==='ค่าเน็ต');o.push(r.cat,r.sub,subs(c).length);X.rnew('insu');render();o.push(q('#r-c').value,U.sheet.rk);X.rk('mo');o.push(q('#r-c').value);sheet();return o},['util','ค่าเน็ต','util','sq',1,'insu','yr','insu']);
P1('แบ่งบัญชีใช้จ่ายเป็นส่วนสำรอง เงินทั้งหมดและใช้ได้เท่าเดิม ก้อนใหม่เริ่ม 0 ย้ายในบัญชีเดียวกันไม่ต้องโอน รวมกลับได้',()=>{const k=acc('kb'),A0=allB(),v0=avM(m),r0=potT('res'),g0=grpB(k);X.part('kb');q('#p-r').value='res';q('#p-v').value='5000';X.psave();const c=kids(k)[0],o=[kids(k).length,rnd(allB()-A0),rnd(avM(m)-v0),rnd(potT('res')-r0),grpB(k)===g0,c.name.startsWith(k.name)];X.anew(c.id);q('#c-name').value='ซ่อมรถ';X.csave();const n=S.cats.find(x=>x.name==='ซ่อมรถ'),e0=S.E.length;o.push(potB(n));X.pmv(potM('res'));q('#m-v').value='2000';q('#m-p').value=n.id;X.wok();o.push(potB(n),S.E.length-e0,prt(n,c));X.acc('kb');q('#a-b').value=String(g0+100);X.asave();o.push(rnd(grpB(k)-g0),rnd(bal(c)));X.acc(c.id);X.adel(c.id);o.push(kids(k).length,rnd(allB()-A0-100),rnd(potT('res')-r0),potB(n));X.part('kb');q('#p-r').value='res';q('#p-v').value=String(bal(k)+1);X.psave();o.push(kids(k).length);return o},[1,0,0,5000,true,true,0,2000,0,2000,100,5000,0,0,0,0,0]);
P1('ปรับบัตรจากวงเงินคงเหลือ ใช้เกินที่จดจดเป็นค่าใช้จ่ายอื่นๆ รอเลือกหมวด น้อยกว่าปรับยอด',()=>{const a=acc('ktc'),io=instOn(a),b0=bal(a),av=rnd(a.lim-b0-io),v0=avM(m);X.acc('ktc');q('#a-av').value=String(av-700);X.asave();const e=S.E.at(-1),o=[e.cat,e.amt,e.acct,rnd(bal(a)-b0),rnd(v0-avM(m)),!!document.querySelector('#main')];X.acc('ktc');q('#a-av').value=String(av+300);const n=S.E.length;X.asave();o.push(S.E.length-n+(S.E.at(-1).aj?-1:0),rnd(bal(a)-b0),rnd(a.lim-bal(a)-io)-av);X.acc('ktc');q('#a-av').value=String(a.lim+1);X.asave();o.push(U.sheet?.k);sheet();return o},['?',700,'ktc',700,700,true,0,-300,300,'acc']);
P1('เกินงบนับจากเงินจริง: ใช้เกินรวมรายการที่ยังไม่จ่าย = เกินงบ ยังไม่มีรายรับและยังไม่ใช้ = ไม่เกิน',()=>{const a=avM(m),u=rnd(needM(m)-needA(m));add({t:'x',n:S.today,name:'x',cat:'shop',amt:rnd(a+u+500),acct:'kb'});save();const o=[ovM(m),sumM(m).ov,shortM(m)===u];S.E=S.E.filter(e=>!(e.t==='i'&&e.m===m)&&e.name!=='x');save();o.push(ovM(m)===sumM(m).ov,ovM(m)===rnd(needA(m)+useM(m)));S.E=S.E.filter(e=>mi(e.n)!==m);save();o.push(ovM(m),sumM(m).ov,shortM(m)>0);return o},[500,500,true,true,true,0,0,true]);
P1('แบ่งบัญชีและปรับให้ตรงจดเป็นรายการวันนี้ เดือนก่อนไม่เปลี่ยน',()=>{const k=acc('kb'),p=rnd(bal(k,last(m-1))),r0=rnd(potT('res',last(m-1))),c0=avM(m);X.part('kb');q('#p-r').value='res';q('#p-v').value='3000';X.psave();X.acc('kb');q('#a-b').value=String(grpB(k)+250);X.asave();const L=S.E.filter(e=>e.aj);return[rnd(bal(k,last(m-1))-p),rnd(potT('res',last(m-1))-r0),rnd(avM(m)-c0),L.length,L.every(e=>e.n===S.today)]},[0,0,0,2,true]);
P1('จ่ายจากบัญชีของก้อน แต่เงินของก้อนอยู่อีกบัญชี จดโอนส่วนที่ขาดให้ บัญชีไม่ติดลบ',()=>{U.sheet={k:'pot',c:'efund'};if(askL('efund','trp',U.sheet)){render();X.lnk(0)}save();const b=acc('trp'),e0=S.E.length,p0=prt(cat('efund'),b);add({t:'x',n:S.today,name:'หมอ',cat:'hlth',amt:3600,acct:'trp'});const e=S.E.at(-1);setPot(e,'efund');save();const T=S.E.slice(e0).filter(x=>x.t==='t');sheet();return[p0,T.length,T[0]?.acct,rnd(sum(T,x=>x.amt)),rnd(remA(b))>=0]},[0,1,'sav',3600,true]);
P1('เงินเดือนยังไม่จดรับ ไม่นับเป็นเงินใช้ได้ แต่ยังใช้วางแผน จดแล้วนับ',()=>{const c=S.icats.find(c=>c.id==='i-sal'),o=[];S.E=S.E.filter(e=>e.t!=='i');for(const[pd,d]of[[1,16],[1,17],[0,16],[0,30],[25,30]]){if(pd)c.pd=pd;else delete c.pd;S.today=first(m)+d-1;o.push(incB(m)>0?1:0,incB(m,1)>0?1:0,waitI().filter(x=>x.t===m).length)}delete c.pd;S.today=first(m)+29;X.inget('i-sal:'+m);X.ok();return[...o,incB(m)]},[0,1,1,0,1,1,0,1,1,0,1,1,0,1,1,45000]);
P1('รายได้เสริมไม่ทำให้เดาวันเงินออกผิด',()=>{S.E=S.E.filter(e=>e.t!=='i');add({t:'i',n:first(m),m,name:'เงินเดือน',cat:'i-sal',amt:45000,acct:'kb'});add({t:'i',n:first(m)+19,m,name:'ค่าล่วงเวลา',cat:'i-sal',amt:3000,acct:'kb'});return[payI(cat('i-sal')).d,autoN({t:'i',cat:'i-sal',n:first(m)+29,amt:45000,name:''})]},[1,1]);
P1('ปุ่มเตือนเงินเข้าจากสองเครื่อง ได้รายการเดียว',()=>{S.today=first(m)+29;const b=JSON.stringify(S),go=()=>{X.inget('i-sal:'+(m+1));X.ok();return S.E.at(-1).id},a=go();S=JSON.parse(b);const c=go(),d=go();return[a===c,c!==d]},[true,true]);
P1('หนี้และลงทุน จดย้อนหลังก่อนวันอัปเดตยอด ไม่นับซ้ำ',()=>{const t=Date.now();S.debt=[{id:'l1',k:'loan',name:'กู้',pm:0,bal:47000,at:t-1000,chk:S.today}];S.ast=[{id:'w1',k:'fund',name:'กอง',val:10000,cost:8000,at:t-1000,chk:S.today}];const x=(n,o)=>add({t:'x',n,name:'z',amt:3000,acct:'kb',...o});x(S.today-10,{cat:'inst',debt:'l1'});x(S.today-10,{cat:'fund',ast:'w1'});const a=[debB(S.debt[0]),astN(S.ast[0]).v];x(S.today,{cat:'inst',debt:'l1'});x(S.today,{cat:'fund',ast:'w1'});S.ast.push({id:'w2',k:'oth',name:'ใหม่',val:0,cost:0,at:0,chk:S.today});x(S.today-10,{cat:'fund',ast:'w2'});return[...a,debB(S.debt[0]),astN(S.ast[0]).v,astN(S.ast[2]||S.ast[1]).v]},[47000,10000,44000,13000,3000]);
P1('รายการหักตั้งเองหลายบรรทัด เลือกจ่ายหรือออม จดรับแล้วลงแยกหมวด เอาออกแล้วรายการเดิมยังอยู่',()=>{S.E=S.E.filter(e=>e.t!=='i');S.today=first(m)+29;X.ip('i-sal');$('dx-n').value='หุ้นสหกรณ์';$('dx-g').value='inv';X.dxok();$('dx-n').value='กู้สหกรณ์';X.dxok();const K=DXC().map(c=>c.dk);$('c-p').value='45000';$('i-sso').value='750';$('i-'+K[0]).value='2000';$('i-'+K[1]).value='3000';X.ipsave();X.inget('i-sal:'+m);X.ok();const ch=k=>S.E.find(e=>e.dk===k),i=S.E.find(e=>e.t==='i');const o=[cat(ch(K[0]).cat).g,ch(K[0]).amt,cat(ch(K[1]).cat).g,ch(K[1]).amt,i.amt,gI(i)];X.ip('i-sal');X.dxdel(K[1]);sheet();return[...o,DXC().length,!!ch(K[1]),ipG('i-sal',m,K[1]),ipG('i-sal',m,K[0])]},['inv',2000,'need',3000,39250,45000,1,true,0,2000]);
P1('จ่ายประจำในหมวดแปรผัน กันยอดออกจากงบต่อวัน จ่ายแล้วตัวเลขต่อวันไม่ลด',()=>{S.today=first(m)+4;const k0=calc(),d0=itemDay(cat('fun'));S.rec.push({id:'nf',name:'Netflix',amt:419,day:20,every:1,next:m,from:m,cat:'fun',acct:'kb',done:[]});linkSub(S.rec.at(-1));save();const k1=calc(),d1=itemDay(cat('fun'));S.today=first(m)+19;const k2=calc();X.bill('nf:'+m);X.bok();const k3=calc();return[rnd(k0.V-k1.V),rnd((d0-d1)*(last(m)-first(m)-3)),rnd(k2.day)===rnd(k3.day),rnd(k2.V)===rnd(k3.V),spent('fun',m)-0>=419,mvTo(cat('hlth')).some(c=>c.id==='fun')]},[419,419,true,true,true,true]);
P1('สร้างหมวดพร้อมจ่ายประจำในหน้าเดียว ใส่ไม่ครบไม่สร้าง',()=>{const n0=S.cats.length;X.cat('new:need');$('c-name').value='ค่าเน็ต';X.crt();X.crk('inst');$('r-a').value='1000';$('r-d').value='5';X.csave();const a=S.cats.length-n0;$('r-l').value='10';X.csave();const c=S.cats.find(c=>c.name==='ค่าเน็ต'),r=S.rec.find(r=>r.cat===c?.id);return[a,!!c,r?.k,r?.n,r?.tot,r?.amt,P(c.id,lastDue(r)),P(c.id,lastDue(r)+1)]},[0,true,'inst',10,10,1000,1000,0]);
P1('อ่านสลิปหลายธนาคาร ยอด วัน ผู้รับ อ้างอิง กันซ้ำ และโอนให้ตัวเองไม่ติ๊ก',()=>{S.name='สมชาย';S.today=fromIso('2026-12-31');const T="โอนเงินสำเร็จ\n31 ธ.ค. 69 14:05 น.\nนาย สมชาย ใจดี\nธ.กสิกรไทย\nxxx-x-x1234-x\nนาง สมศรี มีสุข\nธ.ไทยพาณิชย์\nxxx-x-x5678-x\nเลขที่รายการ:\n016365140512ATF07711\nจำนวน:\n1,250.00 บาท\nค่าธรรมเนียม:\n0.00 บาท\nสแกนตรวจสอบสลิป\n---JOD---\nโอนเงินสำเร็จ\n31 ธ.ค. 2569 - 09:15\nรหัสอ้างอิง: 202612310915ABC1234\nจาก\nนาย สมชาย ใจดี\nxxx-xxx123-4\nไปยัง\nร้าน ก๋วยเตี๋ยวเรือ\nxxx-xxx567-8\nจำนวนเงิน\n85.00\n---JOD---\nกรุงไทย\nโอนเงินสำเร็จ\nรหัสอ้างอิง A0123456789B\nจาก นาย สมชาย ใจดี\nXXX-X-XX123-4\nไปยัง นางสาว ใจดี มากมาย\nพร้อมเพย์ XXX-XXX-1234\nจำนวนเงิน 500.00 บาท\nค่าธรรมเนียม 0.00 บาท\nวันที่ทำรายการ 31 ธ.ค. 2569 - 10:22\n---JOD---\nttb\nTransfer successful\n31 Dec 2026, 18:40\nFrom\nMR SOMCHAI JAIDEE\nxxx-x-x1234-x\nTo\n7-ELEVEN\nAmount\n62.00 THB\nFee 0.00 THB\nRef. No. 2026123118401234\n---JOD---\nจ่ายบิลสำเร็จ\n30 ธ.ค. 69 12:30 น.\nนาย สมชาย ใจดี\nธ.กสิกรไทย\nxxx-x-x1234-x\nCAFE AMAZON\nรหัสร้านค้า 123456\nเลขที่รายการ:\n016364123045BPM01234\nจำนวน:\n65.00 บาท\n---JOD---\nโอนเงินสำเร็จ\n29 ธ.ค. 69 08:00 น.\nนาย สมชาย ใจดี\nธ.กสิกรไทย\nxxx-x-x1234-x\nนาย สมชาย ใจดี\nธ.ทหารไทยธนชาต\nxxx-x-x9999-x\nเลขที่รายการ:\n016363080012ATF01111\nจำนวน:\n5,000.00 บาท\n",L=slipL(T),o=L.map(r=>[r.amt,iso(r.n),r.to,r.on]);for(let i=0;i<L.length;i++)L[i].on=true;sheet('slip',{L});L.forEach((r,i)=>{if(!r.tr)$('sl-k'+i).checked=true});const n=S.E.length;X.slipok();const a=S.E.length-n,b=slipL(T).filter(r=>r.tag==='จดไปแล้ว').length;return[...o,a,b,slipL('สวัสดี 123').length]},[[1250,'2026-12-31','นาง สมศรี มีสุข',true],[85,'2026-12-31','ร้าน ก๋วยเตี๋ยวเรือ',true],[500,'2026-12-31','นางสาว ใจดี มากมาย',true],[62,'2026-12-31','7-ELEVEN',true],[65,'2026-12-30','CAFE AMAZON',false],[5000,'2026-12-29','นาย สมชาย ใจดี',false],5,5,0]);
P1('สลิปจริง 9 ธนาคาร: ชื่อผู้รับ เติมเงิน ร้านค้า โอนเข้าตัวเอง จ่ายบัตร วันที่อ่านไม่ได้ และก่อนเริ่มใช้',()=>{S.E=[];S.name='สมชาย ใจดี';S.today=fromIso('2027-01-01');const L=slipL("โอนเงินสำเร็จ\n28 ธ.ค. 69 21:24 น.\n1<+\nนาย สมชาย ป\nธ.กสิกรไทย\nxxx-x-x4400-x\nน.ส. สมศรี มีสุข\nธ.กสิกรไทย\nxxx-x-x2908-x\nจำนวน:\n775.00 บาท\nค่าธรรมเนียม:\nเลขที่รายการ:\n0.00 บาท\n016362219999BTF01234\nสแกน\nตรวจสอบสลิป\nบันทึกช่วยจำ: คืนทุน\n---JOD---\nKKP\nBetter\nโอนเงินสำเร็จ\n2,000.00 THB\nRotter\nนาย สมชาย ใจดี\nxxxxxx8944\nเกียรตินาคินภัทร\nนาย สมชาย ใจดี\nxxxxxxxx9454\nออมสิน\nวันที่\nรหัสอ้างอิง\n31 ธ.ค. 2569 13:12\n636513800001\n---JOD---\nโอนเงินสำเร็จ\n31 ธ.ค. 2569 22:58\nmake\nby KBank\nสมชาย ป\nxxx-x-x1016-x\nสมศรี มีสุข\nxxx-x-x2908-x\nจำนวน\n20.00 บาท\nค่าธรรมเนียม\n0.00 บาท\nเลขที่รายการ: 046365500a1bcdefGh2p\nสแกนเพื่อตรวจสอบ\n---JOD---\nHappy New Year\n2027\nQVD\nBangkok Bank\nรายการสำเร็จ\n31 ธ.ค. 69, 13:15\nจำนวนเงิน\n3,000.57 THB\nจาก\nไปที่\nนาย สมชาย\n098-4-xxx460\nธนาคารกรุงเทพ\nนาย สมชาย ใจดี\n115-2-xxx160\nธนาคารกสิกรไทย\nค่าธรรมเนียม 0.00 THB\nหมายเลขอ้างอิง\n331700\nเลขที่อ้างอิง\n2026123113151300000000001\nสแกนเพื่อตรวจสอบ\n---JOD---\nรายการโอนเงินสำเร็จ\nจำนวนเงิน\n2,000.00\n0.00 ค่าธรรมเนียม\nรหัสอ้างอิง: 636213900000I000015B1234\n28 ธ.ค. 2569 13:16\nจาก\nนาย สมชาย ใจดี\nธนาคารออมสิน\n0204xxxx9454\nถึง\nนาย สมชาย ใจดี\nธนาคารกสิกรไทย\n11xxxx0160\nQR Code\nสแกน QR เพื่อตรวจสอบรายละเอียด\nของรายการ\nmmo\nby GSB\n---JOD---\nKrungthai\nกรุงไทย\nเติมเงินสำเร็จ\nรหัสอ้างอิง Ac2900a1f9bc10001\nสมชาย ป***_\nกรุงไทย\nXXX-X-XX075-8\nเติมเงิน เป๋าตังเปย์\n(PaotangPay)\nWallet ID 15 Kan\nจำนวนเงิน\nค่าธรรมเนียม\nวันที่ทำรายการ\nXXX-XXXXXXXX-8813\n80.00 บาท\n0.00 บาท\n24 S.A.2569 -09:41\n---JOD---\nSCB÷\nจ่ายเงินสำเร็จ\n09 พ.ย. 2569 - 23:35\nรหัสอ้างอิง: 202611094ABCDEFGhi6OL000a\nจาก\nไปยัง\nนาย สมชาย ป.\nxxX-xXX300-5\nรามคำแหง 24 แยก 18\nBiller ID : 010753600031501\nรหัสร้านค้า : KB000001880939\nรหัสธุรกรรม : APIC10000000000000L8\nจำนวนเงิน\n225.00\nผู้รับเงินสามารถสแกนคิวอาร์โค้ดนี้เพื่อ\nตรวจสอบสถานะการจ่ายเงิน\n---JOD---\nหมายเลขอ้างอิง 2612016500000001\n#*UOB | TMRW\nTHB 6,649.55\nฟรีค่าธรรมเนียม\nนาย สมชาย ใจดี\nTMRW Everyday Account\nxxX xXX 204 6\nนาย สมชาย ใจดี\n4000123400005678\n30 Nov 2026\nทันที่\n11:13 PM\nโน้ตช่วยจำ\nจ่ายบิล\nสแกน QR เพื่อตรวจสอบรายละเอียด\n---JOD---\n021 و289 22 و209 80 و8 22\n089 وا9 2ل2 وا8 و02 وا\n05 2do 0o وق 2do ado 0\n0o 00o 00511005\nจ่ายบิลสำเร็จ\n30 ธ.ค. 69, 23:57 น.\n1,263.00\nค่าธรรมเนียม 0.00\ntib\nนาย สมชาย ใจดี\nXXX-X-XX002-7\nttb\n225 010 839\n1000 000\ntib\nบัตรเครดิต ทีทีบี\n(0699)\nรายละเอียด\nหมายเลขบัตร\n4000-12XX-XXXX-5678\nรหัสอ้างอิง: 261230235700000001\nODisne\nDisNEy\n");sheet('slip',{L});const tr=L.findIndex(r=>r.tr),q=$('sl-t'+tr);q.value=[...q.options].map(o=>o.value).find(v=>v&&v!==$('sl-w'+tr).value);X.sliptr(tr);const ok=U.sheet.k==='entry'&&U.d.t==='t'&&U.d.amt===L[tr].amt;sheet();return[...L.map(r=>[r.amt,r.n>=1?iso(r.n):'ก่อน',r.name,r.tag,r.tr]),L.filter(r=>r.ref).length,L[0].memo,ok]},[[775,'2026-12-28','น.ส. สมศรี มีสุข','',false],[20,'2026-12-31','สมศรี มีสุข','',false],[80,'2026-12-24','เติมเงิน เป๋าตังเปย์','เดาเดือน ตรวจวันที่',false],[225,'ก่อน','รามคำแหง 24 แยก 18','ก่อนเริ่มใช้ JOD (1 ธ.ค. 69)',false],[2000,'2026-12-31','นาย สมชาย ใจดี','โอนเข้าบัญชีตัวเอง',true],[3000.57,'2026-12-31','นาย สมชาย ใจดี','โอนเข้าบัญชีตัวเอง',true],[2000,'2026-12-28','นาย สมชาย ใจดี','โอนเข้าบัญชีตัวเอง',true],[6649.55,'ก่อน','','จ่ายบัตรเครดิต',true],[1263,'2026-12-30','','จ่ายบัตรเครดิต',true],9,'คืนทุน',true]);
P1('เดือนอ่านไม่ได้ ใช้วันของรูป แล้วเลขอ้างอิง แล้วเดาเดือน สลิปส่งต่อใช้วันในสลิป',()=>{S.E=[];S.today=fromIso('2027-01-01');const K="โอนเงินสำเร็จ\n28 ธ.ค. 69 21:24 น.\n1<+\nนาย สมชาย ป\nธ.กสิกรไทย\nxxx-x-x4400-x\nน.ส. สมศรี มีสุข\nธ.กสิกรไทย\nxxx-x-x2908-x\nจำนวน:\n775.00 บาท\nค่าธรรมเนียม:\nเลขที่รายการ:\n0.00 บาท\n016362219999BTF01234\nสแกน\nตรวจสอบสลิป\nบันทึกช่วยจำ: คืนทุน\n---JOD---\nKKP\nBetter\nโอนเงินสำเร็จ\n2,000.00 THB\nRotter\nนาย สมชาย ใจดี\nxxxxxx8944\nเกียรตินาคินภัทร\nนาย สมชาย ใจดี\nxxxxxxxx9454\nออมสิน\nวันที่\nรหัสอ้างอิง\n31 ธ.ค. 2569 13:12\n636513800001\n---JOD---\nโอนเงินสำเร็จ\n31 ธ.ค. 2569 22:58\nmake\nby KBank\nสมชาย ป\nxxx-x-x1016-x\nสมศรี มีสุข\nxxx-x-x2908-x\nจำนวน\n20.00 บาท\nค่าธรรมเนียม\n0.00 บาท\nเลขที่รายการ: 046365500a1bcdefGh2p\nสแกนเพื่อตรวจสอบ\n---JOD---\nHappy New Year\n2027\nQVD\nBangkok Bank\nรายการสำเร็จ\n31 ธ.ค. 69, 13:15\nจำนวนเงิน\n3,000.57 THB\nจาก\nไปที่\nนาย สมชาย\n098-4-xxx460\nธนาคารกรุงเทพ\nนาย สมชาย ใจดี\n115-2-xxx160\nธนาคารกสิกรไทย\nค่าธรรมเนียม 0.00 THB\nหมายเลขอ้างอิง\n331700\nเลขที่อ้างอิง\n2026123113151300000000001\nสแกนเพื่อตรวจสอบ\n---JOD---\nรายการโอนเงินสำเร็จ\nจำนวนเงิน\n2,000.00\n0.00 ค่าธรรมเนียม\nรหัสอ้างอิง: 636213900000I000015B1234\n28 ธ.ค. 2569 13:16\nจาก\nนาย สมชาย ใจดี\nธนาคารออมสิน\n0204xxxx9454\nถึง\nนาย สมชาย ใจดี\nธนาคารกสิกรไทย\n11xxxx0160\nQR Code\nสแกน QR เพื่อตรวจสอบรายละเอียด\nของรายการ\nmmo\nby GSB\n---JOD---\nKrungthai\nกรุงไทย\nเติมเงินสำเร็จ\nรหัสอ้างอิง Ac2900a1f9bc10001\nสมชาย ป***_\nกรุงไทย\nXXX-X-XX075-8\nเติมเงิน เป๋าตังเปย์\n(PaotangPay)\nWallet ID 15 Kan\nจำนวนเงิน\nค่าธรรมเนียม\nวันที่ทำรายการ\nXXX-XXXXXXXX-8813\n80.00 บาท\n0.00 บาท\n24 S.A.2569 -09:41\n---JOD---\nSCB÷\nจ่ายเงินสำเร็จ\n09 พ.ย. 2569 - 23:35\nรหัสอ้างอิง: 202611094ABCDEFGhi6OL000a\nจาก\nไปยัง\nนาย สมชาย ป.\nxxX-xXX300-5\nรามคำแหง 24 แยก 18\nBiller ID : 010753600031501\nรหัสร้านค้า : KB000001880939\nรหัสธุรกรรม : APIC10000000000000L8\nจำนวนเงิน\n225.00\nผู้รับเงินสามารถสแกนคิวอาร์โค้ดนี้เพื่อ\nตรวจสอบสถานะการจ่ายเงิน\n---JOD---\nหมายเลขอ้างอิง 2612016500000001\n#*UOB | TMRW\nTHB 6,649.55\nฟรีค่าธรรมเนียม\nนาย สมชาย ใจดี\nTMRW Everyday Account\nxxX xXX 204 6\nนาย สมชาย ใจดี\n4000123400005678\n30 Nov 2026\nทันที่\n11:13 PM\nโน้ตช่วยจำ\nจ่ายบิล\nสแกน QR เพื่อตรวจสอบรายละเอียด\n---JOD---\n021 و289 22 و209 80 و8 22\n089 وا9 2ل2 وا8 و02 وا\n05 2do 0o وق 2do ado 0\n0o 00o 00511005\nจ่ายบิลสำเร็จ\n30 ธ.ค. 69, 23:57 น.\n1,263.00\nค่าธรรมเนียม 0.00\ntib\nนาย สมชาย ใจดี\nXXX-X-XX002-7\nttb\n225 010 839\n1000 000\ntib\nบัตรเครดิต ทีทีบี\n(0699)\nรายละเอียด\nหมายเลขบัตร\n4000-12XX-XXXX-5678\nรหัสอ้างอิง: 261230235700000001\nODisne\nDisNEy\n".split('---JOD---'),k=K[0],g=K.find(x=>x.includes('เป๋าตังเปย์')),r=t=>{const x=slipL(t)[0];return[iso(x.n),x.tag,x.on]};return[r('JOD-DATE: 2026-12-24 09:41\n'+g),r(g),r(k.replace('28 ธ.ค. 69','28 S.A. 69')),r('JOD-DATE: 2026-12-31 10:00\n'+k),r('JOD-DATE: 2026-12-20 10:00\n'+k),r(k)]},[['2026-12-24','ใช้วันที่ของรูป',true],['2026-12-24','เดาเดือน ตรวจวันที่',false],['2026-12-28','ใช้วันที่จากเลขอ้างอิง',true],['2026-12-28','',true],['2026-12-20','วันที่ในสลิปหลังวันของรูป ใช้วันของรูป ตรวจวันที่',false],['2026-12-28','',true]]);
T('พูดสองยอด เตือน',()=>({a:parse('กาแฟ 65 ข้าว 50').two,b:parse('ข้าวผัดหกสิบ กาแฟห้าสิบ').two,c:parse('ข้าว 2 จาน 120').two}),{a:1,b:1,c:0});
'''
TAIL="S=JSON.parse(base);U.sheet=null;U.open=Infinity;save();render();return out}"
# สุ่มลำดับการใช้งานจริง (เก็บ ใช้ เบิก คืน ย้าย โอน แก้ ลบ) แล้วตรวจกฎทุกครั้ง
FUZZ=r'''([from,to])=>{const m=mi(S.today),base=JSON.stringify(S),out=[],q=s=>document.querySelector(s);let bad=0,cnt={};
const D=(o,sh)=>{U.d=blank(o);U.d.s=String(o.amt||'');U.sheet={k:'entry',mode:'key',...sh};render()};
for(let seed=from;seed<=to&&bad<4;seed++){S=JSON.parse(base);let r=seed*7919;const R=k=>{r=(r*1103515245+12345)%2147483648;return Math.floor(r/65536)%k};
 S.cats.push({id:'c3',g:'sav',name:'สาม',ico:'tag',pa:'trp'},{id:'r2',g:'res',name:'สอง',ico:'tag'});S.plan.c3=Array(NM_).fill(0);S.plan.r2=Array(NM_).fill(0);S.acc.push({id:'s3',k:'bank',name:'สามบช',r:'sav',base:5000,chk:1},{id:'rx',k:'bank',name:'สำรองสอง',r:'res',base:3000,chk:1});save();S=JSON.parse(JSON.stringify(S));
 const V=()=>Object.fromEntries(pots().map(x=>[x.id,potB(x)])),V0=V(),n0=S.E.length,ids=new Set(S.E.map(e=>e.id)),av0=avM(m),
 K=()=>rnd(sum(AL().filter(a=>role(a)==='use'),a=>a.k==='card'?-bal(a):bal(a))-sum(pots(),wdL)-avM(m)),k0=K(),log=[];let f1='';
 const chkS=w=>{for(const g of['sav','res']){const d=rnd(sum(gA(g),a=>bal(a))-sum(pots().filter(x=>x.g===g),potB));if(Math.abs(d)>.01)f1=`รวม ${g} ไม่ตรง ${d}`}
  if(Math.abs(K()-k0)>.01)f1=`ยอดใช้ได้เพี้ยน ${K()-k0}`;for(const e of S.E)if(e.src&&!e.link){const t=rnd(Object.values(e.src).reduce((a,b)=>a+b,0));if(Math.abs(t-e.amt)>.01)f1='src ไม่ครบ '+JSON.stringify(e)}
  for(const c of pots())if(potB(c)<-.01)f1='ก้อนติดลบ '+c.id+' '+potB(c);if(sum(pots(),c=>Math.max(0,-wdR(c)))>.01)f1='เบิกติดลบ';if(f1)f1+=' หลัง '+w};
 for(let i=0;i<16&&!f1;i++){U.sheet=null;const C=pots().filter(alv),c=C[R(C.length)],amt=100*(1+R(70)),o=R(10),b=V();let w='';
  if(o===0){w='เก็บ '+c.id+' '+amt;X.kin(c.id);q('#k-v').value=String(amt);X.kok();if(S.E.at(-1).amt!==amt)X.kok()}
  if(o===1||o===2){const ac=['kb','ktc','cash','sav','trp','rsv'][R(6)];w='ใช้ '+c.id+' '+amt+' @'+ac;D({t:'x',cat:['fun','food','go'][R(3)],amt,acct:ac,pot:c.id});X.ok()}
  if(o===3&&amt<=b[c.id]){const A_=gA(c.g).filter(a=>potsA(a).includes(c)),a=A_[R(A_.length)];if(a&&bal(a)>=amt){w='เบิก '+c.id+' '+a.id+' '+amt;D({t:'t',acct:a.id,to:'kb',amt,kc:c.id});X.ok()}}
  if(o===4){const L=C.filter(x=>x!==c&&x.g===c.g),d=L[R(L.length)];if(d&&amt<=b[c.id]){w='แบ่ง '+c.id+'>'+d.id+' '+amt;const n1=S.E.length;X.pmv(c.id);q('#m-v').value=String(amt);q('#m-p').value=d.id;X.wok();const y=rnd(amt-sum(S.E.slice(n1),e=>e.amt));V0[c.id]-=y;V0[d.id]+=y}}
  if(o===5&&wdL(c)>0){w='คืน '+c.id;U.sheet={k:'pot',c:c.id};X.wback()}
  if(o===6||o===7){const L=S.E.filter(e=>!ids.has(e.id)&&!e.link&&!e.aj),e=L[R(L.length||1)];if(e){w='ลบ '+e.name+' '+e.amt;U.sheet=null;X.del(e.id);if(U.sheet?.k==='neg')X.del(e.id)}}
  if(o===8){const L=S.E.filter(e=>!ids.has(e.id)&&!e.link&&!e.aj),e=L[R(L.length||1)];if(e){w='แก้ '+e.name+' '+e.amt+'→'+amt;X.edit(e.id);U.d.amt=amt;U.d.s=''+amt;X.ok();if(U.sheet?.sure)X.ok()}}
  if(o===9){const L=AL().filter(a=>K2(role(a))),a=L[R(L.length)],z=L[R(L.length)];if(a!==z&&bal(a)>=amt&&remA(a)>=amt){w='โอน '+a.id+' '+z.id+' '+amt;D({t:'t',acct:a.id,to:z.id,amt});X.ok()}}
  if(!w)continue;cnt[w.split(' ')[0]]=(cnt[w.split(' ')[0]]||0)+1;log.push(w);chkS(w)}
 if(!f1){for(let g=0;g<90&&!f1;g++){const L=S.E.filter(e=>!ids.has(e.id)&&!e.link&&!e.aj);if(!L.length)break;const e=L[R(L.length)];U.sheet=null;X.del(e.id);if(U.sheet?.k==='neg')X.del(e.id);log.push('ลบ* '+e.name+' '+e.amt);chkS('ลบหมด')}
  const a=V(),lft=S.E.some(e=>!ids.has(e.id)&&!e.link&&!(e.t==='t'&&!e.pot&&acc(e.to)&&K2(role(acc(e.to)))&&remA(acc(e.to))<e.amt-.004));cnt.ค้าง=(cnt.ค้าง||0)+lft;if(lft&&!Object.values(V0).some(v=>v<0))f1='ลบไม่หมด';if(!f1&&!S.E.some(e=>!ids.has(e.id)&&!e.link))for(const k in V0)if(Math.abs((a[k]||0)-V0[k])>.01)f1=`ลบหมดแล้ว ${k} ไม่กลับ ${V0[k]}→${a[k]}`;if(!f1&&!lft&&Math.abs(avM(m)-av0)>.01)f1='ใช้ได้ไม่กลับ'}
 if(f1){bad++;out.push(`seed ${seed}: ${f1} :: ${log.slice(0,26).join(' / ')}`)}}
S=JSON.parse(base);U.sheet=null;return[bad,JSON.stringify(cnt),...out].join('\n')}'''
# สุ่มข้ามเดือน: ลิงก์บัญชี รวมหมวด ปิดบัญชี จ่ายบิล เก็บย้อนหลัง ยอดก้อนต้องไม่ย้ายเอง และบัญชีเก็บต้องไม่ติดลบ
FUZZ2=r'''([from,to])=>{const m0=mi(S.today),base=JSON.stringify(S),out=[],q=s=>document.querySelector(s),seen=new Set();let ops={};
const D=(o,sh)=>{U.d=blank(o);U.d.s=String(o.amt||'');U.sheet={k:'entry',mode:'key',...sh};render()};
for(let seed=from;seed<=to;seed++){S=JSON.parse(base);let r=seed*7919;const R=k=>{r=(r*1103515245+12345)%2147483648;return Math.floor(r/65536)%k};
 S.cats.push({id:'c3',g:'sav',name:'สาม',ico:'tag',pa:'trp'},{id:'r2',g:'res',name:'สอง',ico:'tag'});S.plan.c3=Array(NM_).fill(500);S.plan.r2=Array(NM_).fill(0);S.acc.push({id:'s3',k:'bank',name:'สามบช',r:'sav',base:5000,chk:1},{id:'rx',k:'bank',name:'สำรองสอง',r:'res',base:3000,chk:1});S.rec.push({id:'yr',name:'เช็กรถ',amt:2400,cat:'fix',acct:'kb',day:5,every:3,next:m0+1,from:m0,done:[]},{id:'sv',name:'ออม',amt:1500,cat:'efund',acct:'kb',day:1,every:1,n:4,next:m0,from:m0,done:[]});save();
 const V=()=>Object.fromEntries(S.cats.filter(c=>K2(c.g)).map(x=>[x.id,potB(x)])),ids=new Set(S.E.map(e=>e.id)),log=[];
 const use=()=>rnd(sum(AL().filter(a=>role(a)==='use'),a=>a.k==='card'?-bal(a):bal(a))-sum(pots(),wdL)),
 // เงินที่เปลี่ยนควรเท่ากับที่นับไว้ในเดือนต่างๆ: รับ − จ่ายจริงทุกหมวด − เก็บ (ไม่รวมส่วนที่กันล่วงหน้า)
 cnt=()=>{let t=0;for(let i=-1;i<=mi(S.today);i++)t+=income(i)-sum(S.cats.filter(c=>c.g==='need'),c=>sum(EM(i).filter(e=>planE(e)&&!e.nb&&e.cat===c.id),e=>e.amt))-keepM(i)-sum(EM(i).filter(e=>planE(e)&&cat(e.cat).g==='vary'),e=>e.amt)-srcOf('var',i);return rnd(t)};
 let f1='',b0=use()-cnt();const bad=w=>{const k=w.replace(/[-0-9.]+/g,'#');if(seen.has(k))return;seen.add(k);out.push(`seed ${seed}: ${w}\n     ${log.slice(-12).join(' / ')}`)};
 for(let i=0;i<26;i++){U.sheet=null;const C=pots().filter(alv);if(!C.length)break;const c=C[R(C.length)],amt=100*(1+R(50)),o=R(18),b=V(),A0=allB();let w='',keep=0,tol=0;
  try{
  if(o<2){w='เก็บ '+c.id+' '+amt;X.kin(c.id);q('#k-v').value=String(amt);const n=S.E.length;X.kok();if(S.E.length===n)X.kok()}
  if(o===2||o===3){const ac=['kb','ktc','cash','sav','trp'][R(5)];w='ใช้ '+c.id+' '+amt+' @'+ac;D({t:'x',cat:['fun','food','go','rent'][R(4)],amt,acct:acc(ac)&&!acc(ac).off?ac:'kb',pot:c.id,n:S.today-R(6)});X.ok()}
  if(o===4&&amt<=b[c.id]){const L=gA(c.g).filter(a=>potsA(a).includes(c)),a=L[R(L.length)];if(a&&bal(a)>=amt){w='เบิก '+c.id+' '+a.id+' '+amt;D({t:'t',acct:a.id,to:'kb',amt,kc:c.id});X.ok()}}
  if(o===5){const L=C.filter(x=>x!==c&&x.g===c.g),d=L[R(L.length||1)];if(d&&amt<=b[c.id]){w='แบ่ง '+c.id+'>'+d.id+' '+amt;X.pmv(c.id);q('#m-v').value=String(amt);q('#m-p').value=d.id;X.wok()}}
  if(o===6){const L=S.E.filter(e=>!ids.has(e.id)&&!e.link&&!e.aj),e=L[R(L.length||1)];if(e){w='ลบ '+e.name+' '+e.amt;X.del(e.id);if(U.sheet?.k==='neg')X.del(e.id)}}
  if(o===7){const L=S.E.filter(e=>!ids.has(e.id)&&!e.link&&!e.aj&&!(e.t==='t'&&e.ast)),e=L[R(L.length||1)];if(e){w='แก้ '+e.name+' '+e.amt+'→'+amt;X.edit(e.id);U.d.amt=amt;U.d.s=''+amt;X.ok();if(U.sheet?.sure)X.ok()}}
  if(o===8){const L=gA(c.g),a=L[R(L.length)];if(a){w='ลิงก์ '+c.id+' '+a.id;keep=2;U.sheet={k:'pot',c:c.id};if(askL(c.id,a.id,U.sheet)){render();X.lnk(1)}save()}}
  if(o===9&&!R(3)){const L=mvTo(c,'');const d=L[R(L.length||1)];if(d&&!wdL(c)){w='ย้ายหมวด '+c.id+'>'+d.id;moveCat(c.id,'',d.id,R(2));save();const a=V();for(const g of[c.g]){}if(Math.abs((a[d.id]||0)-(b[d.id]||0)-(b[c.id]||0))>.01)bad(`ย้ายหมวดแล้วเงินไม่ครบ ${b[c.id]}+${b[d.id]}→${a[d.id]}`)}}
  if(o===10&&!R(3)&&mi(S.today)<m0+5){w='เดือนใหม่';S.today=first(mi(S.today)+1)+R(20);add({t:'i',n:S.today,m:mi(S.today),name:'เงินเดือน',cat:'i-sal',amt:45000,acct:'kb'});ids.add(S.E.at(-1).id);save()}
  if(o===11){const L=chk().un,x=L[R(L.length||1)];if(x){w='จ่ายบิล '+x.r.name+' '+x.m;X.bill(x.r.id+':'+x.m);X.bok()}}
  if(o===12&&!R(4)){const L=gA(c.g).filter(a=>!par(a)),a=L[R(L.length||1)];if(a&&L.length>1&&bal(a)>0){w='ปิดบัญชี '+a.id;keep=2;X.acc(a.id);X.adel(a.id);if(U.sheet?.k==='aout'){w+='>'+q('#o-t').value;X.aout(1)}}}
  if(o===13&&R(2)){const L=late();if(L.length){w='เก็บย้อนหลัง';X.keep(mi(S.today)-1);X.kin(L[0].c.id);const n=S.E.length;X.kok();if(S.E.length===n)X.kok()}}
  if(o===14&&wdL(c)>0){w='คืน '+c.id;U.sheet={k:'pot',c:c.id};X.wback()}
  if(o===15){w='ใช้ปกติ '+amt;D({t:'x',cat:['fun','food'][R(2)],amt,acct:['kb','ktc','cash'][R(3)],n:S.today-R(8)});X.ok()}
  if(o===16&&!R(2)){const L=AL().filter(x=>x.k==='bank'&&x.id!=='cash'&&!par(x)),p=L[R(L.length)],G_=Object.keys(RN).filter(r=>!grpR(p).includes(r)&&r!=='inv'),r=G_[R(G_.length||1)];if(p&&r){const v=Math.min(amt*10,Math.floor(partM(p))),u0=use();w='แยกบช '+p.id+' '+r+' '+v;X.part(p.id);q('#p-r').value=r;q('#p-v').value=String(v);X.psave();b0+=use()-u0;if(rnd(allB()-A0))bad(`แบ่งบัญชีแล้วเงินทั้งหมดเปลี่ยน ${rnd(allB()-A0)}`)}}
  if(o===17&&!R(2)){const L=AL().filter(x=>par(x)),k=L[R(L.length||1)];if(k){const u0=use();w='รวมกลับ '+k.id;X.acc(k.id);X.adel(k.id);b0+=use()-u0;if(rnd(allB()-A0))bad(`รวมกลับแล้วเงินทั้งหมดเปลี่ยน ${rnd(allB()-A0)}`)}}
  }catch(e){bad('THROW '+w+' '+e.message+(e.stack||'').split('\n')[1]);break}
  if(!w)continue;log.push(w);for(const g of['sav','res'])for(const a of gA(g)){if(bal(a)<-.01){bad(`บัญชีเก็บติดลบ ${a.id} ${rnd(bal(a))} หลัง ${w}`);f1=1}}ops[w.split(' ')[0]]=(ops[w.split(' ')[0]]||0)+1;
  for(const g of['sav','res'])if(gA(g).length){const d=rnd(sum(gA(g),a=>bal(a))-sum(pots().filter(x=>x.g===g),potB));if(Math.abs(d)>.01){bad(`รวม ${g} ไม่ตรง ${d} หลัง ${w}`);f1=1}}
  if(keep===2){const a=V();for(const k in b)if(Math.abs(a[k]-b[k])>.01){bad(`${w}: ก้อน ${k} ${b[k]}→${a[k]}`);f1=1}}
  for(const x of pots())if(potB(x)<-.01){bad(`ก้อนติดลบ ${x.id} ${potB(x)} หลัง ${w}`);f1=1}for(const a of AL().filter(a=>K2(role(a))))if(remA(a)<-.01&&bal(a)>=-.01){bad(`ส่วนก้อนหลักในบัญชีติดลบ ${a.id} ${rnd(remA(a))} หลัง ${w}`);f1=1}
  const z=use()-cnt();if(Math.abs(z-b0)>.02){bad(`เงินไม่ตรงบัญชี ${rnd(z-b0)} หลัง ${w}`);f1=1}
  if(f1)break}}
S=JSON.parse(base);U.sheet=null;save();render();return JSON.stringify(ops)+'\n'+out.join('\n')}'''
SAY='''ค่าน้ำมัน 800|x|go
น้ำมัน 500|x|go
ค่าน้ำ 250|x|rent
ค่าไฟ 1400|x|rent
ยาสีฟัน 60|x|hse
ที่พักพัทยา 1500|x|fun
ชาร์จมือถือ 50|x|
ชาเย็น 45|x|cafe
ยาแก้ปวด 60|x|hlth
คาราโอเกะทองหล่อ 300|x|fun
กินข้าวทองหล่อ 200|x|food
ดูหมอลำ 200|x|
ของขวัญวันเกิดเพื่อน 500|x|
ได้ของขวัญ 500|i|i-gift
ค่าจ้างช่าง 2000|x|
ค่าจ้าง 5000|i|i-free
ฟรีแลนซ์ 5000|i|i-free
เงินเดือนแม่บ้าน 8000|x|
เงินเดือน 45000|i|i-sal
เงินเดือนเข้า 45000|i|i-sal
จ่ายเงินเดือนลูกน้อง 8000|x|
โบนัส 10000|i|i-sal
เก็บเงินลูกค้า 5000|i|i-biz
ลูกค้าโอน 3000|i|i-biz
เก็บเงิน 500|x|efund
เก็บเงิน 500 ไปเที่ยว|x|goal
ใส่ซองงานแต่ง 1000|x|
ซื้อหุ้นกู้ 1000|x|fund
ซื้อทอง 5000|x|gold
หนังสือ 300|x|
ดูหนัง 280|x|fun
แม่น้ำ 100|x|
ให้แม่ 3000|x|fam
ประกันรถ 12000|x|insu
กาแฟหกสิบห้าบาท|x|cafe|65
กาแฟ ๖๕ บาท|x|cafe|65
กาแฟ หกสิบ ห้า บาท|x|cafe|65
รองเท้า 1,500 บาท|x|shop|1500
ชานมไข่มุก 55|x|cafe|55
อาหารแมว 350|x||350
แม่ให้เงิน 1000|i||1000
กาแฟหกสิบห้า|x|cafe|65
ค่าห้องเก้าพัน|x|rent|9000
ฟรีแลนซ์สองพันห้า|i|i-free|2500
ฟรีแลนซ์ 3 พัน|i|i-free|3000
เงินเดือน 4 หมื่นห้า|i|i-sal|45000
ข้าว 50 x2|x|food|100
ข้าว 50 บาท x 3|x|food|150
ข้าว 50+20|x|food|70
ข้าว 50 บวก 20 บวก 5|x|food|75
กาแฟ 65.555|x|cafe|65.56
iphone 16 pro 48900 บาท|x||48900
ข้าวร้อยยี่สิบบาท|x|food|120
ข้าว 2 จาน 120|x|food|120
ผ้าพันแผล 50|x||50
ผ้าพันแผล|x||0
รองเท้าหนึ่งพันสองร้อยห้าสิบบาท|x|shop|1250
ก๋วยเตี๋ยว 50 บาท.|x|food|50
กาแฟ 65.50|x|cafe|65.5
กาแฟ 65 ข้าว 50|x|food|50
ทองหนึ่งแสนสองหมื่น|x|gold|120000
รถเข็นเด็ก 2500|x|
โอนให้ช่าง 1500|x|
อั่งเปาหลาน 500|x|
อั่งเปา 500|i|i-gift
ดอกเบี้ยบ้าน 3000|x|
ดอกเบี้ย 30|i|i-inv
คืนเงินเพื่อน 500|x|
เงินคืน 500|i|i-back
สองแถวสิบบาท|x||10
สามีให้ 500 ได้เงิน|i|
หกล้ม หมอ 300|x|hlth
ยี่สิบเอ็ดบาทน้ำเปล่า|x|food|21
ห้าง 500|x|
ล้านนา 200|x|'''
def ok(n,bad):print('FAIL' if bad else 'OK  ',n,bad or '');bad and fails.append(n)
with P() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));p=ctx(b,viewport={'width':402,'height':874},locale='th-TH',timezone_id='Asia/Bangkok').new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    p.goto(U);p.click('[data-m=up]');p.fill('[name=name]','pot');p.fill('[name=email]','pot@x.co');p.fill('[name=pw]','longpass99');p.click('form .btn');p.wait_for_selector('#main h1');p.wait_for_timeout(900);p.evaluate(SEED)
    for l in SAY.split('\n'):
        t,ty,c,*x=l.split('|');g=p.evaluate("t=>{const r=parse(t);return[r.t,r.cat,r.amt]}",t);ok('พูด '+t,'' if g[0]==ty and g[1]==c and(not x or g[2]==float(x[0])) else g)
    for n,d in p.evaluate(HEAD.replace('const near','const FULL=0;const near')+LINK+TAIL):ok(n,d)
    r=p.evaluate(FUZZ,[1,int(os.environ.get('FUZZ','60'))]);ok('สุ่มลำดับการใช้งาน','' if r.startswith('0\n') else r)
    r=p.evaluate(FUZZ2,[1,int(os.environ.get('FUZZ','60'))]);ok('สุ่มข้ามเดือน ลิงก์ รวมหมวด ปิดบัญชี','' if '\nseed' not in r else r)
    p.evaluate(ONE)
    for n,d in p.evaluate(HEAD.replace('const near','const FULL=1;const near')+FIX+TAIL):ok(n,d)
    for d in('2027-01-01','2027-02-28','2027-12-31'):
        q=ctx(b,d,viewport={'width':402,'height':874},locale='th-TH',timezone_id='Asia/Bangkok').new_page();q.on('pageerror',lambda e:errs.append(str(e)));q.goto(U);q.fill('[name=email]','pot@x.co');q.fill('[name=pw]','longpass99');q.click('form .btn');q.wait_for_selector('#main h1');q.evaluate(SEED);r=q.evaluate(FUZZ2,[1,25]);ok('สุ่มวันที่ '+d,'' if '\nseed' not in r else r);q.context.close()
    ok('ไม่มี error',errs)
print('FAILS',fails);sys.exit(bool(fails))
