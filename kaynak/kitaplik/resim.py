"""Kitap kapağı ve sırt resimleri: python3 kaynak/kitaplik/resim.py  ->  kitaplik/k/<konu>.webp, kitaplik/s/<konu>.webp
Yeni konu eklenirse (kaynak/soru-bankasi/konular) yeniden çalıştır ve kitaplik/ klasörünü main'e gönder. simgeler.py'ye simgesini de ekle."""
import base64,glob,io,os,re,runpy,sys
from PIL import Image
from playwright.sync_api import sync_playwright
B=os.path.dirname(os.path.abspath(__file__)); KOK=os.path.dirname(os.path.dirname(B)); sys.path[:0]=[B,KOK+'/kaynak/soru-bankasi']
from simgeler import simge
RENK=[('#2F52E0','#1530A8'),('#17A2A8','#0B6F78'),('#FF8A2A','#D95F00'),('#8B5CD6','#5B33A6'),('#E5484D','#A8262B'),('#2FA05A','#176B3A'),('#3E8EDE','#1D5DA8'),('#E2579A','#A92C6C'),('#F2A91E','#C27800'),('#5F6E8C','#374260')]
l=[]
for f in glob.glob(KOK+'/kaynak/soru-bankasi/konular/*.py'):
    c=runpy.run_path(f); t,n=re.match(r'(.*): (\d+) soru',c['KART'][0]).groups()
    l.append((c['SINIF'],c.get('SIRA',0),[int(x) for x in c['KONU'].split('.')],os.path.basename(f)[:-3],t,n))
l.sort(); css=open(B+'/cilt.css',encoding='utf-8').read()
def buyuk(x): return x.replace('i','İ').replace('ı','I').upper()
def kaydet(b,yol):
    os.makedirs(os.path.dirname(yol),exist_ok=True); Image.open(io.BytesIO(b)).save(yol,'WEBP',quality=86,method=6)
with sync_playwright() as p:
    br=p.chromium.launch(); g=br.new_page(viewport={'width':300,'height':300},device_scale_factor=3)
    g.set_content(f'<!doctype html><meta charset="utf-8"><style>{css} html,body{{background:transparent!important;margin:0}} #c *{{animation:none!important;transition:none!important}}</style><div id="c"></div>')
    def cek(h,w,hh):
        g.evaluate("x=>document.getElementById('c').innerHTML=x",h); g.wait_for_timeout(30)
        g.evaluate("""()=>{const a=document.querySelector('#c .kb-ad');if(a){let f=10.5;while(a.scrollWidth>a.clientWidth&&f>7){f-=.25;a.style.fontSize=f+'px'}}const b=document.querySelector('#c .ks b');if(b){let f=9.5;b.style.height='126px';b.style.marginTop='3px';while((b.scrollHeight>b.clientHeight||b.scrollWidth>b.clientWidth)&&f>7){f-=.25;b.style.fontSize=f+'px'}}}""")
        return g.screenshot(clip={'x':0,'y':0,'width':w,'height':hh},omit_background=True)
    sira={}
    for sn,_,_,ad,t,n in l:
        i=sira.get(sn,0); sira[sn]=i+1; r=RENK[i%len(RENK)]; st=f'--c1:{r[0]};--c2:{r[1]}'
        sv=f'<svg class="kb-lo" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{simge(ad)}</svg>'
        kaydet(cek(f'<div class="kt-raf" style="display:block;margin:0;padding:0;background:none;box-shadow:none;border:0;overflow:visible;border-radius:0;position:absolute;left:4px;top:4px;width:96px;height:144px"><div class="kt-bk" style="{st};display:block;width:96px;height:144px;max-width:none"><span class="kb-kap"><i class="kb-cilt"></i><span class="kb-ic">{sv}<b class="kb-ad" lang="tr">{buyuk(t)}</b><small>{n} SORU</small></span></span></div></div>',108,156),f'{KOK}/kitaplik/k/{ad}.webp')
        sv2=sv.replace('class="kb-lo" ','').replace('stroke-width="2.1"','stroke-width="2.6"')
        kaydet(cek(f'<div class="ks-dolap" style="display:block;margin:0;padding:0;background:none;box-shadow:none;position:absolute;left:5px;top:5px;width:34px;height:178px"><span class="ks" style="{st};height:178px;width:34px;max-width:none;box-shadow:2px 3px 5px rgba(0,0,0,.45)"><b lang="tr">{t}</b>{sv2}</span></div>',46,190),f'{KOK}/kitaplik/s/{ad}.webp')
    br.close()
print(len(l),'konu')
