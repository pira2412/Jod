# บั๊กที่เคยเจอ 28 ธ.ค. 2026 ข้อละ 1 เทสต์ ใช้เซิร์ฟเวอร์เดียวกับ e2e.py (ฐานข้อมูลใหม่ทุกครั้ง)
import os,sys
from playwright.sync_api import sync_playwright as P
U='http://localhost:8123';fails=[]
def ok(n,c,got=''):
    print('OK  ' if c else 'FAIL',n,'' if c else got);c or fails.append(n)
def page(b,w=402):
    p=b.new_context(viewport={'width':w,'height':874},locale='th-TH',timezone_id='Asia/Bangkok').new_page();p.errs=[];p.on('pageerror',lambda e:p.errs.append(str(e)));p.on('dialog',lambda x:x.accept());p.goto(U);return p
def enter(p,mail,new=0,pw='longpass99',code=''):
    if new:p.click('[data-m=up]');p.fill('[name=name]',mail[:3])
    p.fill('[name=email]',mail);p.fill('[name=pw]',pw);p.click('form .btn')
    if code:p.wait_for_selector('[name=code]');p.fill('[name=code]','ZZZZZZZZ');p.click('form .btn');p.wait_for_timeout(400);ok('รหัสสมัครผิด เข้าไม่ได้','รหัสไม่ถูกต้อง' in p.inner_text('form'));p.reload();p.wait_for_selector('[name=code]');p.fill('[name=code]',code.lower());p.click('form .btn')
    p.wait_for_selector('#main h1');sy(p);return p
def sy(p):
    p.wait_for_timeout(900);p.evaluate('Sync.now()');p.wait_for_timeout(500)
with P() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    a=enter(page(b),'bug1@x.co',1)
    a.evaluate("S.acc.push({id:'kb',k:'bank',name:'KBank',r:'use',base:20000,chk:S.today},{id:'ef',k:'bank',name:'SCB ฉุกเฉิน',r:'sav',base:50000,chk:S.today},{id:'cd',k:'card',name:'KTC',lim:50000,base:0,cut:25,due:10,chk:S.today});save()");sy(a)
    T="(fn)=>{const k=JSON.stringify(S),t=S.today;try{return eval('('+fn+')')()}finally{S=JSON.parse(k);S.today=t;U.sheet=null;U.undo=null}}"
    def t(n,js,want):
        r=a.evaluate(T,js);ok(n,r==want,r)
    t('ใช้บ่อยและพิมพ์ ไม่ลงบัตรที่ลบแล้ว',"()=>{add({t:'x',n:S.today,name:'cof',cat:'cafe',amt:65,acct:'cd'});X.adel('cd');X.fav(S.E.at(-1).id);return[U.d.acct===def(),parse('cof 65').acct===def(),!!acc(def()).off]}",[True,True,False])
    t('หมวดที่ลบแล้วไม่อยู่ในใช้บ่อย',"()=>{add({t:'x',n:S.today,name:'cof',cat:'cafe',amt:65,acct:'kb'});const n=freq().length;X.kdel('cafe');return[n,freq().length,parse('cof 65').cat==='cafe']}",[1,0,False])
    SRC="add({id:'z1',t:'x',n:S.today,name:'hosp',cat:'hlth',amt:5000,acct:'kb',un:1});U.open=Date.now()+1e6;X.src('z1');U.sheet.v={res:0,var:0,ef:5000,inv:0,goal:0};"
    B="['sav','ef','kb'].map(i=>bal(acc(i)))"
    t('ดึงเงินออมจากบัญชีที่มีเงิน',"()=>{"+SRC+"X.srcok();return "+B+"}",[0,45000,20000])
    t('ดึงจากบัญชีที่เลือก ไม่พอจึงดึงอีกบัญชี',"()=>{acc('sav').base=2000;"+SRC+"U.sheet.from='sav';X.srcok();const r="+B+";X.del('z1');return[r,"+B+"]}",[[0,47000,20000],[2000,50000,20000]])
    t('จ่ายจากบัญชีออมอยู่แล้ว ไม่ย้ายซ้ำ',"()=>{"+SRC+"S.E.at(-1).acct='ef';X.srcok();return "+B+"}",[0,45000,20000])
    t('จ่ายบิลบัตรที่จ่ายเกิน ไม่ติดลบ',"()=>{const n=S.E.length;acc('cd').base=-50;X.new('bill:cd');const r=[U.d.amt,U.d.s];X.ok();return[...r,S.E.length-n]}",[0,'',0])
    t('ยอดบิลมีสตางค์ไม่เพี้ยน',"()=>{for(const v of[100.1,200.2])add({t:'x',n:S.today,name:'a',cat:'food',amt:v,acct:'cd'});X.new('bill:cd');return U.d.s}",'300.3')
    t('ชื่อเดือนก่อน ธ.ค. 2026',"()=>eRow({id:'k',t:'i',n:first(-2)+3,m:-1,name:'s',cat:'i-sal',amt:1,acct:'kb'}).includes('undefined')",False)
    t('ลบหมวดล่วงหน้า รายการประจำอยู่จนถึงเดือนนั้น',"()=>{const m=mi(S.today);S.rec=[{id:'w',name:'x',amt:9,cat:'rent',acct:'kb',day:1,every:1,auto:0,next:m,done:[]}];endCat('rent',m+1);const n=recL().length;S.today=first(m+1);return[n,recL().length]}",[1,0])
    # สูตรที่เจ้าของตกลง 28 ธ.ค. 2026 (วันที่ 11 ของเดือน 31 วัน เหลือ 21 วันรวมวันนี้)
    Z="()=>{const m=1;S.today=first(m)+10;S.E=[];S.rec=[];S.ast=[];S.inc=S.inc.map(()=>0);S.ip={};for(const k in S.plan)S.plan[k]=S.plan[k].map(()=>0);S.acc=[{id:'cash',k:'bank',name:'c',base:0,chk:S.today},{id:'sav',k:'bank',name:'s',r:'sav',base:9000,chk:S.today}];const B=(id,r,base)=>S.acc.push({id,k:'bank',name:id,r,base,chk:S.today}),inc=(k,v)=>ipO(k).v[m]=v,c=(n,p,i=m)=>S.plan[n][i]=p,x=(cat,amt,o)=>add(place({t:'x',n:S.today,name:cat,cat,amt,acct:'cash',...o})),got=(cat,amt)=>add({t:'i',n:S.today,m,name:cat,cat,amt,acct:'cash'}),mv=(acct,to,amt)=>add({t:'t',n:S.today,name:'mv',amt,acct,to}),r=x=>Math.round(x*100)/100;%s}"
    z=lambda n,js,want:t(n,Z%js,want)
    z('วันนี้ใช้ได้อีก หารวันที่เหลือ หักวันนี้เต็ม',"inc('i-sal',30000);c('food',6300);x('food',2100,{n:S.today-3});const a=r(calc().day);x('food',50);return[a,r(calc().day),calc().left]",[200,150,4150])
    z('รายการทั้งเดือนไม่รวมในยอดวันนี้',"inc('i-sal',30000);c('food',2100);c('shop',5000);cat('shop').mo=1;x('shop',1500);const k=calc();return[r(k.day),k.mo,k.left,r(itemDay(cat('food')))]",[100,3500,2100,100])
    z('จดไม่เลือกหมวดลดยอดวันนี้ทันที',"inc('i-sal',30000);c('food',2100);x('?',40);return r(calc().day)",60)
    z('แหล่งแน่นอนนับตามแผน ไม่แน่นอนนับเมื่อเงินเข้า',"inc('i-sal',20000);inc('i-free',8000);const a=[incB(m),incU(m)];got('i-sal',12000);got('i-free',3000);return[...a,incB(m),incU(m)]",[20000,8000,15000,5000])
    z('เงินเดือนเข้าน้อยหรือมากกว่าแผน ใช้ยอดจริงเอง',"inc('i-sal',20000);got('i-sal',19000);const a=incB(m);got('i-sal',3000);return[a,incB(m)]",[19000,22000])
    z('เงินของขวัญไม่ทำให้รายรับไม่ระบุแหล่งหาย',"S.inc[m]=20000;got('i-gift',500);const a=incB(m);got('i-gift',25000);return[a,incB(m)]",[20000,25500])
    z('งบที่เหลือ = รายได้ − งบทุกประเภท',"inc('i-sal',20000);c('rent',5000);c('food',3000);c('efund',2000);c('fix',1000);x('food',500);return free(m)",9000)
    z('ออมเพิ่มพิเศษแยกจากแผน',"inc('i-sal',20000);c('food',3000);c('efund',5000);x('efund',2000,{ex:1});const s=sumM(m);return[free(m),s.SA,s.SP,s.SX,calc().V]",[10000,0,5000,2000,3000])
    z('เงินพิเศษเข้า แล้วถาม และจัดการได้',"inc('i-sal',20000);c('food',3000);c('goal',1000);U.d=blank({t:'i',cat:'i-gift',amt:4000,acct:'cash'});sheet('entry',{mode:'key'});X.ok();const a=[U.sheet?.k,U.sheet?.amt,free(m)];$('x-c').value='goal';X.xsave();return[...a,free(m),savX(m)]",['xtra',4000,20000,16000,4000])
    z('เงินเดือนตามแผนเข้า ไม่ถาม',"inc('i-sal',20000);c('food',3000);U.d=blank({t:'i',cat:'i-sal',amt:20000,acct:'cash'});sheet('entry',{mode:'key'});X.ok();return U.sheet",None)
    z('สำรอง: ใช้งบเดือนก่อน แล้วค่อยบัญชี ไม่พอจึงเกิน',"inc('i-sal',20000);c('food',1000);c('fix',1000);B('r','res',2000);const o=[held(m)];x('fix',2500);o.push(sumM(m).sh);x('fix',1000);o.push(sumM(m).sh);return o",[3000,0,500])
    z('ย้ายเข้าบัญชีสำรองคือการกันตามงบ ไม่หักซ้ำ',"inc('i-sal',20000);c('fix',1000);B('r','res',2000);const a=[calc().V,held(m)];mv('cash','r',1000);return[...a,calc().V,held(m)]",[19000,3000,19000,3000])
    z('เหลือสิ้นเดือน',"got('i-sal',20000);c('food',3000);c('fix',1000);c('efund',5000);x('food',2500);x('efund',4000);S.today=first(m+1);return sumM(m).left",12500)
    z('ซื้อทอง Net Worth ไม่ลด',"B('kb','use',20000);const a=NW().N;x('gold',5000,{acct:'kb'});const w=NW();return[w.N-a,w.inv,S.ast.length,astN(S.ast[0])]",[0,5000,1,{'v':5000,'c':5000}])
    z('ซื้อเพิ่ม แล้วแก้มูลค่า ไม่บวกซ้ำ',"S.ast=[{id:'g',k:'gold',name:'ทอง',val:50000,cost:40000,at:Date.now()-9e5,chk:S.today}];x('gold',5000);const a=astN(S.ast[0]);X.ast('g');$('w-v').value='56,000';X.astsave();return[a,astN(S.ast[0])]",[{'v':55000,'c':45000},{'v':56000,'c':45000}])
    z('ขายการลงทุน ไม่ใช่รายได้ ต้นทุนลดตามสัดส่วน',"inc('i-sal',20000);S.ast=[{id:'g',k:'gold',name:'ทอง',val:50000,cost:40000,at:1,chk:S.today}];const a=NW().N,i=incB(m);X.sell('g');$('s-v').value='10000';$('s-a').value='cash';X.sellsave();const b=[NW().N-a,incB(m)-i,bal(acc('cash')),astN(S.ast[0]),sumM(m).ov];X.del(S.E.at(-1).id);return[...b,astN(S.ast[0]).v]",[0,0,10000,{'v':40000,'c':32000},0,50000])
    z('ย้ายเข้าบัญชีลงทุนแล้วซื้อ นับออมครั้งเดียว',"inc('i-sal',20000);c('gold',3000);B('i1','inv',0);mv('cash','i1',3000);x('gold',3000,{acct:'i1'});return[sumM(m).SA,calc().V]",[3000,17000])
    z('ออมเข้าบัญชีที่เลือก และจำไว้ครั้งต่อไป',"B('scb','sav',50000);x('efund',1000);x('goal',500,{to:'sav'});return[bal(acc('scb')),bal(acc('sav')),savTo('goal')]",[51000,9500,'sav'])
    z('รายการออมเก่าที่ไม่มีบัญชี ยังอยู่บัญชีออมเดิม',"B('scb','sav',50000);add({t:'x',n:S.today,name:'e',cat:'efund',amt:1000,acct:'cash'});return[bal(acc('scb')),bal(acc('sav'))]",[50000,10000])
    z('ย้ายเงินเหลือสิ้นเดือน แล้วเหลือ 0',"got('i-sal',20000);c('food',3000);x('food',2500);S.today=first(m+1);const a=sumM(m).left;X.sweep('efund');return[a,sumM(m).left,sumM(m).SX]",[17500,0,17500])
    # ตรวจโค้ด 29 ธ.ค. 2026
    z('เงินสำรองที่ใช้เกินแล้ว ไม่หักซ้ำเดือนถัดไป',"for(const i of[1,2,3])c('fix',1000,i);x('fix',3000);const o=[sumM(1).sh];S.today=first(3);return[...o,held(2),held(3)]",[2000,1000,2000])
    z('ใช้พอดีงบ ไม่ขึ้นเกิน 0',"c('food',3.3);x('food',1.1);x('food',2.2);U.bg='vary';return V.budget().includes('>เกิน ')",False)
    # จ่ายประจำ: รายเดือน ผ่อน รายปี ลงงบจนถึงงวดสุดท้าย และยืนยันก่อนจด (29 ธ.ค. 2026)
    RC="const rc=o=>{const r={id:'q',name:'net',amt:600,cat:'util',acct:'cash',day:5,every:1,next:m,from:m,done:[],...o};S.rec.push(r);return r},pay=(r,q,v=r.amt)=>add(place(recE(r,q,v)));"
    y=lambda n,js,want:z(n,RC+'return(()=>{'+js+'})()',want)
    y('รายเดือน: กันเงินตั้งแต่ต้นเดือน จ่ายแล้วไม่หักซ้ำ',"inc('i-sal',20000);const r=rc({}),a=[calc().V,free(m)];pay(r,m);return[...a,calc().Vi,free(m)]",[19400,19400,19400,19400])
    y('รายเดือน: เริ่มเดือนหน้า ไม่หักงบเดือนนี้',"inc('i-sal',20000);ipO('i-sal').v[m+1]=20000;rc({next:m+1,from:m+1});return[free(m),free(m+1)]",[20000,19400])
    y('งบที่ตั้งเองกับจ่ายประจำ ใช้ยอดที่มากกว่า ไม่บวกซ้ำ',"rc({});c('util',2000);const a=P('util',m);c('util',300);return[a,P('util',m)]",[2000,600])
    y('ผ่อน: ลงงบครบงวดแล้วหยุดเอง',"const r=rc({k:'inst',cat:'inst',amt:1500,n:3,tot:10});return[1,2,3,4].map(i=>P('inst',i)).concat(left(r),owe(r),kth(r,2))",[1500,1500,1500,0,3,4500,'งวด 9/10'])
    y('ผ่อนผ่านบัตร: ยืนยันแล้วหนี้ผ่อนย้ายไปเป็นยอดบัตร หนี้รวมเท่าเดิม',"S.acc.push({id:'cd',k:'card',name:'k',lim:50000,base:0,cut:25,due:10,chk:first(-11)});const r=rc({k:'inst',cat:'inst',amt:1500,n:3,acct:'cd'}),a=NW();pay(r,m);const b=NW();return[a.D,a.inst,b.D,b.inst,b.card,left(r),bal(acc('cd'))+instOn(acc('cd'))]",[4500,4500,4500,3000,1500,2,4500])
    y('ผ่อนยาวเกินตาราง ยังบอกงวดสุดท้ายถูก',"rc({k:'inst',cat:'inst',n:60});U.open=Date.now()+1e6;const R=V.worth().match(/งวดสุดท้าย [^ ]* ../)[0];U.open=0;return R",'งวดสุดท้าย ธ.ค. 74')
    y('รายปี: หารตามเดือนที่เหลือ รอบต่อไปหาร 12 และจบตามจำนวนครั้ง',"const r=rc({cat:'insu',amt:12000,every:12,next:6,from:1,n:2});return[1,6,7,18,19].map(i=>P('insu',i)).concat(savedR(r,3))",[2000,2000,1000,1000,0,6000])
    y('รายปี: เงินที่กันไว้ก่อนแล้วหักออก',"const r=rc({cat:'insu',amt:12000,every:12,next:6,from:1,sv:6000});return[P('insu',1),P('insu',7),savedR(r,1)]",[1000,1000,7000])
    y('รายปี: จ่ายแล้วไม่เกินงบ จ่ายแพงกว่าที่กันไว้นับเฉพาะส่วนต่าง',"const r=rc({cat:'insu',amt:12000,every:12,next:6,from:1});S.today=first(6)+9;const e=pay(r,6);const a=[spent('insu',6),over(e),bal(acc('cash'))];e.amt=12500;return[...a,spent('insu',6),savedR(r,7)]",[2000,False,-12000,2500,1000])
    y('รายปี: ภาพรวมใช้ยอดจ่ายจริง',"const r=rc({cat:'insu',amt:12000,every:12,next:2,from:1});S.today=first(3);pay(r,2);const h=document.createElement('div'),k=o=>{U.p.home=o;h.innerHTML=ovr();return h.querySelector('.kp b').textContent};U.page='home';const R=[k({k:'year',o:0}),k({k:'month',o:-1}),k({k:'month',o:0})];U.p.home={k:'month',o:0};return R",['12,000','12,000','0'])
    y('รายปี: เหลือสิ้นเดือนไม่รวมเงินที่กันไว้ และรวมทั้งปีตรงกับเงินจริง',"[1,2,3,4].forEach(i=>got('i-sal',20000)&&(S.E.at(-1).n=first(i),S.E.at(-1).m=i));const r=rc({cat:'insu',amt:12000,every:12,next:3,from:1,n:1});S.today=first(3)+9;pay(r,3);S.today=first(5);const l=[1,2,3,4].map(i=>sumM(i).left);return[...l,sum(l,x=>x)-bal(acc('cash'))]",[16000,16000,16000,20000,0])
    y('เช็กลิสต์: ขึ้นตั้งแต่ต้นเดือน ค้างข้ามเดือนไม่หาย ลงวันที่เดิม',"const r=rc({day:28});const a=chk().un.length;S.today=first(3)+1;const b=chk().un.map(x=>x.m);U.sheet=null;X.bill('q:1');X.bok();const e=S.E.at(-1);return[a,b,mi(e.n),e.n===rday(r,1),chk().un.map(x=>x.m)]",[1,[1,2,3],1,True,[2,3]])
    y('เช็กลิสต์: ไม่จดเองจนกว่าจะยืนยัน และใช้ยอดที่ยืนยัน',"rc({});S.today=last(m);const a=S.E.length;X.bill('q:1');$('b-v').value='712.50';X.bok();return[a,S.E.at(-1).amt,chk().ok.length,chk().un.length]",[0,712.5,1,0])
    y('เช็กลิสต์: ข้ามเดือน แล้วไม่กันเงินเดือนนั้น',"inc('i-sal',20000);rc({});X.bill('q:1');X.rskip();return[chk().un.length,S.E.length]",[0,0])
    y('ลบรายการที่จดจากเช็กลิสต์ แล้วกลับมาให้ยืนยันใหม่',"const r=rc({});pay(r,m);const a=chk().un.length;X.del(S.E.at(-1).id);return[a,chk().un.length]",[0,1])
    y('ยืนยันย้อนหลังหลังปรับยอดบัญชี ไม่หักซ้ำ',"rc({});S.today=first(2)+1;acc('cash').chk=S.today;const v=bal(acc('cash'));X.bill('q:1');X.bok();return bal(acc('cash'))-v",0)
    y('แก้ยอด: เดือนที่ผ่านมาไม่เปลี่ยน',"S.plan.util=S.plan.util.map(()=>0);const r=rc({});S.today=first(2)+9;pay(r,1);X.rec('q');$('r-a').value='900';X.rsave();return[1,2,3].map(i=>P('util',i))",[600,900,900])
    y('ลบ: เดือนที่ผ่านมาไม่เปลี่ยน เดือนนี้ที่จ่ายแล้วไม่กลายเป็นเกินงบ',"const r=rc({});S.today=first(2)+9;pay(r,1);pay(r,2);X.rdel('q');return[1,2,3].map(i=>P('util',i))",[600,600,0])
    y('แก้รายปีระหว่างทาง เงินที่กันไว้ไม่หาย',"const r=rc({cat:'insu',amt:12000,every:12,next:6,from:1});S.today=first(3)+9;X.rec('q');const v=$('r-s').value;$('r-a').value='16000';X.rsave();return[v,P('insu',1),P('insu',3),P('insu',6),P('insu',7)]",['4,000',2000,3000,3000,1333.33])
    y('พิมพ์งบต่ำกว่ารายการที่ต้องจ่ายไม่ได้ และบันทึกหน้ารายการไม่ทำให้งบค้างหลังงวดสุดท้าย',"rc({k:'inst',cat:'inst',amt:1500,n:2});S.today=first(m)+3;U.page='budget';U.bp=0;X.cat('inst');$('c-p').value='1,500';X.csave();return[1,2,3].map(i=>P('inst',i))",[1500,1500,0])
    y('ลบหมวดที่ยังผ่อนไม่ครบไม่ได้',"rc({k:'inst',cat:'inst',n:3});X.kdel('inst');return[S.rec.length,cat('inst').end??null]",[1,None])
    y('ย้ายรายการผ่อนแบบเก่ามาให้',"S.debt=[{id:'d1',k:'inst',name:'iPhone',pm:1500,left:7,tot:10,card:'',at:mK(0),chk:1},{id:'d2',k:'loan',name:'car',bal:9,chk:1}];upInst();const r=S.rec[0];return[S.debt.length,r.amt,left(r),r.tot,mL(lastDue(r)),chk().un.length,upInst()]",[1,1500,7,10,'ก.ค. 70',1,0])
    a.evaluate('save();render()');sy(a)
    # 2 เครื่อง
    d=enter(page(b,1300),'bug1@x.co');o="S.acc.map(x=>x.id).join()"
    d.evaluate("S.acc.sort((x,y)=>(y.id==='kb')-(x.id==='kb'));save()");sy(d);sy(a)
    a.evaluate("add({t:'x',n:S.today,name:'n',cat:'food',amt:9,acct:'kb'});save()");sy(a);sy(d)
    ok('ลำดับบัญชีไม่เด้งกลับ',d.evaluate(o)==a.evaluate(o) and d.evaluate('def()')=='kb',d.evaluate(o))
    a.evaluate("S.plan.food[1]=5000;save()");sy(a);sy(d)
    d.evaluate("window.DN=Date.now;Date.now=()=>DN()-6e5;S.plan.food[1]=7000;save()");sy(d);sy(a);d.evaluate("Date.now=DN")
    ok('นาฬิกาช้า 10 นาที แก้แล้วถึงอีกเครื่อง',a.evaluate("S.plan.food[1]")==7000,a.evaluate("S.plan.food[1]"))
    a.evaluate("add({id:'big',t:'x',n:S.today,name:'n',cat:'food',amt:77,acct:'kb',note:'ก'.repeat(3000)});save()");sy(a);sy(a);a.evaluate("X.go('set')")
    ok('รายการที่ระบบไม่รับ แสดงค้างไว้',a.evaluate('Sync.left()')==1 and a.locator('.note [data-v=big]').count()==1)
    a.reload();a.wait_for_selector('#main h1');sy(a);ok('เปิดใหม่ยังแสดงอยู่',a.evaluate('Sync.rej().join()')=='e:big' and a.evaluate("S.E.some(e=>e.id==='big')"))
    a.evaluate("S.E.find(e=>e.id==='big').note='สั้น';save()");sy(a);sy(d);ok('แก้แล้วขึ้นระบบ',a.evaluate('Sync.left()')==0 and d.evaluate("S.E.some(e=>e.id==='big')"))
    # เลิกทำรายการประจำ แล้วสองเครื่องต้องตรงกัน
    a.evaluate("X.close();S.rec=[{id:'rt',name:'rent',amt:9000,cat:'rent',acct:'kb',day:1,every:1,next:mi(S.today),done:[]}];save();render()");sy(a);sy(d);R="[chk().un.length,calc().Vi]";w0=a.evaluate(R)
    a.evaluate("X.bill('rt:'+mi(S.today));X.bok()");sy(a);sy(d);a.evaluate("X.undo()");sy(a);sy(d);r=[p.evaluate(R) for p in(a,d)];ok('เลิกทำแล้วการ์ดกลับมาทั้งสองเครื่อง',r==[w0,w0] and w0[0]==1,[w0,r]);a.evaluate("S.rec=[];save()");sy(a);sy(d)
    # คนที่ 2 และรหัสสมัคร
    a.evaluate("X.go('set')");a.click('[data-a=ucode]');a.wait_for_selector('#uscode');q=enter(page(b),'bug2@x.co',1,code=a.inner_text('#uscode'));q.evaluate("X.go('set')");q.wait_for_timeout(500);ok('คนที่ไม่ใช่ผู้ดูแลออกรหัสไม่ได้',q.locator('[data-a=ucode]').count()==0);a.evaluate("X.go('set')");a.wait_for_timeout(500);ok('นับผู้ใช้ และรหัสที่ใช้แล้วหาย','2 จาก 5 คน' in a.inner_text('#main') and a.locator('#uscode').count()==0);a.evaluate("X.go('home')")
    # ตั้งรหัสผ่านแล้วใช้ดูยอด
    d.evaluate("X.go('set')");d.evaluate('void X.bk()');d.wait_for_selector('#pw');d.fill('#pw [type=password]','longpass99');d.click('#pw .btn:not(.btn2)');d.wait_for_timeout(500)
    with d.expect_download() as dl:d.click('[data-a=bk]')
    ok('ดาวน์โหลดไฟล์สำรองได้หลังยืนยันตัวเท่านั้น',dl.value.suggested_filename.startswith('jod-'));d.evaluate('U.open=0')
    d.evaluate("X.go('set')");d.click('[data-a=pw]');d.click('[data-m=back]');ok('ยกเลิกตั้งรหัสแล้วกลับมาเดิม',d.locator('#main [data-a=pw]').is_visible())
    d.click('[data-a=pw]');d.fill('[name=pw]','newpass1234');d.click('#auth .btn');d.wait_for_timeout(500);d.evaluate("X.go('acct')");d.click('[data-a=face]');d.fill('#pw [type=password]','newpass1234');d.click('#pw .btn:not(.btn2)');d.wait_for_timeout(500)
    ok('ตั้งรหัสใหม่แล้วใช้ดูยอดได้','KBank' in d.inner_text('#main'))
    a.evaluate('void X.face()');a.wait_for_selector('#pw');a.evaluate('render()');ok('วาดหน้าใหม่ระหว่างถามรหัสได้',a.locator('#pw').count()==1)
    for p in(a,d,q):ok('ไม่มี error',not p.errs,p.errs)
print('FAILS',fails);sys.exit(bool(fails))
