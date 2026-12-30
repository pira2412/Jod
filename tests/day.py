# ล็อกวันที่ในเบราว์เซอร์ ผลเทสต์จึงไม่ขึ้นกับวันที่รัน ลองวันอื่นได้ด้วย DAY=2027-01-01
import os
def ctx(b,day=None,**k):
    c=b.new_context(**k);d=day or os.environ.get('DAY','2026-12-30')
    c.add_init_script("(()=>{const R=Date,o=R.parse('"+d+"T10:00:00+07:00')-R.now();window.Date=class extends R{constructor(...a){a.length?super(...a):super(R.now()+o)}static now(){return R.now()+o}}})()")
    return c
