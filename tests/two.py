# สองเครื่องจดและแก้พร้อมกันตอนไม่มีเน็ต แล้วซิงก์: ข้อมูลต้องตรงกัน และไม่มีรายการที่บัญชีหาย
import os,re,sys
from day import ctx
from playwright.sync_api import sync_playwright as P
U='http://localhost:8123';SEED=re.search(r"SEED=r'''(.*?)'''",open(os.path.join(os.path.dirname(__file__),'pots.py')).read(),re.S)[1];bad=[]
OP=r'''([seed,n])=>{let r=seed*7919;const R=k=>{r=(r*1103515245+12345)%2147483648;return Math.floor(r/65536)%k},q=s=>document.querySelector(s),L=[];
const D=(o)=>{U.d=blank(o);U.d.s=String(o.amt||'');U.sheet={k:'entry',mode:'key'};render()};
for(let i=0;i<n;i++){U.sheet=null;U.undo=null;const C=pots().filter(alv),c=C[R(C.length)],amt=100*(1+R(30)),o=R(15);
try{if(o<2){L.push('เก็บ '+c.id+amt);X.kin(c.id);q('#k-v').value=String(amt);const z=S.E.length;X.kok();if(S.E.length===z)X.kok()}
if(o===2){L.push('ใช้ '+c.id+amt);D({t:'x',cat:'fun',amt,acct:'kb',pot:c.id});X.ok()}
if(o===3){const e=S.E[R(S.E.length)];L.push('ลบ '+e.id.slice(0,6));X.del(e.id);if(U.sheet?.k==='neg')X.del(e.id)}
if(o===4){const e=S.E.filter(e=>!e.link&&e.t==='x')[R(8)];if(e){L.push('แก้ '+e.id.slice(0,6)+amt);X.edit(e.id);if(U.sheet){U.d.amt=amt;X.ok();if(U.sheet?.sure)X.ok()}}}
if(o===5){L.push('บช');S.acc.push({id:'n'+seed+'_'+i,k:'bank',name:'ใหม่'+seed,r:'use',base:1,chk:S.today});save();}
if(o===6){const a=AL().filter(a=>a.id.startsWith('n'))[0];if(a){L.push('ลบบช '+a.id);X.adel(a.id);if(U.sheet?.k==='aout')X.aout('')}}
if(o===7){const a=AL().filter(a=>a.id.startsWith('n'))[0];if(a){L.push('จ่าย '+a.id);D({t:'x',cat:'food',amt:5,acct:a.id});X.ok()}}
if(o===8){const x=chk().un[0];if(x){L.push('บิล '+x.r.id);X.bill(x.r.id+':'+x.m);X.bok()}}
if(o===9){L.push('งบ');S.plan.food=S.plan.food.map(()=>amt);save()}
if(o===10){const p=acc('kb'),G=Object.keys(RN).filter(r=>r!=='inv'&&!grpR(p).includes(r));if(G.length){L.push('แยกบช '+G[0]+amt);X.part('kb');q('#p-r').value=G[0];q('#p-v').value=String(Math.min(amt,Math.floor(partM(p))));X.psave()}}
if(o===11){const p=acc('kb');L.push('ปรับยอด '+amt);X.acc('kb');q('#a-b').value=String(grpB(p)+amt-1500);X.asave()}
if(o===12){const k=kids(acc('kb'))[0];if(k){L.push('รวมกลับ '+k.id);X.acc(k.id);X.adel(k.id)}}
if(o===13){const k='x'+seed+'q'+i,s=Object.keys(S.ip)[0];L.push('หักเอง '+k);S.cats.push({id:'d-'+k,g:R(2)?'inv':'need',name:'หัก'+k,ico:'scissors',col:'#8a8370',dk:k});S.plan['d-'+k]=Array(NM_).fill(0);if(s){const q=ipO(s);q[k]=q[k].map(()=>amt)}save()}
if(o===14){L.push('ประจำแปรผัน '+amt);S.rec.push({id:'v'+seed+'q'+i,name:'สมาชิก'+seed+i,amt,day:1+R(28),every:1,next:mi(S.today),from:mi(S.today),cat:'fun',acct:'kb',done:[]});linkSub(S.rec.at(-1));save()}}catch(e){L.push('THROW '+e.message)}}
U.sheet=null;render();return L}'''
R="[...Sync.rows()].filter(([k])=>k!=='nw').map(([k,v])=>k+canon(v)).sort()"
CK="(()=>{const o=[];for(const g of['sav','res']){const d=rnd(sum(gA(g),a=>bal(a))-sum(pots().filter(x=>x.g===g),potB));if(Math.abs(d)>.01)o.push(g+d)}for(const c of pots()){if(potB(c)<-.01)o.push('neg '+c.id+potB(c));if(wdR(c)<-.01)o.push('wd '+c.id+wdR(c))}for(const e of S.E){if(e.acct&&!acc(e.acct))o.push('noacc '+e.name);if(e.link&&!S.E.some(x=>x.id===e.link))o.push('orphan '+e.name+e.amt)}for(const p of Object.keys(V)){U.page=p;try{render()}catch(x){o.push('render '+p+x.message)}}U.page='home';render();return o})()"
with P() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    def page():
        p=ctx(b,viewport={'width':402,'height':874},timezone_id='Asia/Bangkok',service_workers='block').new_page();p.on('pageerror',lambda e:bad.append(str(e)));p.goto(U);return p
    a=page();a.click('[data-m=up]');a.fill('[name=name]','m');a.fill('[name=email]','two@x.co');a.fill('[name=pw]','longpass99');a.click('form .btn');a.wait_for_selector('#main h1');a.wait_for_timeout(900);a.evaluate(SEED);a.wait_for_timeout(900)
    n=page();n.fill('[name=email]','two@x.co');n.fill('[name=pw]','longpass99');n.click('form .btn');n.wait_for_selector('#main h1');n.evaluate("U.open=Infinity")
    for s in range(1,int(os.environ.get('TWO','20'))+1):
        for p in(a,n):p.context.set_offline(True)
        la=a.evaluate(OP,[s*2,5]);ln=n.evaluate(OP,[s*2+1,5])
        for p in(a,n):p.context.set_offline(False)
        for _ in range(3):
            for p in(a,n):p.evaluate('Sync.now()');p.wait_for_timeout(120)
        ra,rn=a.evaluate(R),n.evaluate(R);ck=a.evaluate(CK)
        if ra!=rn or ck or any('THROW' in x for x in la+ln):
            bad.append(s);print('FAIL รอบ',s,'ตรงกัน',ra==rn,ck,la,ln,[x[:150] for x in set(ra)^set(rn)][:4])
        else:print('OK   ซิงก์รอบ',s)
print('FAILS',bad);sys.exit(bool(bad))
