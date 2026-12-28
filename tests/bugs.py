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
    REC="const m=mi(S.today);S.today=last(m)-3;S.acc.forEach(x=>x.chk=S.today);S.rec=[{id:'q',name:'net',amt:599,cat:'util',acct:'kb',day:29,every:1,auto:1,next:m,done:[]},{id:'w',name:'rent',amt:9000,cat:'rent',acct:'kb',day:30,every:1,auto:0,next:m,done:[]}];autos();S.today=first(m+1)+1;autos();"
    t('ข้ามเดือน: อัตโนมัติถูกบันทึกลงเดือนเดิม ครั้งเดียว',"()=>{"+REC+"autos();return S.E.filter(e=>e.rec==='q').map(e=>[mi(e.n)-m,e.n===rday(S.rec[0],m),!!e.nb])}",[[0,True,False]])
    t('ข้ามเดือน: การ์ดยังอยู่ ยืนยันแล้วลงเดือนเดิม',"()=>{"+REC+"const n=wait().length;render();const s=document.querySelectorAll('[data-a=rskip]').length;X.conf('w:'+m);return[n,s,wait().length,S.E.filter(e=>e.rec==='w').map(e=>mi(e.n)-m)]}",[1,1,0,[0]])
    t('ข้ามเดือน: ไม่ได้จ่าย กดข้ามได้',"()=>{"+REC+"X.rskip('w:'+m);return[wait().length,S.E.filter(e=>e.rec==='w').length]}",[0,0])
    t('ห่างแอพ 2 เดือน บันทึกครบ',"()=>{"+REC+"S.today=last(m+2);autos();return S.E.filter(e=>e.rec==='q').length}",3)
    t('ปรับยอดบัญชีหลังวันจ่ายแล้ว ยืนยันย้อนหลังไม่หักซ้ำ',"()=>{"+REC+"acc('kb').chk=S.today;const v=bal(acc('kb'));X.conf('w:'+m);return bal(acc('kb'))-v}",0)
    t('ใช้บ่อยและพิมพ์ ไม่ลงบัตรที่ลบแล้ว',"()=>{add({t:'x',who:'me',n:S.today,name:'cof',cat:'cafe',amt:65,acct:'cd'});X.adel('cd');X.fav(S.E.at(-1).id);return[U.d.acct===def(),parse('cof 65').acct===def(),!!acc(def()).off]}",[True,True,False])
    t('หมวดที่ลบแล้วไม่อยู่ในใช้บ่อย',"()=>{add({t:'x',who:'me',n:S.today,name:'cof',cat:'cafe',amt:65,acct:'kb'});const n=freq().length;X.kdel('cafe');return[n,freq().length,parse('cof 65').cat==='cafe']}",[1,0,False])
    SRC="add({id:'z1',t:'x',who:'me',n:S.today,name:'hosp',cat:'hlth',amt:5000,acct:'kb',un:1});U.open=Date.now()+1e6;X.src('z1');U.sheet.v={res:0,var:0,ef:5000,inv:0,goal:0};"
    B="['sav','ef','kb'].map(i=>bal(acc(i)))"
    t('ดึงเงินออมจากบัญชีที่มีเงิน',"()=>{"+SRC+"X.srcok();return "+B+"}",[0,45000,20000])
    t('ดึงจากบัญชีที่เลือก ไม่พอจึงดึงอีกบัญชี',"()=>{acc('sav').base=2000;"+SRC+"U.sheet.from='sav';X.srcok();const r="+B+";X.del('z1');return[r,"+B+"]}",[[0,47000,20000],[2000,50000,20000]])
    t('จ่ายจากบัญชีออมอยู่แล้ว ไม่ย้ายซ้ำ',"()=>{"+SRC+"S.E.at(-1).acct='ef';X.srcok();return "+B+"}",[0,45000,20000])
    t('ลบรายการประจำแล้วคืนงบ',"()=>{const m=mi(S.today)+1;S.plan.insu=S.plan.insu.map(()=>200);X.rec();$('r-n').value='ins';$('r-a').value='12000';$('r-e').value='12';$('r-c').value='insu';X.rsave();const p=P('insu',m);X.rdel(S.rec.at(-1).id);return[p,P('insu',m),P('insu',m-1)]}",[1200,200,200])
    t('จ่ายบิลบัตรที่จ่ายเกิน ไม่ติดลบ',"()=>{const n=S.E.length;acc('cd').base=-50;X.new('bill:cd');const r=[U.d.amt,U.d.s];X.ok();return[...r,S.E.length-n]}",[0,'',0])
    t('ยอดบิลมีสตางค์ไม่เพี้ยน',"()=>{for(const v of[100.1,200.2])add({t:'x',who:'me',n:S.today,name:'a',cat:'food',amt:v,acct:'cd'});X.new('bill:cd');return U.d.s}",'300.3')
    t('ชื่อเดือนก่อน ธ.ค. 2026',"()=>eRow({id:'k',t:'i',who:'me',n:first(-2)+3,m:-1,name:'s',cat:'i-sal',amt:1,acct:'kb'}).includes('undefined')",False)
    t('ลบหมวดล่วงหน้า รายการประจำอยู่จนถึงเดือนนั้น',"()=>{const m=mi(S.today);S.rec=[{id:'w',name:'x',amt:9,cat:'rent',acct:'kb',day:1,every:1,auto:0,next:m,done:[]}];endCat('rent',m+1);const n=recL().length;S.today=first(m+1);return[n,recL().length]}",[1,0])
    # สูตรที่เจ้าของตกลง 28 ธ.ค. 2026 (วันที่ 11 ของเดือน 31 วัน เหลือ 21 วันรวมวันนี้)
    Z="()=>{const m=1;S.today=first(m)+10;S.E=[];S.rec=[];S.ast=[];S.inc=S.inc.map(()=>0);S.ip={};for(const k in S.plan)S.plan[k]=S.plan[k].map(()=>0);S.acc=[{id:'cash',k:'bank',name:'c',base:0,chk:S.today},{id:'sav',k:'bank',name:'s',r:'sav',base:9000,chk:S.today}];const B=(id,r,base)=>S.acc.push({id,k:'bank',name:id,r,base,chk:S.today}),inc=(k,v)=>ipO(k).v[m]=v,c=(n,p)=>S.plan[n][m]=p,x=(cat,amt,o)=>add(place({t:'x',who:'me',n:S.today,name:cat,cat,amt,acct:'cash',...o})),got=(cat,amt)=>add({t:'i',who:'me',n:S.today,m,name:cat,cat,amt,acct:'cash'}),mv=(acct,to,amt)=>add({t:'t',who:'me',n:S.today,name:'mv',amt,acct,to}),r=x=>Math.round(x*100)/100;%s}"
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
    z('ค่าประจำกันเงินตั้งแต่ต้นเดือน แม้ยังไม่ตั้งงบ จ่ายแล้วไม่หักซ้ำ',"inc('i-sal',20000);S.rec=[{id:'q',name:'net',amt:600,cat:'util',acct:'cash',day:28,every:1,auto:1,next:m,done:[]}];const a=[calc().V,free(m)];S.today=last(m);autos();return[...a,calc().Vi]",[19400,19400,19400])
    z('สำรอง: ใช้งบเดือนก่อน แล้วค่อยบัญชี ไม่พอจึงเกิน',"inc('i-sal',20000);c('food',1000);c('fix',1000);B('r','res',2000);const o=[held(m)];x('fix',2500);o.push(sumM(m).sh);x('fix',1000);o.push(sumM(m).sh);return o",[3000,0,500])
    z('ย้ายเข้าบัญชีสำรองคือการกันตามงบ ไม่หักซ้ำ',"inc('i-sal',20000);c('fix',1000);B('r','res',2000);const a=[calc().V,held(m)];mv('cash','r',1000);return[...a,calc().V,held(m)]",[19000,3000,19000,3000])
    z('เหลือสิ้นเดือน',"got('i-sal',20000);c('food',3000);c('fix',1000);c('efund',5000);x('food',2500);x('efund',4000);S.today=first(m+1);return sumM(m).left",12500)
    z('ซื้อทอง Net Worth ไม่ลด',"B('kb','use',20000);const a=NW().N;x('gold',5000,{acct:'kb'});const w=NW();return[w.N-a,w.inv,S.ast.length,astN(S.ast[0])]",[0,5000,1,{'v':5000,'c':5000}])
    z('ซื้อเพิ่ม แล้วแก้มูลค่า ไม่บวกซ้ำ',"S.ast=[{id:'g',k:'gold',name:'ทอง',val:50000,cost:40000,at:Date.now()-9e5,chk:S.today}];x('gold',5000);const a=astN(S.ast[0]);X.ast('g');$('w-v').value='56,000';X.astsave();return[a,astN(S.ast[0])]",[{'v':55000,'c':45000},{'v':56000,'c':45000}])
    z('ขายการลงทุน ไม่ใช่รายได้ ต้นทุนลดตามสัดส่วน',"inc('i-sal',20000);S.ast=[{id:'g',k:'gold',name:'ทอง',val:50000,cost:40000,at:1,chk:S.today}];const a=NW().N,i=incB(m);X.sell('g');$('s-v').value='10000';$('s-a').value='cash';X.sellsave();const b=[NW().N-a,incB(m)-i,bal(acc('cash')),astN(S.ast[0]),sumM(m).ov];X.del(S.E.at(-1).id);return[...b,astN(S.ast[0]).v]",[0,0,10000,{'v':40000,'c':32000},0,50000])
    z('ย้ายเข้าบัญชีลงทุนแล้วซื้อ นับออมครั้งเดียว',"inc('i-sal',20000);c('gold',3000);B('i1','inv',0);mv('cash','i1',3000);x('gold',3000,{acct:'i1'});return[sumM(m).SA,calc().V]",[3000,17000])
    z('ออมเข้าบัญชีที่เลือก และจำไว้ครั้งต่อไป',"B('scb','sav',50000);x('efund',1000);x('goal',500,{to:'sav'});return[bal(acc('scb')),bal(acc('sav')),savTo('goal')]",[51000,9500,'sav'])
    z('รายการออมเก่าที่ไม่มีบัญชี ยังอยู่บัญชีออมเดิม',"B('scb','sav',50000);add({t:'x',who:'me',n:S.today,name:'e',cat:'efund',amt:1000,acct:'cash'});return[bal(acc('scb')),bal(acc('sav'))]",[50000,10000])
    z('ย้ายเงินเหลือสิ้นเดือน แล้วเหลือ 0',"got('i-sal',20000);c('food',3000);x('food',2500);S.today=first(m+1);const a=sumM(m).left;X.sweep('efund');return[a,sumM(m).left,sumM(m).SX]",[17500,0,17500])
    a.evaluate('save();render()');sy(a)
    # 2 เครื่อง
    d=enter(page(b,1300),'bug1@x.co');o="S.acc.map(x=>x.id).join()"
    d.evaluate("S.acc.sort((x,y)=>(y.id==='kb')-(x.id==='kb'));save()");sy(d);sy(a)
    a.evaluate("add({t:'x',who:'me',n:S.today,name:'n',cat:'food',amt:9,acct:'kb'});save()");sy(a);sy(d)
    ok('ลำดับบัญชีไม่เด้งกลับ',d.evaluate(o)==a.evaluate(o) and d.evaluate('def()')=='kb',d.evaluate(o))
    a.evaluate("S.plan.food[1]=5000;save()");sy(a);sy(d)
    d.evaluate("window.DN=Date.now;Date.now=()=>DN()-6e5;S.plan.food[1]=7000;save()");sy(d);sy(a);d.evaluate("Date.now=DN")
    ok('นาฬิกาช้า 10 นาที แก้แล้วถึงอีกเครื่อง',a.evaluate("S.plan.food[1]")==7000,a.evaluate("S.plan.food[1]"))
    a.evaluate("add({id:'big',t:'x',who:'me',n:S.today,name:'n',cat:'food',amt:77,acct:'kb',note:'ก'.repeat(3000)});save()");sy(a);sy(a);a.evaluate("X.go('set')")
    ok('รายการที่ระบบไม่รับ แสดงค้างไว้',a.evaluate('Sync.left()')==1 and a.locator('.note [data-v=big]').count()==1)
    a.reload();a.wait_for_selector('#main h1');sy(a);ok('เปิดใหม่ยังแสดงอยู่',a.evaluate('Sync.rej().join()')=='e:big' and a.evaluate("S.E.some(e=>e.id==='big')"))
    a.evaluate("S.E.find(e=>e.id==='big').note='สั้น';save()");sy(a);sy(d);ok('แก้แล้วขึ้นระบบ',a.evaluate('Sync.left()')==0 and d.evaluate("S.E.some(e=>e.id==='big')"))
    # กองกลาง
    a.evaluate("X.go('set')");a.click('[data-a=ucode]');a.wait_for_selector('#uscode');q=enter(page(b),'bug2@x.co',1,code=a.inner_text('#uscode'));q.evaluate("X.go('set')");q.wait_for_timeout(500);ok('คนที่ไม่ใช่ผู้ดูแลออกรหัสไม่ได้',q.locator('[data-a=ucode]').count()==0);a.evaluate("X.go('set')");a.wait_for_timeout(500);ok('นับผู้ใช้ และรหัสที่ใช้แล้วหาย','2 จาก 5 คน' in a.inner_text('#main') and a.locator('#uscode').count()==0);a.evaluate("X.go('set');X.hcode()");a.wait_for_timeout(1500);q.evaluate("X.go('set')");q.fill('#hj',a.evaluate('S.hh.code'));q.click('[data-a=hjoin]');q.wait_for_timeout(1500);sy(a)
    a.evaluate("add({t:'x',who:'me',n:S.today-1,name:'pool',cat:'pool',amt:3000,acct:'kb',nb:1});save()");sy(a);sy(q)
    r=[p.evaluate("bal(acc('pot'))") for p in(a,q)];ok('กองกลางเท่ากันแม้กดอยู่ในยอดบัญชีแล้ว',r==[3000,3000],r)
    # ตั้งรหัสผ่านแล้วใช้ดูยอด
    d.evaluate("X.go('set')");d.click('[data-a=pw]');d.click('[data-m=back]');ok('ยกเลิกตั้งรหัสแล้วกลับมาเดิม',d.locator('#main [data-a=pw]').is_visible())
    d.click('[data-a=pw]');d.fill('[name=pw]','newpass1234');d.click('#auth .btn');d.wait_for_timeout(500);d.evaluate("X.go('acct')");d.click('[data-a=face]');d.fill('#pw [type=password]','newpass1234');d.click('#pw .btn:not(.btn2)');d.wait_for_timeout(500)
    ok('ตั้งรหัสใหม่แล้วใช้ดูยอดได้','KBank' in d.inner_text('#main'))
    a.evaluate('void X.face()');a.wait_for_selector('#pw');a.evaluate('render()');ok('วาดหน้าใหม่ระหว่างถามรหัสได้',a.locator('#pw').count()==1)
    for p in(a,d,q):ok('ไม่มี error',not p.errs,p.errs)
print('FAILS',fails);sys.exit(bool(fails))
