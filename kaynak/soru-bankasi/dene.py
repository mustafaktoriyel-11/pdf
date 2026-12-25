"""python3 dene.py <ad>  -> bütün soruları telefonda çözer, taşma arar, /tmp/dene/ altına görüntü koyar."""
import sys,re,os
from ortak import *
from playwright.sync_api import sync_playwright
from PIL import Image
ad=sys.argv[1]; c=ayar(ad); f=sys.argv[2] if len(sys.argv)>2 else f"{KOK}/{c['DOSYA']}"; h=open(f,encoding='utf-8').read(); D=os.environ.get('DENE','/tmp/dene'); os.makedirs(D,exist_ok=True); th=open(f'{K}/tema.css',encoding='utf-8').read()
if c['SINIF']<9: th+=':root{--turuncu:#0E93A8;--zemin:#ECF6F8;--kart:#F9FEFF;--kenar:#C4E3E8;--mavi-z:#E4F4F7;--cubuk:#D3EAEE;--metin:#10343B;--metin2:#476970;--baslik:#00525F;--link:#007A91}'
def kab(g): 
    y=f'{D}/t{g}.html'; open(y,'w',encoding='utf-8').write(f"<!doctype html><html class='mf-sayfa-item{' mf-gece' if g else ''}'><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><style>{th}</style><body class='mf-ic'><main class='mf-ana'><div class='mf-ana-ic'><div class='section'><div class='widget Blog'><article class='mf-yazi'><h1>{c['BASLIK']}</h1><div class='mf-govde'>{h}</div></article></div></div></div></main>"); return 'file://'+y
with sync_playwright() as p:
    b=p.chromium.launch(); kotu=0
    for w in (320,360,412):
        x=b.new_context(viewport={'width':w,'height':800},has_touch=True,is_mobile=True).new_page(); e=[]; x.on('pageerror',lambda m:e.append(str(m))); x.goto(kab(0))
        if w==360:
            for t,(z,l) in enumerate(c['T']):
                for i in l:
                    q=x.locator('.mfs-q.acik'); assert q.get_attribute('id')=='s'+i,i; q.locator('.mfs-b').nth(c['Q'][i]['c']).tap(); assert q.locator('.mfs-d').inner_text()=='Doğru!',i
                    assert q.locator('.mfs-c').text_content().strip().endswith('Cevap: '+'ABCDE'[c['Q'][i]['c']]),i; x.locator('[data-is=ileri]').tap()
                assert x.inner_text('.mfs-p').replace('\n','')==f'{len(l)} / {len(l)}'
                if t+1<len(c['T']): x.get_by_text(f'Test {t+2}’').tap()
        x.locator('.mfs-l button').tap(); x.evaluate("document.querySelectorAll('.mfs-c').forEach(d=>d.open=true)")
        tas=x.evaluate("[...document.querySelectorAll('.mfs-s,.mfs-b,.mfs-c div,.mfs-f,.mfs-t')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.closest('section').id+' '+e.className)")
        g=x.evaluate('document.documentElement.scrollWidth'); print(w,'genişlik',g,'taşan',tas,'hata',e); kotu+=g>w or bool(tas and w>320) or bool(e)
    def sayfa(g,ad2):
        x=b.new_page(viewport={'width':384,'height':800}); x.goto(kab(g)); x.click('.mfs-l button'); x.evaluate("document.querySelectorAll('.mfs-c').forEach(d=>d.open=true)")
        k=[]; 
        for i,(z,l) in enumerate(c['T']):
            im=[]
            for s in l: x.locator('#s'+s).screenshot(path=f'{D}/_.png'); im.append(Image.open(f'{D}/_.png').convert('RGB'))
            W=im[0].width+8; sut=[[],[],[],[]]; 
            for m in im: min(sut,key=lambda s:sum(a.height+8 for a in s)).append(m)
            T=Image.new('RGB',(W*4,max(sum(a.height+8 for a in s) for s in sut)),'gray')
            for j,s in enumerate(sut):
                yy=0
                for a in s: T.paste(a,(j*W,yy)); yy+=a.height+8
            T.save(f'{D}/{ad}-{ad2}{i+1}.png')
            if g: break
    sayfa(0,'test'); sayfa(1,'gece')
    x=b.new_page(viewport={'width':384,'height':800}); x.goto(kab(0)); x.click('.mfs-oz summary'); x.screenshot(path=f'{D}/{ad}-ust.png')
print('SORUN VAR' if kotu else 'TAMAM','| görüntüler:',f'{D}/{ad}-test1..{len(c["T"])}.png, -gece1.png, -ust.png'); sys.exit(bool(kotu))
