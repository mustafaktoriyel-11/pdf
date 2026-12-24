import sys,re,json
from playwright.sync_api import sync_playwright
from PIL import Image
K='/home/claude/chk-pdf/'; th=open(K+'kaynak/soru-bankasi/tema.css').read(); D='/tmp/dn/'
def kab(f,t,g=0):
    h=open(K+f).read(); h=re.sub(r'<div class="mf-pdf" data-pdf="([^"]*)"></div>',r'<div style="border:1.5px dashed #9AA3C7;border-radius:16px;padding:16px;margin:0 0 20px">PDF kartı burada çıkacak<br>(Göz at / İndir)</div>',h)
    y=f'{D}t{g}.html'; open(y,'w').write(f"<!doctype html><html class='mf-sayfa-item{' mf-gece' if g else ''}'><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><style>{th}</style><body class='mf-ic'><main class='mf-ana'><div class='mf-ana-ic'><div class='section'><div class='widget Blog'><article class='mf-yazi'><h1>{t}</h1><div class='mf-govde'>{h}</div></article></div></div></div></main>"); return 'file://'+y
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in (1,2,3):
        A=json.load(open(f'{K}kaynak/denemeler/ayt-matematik-deneme-{n}.json'))['cevap_anahtari']; T=f'AYT Matematik Denemesi {n}: PDF, Optik Form ve Çözümler'
        for w in (320,360,412):
            c=b.new_context(viewport={'width':w,'height':800},has_touch=True,is_mobile=True); x=c.new_page(); e=[]; x.on('pageerror',lambda m:e.append(str(m))); x.goto(kab(f'blogger/yazilar/ayt-matematik-denemesi-{n}.html',T))
            if w==360 and n==1: x.screenshot(path=D+'s1.png',full_page=True)
            bek=[0,0,0]
            for i in range(40):
                r=x.locator('.mfd-s').nth(i%10)
                if i%10==0 and i: x.locator('.mfd-b').first.tap()
                if i in(4,33): bek[2]+=1
                elif i in(8,21,25,30,38): r.locator('button').nth(('ABCDE'.index(A[i])+1)%5).tap(); bek[1]+=1
                else: r.locator('button').nth('ABCDE'.index(A[i])).tap(); bek[0]+=1
                if w==360 and n==1 and i==6: x.locator('.mfd-kart').screenshot(path=D+'s2.png')
            x.locator('.mfd-b').first.tap(); assert '2 soru boş' in x.inner_text('.mfd-u'); x.locator('.mfd-b').first.tap()
            s=x.inner_text('.mfd-ay'); net=x.inner_text('.mfd-net'); assert s==f'{bek[0]} doğru, {bek[1]} yanlış, {bek[2]} boş',s; assert net.startswith('31,75'),net
            if w==360 and n==1: x.locator('.mfd-kart').screenshot(path=D+'s3.png')
            x.reload(); assert x.inner_text('.mfd-ay')==s
            x.locator('.mfd-r a[href="#cozum-39"]').tap(); x.wait_for_timeout(100); top=x.evaluate("document.getElementById('cozum-39').getBoundingClientRect().top|0"); assert x.locator('#cozum-39').is_visible() 
            if w==360 and n==1: x.screenshot(path=D+'s4.png')
            x.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            print(n,w,'genişlik',x.evaluate('document.documentElement.scrollWidth'),'çözüm konumu',top,'kayan çözüm',x.evaluate("[...document.querySelectorAll('.mfd-c>div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.parentNode.id)"),e)
            x.locator('.iki').tap(); x.wait_for_timeout(80); v=x.locator('.mfd-alt .mfd-u').inner_text(); assert v.startswith('0 / 40'),v
    x=b.new_page(viewport={'width':384,'height':800}); x.goto(kab('blogger/yazilar/ayt-matematik-denemesi-2.html','Gece',1)); x.locator('.mfd-s button').nth(3).click(); x.screenshot(path=D+'s5.png',full_page=True)
    x=b.new_page(viewport={'width':384,'height':800}); x.goto(kab('blogger/sayfalar/ayt-matematik-denemeleri.html','AYT Matematik Denemeleri: PDF, Optik Form ve Çözümler')); x.screenshot(path=D+'s6.png',full_page=True)
im=[Image.open(f'{D}s{i}.png').convert('RGB') for i in range(1,7)]; H=max(i.height for i in im); c=Image.new('RGB',(sum(i.width+10 for i in im),H),'gray'); q=0
for i in im: c.paste(i,(q,0)); q+=i.width+10
c.save(D+'hep.png'); print(c.size)
