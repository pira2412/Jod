# สมัคร จด งบ ออฟไลน์ 2 เครื่อง 2 คน กู้คืนไฟล์
import json,os,sys,urllib.request
from day import ctx
from playwright.sync_api import sync_playwright as P
U='http://localhost:8123';O='/tmp/shots/';fails=[]
def ok(n,c,got=''):
    print('OK  ' if c else 'FAIL',n,'' if c else got);c or fails.append(n)
def signup(c,mail,name,code=''):
    p=c.new_page();p.set_default_timeout(8000);p.errs=[]
    p.on('pageerror',lambda e:p.errs.append(str(e)));p.on('console',lambda m:p.errs.append(m.text) if m.type=='error' and 'Failed to load' not in m.text and 'ERR_INTERNET' not in m.text else None)
    p.goto(U);p.click('[data-m=up]');p.fill('[name=name]',name);p.fill('[name=email]',mail);p.fill('[name=pw]','longpass99');p.click('form .btn')
    if code:p.wait_for_selector('[name=code]');p.fill('[name=code]',code);p.click('form .btn')
    p.wait_for_selector('#main h1');return p
def key(p,s):
    for ch in s:p.click(f'.keys button[data-v="{ch}"]')
def until(p,x,t=8000):
    for _ in range(t//100):
        if p.evaluate(x):return
        p.wait_for_timeout(100)
    raise Exception('timeout '+x)
def synced(p):until(p,'Sync.left()===0');p.wait_for_timeout(500)
def go(p,x):p.evaluate(f"X.go('{x}')")
def main(p):return p.inner_text('#main')
with P() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    ph=dict(viewport={'width':402,'height':874},device_scale_factor=2,is_mobile=True,has_touch=True,locale='th-TH',timezone_id='Asia/Bangkok')
    c1=ctx(b,**ph);a=c1.new_page();a.goto(U);a.wait_for_selector('form');a.screenshot(path=O+'login.png');a.close()
    a=signup(c1,'tree@x.co','Tree');a.wait_for_timeout(400);a.screenshot(path=O+'home0.png')
    ok('หน้าแรกว่าง ไม่มียอดติดลบ','ยังไม่มีรายรับของเดือน' in main(a))
    a.click('.hero button');key(a,'30000');a.click('[data-a=dc][data-v=i-sal]');a.click('.save');a.wait_for_timeout(200)
    ok('รับเงินแล้วขึ้นยอดใช้ได้','ใช้ได้เดือนนี้' in main(a))
    ok('เงินที่รับก่อนเริ่มใช้ไม่บวกซ้ำ',a.evaluate("bal(acc('cash'))")==0 and a.evaluate('calc().V')==30000)
    # บัญชี + บัตร
    a.evaluate("U.open=Date.now()+3e5");go(a,'acct');a.click('.btn2[data-a=acc]');a.fill('#a-n','กสิกร');a.fill('#a-b','5000');a.select_option('#a-app','kplus');a.click('[data-a=asave]')
    a.click('.btn[data-a=card]');a.fill('#a-n','บัตร KTC');a.fill('#a-b','0');a.click('[data-a=asave]');ok('บัตรต้องมีวงเงิน',a.locator('#a-lim').count()==1);a.fill('#a-lim','50,000');a.click('[data-a=asave]')
    ok('เห็นวงเงินบัตร',a.locator('.kp b').all_inner_texts()==['50,000','0','50,000']);a.evaluate("X.card()");a.fill('#a-n','ทดลอง');a.fill('#a-lim','30000');a.fill('#a-b','12000');a.click('[data-a=asave]');ok('รวมหลายใบ',a.locator('.kp b').all_inner_texts()==['80,000','12,000','68,000'])
    a.click('.row:has-text("ทดลอง")');a.fill('#a-lim','10000');a.keyboard.press('Tab');a.wait_for_timeout(150);a.click('.box [data-a=close]');ok('แก้วงเงิน และเตือนเมื่อเกิน','เกินวงเงิน' in a.inner_text('.row:has-text("ทดลอง")'));a.evaluate("document.querySelector('.kp').scrollIntoView()");a.wait_for_timeout(200);a.screenshot(path=O+'cards.png');a.click('.row:has-text("ทดลอง")');a.wait_for_timeout(150);a.screenshot(path=O+'card-sheet.png');a.click('[data-a=adel]')
    a.wait_for_timeout(200);a.screenshot(path=O+'acct.png')
    # งบ
    go(a,'budget');a.click('[data-a=cat][data-v=food]');a.fill('#c-p','6000');a.click('[data-a=csave]')
    a.click('[data-a=bg][data-v=need]');a.click('[data-a=cat][data-v=rent]');a.fill('#c-p','12000');a.click('[data-a=csave]');a.click('[data-a=bg][data-v=vary]');a.wait_for_timeout(200);a.screenshot(path=O+'budget.png')
    ok('เหลือให้ใช้ = รับ - กันไว้',a.evaluate('calc().Vi+unbV(mi(S.today))')==18000)
    ok('ตั้งงบครั้งแรกใช้ทุกเดือน',a.evaluate("P('food',mi(S.today)+1)")==6000)
    # พูด/พิมพ์
    go(a,'home');a.click('.say');a.fill('#say','กาแฟ 65 บัตร KTC');a.wait_for_timeout(100);a.screenshot(path=O+'say.png');a.click('#fields .btn');a.wait_for_timeout(200)
    e=a.evaluate("S.E.at(-1)");ok('แยกประโยค',e['amt']==65 and e['cat']=='cafe' and a.evaluate(f"acc('{e['acct']}').name")=='บัตร KTC')
    ok('บัตรค้าง 65',a.evaluate("bal(S.acc.find(x=>x.k==='card'))")==65)
    a.evaluate("U.open=Date.now()+3e5");go(a,'acct');ok('ใช้บัตรแล้ววงเงินลด',a.locator('.kp b').all_inner_texts()==['50,000','65','49,935'])
    # ทรัพย์สินและหนี้สิน
    a.click('[data-a=go][data-v=worth]');W="(()=>{const w=NW();return[w.A,w.D,w.N]})()";w0=a.evaluate(W);ok('หนี้บัตรเข้าหน้าหนี้สิน',w0[1]==65)
    a.click('[data-a=ast][data-v=""]');a.fill('#w-n','ทองแท่ง');a.fill('#w-v','50,000');a.fill('#w-c','40000');a.click('[data-a=astsave]');ok('เพิ่มการลงทุน เห็นกำไร','กำไร 10,000 (25%)' in a.inner_text('#main'))
    a.click('[data-a=rec][data-v="new:inst"]');a.wait_for_timeout(150);a.fill('#r-n','iPhone');a.fill('#r-a','1500');a.select_option('#r-m',a.evaluate('String(mi(S.today)+1)'));a.fill('#r-l','7');a.fill('#r-t','10');a.select_option('#r-w',label='บัตร KTC');ok('บอกว่าลงงบถึงเดือนไหน','รวม 10,500' in a.inner_text('#r-x'));a.screenshot(path=O+'inst-sheet.png');a.click('[data-a=rsave]')
    a.click('[data-a=debt][data-v=""]');a.fill('#w-n','รถ');a.fill('#w-v','200000');a.fill('#w-p','8000');a.click('[data-a=debtsave]');ok('หนี้มีค่างวด ชวนตั้งจ่ายประจำ',a.evaluate('U.sheet?.k')=='rec');a.evaluate('X.close()')
    ok('สุทธิถูก',a.evaluate(W)==[w0[0]+50000,65+10500+200000,w0[0]+50000-210565]);a.wait_for_timeout(200);a.evaluate("document.querySelector('#toast').innerHTML=''");a.screenshot(path=O+'worth-phone.png');a.evaluate("document.querySelector('#main .grid section:nth-child(2)').scrollIntoView()");a.screenshot(path=O+'worth-phone2.png')
    ok('ผ่อนลงงบให้ 7 เดือน',a.evaluate("Array.from({length:9},(_,i)=>P('inst',mi(S.today)+i))")==[0]+[1500]*7+[0])
    ok('ไม่ล้นจอ หน้าทรัพย์สิน',a.evaluate("[...document.querySelectorAll('#main *')].every(e=>e.getBoundingClientRect().right<=innerWidth+1)"))
    a.click('[data-a=go][data-v=acct]:not(#tabs *)');ok('ผ่อนกันวงเงินบัตร',a.locator('.kp b').all_inner_texts()==['50,000','10,565','39,435']);synced(a)
    d2=a.evaluate("canon([S.ast,S.debt,S.nw])");a.evaluate("U.open=0");go(a,'worth');ok('ต้องยืนยันก่อนดูยอด',a.locator('.lock').count()==1 and '50,000' not in a.inner_text('#main'));a.evaluate("U.open=Date.now()+3e5")
    a.evaluate("X.close();U.d=blank({t:'t',acct:S.acc.find(x=>x.name==='กสิกร').id,to:defC(),amt:65,s:'65'});sheet('entry',{mode:'key'})");V=a.evaluate('avM(mi(S.today))');a.click('.save')
    ok('จ่ายบิลแล้วใช้ได้เดือนนี้ไม่หักซ้ำ',a.evaluate("bal(S.acc.find(x=>x.k==='card'))")==0 and a.evaluate('avM(mi(S.today))')==V)
    a.evaluate("X.close()");go(a,'home');a.wait_for_timeout(5200);a.screenshot(path=O+'home.png',full_page=False)
    # ใช้บ่อย + เลิกทำ
    a.click('.favs button');a.click('.save');n=a.evaluate('S.E.length');a.click('#toast [data-a=undo]');ok('เลิกทำ',a.evaluate('S.E.length')==n-1);synced(a)
    # ออฟไลน์ ปิดแอพ เปิดใหม่ แล้วกลับมาออนไลน์
    a.evaluate('navigator.serviceWorker.ready');a.reload();a.wait_for_selector('.hero');c1.set_offline(True)
    a.reload();a.wait_for_selector('.hero');ok('เปิดแอพได้ตอนไม่มีเน็ต','ออฟไลน์' in main(a))
    a.click('.plus');key(a,'80');a.click('[data-a=dc][data-v=food]');a.click('.save');a.evaluate("X.close()");a.wait_for_timeout(900);go(a,'home')
    ok('ขึ้นป้ายรอส่ง','รอส่ง' in main(a));a.screenshot(path=O+'offline.png')
    a.reload();a.wait_for_selector('.hero');c1.set_offline(False);a.wait_for_timeout(300);synced(a);ok('ออนไลน์แล้วป้ายหาย','รอส่ง' not in main(a))
    # เครื่องที่ 2 ของคนเดิม (คอม)
    c2=ctx(b,viewport={'width':1360,'height':860},locale='th-TH',timezone_id='Asia/Bangkok');d=c2.new_page();d.set_default_timeout(8000);d.errs=[];d.on('pageerror',lambda e:d.errs.append(str(e)))
    d.goto(U);d.fill('[name=email]','tree@x.co');d.fill('[name=pw]','wrong');d.click('form .btn');d.wait_for_timeout(300);ok('รหัสผิดบอกเป็นไทย','ไม่ถูกต้อง' in d.inner_text('form'))
    d.fill('[name=pw]','longpass99');d.click('form .btn');d.wait_for_selector('#main h1')
    ok('สองเครื่องข้อมูลตรงกัน',d.evaluate('JSON.stringify([...Sync.rows()].map(([k,v])=>k+canon(v)).sort())')==a.evaluate('JSON.stringify([...Sync.rows()].map(([k,v])=>k+canon(v)).sort())'))
    ok('ออฟไลน์ขึ้นระบบครั้งเดียว',d.evaluate("S.E.filter(e=>e.amt===80).length")==1)
    go(d,'plan');d.click('[data-a=pv][data-v=y]');d.wait_for_timeout(200);i=d.locator('input[data-c=go]').first;d.locator('input[data-c=go]:not([disabled])').first.fill('1800');d.keyboard.press('Tab');d.screenshot(path=O+'plan.png');synced(d)
    a.evaluate('Sync.now()');a.wait_for_timeout(600);ok('แก้งบบนคอม ขึ้นบน iPhone',a.evaluate("P('go',mi(S.today))")==1800)
    go(d,'home');ok('รายจ่ายของบ้านและกองกลางถูกเอาออกแล้ว','ของบ้าน' not in d.inner_text('body') and 'กองกลาง' not in d.inner_text('body'));ok('รวมหน้าแรกกับ Dashboard',d.locator('#side [data-v=dash]').count()==0 and all(x in d.inner_text('#main') for x in('ภาพรวม','งบเทียบใช้จริง','ใช้มากสุด')) and d.locator('.per').count()==1);d.click('[data-a=shift][data-v="-1"]');ok('ย้อนเดือนในภาพรวมได้',d.evaluate("U.p.home.k+U.p.home.o")=='month-1');d.click('[data-a=per][data-v=year]');ok('ดูทั้งปีได้',d.evaluate("U.p.home.k")=='year');d.click('[data-a=per][data-v=month]');go(d,'home');d.wait_for_timeout(200);d.screenshot(path=O+'deskhome.png')
    RW="canon([...Sync.rows()].filter(([k])=>/^(ast|debt|rec|nw)/.test(k)).sort())"
    d.evaluate("U.open=Date.now()+3e5;Sync.now()");d.wait_for_timeout(800);go(d,'worth');ok('คอมได้ทรัพย์สินหนี้สินครบ',d.evaluate(RW)==a.evaluate(RW) and d.evaluate('S.ast.length+S.debt.length+S.rec.length')==3 and d.evaluate(W)==a.evaluate(W));d.wait_for_timeout(200);d.screenshot(path=O+'worth.png')
    for i,k in(('ast','wdel'),('debt','wdel'),('rec','rdel')):d.click(f'#main .row[data-a={i}]');d.click(f'.box [data-a={k}]')
    ok('ลบครบ',d.evaluate('S.ast.length+S.debt.length+S.rec.length')==0);synced(d);a.evaluate('Sync.now()');a.wait_for_timeout(600);ok('ลบแล้วหายทั้งสองเครื่อง',a.evaluate('S.ast.length+S.debt.length+S.rec.length')==0)
    # วางงบรายเดือน: คอมแล้วมือถือ
    go(d,'plan');d.click('[data-a=pv][data-v=m]');m0=d.evaluate('mi(S.today)');g0=d.evaluate(f"P('go',{m0})");d.click('[aria-label="เดือนถัดไป"]');d.fill('#mp input[data-c=go]','2500');d.fill('#mp input[data-ip=i-sal]','40000');d.keyboard.press('Tab');d.wait_for_timeout(200)
    ok('แก้งบรายเดือน กระทบเดือนเดียว',d.evaluate(f"[P('go',{m0}),P('go',{m0}+1),P('go',{m0}+2)]")==[g0,2500,d.evaluate(f"P('go',{m0}+2)")] and d.evaluate(f"P('go',{m0}+2)")!=2500)
    ok('ยังไม่ได้จัดสรรคิดถูก',d.inner_text('#mp-un')==d.evaluate(f"f(40000-sum(S.cats.filter(c=>act(c,{m0}+1)),c=>P(c.id,{m0}+1)))"));d.screenshot(path=O+'month.png');synced(d)
    # ปุ่มใช้กับเดือนหน้า และใช้ทั้งปี (อยู่ที่เดือน m0+1)
    J="JSON.stringify([S.plan,S.inc,S.ip])";B=d.evaluate(J);d.click('[data-a=apn][data-v=go]');ok('ใช้กับเดือนหน้า',d.evaluate(f"P('go',{m0}+2)")==2500 and d.evaluate(f"P('go',{m0}+3)")!=2500);d.click('#toast [data-a=undo]')
    ok('เลิกทำปุ่มใช้กับเดือนหน้า',d.evaluate(J)==B)
    y=d.evaluate(f"yrR({m0}+1)");d.click('[data-a=apy][data-v=go]');ok('ใช้ทั้งปี ไม่เลยปี',d.evaluate(f"[...S.plan.go.keys()].every(i=>i>={y[0]}&&i<={y[1]}?S.plan.go[i]===2500:S.plan.go[i]===JSON.parse({json.dumps(B)})[0].go[i])"));d.click('#toast [data-a=undo]')
    d.click('[data-a=apy][data-v="ip:i-sal"]');ok('รายรับใช้ทั้งปี',d.evaluate(f"ipG('i-sal',{y[1]})")==40000);d.click('#toast [data-a=undo]')
    # ปุ่มใช้ทั้งปีของทั้งประเภท: เดือนหลังจากเดือนที่จัด
    d.fill('#mp input[data-c=food]','3000');d.keyboard.press('Tab');B=d.evaluate(J);r=d.evaluate(f"grR({m0}+1)");d.click('#mp [data-a=apg][data-v=vary]')
    ok('ใช้ทั้งปีทั้งประเภท',d.evaluate(f"['go','food'].every(c=>S.plan[c].slice({r[0]},{r[1]}+1).every(x=>x===P(c,{m0}+1)))") and d.evaluate(f"['go','food'].every(c=>S.plan[c][{m0}]===JSON.parse({json.dumps(B)})[0][c][{m0}])") and r[0]==m0+2);d.click('#toast [data-a=undo]');ok('เลิกทำใช้ทั้งประเภท',d.evaluate(J)==B)
    d.click('#mp [data-a=apg][data-v=inc]');ok('รายรับทั้งประเภทใช้ทั้งปี',d.evaluate(f"ipG('i-sal',{r[1]})")==40000);d.click('#toast [data-a=undo]')
    d.fill('#mp input[data-c=food]','0');d.keyboard.press('Tab');d.evaluate(f"S.plan.food[{m0}+3]=777");d.click('#mp [data-a=apg][data-v=vary]');ok('รายการยอดศูนย์ไม่ล้างเดือนหลัง',d.evaluate(f"P('food',{m0}+3)")==777);d.click('#toast [data-a=undo]')
    d.click('#mp [data-a=cat][data-v=go]');d.click('.box .icd summary');d.click('.box .icg [data-v=car]');d.click('[data-a=csave]');ok('เปลี่ยนไอคอนจากหน้ารายการ',d.evaluate("cat('go').ico")=='car')
    go(d,'set');d.click('#main [data-a=icos][data-v="i-sal"]');d.click('.box .icg [data-v=wallet]');ok('เปลี่ยนไอคอนรายรับจากตั้งค่า',d.evaluate("cat('i-sal').ico")=='wallet');synced(d);a.evaluate('Sync.now()');a.wait_for_timeout(600);ok('ไอคอนขึ้นอีกเครื่อง',a.evaluate("[cat('go').ico,cat('i-sal').ico]")==['car','wallet']);go(d,'plan');d.click('[data-a=pv][data-v=m]');d.select_option('#pm',str(m0+1))
    ok('เดือนธันวา ปุ่มหมายถึงปีหน้า',d.evaluate("(()=>{const t=S.today;S.today=first(0)+26;const r=yrR(0);S.today=t;return r})()")==[1,12,2027])
    # รายรับหลายแหล่ง แต่ละแหล่งโดนหัก
    d.click('#mp [data-a=ip][data-v=i-sal]');d.fill('#i-sso','750');d.fill('#i-pvd','2000');d.fill('#i-tax','1000');d.wait_for_timeout(100);ok('บอกยอดเหลือรับ','36,250' in d.inner_text('#i-t'));d.wait_for_timeout(150);d.screenshot(path=O+'src-sheet.png');d.click('[data-a=ipsave]')
    d.click('#mp [data-a=ip][data-v=""]');d.select_option('#i-c','i-free');d.fill('#c-p','10000');d.click('[data-a=ip3]');ok('คิด 3% ให้',d.input_value('#i-tax')=='300');d.click('[data-a=sc][data-v="1"]');d.click('[data-a=ipsave]')
    d.click('#mp [data-a=ip][data-v=""]');d.select_option('#i-c','+');d.fill('#i-n','สอนพิเศษ');d.fill('#c-p','2000');d.fill('#i-oth','5000');d.click('[data-a=ipsave]');ok('หักเกินรายรับไม่ให้บันทึก',d.locator('#i-oth').count()==1);d.fill('#i-oth','');d.click('[data-a=ipsave]')
    ok('รวมรายรับก่อนหัก',d.inner_text('#mp-inc')==d.inner_text('#mp-in2')=='52,000');ok('แหล่งใหม่ใช้ทุกเดือน แหล่งแรกเดือนเดียว',d.evaluate(f"[incP({m0}+1),incP({m0}+2)]")==[52000,2000])
    d.wait_for_timeout(200);d.evaluate("document.querySelector('#main').scrollTop=0");d.screenshot(path=O+'src-month.png');d.click('[data-a=pv][data-v=y]');d.wait_for_timeout(200);ok('ทั้งปีตรงกัน',d.inner_text(f'#inc-{m0+1}')==d.inner_text(f'#in2-{m0+1}')=='52,000' and d.inner_text(f'#ind-{m0+1}')=='−4,050');d.screenshot(path=O+'src-year.png');d.click('[data-a=pv][data-v=m]');synced(d)
    # ลบจากหน้ารายเดือน: เด้งถาม เฉพาะเดือน หรือทั้งหมด
    vis=lambda p,c:p.evaluate(f"[{m0},{m0}+1,{m0}+2,{m0}+9].map(m=>+act(cat('{c}'),m))");X=lambda c:d.click(f'#mp [data-a=ask][data-v="{c}"]');un=lambda:d.click('#toast [data-a=undo]')
    X('shop');d.wait_for_timeout(150);d.screenshot(path=O+'del.png');d.click('.box .btn[data-a=close]');ok('ไม่ลบ แล้วยังอยู่',vis(d,'shop')==[1,1,1,1])
    X('go');d.click('[data-a=delm]');ok('ลบเฉพาะเดือนที่เปิด',vis(d,'go')==[1,0,1,1] and d.locator('#mp input[data-c=go]').count()==0 and d.evaluate(f"P('go',{m0}+1)")==0);un();ok('เลิกทำลบเดือนเดียว',vis(d,'go')==[1,1,1,1] and d.evaluate(f"P('go',{m0}+1)")==2500)
    X('shop');d.click('[data-a=dela]');ok('ลบทั้งหมดตั้งแต่เดือนนี้',vis(d,'shop')==[0,0,0,0]);d.click('[data-a=pv][data-v=y]');ok('ลบแล้วไม่ค้างในตารางทั้งปี',d.locator('#cy-shop').count()==0);un();d.click('[data-a=pv][data-v=m]')
    X('shop');d.click('[data-a=delm]');synced(d);a.evaluate('Sync.now()');a.wait_for_timeout(600);ok('อีกเครื่องเห็นว่าลบเฉพาะเดือน',vis(a,'shop')==[1,0,1,1]);d.select_option('#pm',str(m0));d.click('#mp [data-a=apn][data-v=shop]');ok('ใส่งบเดือนหน้าแล้วรายการกลับมา',vis(d,'shop')==[1,1,1,1] and d.evaluate("!('skip' in cat('shop'))"));d.select_option('#pm',str(m0+1));synced(d)
    X('ip:i-sal');d.click('[data-a=delm]');ok('ลบแหล่งรายรับเฉพาะเดือน',d.locator('#mp input[data-ip=i-sal]').count()==0);un();X('ip:i-sal');d.click('[data-a=dela]');ok('ลบแหล่งรายรับทั้งหมด',d.evaluate("sum(S.ip['i-sal'].v,x=>x)")==0);un();ok('เลิกทำแล้วรายรับครบ',d.inner_text('#mp-inc')=='52,000')
    d.select_option('#pm',str(m0-1));ok('เดือนที่ผ่านมาแก้ไม่ได้',d.locator('#mp input:not([disabled])').count()==0)
    a.evaluate('Sync.now()');a.wait_for_timeout(600);go(a,'budget');a.click('[data-a=bp][data-v="1"]');a.click('[aria-label="เดือนถัดไป"]');ok('มือถือเห็นงบเดือนหน้าที่แก้จากคอม',a.input_value('#mp input[data-c=go]')=='2,500');ok('มือถือได้แหล่งรายรับและยอดหัก',a.inner_text('#mp-inc')=='52,000' and a.evaluate(f"ipD('i-sal',{m0}+1)")==3750);a.wait_for_timeout(200);a.screenshot(path=O+'month-phone.png')
    a.click('#mp [data-a=cat][data-v=food]');a.fill('#c-p','7000');a.click('[data-a=csave]');a.wait_for_timeout(200);ok('แก้จากชื่อรายการ เริ่มที่เดือนที่เลือก',a.evaluate(f"[P('food',{m0}),P('food',{m0}+1),P('food',{m0}+2)]")==[6000,7000,6000] and a.input_value('#mp input[data-c=food]')=='7,000')
    ok('รายเดือนไม่ล้นจอ',a.evaluate("[...document.querySelectorAll('#mp *')].every(e=>e.getBoundingClientRect().right<=innerWidth+1)"));a.click('[data-a=bp][data-v="0"]');synced(a);d.evaluate("U.pm=null;U.pv='y'")
    # คิดจากรายได้ของเดือน ไม่ใช่เงินในบัญชี + สรุปผลสิ้นเดือน
    T="(fn)=>{const k=JSON.stringify(S),t=S.today;try{return eval('('+fn+')')()}finally{S=JSON.parse(k);S.today=t}}"
    x=a.evaluate(T,"()=>{const m=mi(S.today);S.E=[];S.acc.forEach(a=>{if(a.k==='card')a.base=0});S.icats.find(c=>c.id==='i-sal').pd=25;S.inc=S.inc.map(()=>0);S.ip={};for(const k in S.plan)S.plan[k]=S.plan[k].map(()=>0);const o=ipO('i-sal');o.v[m]=20000;o.sso[m]=750;const q=ipO('i-free');q.v[m]=5000;const c=(n,p)=>S.plan[n][m]=p;c('util',3000);c('food',4000);c('efund',2000);const a0=calc().Vi;acc('sav').base=999999;const a1=calc().Vi;add({t:'i',n:S.today,m,name:'s',cat:'i-sal',amt:19000,acct:'cash'});const a2=incB(m),a3=calc().Vi;add({t:'x',n:S.today,name:'f',cat:'food',amt:5200,acct:'cash'});add({t:'x',n:S.today,name:'u',cat:'util',amt:2500,acct:'cash'});const z=sumM(m);S.today=first(m+1);const y=sumM(m);return[a0,a1,a2,a3,z.B,z.use,z.over.map(v=>v.c.id),z.left,y.I]}")
    ok('คิดจากรายได้ที่เข้าแล้ว ไม่ใช้ยอดบัญชี กันยอดหักตามแผนไว้',x[:2]==[-5750,-5750]);ok('รับจริงแทนที่คาดเฉพาะแหล่งนั้น',x[2:4]==[19000,14000]);ok('สรุปเทียบงบถูก',x[4:8]==[7000,7700,['food'],19000-7700]);ok('เดือนที่ผ่านแล้วใช้รายรับจริง',x[8]==19000)
    Z="()=>{const m=mi(S.today);S.E=[];S.inc=S.inc.map(()=>0);S.ip={};for(const k in S.plan)S.plan[k]=S.plan[k].map(()=>0);S.acc=S.acc.filter(a=>a.id==='cash'||a.id==='sav');acc('sav').base=9000;const B=(id,r,base)=>S.acc.push({id,k:'bank',name:id,r,base,chk:S.today}),inc=v=>{ipO('i-sal').v[m]=v;S.E=S.E.filter(e=>e.name!=='รับเงินเดือน');add({t:'i',n:first(m),m,name:'รับเงินเดือน',cat:'i-sal',amt:v,acct:'cash'})},c=(n,p)=>S.plan[n][m]=p,x=(cat,amt,o)=>add({t:'x',n:S.today,name:cat,cat,amt,acct:'cash',...o}),mv=(acct,to,amt)=>add({t:'t',n:S.today,name:'mv',amt,acct,to}),o=[],q=(...k)=>{const s=sumM(m);o.push(k.length>1?k.map(i=>s[i]):s[k[0]])};S.icats.find(c=>c.id==='i-sal').pd=25;inc(20000);%s;return o}"
    def z(js):
        try:return a.evaluate(T,Z%js)
        except Exception as x:return str(x)[:200]
    r=z("o.push(calc().V);c('food',3000);o.push(calc().V,free(m));inc(1000);o.push(calc().V)");ok('ใช้ได้ไม่เกินงบแปรผัน และไม่เกินรายได้',r==[20000,3000,17000,1000],r)
    r=z("c('rent',5000);c('food',1000);x('rent',4000);x('food',1800);q('ov','nd','vd')");ok('กติกา 1 หมวดเกินแต่ยังมีเงินเดือนนี้ แค่เตือน ไม่เกินงบ',r==[[0,0,800]],r)
    r=z("c('food',1000);B('r1','res',1000);const p=a=>{setPot(x('go',a),'fix');o.push([sumM(m).ov,srcOf('var',m),avM(m)])};p(900);p(4100)");ok('กติกา 2 สำรองใช้ได้เท่าที่มี ส่วนที่ขาดหักเงินเดือนนี้',r==[[0,0,20000],[0,4000,16000]],r)
    r=z("c('food',1000);B('r1','res',6000);x('shop',5000,{acct:'r1'});q('ov','ru','uv');x('shop',2000,{acct:'r1'});q('ov');o.push(over(S.E.at(-1)))");ok('กติกา 2 จ่ายตรงจากบัญชีสำรอง',r==[[0,5000,0],1000,False],r)
    r=z("c('food',1000);c('fix',500);x('fix',2500);q('ov');o.push(resBal())");ok('กติกา 2 ยังไม่ยืนยันเก็บ ใช้สำรองนับเกินทั้งหมด',r==[2500,0],r)
    r=z("c('food',1000);c('efund',5000);mv('cash','sav',2000);q('ov','SA','SP');x('efund',1000);q('SA');mv('sav','cash',500);q('SA','ov')");ok('กติกา 3 ออมขาดไม่นับเกินงบ และนับการย้ายเงิน',r==[[0,2000,5000],3000,[2500,500]],r)
    r=z("inc(12000);c('rent',10000);c('food',5000);x('rent',10000);x('food',4000);q('ov','io')");ok('กติกา 4 ใช้เกินรายได้คือเกินงบ',r==[[2000,2000]],r)
    r=z("c('food',1000);x('fun',4000,{acct:'sav',goal:'goal'});q('ov','gs');x('fun',7000,{acct:'sav',goal:'goal'});q('ov')");ok('กติกา 5 ใช้ตามเป้าไม่นับ เกินยอดจึงนับ',r==[[0,4000],2000],r)
    r=z("c('food',1000);B('i1','inv',9000);x('food',300,{acct:'sav'});x('food',200,{acct:'i1'});q('ov','uv','sv')");ok('กติกา 6 จ่ายจากบัญชีออมหรือลงทุนนับเกิน',r==[[500,0,500]],r)
    r=z("c('food',1000);c('fix',700);x('shop',700,{un:1,src:{res:700,var:0,ef:0,inv:0,goal:0}});q('ov');x('shop',900,{un:1,src:{res:0,var:0,ef:300,inv:500,goal:100}});q('ov')");ok('ข้อมูลเก่าที่แบ่งแหล่งเงิน ยังไม่เก็บสำรองนับเกิน',r==[700,1500],r)
    a.evaluate("U.open=Date.now()+3e5;S.acc.push({id:'gx',k:'bank',name:'TTB-สำรอง',base:3000,chk:S.today});save()");go(a,'acct');ok('เดาป้ายให้จากชื่อ','TTB-สำรอง = สำรอง' in main(a));a.wait_for_timeout(150);a.screenshot(path=O+'role.png');a.click('[data-a=gok][data-v="1"]');ok('ติดป้ายแล้ว',a.evaluate("role(acc('gx'))")=='res' and a.locator('[data-a=gok]').count()==0)
    # ใช้เงินเก็บจากแผ่นจด
    h0=a.evaluate("[potB(cat('fix')),avM(mi(S.today)),S.E.length]");a.evaluate("X.new('key')");key(a,'500');a.click('[data-a=dc][data-v=shop]');a.click('[data-a=po]');a.click('[data-a=pt][data-v=fix]');a.wait_for_timeout(150);a.screenshot(path=O+'goal.png');a.click('.save');a.wait_for_timeout(200)
    h1=a.evaluate("[potB(cat('fix')),avM(mi(S.today)),S.E.length]");ok('ใช้เงินสำรอง ยอดเดือนนี้ไม่ลด จดย้ายเงินให้',h1==[h0[0]-500,h0[1],h0[2]+2],[h0,h1]);a.evaluate("X.close();X.del(S.E.find(e=>e.pot==='fix'&&e.amt===500).id)");ok('ลบแล้วเงินสำรองคืนครบ',a.evaluate("[potB(cat('fix')),avM(mi(S.today)),S.E.length]")==h0);a.evaluate("X.close();S.acc=S.acc.filter(x=>x.id!=='gx');save()");synced(a)
    go(a,'home');ok('มีสรุปผลเดือนในภาพรวม','สรุปผล' in main(a) and ('อยู่ในงบ' in main(a) or 'เกินงบ' in main(a)));a.evaluate("document.querySelector('.msum').scrollIntoView()");a.wait_for_timeout(200);a.screenshot(path=O+'msum.png');a.evaluate("document.querySelector('#main').scrollTop=0")
    # จ่ายประจำ: เพิ่มจากเมนู ขึ้นเช็กลิสต์หน้าแรก ยืนยันยอดแล้วจดให้ ตรงกันทั้งสองเครื่อง
    a.evaluate("X.close()");a.click('#tabs [data-v=bills]');a.click('[data-a=rec][data-v="new:mo"].btn2');a.click('[data-a=rq] >> nth=0');a.fill('#r-a','9000');a.select_option('#r-m',a.evaluate('String(mi(S.today))'));a.wait_for_timeout(150);a.screenshot(path=O+'rec-sheet.png');a.click('[data-a=rsave]')
    a.click('[data-a=rec][data-v="new:yr"]');a.fill('#r-n','ประกันรถ');a.fill('#r-a','12000');a.select_option('#r-m',a.evaluate('String(mi(S.today)+5)'));ok('รายปีบอกยอดกันต่อเดือน','เดือนละ 2,000' in a.inner_text('#r-x'));a.screenshot(path=O+'yr-sheet.png');a.click('[data-a=rsave]')
    a.click('[data-a=rec][data-v="new:mo"].btn2');a.fill('#r-n','ค่าไฟ');a.fill('#r-a','1200');a.fill('#r-d','31');a.select_option('#r-m',a.evaluate('String(mi(S.today))'));a.click('[data-a=rsave]');a.evaluate("document.querySelector('#toast').innerHTML=''");a.wait_for_timeout(150);a.screenshot(path=O+'bills.png',full_page=True)
    go(a,'home');ok('หน้าแรกมีแค่ปุ่มเดียว',a.locator('#main [data-a=bill]').count()==0 and 'เลยกำหนด 1' in a.inner_text('#ck'));a.evaluate("document.querySelector('#toast').innerHTML=''");a.wait_for_timeout(150);a.screenshot(path=O+'ck-home.png');a.click('#ck');a.wait_for_timeout(300);ok('กดแล้วเช็กลิสต์เด้งขึ้นมา',a.locator('.box [data-a=bill]').count()==2 and 'เหลือ 10,200' in a.inner_text('.box'));n0=a.evaluate('S.E.length');a.click('.box [data-a=bill]:has-text("ค่าไฟ")');a.fill('#b-v','1,350');a.wait_for_timeout(150);a.screenshot(path=O+'bill-sheet.png');a.click('[data-a=bok]')
    if a.evaluate('U.sheet?.k')=='over':a.evaluate("X.close();X.chk()")
    ok('ยืนยันแล้วจดตามยอดจริง',a.evaluate('S.E.length')==n0+1 and a.evaluate('S.E.at(-1).amt')==1350 and a.locator('.box .cb.on').count()==1);a.evaluate("document.querySelector('#toast').innerHTML=''");a.wait_for_timeout(150);a.screenshot(path=O+'check.png')
    a.click('.box [data-a=bill]');a.click('[data-a=rskip]');ok('ครบแล้วปิดเอง ปุ่มบอกว่าครบ',a.evaluate('U.sheet')is None and 'ครบแล้ว' in a.inner_text('#ck'));a.evaluate("X.undo()");a.click('#ck');a.click('.box [data-a=go]');ok('ไปหน้าจ่ายประจำได้',a.evaluate('[U.page,U.sheet]')==['bills',None]);go(a,'home')
    synced(a);d.evaluate('Sync.now()');d.wait_for_timeout(700);ok('เช็กลิสต์ตรงกันอีกเครื่อง',d.evaluate("[chk().un.length,chk().ok.length,P('insu',mi(S.today)+5),P('insu',mi(S.today)+6)]")==[1,1,2000,1000]);go(d,'bills');d.wait_for_timeout(150);d.screenshot(path=O+'bills-desk.png')
    a.evaluate("S.rec=[];S.E=S.E.filter(e=>!e.rec);save();U.sheet=null;render()");synced(a);d.evaluate('Sync.now()');d.wait_for_timeout(600)
    # รายการย่อยและย้ายหมวด: เพิ่มตอนจด ตั้งงบย่อย ย้าย และตรงกันอีกเครื่อง
    TC="document.querySelector('#toast').innerHTML=''";pf=a.evaluate("P('food',mi(S.today))");E0=a.evaluate("JSON.stringify([S.E,S.cats,S.plan])")
    a.evaluate("X.close();X.new('key')");key(a,'45');a.click('[data-a=ty][data-v=vary]');a.click('[data-a=dc][data-v=food]');a.click('[data-a=more]');a.click('[data-a=ns]');a.fill('#sn','ขนม');a.click('[data-a=snew]');ok('เพิ่มรายการย่อยตอนจดแล้วเลือกให้',a.locator('.sc [aria-pressed=true]').inner_text()=='ขนม');a.evaluate(TC);a.wait_for_timeout(150);a.screenshot(path=O+'sub-entry.png');a.click('.save');a.wait_for_timeout(200);a.evaluate('X.close()')
    ok('จดเข้ารายการย่อย',a.evaluate("[cn(S.E.at(-1)),S.E.at(-1).name]")==['อาหาร › ขนม','ขนม'])
    # ช่องชื่ออยู่หน้าแรกของแผ่น พิมพ์แล้วเลือกหมวดให้ เลือกเองแล้วไม่เปลี่ยนให้
    a.evaluate("X.new('key')");ok('ยอดเงินอยู่กึ่งกลางแผ่น',abs(a.evaluate("(()=>{const r=document.querySelector('#amt').getBoundingClientRect(),b=document.querySelector('.box').getBoundingClientRect();return r.x+r.width/2-b.x-b.width/2})()"))<2);ok('แป้นตัวเลขไม่ทับแถววันที่',a.evaluate("document.querySelector('.keys').getBoundingClientRect().top>=document.querySelector('.opt').getBoundingClientRect().bottom"));a.wait_for_timeout(250);a.screenshot(path=O+'name0.png');ok('เห็นช่องชื่อโดยไม่ต้องกดเปิด',a.locator('#d-name').is_visible());key(a,'25');a.click('#d-name');a.keyboard.type('ขนม');a.wait_for_timeout(100);ok('พิมพ์ชื่อแล้วเลือกหมวดและรายการย่อยให้ ช่องไม่หลุดโฟกัส',a.evaluate("[U.d.cat,subOf(U.d)?.name,document.activeElement.id]")==['food','ขนม','d-name']);a.evaluate(TC);a.screenshot(path=O+'name.png')
    a.click('[data-a=dc][data-v=shop]');a.fill('#d-name','กาแฟ');ok('เลือกหมวดเองแล้วไม่เปลี่ยนให้',a.evaluate('U.d.cat')=='shop');a.press('#d-name','Enter');a.click('.save');a.wait_for_timeout(200);ok('ชื่อที่พิมพ์ถูกบันทึก',a.evaluate("[S.E.at(-1).name,S.E.at(-1).cat]")==['กาแฟ','shop']);a.evaluate("X.del(S.E.at(-1).id)");a.evaluate("X.new('key')");a.wait_for_timeout(200);a.evaluate("document.querySelector('.save').scrollIntoView()");a.click('[data-a=dc][data-v=food]');ok('แผ่นจดพอดีจอ iPhone ไม่ต้องเลื่อน',a.evaluate("(()=>{const b=document.querySelector('.box');return b.scrollHeight<=b.clientHeight&&b.getBoundingClientRect().top>=0})()"));a.evaluate('X.close()')
    a.evaluate("X.go('budget');X.bp(0);X.bg('vary')");a.click('#main [data-a=cat][data-v=food]');a.click('.box [data-a=sub][data-v="food:"]');a.fill('#s-n','น้ำอัดลม');a.fill('#s-b','300');a.wait_for_timeout(150);a.screenshot(path=O+'sub-sheet.png');a.click('[data-a=subsave]');a.evaluate(TC);a.wait_for_timeout(150);a.screenshot(path=O+'sub-cat.png');ok('งบย่อยไม่ทำให้งบหมวดเพิ่มเมื่อยังไม่เกิน',a.evaluate("P('food',mi(S.today))")==max(pf,300));a.evaluate('X.close()');a.wait_for_timeout(150);a.screenshot(path=O+'sub-budget.png',full_page=True);ok('หน้างบแสดงรายการย่อย','น้ำอัดลม' in a.inner_text('.sb') and 'ขนม' in a.inner_text('.sb'))
    B0=a.evaluate("[budA(mi(S.today)),dayS(first(mi(S.today)),last(mi(S.today)))]");a.click('#main [data-a=cat][data-v=cafe]');a.click('.box [data-a=move]');a.select_option('#m-to','food');a.wait_for_timeout(150);a.screenshot(path=O+'move.png');ok('บอกผลก่อนย้าย','จะเป็นรายการย่อย' in a.inner_text('#m-x'));a.click('[data-a=mvok]');ok('ย้ายหมวดแล้วยอดรวมเท่าเดิม',a.evaluate("[budA(mi(S.today)),dayS(first(mi(S.today)),last(mi(S.today)))]")==B0 and a.evaluate("subs(cat('food')).length")==3)
    synced(a);d.evaluate('Sync.now()');d.wait_for_timeout(700);ok('รายการย่อยตรงกันอีกเครื่อง',d.evaluate("[subs(cat('food')).map(s=>[s.name,s.b||0]),P('food',mi(S.today)),spent('food',mi(S.today))]")==a.evaluate("[subs(cat('food')).map(s=>[s.name,s.b||0]),P('food',mi(S.today)),spent('food',mi(S.today))]"));go(d,'list');d.wait_for_timeout(150);d.screenshot(path=O+'sub-desk.png')
    a.evaluate("j=>{const v=JSON.parse(j);S.E=v[0];S.cats=v[1];S.plan=v[2];save();U.sheet=null;render()}",E0);synced(a);d.evaluate('Sync.now()');d.wait_for_timeout(600)
    # จดรับเงินที่โดนหัก + เครื่องที่เคยใช้เวอร์ชันเก่า
    a.evaluate(f"S.ip['i-free'].v[{m0}]=10000;S.ip['i-free'].tax[{m0}]=300;save()");a.evaluate("X.new('inc')");a.click('[data-a=dc][data-v=i-free]');a.click('[data-a=ded]');a.click('[data-a=dpl]');ok('ใช้ยอดหักตามแผน',a.inner_text('#amt') in('9700','9,700') and '10,000' in a.inner_text('#d-g'));a.wait_for_timeout(150);a.screenshot(path=O+'ded-phone.png')
    b0=a.evaluate("bal(acc(U.d.acct))");w0=a.evaluate("U.d.acct");a.click('.save');e=a.evaluate("S.E.filter(e=>e.t==='i').at(-1)");ok('เข้าบัญชีเท่ายอดหลังหัก',e['amt']==9700 and e['ded']=={'tax':300} and a.evaluate("S.E.filter(x=>x.dk).map(x=>[x.cat,x.amt,x.nb])")==[['d-tax',300,1]] and a.evaluate(f"S.E.filter(e=>e.t==='i').at(-1).nb||bal(acc('{w0}'))-({b0})") in(1,9700));synced(a)
    d.evaluate("Sync.now()");d.wait_for_timeout(600);ok('อีกเครื่องเห็นยอดหัก',d.evaluate("dedS(S.E.at(-1))||Math.max(...S.E.map(dedS))")==300)
    d.evaluate("(()=>{const k=Object.keys(localStorage).find(k=>/^jod-[0-9a-f]{8}-/.test(k)),x=JSON.parse(localStorage[k]);delete x.S.ip;delete x.D.v;x.S.E.forEach(e=>delete e.ded);window.onbeforeunload=null;sessionStorage.z=JSON.stringify([k,x])})()");d.evaluate("(()=>{const[k,x]=JSON.parse(sessionStorage.z);localStorage[k]=JSON.stringify(x);location.reload()})()");d.wait_for_selector('#main h1');d.wait_for_timeout(1500)
    ok('อัปเดตจากเวอร์ชันเก่าแล้วได้ครบ',d.evaluate(f"[incP({m0}+1),Math.max(...S.E.map(dedS))]")==[52000,300]);synced(d);a.evaluate("Sync.now()");a.wait_for_timeout(500);ok('ไม่ทับข้อมูลเดิม',a.evaluate(f"[incP({m0}+1),Math.max(...S.E.map(dedS))]")==[52000,300]);a.evaluate("X.del(S.E.find(e=>e.ded).id)");a.evaluate(f"S.ip['i-free'].v[{m0}]=0;S.ip['i-free'].tax[{m0}]=0;save()");synced(a);d.evaluate("U.pv='y'")
    # คนที่ 2
    c3=ctx(b,**ph);q=signup(c3,'pair@x.co','แพร',a.evaluate("JodApi.rpc('jod_signup_code',{make:true}).then(r=>r.code)"));go(a,'set')
    a.screenshot(path=O+'set.png',full_page=True)
    ok('คนที่ 2 ไม่เห็นข้อมูลของคนแรก',q.evaluate("S.E.length")==0 and q.evaluate("S.acc.length")==2)
    # ชื่อที่ผู้ใช้พิมพ์ต้องไม่รันเป็นโค้ด
    a.evaluate("X.close();add({id:'xss',t:'x',n:S.today,name:'<img src=x onerror=window.pwn=1>',cat:'hse',amt:1,acct:'cash'});save()");go(a,'home');a.wait_for_timeout(300);ok('ชื่อรายการแปลกๆ ไม่รันโค้ด',a.evaluate('window.pwn')is None and '<img' in main(a));a.evaluate("X.del('xss')")
    # โทเคนหมดอายุ
    urllib.request.urlopen(U+'/test/expire');a.evaluate("X.close();add({t:'x',n:S.today,name:'หลังโทเคนหมด',cat:'food',amt:7,acct:'cash'});save()");synced(a);ok('ต่ออายุล็อกอินเอง',a.evaluate("!!JodApi.session"))
    # สำรอง กู้คืน
    B=a.evaluate("JSON.stringify({jod:1,rows:Object.fromEntries(Sync.rows())})");open('/tmp/bk.json','w').write(B);n=a.evaluate("S.E.length")
    a.evaluate("S.E=[];save()");synced(a);a.on('dialog',lambda x:x.accept());go(a,'set');a.set_input_files('#bkf','/tmp/bk.json');a.wait_for_timeout(500);synced(a);ok('กู้คืนจากไฟล์',a.evaluate("S.E.length")==n)
    d.evaluate('Sync.now()');d.wait_for_timeout(600);ok('เครื่องอื่นได้ข้อมูลที่กู้คืน',d.evaluate("S.E.length")==n)
    # ลิงก์ Siri
    a.goto(U+'/?say=%E0%B8%82%E0%B9%89%E0%B8%B2%E0%B8%A7%2055%20%E0%B9%80%E0%B8%87%E0%B8%B4%E0%B8%99%E0%B8%AA%E0%B8%94');a.wait_for_selector('#say');ok('ลิงก์ Siri เติมให้ รอกดบันทึก',a.input_value('#say')=='ข้าว 55 เงินสด' and a.evaluate('U.d.amt')==55 and a.evaluate("U.d.acct")=='cash' and '?' not in a.url)
    a.evaluate('X.close()')
    # ยืนยันตัวด้วยรหัสผ่านเมื่อไม่มี Face ID
    go(a,'acct');a.click('[data-a=face]');a.wait_for_selector('#pw');a.fill('#pw [type=password]','longpass99');a.click('#pw .btn');a.wait_for_timeout(400);ok('ยืนยันแล้วเห็นยอด','กสิกร' in main(a))
    # ทุกหน้าไม่ล้นจอ
    for p,n in((a,'มือถือ'),(d,'คอม')):
        for v in('home','list','bills','budget','acct','worth','set','plan'):
            if n=='มือถือ' and v=='plan':continue
            go(p,v);w=p.evaluate("[...document.querySelectorAll('#main>*')].some(e=>e.getBoundingClientRect().right>innerWidth+1&&!e.classList.contains('pills'))")
            if w:ok(f'{n} {v} ไม่ล้น',False)
    go(a,'list');a.wait_for_timeout(200);a.screenshot(path=O+'list.png');a.click('.plus');a.wait_for_timeout(200);a.screenshot(path=O+'entry.png')
    # ปลายเดือน: เปลี่ยนวันที่ไปต้นเดือนถัดไป แล้วเสนอย้ายเงินเหลือ
    d.clock.install();d.clock.set_fixed_time('2027-01-01T09:00:00+07:00');d.evaluate('tick()');go(d,'home');d.wait_for_timeout(200)
    ok('ขึ้นเดือนใหม่เห็นสรุปเดือนก่อน',d.locator('[data-a=sumok]').count()==1);d.click('[data-a=sumok]');ok('รับทราบแล้วหาย',d.locator('[data-a=sumok]').count()==0)
    ok('ข้ามเดือนแล้วเสนอย้ายเงินเหลือ','จะ' in main(d) or 'ย้ายไปเงินฉุกเฉิน' in main(d));L=d.evaluate('Math.floor(sumM(0).left)');d.click('[data-a=sweep][data-v=efund]');d.click('[data-a=kok]');d.evaluate('U.sheet')and d.click('[data-a=kok]');lf=d.evaluate('[sumM(0).left,U.sheet&&U.sheet.k]');ok('ย้ายแล้วเงินเหลือเป็น 0',L>0 and abs(lf[0])<1,[L,lf])
    # ออกจากระบบ
    a.evaluate('X.close();X.out()');a.wait_for_selector('form');ok('ออกแล้วไม่เหลือข้อมูลในเครื่อง',a.evaluate("Object.keys(localStorage).filter(k=>/^jod-[0-9a-f]{8}-|auth/.test(k)).length")==0)
    for p,n in((a,'a'),(d,'d'),(q,'q')):ok('ไม่มี error '+n+' '+str(p.errs[:3]),not p.errs)
print('FAILS',fails);sys.exit(bool(fails))
