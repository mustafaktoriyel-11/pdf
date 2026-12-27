import {kalemKur} from './kalem.js?v=241224d';
const $=id=>document.getElementById(id);
const qs=new URLSearchParams(location.search);
const ID=qs.get('d')||'';
const GOM=qs.get('gom')==='1';
// PDF sayfasının rengi sitenin gece modundan bağımsızdır: hep açık başlar, koyu seçilirse hatırlanır.
(function(){
  const h=document.documentElement,b=$('renk');if(!b)return; // önbellekteki eski sayfa
  function yaz(){const k=h.classList.contains('pdf-koyu'),t=k?'Açık renge dön':'Koyu renk yap';b.setAttribute('aria-pressed',k);b.setAttribute('aria-label',t);b.title=t;b.querySelector('.ar-et').textContent=t;}
  b.addEventListener('click',()=>{const k=h.classList.toggle('pdf-koyu');try{k?localStorage.setItem('mf-pdf-renk','koyu'):localStorage.removeItem('mf-pdf-renk');}catch(e){}yaz();});
  yaz();
})();
if(GOM)addEventListener('message',e=>{const d=e.data;if(d&&d.mfPdf==='tema')document.documentElement.classList.toggle('mf-gece',!!d.gece);});
if(GOM){document.documentElement.classList.add('gom');$('yeni').hidden=false;
  const u=new URL(location.href);u.searchParams.delete('gom');$('yeni').href=u.href;}
if(window.parent===window&&GOM)$('yeni').hidden=true;

const ADIM=.25,ZMIN=.5,ZMAX=3;
let kalem=null,simdiki=0;
let zoom=1,pdf=null,sayfalar=[],obs=null,aktif=new Map(),kayit=null,gorevler=new Map(),ilkCizildi=false;

function hataGoster(baslik,metin,dugmeler){
  $('sayfalar').hidden=true;$('say').textContent='';{const y=$('yuk');if(y)y.remove();}
  const h=$('hata');h.hidden=false;h.innerHTML='';
  const b=document.createElement('h2');b.textContent=baslik;h.appendChild(b);
  const p=document.createElement('p');p.textContent=metin;h.appendChild(p);
  (dugmeler||[]).forEach(d=>{const a=document.createElement('a');a.className='dgm dgm-d';a.href=d.href;a.textContent=d.ad;if(d.indir)a.setAttribute('download','');h.appendChild(a);});
  postYukseklik(true);
}
function yukEkle(m){
  const k=$('sayfalar');k.classList.add('ilk');
  const y=document.createElement('div');y.className='gor-yuk';y.id='yuk';
  y.setAttribute('role','progressbar');y.setAttribute('aria-label','PDF yükleniyor');y.setAttribute('aria-valuemin','0');y.setAttribute('aria-valuemax','100');
  y.style.width=tabanGenislik()+'px';
  if(m.kapak||ID){const im=new Image();im.alt='';im.decoding='async';im.src='../'+(m.kapak||('kapak/'+m.id+'.webp'));im.addEventListener('error',()=>im.remove());y.appendChild(im);}
  const o=document.createElement('div');o.className='yuk-orta';
  const t=document.createElement('p');t.className='yuk-yazi';t.id='yukYazi';t.textContent='Yükleniyor… %0';
  const c=document.createElement('div');c.className='yuk-cubuk';c.appendChild(document.createElement('i'));
  o.appendChild(t);o.appendChild(c);y.appendChild(o);k.appendChild(y);
}
function yukIlerle(loaded,total,tahmin){
  const y=$('yuk');if(!y||y.classList.contains('ustte'))return;
  const t=total||tahmin;
  if(!t){y.classList.add('belirsiz');return;}
  y.classList.remove('belirsiz');
  const n=Math.max(0,Math.min(99,Math.floor(loaded/t*100)));
  $('yukYazi').textContent='Yükleniyor… %'+n;
  y.setAttribute('aria-valuenow',n);
  y.querySelector('.yuk-cubuk i').style.transform='scaleX('+(n/100)+')';
}
function yukKaldir(){
  const y=$('yuk');$('sayfalar').classList.remove('ilk');if(!y)return;
  const bitir=()=>{y.remove();};
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){bitir();return;}
  y.classList.add('git');setTimeout(bitir,600);
}
function katalogHref(){return GOM?'https://pdf.mustafaktoriyel.com/':'../';}

function postYukseklik(sabit){
  if(!GOM||window.parent===window)return;
  const ust=$('ar').offsetHeight;
  const h=sabit?ust+160:ust+sayfalar.reduce((t,s)=>t+s.el.offsetHeight+12,0)+24;
  try{parent.postMessage({mfPdf:'yukseklik',id:ID,h:Math.ceil(h)},'*');}catch(e){}
}

async function basla(){
  let liste;
  try{const r=await fetch('../liste.json');if(!r.ok)throw 0;liste=await r.json();}
  catch(e){hataGoster('Liste yüklenemedi','Bağlantını kontrol edip sayfayı yenile.',[{ad:'PDF kataloğu',href:katalogHref()}]);return;}
  const m=(liste.pdfler||[]).find(p=>p.id===ID||(p.takma||[]).includes(ID));
  if(!m){hataGoster('PDF bulunamadı','Aradığın PDF listede yok ya da bağlantı hatalı.',[{ad:'PDF kataloğuna dön',href:katalogHref()}]);document.title='PDF bulunamadı | MustaFaktoriyel';return;}
  const url=new URL('../'+m.dosya,location.href).href;
  document.title=m.baslik+' | MustaFaktoriyel';
  if(m.sinav==='Meraklısına'){document.documentElement.classList.add('mf-mm');const g=$('geri');if(g)g.href='../?s='+encodeURIComponent(m.sinav);}
  if(m.sinav==='LGS'||/^[5-8]\. Sınıf$/.test(m.sinav)){document.documentElement.classList.add('mf-lgs');const g=$('geri');if(g)g.href='../?s='+encodeURIComponent(m.sinav);}
  $('baslik').textContent=m.baslik;
  const ind=$('indir');ind.href=url;ind.setAttribute('download',m.id+'.pdf');
  /* Yazdır: yalnız fare/dokunmatik olmayan cihazlarda (telefon tarayıcıları sayfa içinden PDF yazdıramıyor). */
  if(matchMedia('(pointer:fine)').matches){
    const yz=$('yazdir');yz.hidden=false;yz.disabled=false;
    yz.addEventListener('click',()=>{
      if(yz.getAttribute('aria-busy'))return;yz.setAttribute('aria-busy','true');
      setTimeout(()=>yz.removeAttribute('aria-busy'),8000);
      const f=document.createElement('iframe');f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';
      f.onload=()=>{setTimeout(()=>{try{f.contentWindow.focus();f.contentWindow.print();}catch(e){open(url,'_blank');}yz.removeAttribute('aria-busy');setTimeout(()=>f.remove(),60000);},300);};
      f.src=url;document.body.appendChild(f);
    });
  }
  if(m.bolumler&&m.bolumler.length&&!GOM){
    const ul=$('bolListe');m.bolumler.forEach(b=>{const li=document.createElement('li');li.textContent=b;ul.appendChild(li);});$('bol').hidden=false;
  }
  const il=m.ilgili&&(liste.pdfler||[]).find(p=>p.id===m.ilgili);
  if(il&&!GOM){
    const d=document.createElement('div');d.className='ilgili';const a=document.createElement('a');
    a.href='?d='+encodeURIComponent(il.id);a.textContent=(il.tur==='Konu özeti'?'Konu özetine geç':'Testine geç')+' →';
    d.appendChild(a);$('bol').insertAdjacentElement('afterend',d);
  }
  yukEkle(m);
  $('paylas').disabled=false;
  $('paylas').addEventListener('click',()=>paylas(m));
  try{
    const lib=await import(new URL('../lib/pdfjs.min.mjs',location.href).href);
    lib.GlobalWorkerOptions.workerSrc=new URL('../lib/pdfjs.worker.min.mjs',location.href).href;
    const gorev=lib.getDocument({url});
    gorev.onProgress=p=>yukIlerle(p.loaded,p.total,(m.boyut_kb||0)*1024);
    pdf=await gorev.promise;
    const y0=$('yuk');if(y0){y0.classList.add('ustte');y0.classList.remove('belirsiz');y0.removeAttribute('aria-valuenow');$('yukYazi').textContent='Sayfalar hazırlanıyor…';y0.querySelector('.yuk-cubuk i').style.transform='scaleX(1)';}
    // tüm sayfaların oranını önceden al: yükseklik baştan kesin bilinsin
    const ps=await Promise.all(Array.from({length:pdf.numPages},(_,i)=>pdf.getPage(i+1)));
    const kap=$('sayfalar');
    sayfalar=ps.map((pg,i)=>{
      const v=pg.getViewport({scale:1});
      const el=document.createElement('div');el.className='gor-s yuk';el.setAttribute('role','img');
      el.setAttribute('aria-label',m.baslik+', sayfa '+(i+1));el.dataset.i=i;kap.appendChild(el);
      return {el,pg,oran:v.height/v.width,w:0,cizilen:0};
    });
    ['eksi','arti','sigdir'].forEach(k=>$(k).disabled=false);
    boyutla();
    obs=new IntersectionObserver(es=>{es.forEach(e=>{const s=sayfalar[+e.target.dataset.i];if(e.isIntersecting){aktif.set(s,1);ciz(s);}else{aktif.delete(s);}});},{root:$('kap'),rootMargin:'100% 0px'});
    sayfalar.forEach(s=>obs.observe(s.el));
    guncelleSayi();
    if(GOM&&$('ciz')&&window.PointerEvent&&window.indexedDB){ // yazının içinde: tam sayfada kalemle aç
      const b=$('ciz');b.hidden=false;b.removeAttribute('aria-pressed');b.setAttribute('aria-label','Üzerine yaz (tam ekranda açılır)');b.title='Üzerine yaz';b.querySelector('.ar-et').textContent='Üzerine yaz';
      b.addEventListener('click',()=>{window.open(new URL('?d='+encodeURIComponent(m.id)+'&ciz=1&yazi=1',location.href).href,'_top');});
    }
    if(!GOM&&window.PointerEvent&&window.indexedDB){
      kalem=kalemKur({id:m.id,kap:$('kap'),sayfalar,olay:{sayfa:()=>simdiki}});
      const b=$('ciz');if(b){b.hidden=false;const yz=()=>{const a=kalem.acikMi();b.setAttribute('aria-pressed',a);b.setAttribute('aria-label',a?'Çizimi bitir':'Üzerine yaz');b.title=a?'Çizimi bitir':'Üzerine yaz';b.querySelector('.ar-et').textContent=a?'Bitir':'Üzerine yaz';};
        b.addEventListener('click',()=>{kalem.ayarla(!kalem.acikMi());yz();});if(qs.get('ciz')==='1')kalem.ayarla(true);yz();}
      if(m.tur==='Deneme'&&m.yazi){const d=document.createElement('div');d.className='bitir';d.innerHTML='<p>Denemeyi bitirdin mi?</p>';const a=document.createElement('a');a.className='dgm dgm-d';a.href='https://www.mustafaktoriyel.com'+m.yazi+'#optik';a.textContent='Cevaplarını işaretle, netini gör';d.appendChild(a);kap.appendChild(d);}
    }
  }catch(e){
    console.warn(e);
    hataGoster('PDF açılamadı','Dosya tarayıcıda gösterilemedi. Doğrudan indirip açabilirsin.',[{ad:'PDF\'i indir',href:url,indir:true},{ad:'PDF kataloğu',href:katalogHref()}]);
  }
}

function tabanGenislik(){const k=$('kap');const cs=getComputedStyle(k);const w=k.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);return Math.max(160,Math.min(w,GOM?900:960));}
function boyutla(){
  const w=Math.round(tabanGenislik()*zoom);
  sayfalar.forEach(s=>{s.w=w;s.el.style.width=w+'px';s.el.style.height=Math.round(w*s.oran)+'px';});
  const yk=$('yuk');if(yk&&sayfalar.length){yk.style.width=w+'px';yk.style.height=Math.round(w*sayfalar[0].oran)+'px';}
  if(kalem)kalem.yenile();
  $('eksi').disabled=zoom<=ZMIN+.001;$('arti').disabled=zoom>=ZMAX-.001;
  postYukseklik();
}
async function ciz(s){
  const dpr=Math.min(window.devicePixelRatio||1,2);
  const hedef=Math.round(s.w*dpr);
  if(s.cizilen===hedef||s.bekle===hedef)return;
  s.bekle=hedef;
  const onceki=gorevler.get(s);if(onceki)try{onceki.cancel();}catch(e){}
  try{
    const v0=s.pg.getViewport({scale:1});
    const vp=s.pg.getViewport({scale:hedef/v0.width});
    const c=document.createElement('canvas');c.width=Math.round(vp.width);c.height=Math.round(vp.height);
    const g=s.pg.render({canvasContext:c.getContext('2d'),viewport:vp});
    gorevler.set(s,g);
    await g.promise;
    if(s.bekle!==hedef)return;
    s.el.querySelectorAll('canvas:not(.kal)').forEach(x=>x.remove());s.el.prepend(c);s.el.classList.remove('yuk');s.cizilen=hedef;
    if(!ilkCizildi){ilkCizildi=true;yukKaldir();}
  }catch(e){if(!(e&&e.name==='RenderingCancelledException'))console.warn(e);}
  finally{if(s.bekle===hedef)s.bekle=0;}
}
function yenidenCiz(){
  boyutla();
  sayfalar.forEach(s=>{if(aktif.has(s))ciz(s);else{s.cizilen=0;s.bekle=0;const c=s.el.querySelector('canvas:not(.kal)');if(c)c.remove();s.el.classList.add('yuk');}});
  guncelleSayi();
}
function guncelleSayi(){
  if(!sayfalar.length)return;
  const kk=$('kap'),k=kk.getBoundingClientRect();
  const ust=Math.max(k.top,0),alt=Math.min(k.bottom,innerHeight);
  let en=0,eniyi=-1;
  for(let i=0;i<sayfalar.length;i++){
    const r=sayfalar[i].el.getBoundingClientRect();
    if(r.top>=alt)break;
    const g=Math.min(r.bottom,alt)-Math.max(r.top,ust);
    if(g>eniyi){eniyi=g;en=i;}
  }
  $('say').innerHTML='<span class="say-u">Sayfa </span>'+(en+1)+' / '+sayfalar.length;
  if(en!==simdiki){simdiki=en;if(kalem)kalem.sayfaDegisti();}
  const maks=kk.scrollHeight-kk.clientHeight;
  const o=maks>1?Math.max(0,Math.min(1,kk.scrollTop/maks)):1;
  $('ilerleDolu').style.transform='scaleX('+o+')';
}
function zoomAyarla(z){
  z=Math.max(ZMIN,Math.min(ZMAX,Math.round(z*100)/100));if(z===zoom)return;
  const k=$('kap');const oran=k.scrollHeight>k.clientHeight?k.scrollTop/k.scrollHeight:0;
  zoom=z;yenidenCiz();k.scrollTop=oran*k.scrollHeight;
}
$('eksi').addEventListener('click',()=>zoomAyarla(zoom-ADIM));
$('arti').addEventListener('click',()=>zoomAyarla(zoom+ADIM));
$('sigdir').addEventListener('click',()=>zoomAyarla(1));
// iki parmakla yakınlaştırma (tam ekranda tarayıcının kendi yakınlaştırması kapalı olduğu için kendimiz yapıyoruz)
(function(){
  const k=$('kap'),ic=$('sayfalar');let p=null;
  const uz=t=>Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY);
  let sz=0;
  function suzul(v){let t0=performance.now();const f=t=>{const dt=Math.min(40,t-t0);t0=t;k.scrollTop-=v*dt;v*=Math.pow(.996,dt);if(Math.abs(v)>.03)sz=requestAnimationFrame(f);};sz=requestAnimationFrame(f);}
  function bas(e){
    cancelAnimationFrame(sz);
    if(e.touches.length!==2||!sayfalar.length)return;
    const r=k.getBoundingClientRect();
    const fx=(e.touches[0].clientX+e.touches[1].clientX)/2-r.left,fy=(e.touches[0].clientY+e.touches[1].clientY)/2-r.top;
    // parmakların altındaki sayfa ve o sayfa içindeki konum
    let i=0;for(;i<sayfalar.length-1;i++){if(sayfalar[i].el.getBoundingClientRect().bottom>=r.top+fy)break;}
    const sr=sayfalar[i].el.getBoundingClientRect();
    const ir=ic.getBoundingClientRect();
    if(kalem)kalem.vazgec();
    p={d0:uz(e.touches),z0:zoom,s:1,fx,fy,mx:fx,my:fy,i,dx:r.left+fx-sr.left,dy:r.top+fy-sr.top};
    ic.style.transformOrigin=(r.left+fx-ir.left)+'px '+(r.top+fy-ir.top)+'px';
  }
  function hareket(e){
    if(!p)return;
    if(e.touches.length!==2){bitir();return;}
    e.preventDefault();
    const z=Math.max(ZMIN,Math.min(ZMAX,p.z0*uz(e.touches)/p.d0));
    p.s=z/p.z0;if(Math.abs(p.s-1)<.07&&!p.b)p.s=1;else p.b=true;
    const r=k.getBoundingClientRect();p.mx=(e.touches[0].clientX+e.touches[1].clientX)/2-r.left;p.my=(e.touches[0].clientY+e.touches[1].clientY)/2-r.top;
    const t=performance.now(),dt=Math.max(1,t-(p.t||t-16));p.vy=(p.vy||0)*.6+(p.my-(p.py==null?p.my:p.py))/dt*.4;p.t=t;p.py=p.my;
    ic.style.transform='translate('+(p.mx-p.fx)+'px,'+(p.my-p.fy)+'px) scale('+p.s+')';
  }
  function bitir(){
    if(!p)return;const q=p;p=null;
    ic.style.transform='';ic.style.transformOrigin='';
    const z=Math.max(ZMIN,Math.min(ZMAX,Math.round(q.z0*q.s*100)/100));
    if(Math.abs(z-zoom)<.01){k.scrollLeft-=q.mx-q.fx;k.scrollTop-=q.my-q.fy;if(performance.now()-(q.t||0)<60)suzul(q.vy||0);return;}
    const r0=z/zoom;zoom=z;yenidenCiz();
    const r=k.getBoundingClientRect(),sr=sayfalar[q.i].el.getBoundingClientRect();
    k.scrollLeft+=(sr.left+q.dx*r0)-(r.left+q.mx);
    k.scrollTop+=(sr.top+q.dy*r0)-(r.top+q.my);
  }
  k.addEventListener('touchstart',bas,{passive:true});
  k.addEventListener('touchmove',hareket,{passive:false});
  k.addEventListener('touchend',bitir);k.addEventListener('touchcancel',bitir);
})();
$('kap').addEventListener('scroll',()=>{if(!kayit)kayit=requestAnimationFrame(()=>{kayit=null;guncelleSayi();});},{passive:true});
let rt=null,sonW=0;
function yenidenSigdir(){
  const w=$('kap').clientWidth;if(w===sonW)return;sonW=w;
  if(!sayfalar.length)return;
  const k=$('kap');const oran=k.scrollHeight>k.clientHeight?k.scrollTop/k.scrollHeight:0;
  yenidenCiz();k.scrollTop=oran*k.scrollHeight;
}
function boyutDegisti(){clearTimeout(rt);rt=setTimeout(yenidenSigdir,200);}
addEventListener('resize',boyutDegisti);
addEventListener('orientationchange',boyutDegisti);
sonW=$('kap').clientWidth;

async function paylas(m){
  const u=new URL(location.href);u.searchParams.delete('gom');
  if(navigator.share){try{await navigator.share({title:m.baslik,text:m.baslik+' (PDF)',url:u.href});return;}catch(e){if(e&&e.name==='AbortError')return;}}
  let ok=false;
  try{await navigator.clipboard.writeText(u.href);ok=true;}catch(e){
    const t=document.createElement('textarea');t.value=u.href;document.body.appendChild(t);t.select();try{ok=document.execCommand('copy');}catch(e2){}t.remove();
  }
  const k=$('kopya');k.textContent=ok?'Bağlantı kopyalandı.':'Kopyalanamadı: '+u.href;k.hidden=false;setTimeout(()=>k.hidden=true,2500);
}
$('tam').addEventListener('click',()=>{
  const d=document;
  if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d);}
  else{const e=d.documentElement;const f=e.requestFullscreen||e.webkitRequestFullscreen;if(f)f.call(e).catch(()=>{});}
});
if(!(document.documentElement.requestFullscreen||document.documentElement.webkitRequestFullscreen))$('tam').hidden=true;

if(!ID)hataGoster('PDF seçilmedi','Bir PDF seçmek için kataloğa dön.',[{ad:'PDF kataloğuna dön',href:katalogHref()}]);
else basla();

// telefon: ikincil düğmeler "⋯" menüsünde
(function(){
  const mq=matchMedia('(max-width:600px)');
  const daha=$('daha'),menu=$('menu'),ic=document.querySelector('#ar .ust-ic');
  const g1=$('eksi').parentNode,g2=$('tam').parentNode;
  function ac(a){menu.hidden=!a;daha.setAttribute('aria-expanded',a?'true':'false');}
  function yerlestir(){
    if(mq.matches){
      [g1,$('paylas'),$('yeni')].concat($('ciz')?[$('indir')]:[]).forEach(e=>menu.appendChild(e));
      daha.hidden=false;
    }else{
      ac(false);daha.hidden=true;
      ic.insertBefore(g1,g2);
      g2.insertBefore($('paylas'),$('renk')||$('tam'));
      g2.insertBefore($('yeni'),daha);
      g2.insertBefore($('indir'),$('yazdir'));
    }
  }
  // siteden gelen geri düğmesiyle yazısına döner
  if(!GOM&&(qs.get('yazi')==='1'||/^https:\/\/(www\.)?mustafaktoriyel\.com\//.test(document.referrer))&&history.length>1){$('geri').setAttribute('aria-label','Yazıya dön');$('geri').title='Yazıya dön';$('geri').addEventListener('click',e=>{e.preventDefault();history.back();});}
  daha.addEventListener('click',e=>{e.stopPropagation();const a=menu.hidden;ac(a);if(a){const f=menu.querySelector('button:not(:disabled),a[href]:not([hidden])');if(f)f.focus();}});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!menu.hidden){ac(false);daha.focus();}});
  document.addEventListener('click',e=>{if(!menu.hidden&&!menu.contains(e.target)&&e.target!==daha&&!daha.contains(e.target))ac(false);});
  menu.addEventListener('focusout',e=>{if(!menu.hidden&&e.relatedTarget&&!menu.contains(e.relatedTarget)&&e.relatedTarget!==daha)ac(false);});
  menu.addEventListener('click',e=>{if(e.target.closest('#paylas,#yeni'))ac(false);});
  mq.addEventListener?mq.addEventListener('change',yerlestir):mq.addListener(yerlestir);
  yerlestir();
})();

// telefon: aşağı kaydırınca alt şeritler (bölüm listesi, "geç" bağlantısı) gizlenir, yukarı kaydırınca döner
(function(){
  const mq=matchMedia('(max-width:600px)'),ar=$('ar'),alt=$('altSerit'),ic=$('altIc'),k=$('kap'),bol=$('bol');
  let son=0,gizli=false,bekle=null,pad=null;
  function ayarla(g){
    if(g===gizli)return;gizli=g;
    ar.classList.toggle('ar-gizli',g);
    if('inert' in ic)ic.inert=g;
  }
  function guncelle(){
    bekle=null;
    const t=k.scrollTop;
    if(!mq.matches||t<40||bol.open||!$('menu').hidden){ayarla(false);son=t;return;}
    const d=t-son;
    if(d>12){ayarla(true);son=t;}else if(d<-12){ayarla(false);son=t;}
  }
  function iste(){if(!bekle)bekle=requestAnimationFrame(guncelle);}
  function bosluk(){
    // şeritler üstte yer kaplamasın diye kaplayan boşluk: kap'ın üst iç boşluğu
    if(!mq.matches){k.style.paddingTop='';pad=null;ayarla(false);return;}
    k.style.paddingTop='';
    const taban=parseFloat(getComputedStyle(k).paddingTop)||0;
    const yeni=taban+alt.offsetHeight;
    if(pad!==null&&yeni!==pad&&k.scrollTop>0)k.scrollTop+=yeni-pad;
    k.style.paddingTop=yeni+'px';pad=yeni;
  }
  k.addEventListener('scroll',iste,{passive:true});
  bol.addEventListener('toggle',()=>{bosluk();guncelle();});
  ic.addEventListener('focusin',()=>ayarla(false));
  addEventListener('keydown',e=>{if(e.key==='Tab')ayarla(false);});
  $('daha').addEventListener('click',()=>setTimeout(guncelle,0));
  mq.addEventListener?mq.addEventListener('change',bosluk):mq.addListener(bosluk);
  if(window.ResizeObserver)new ResizeObserver(bosluk).observe(alt);
  bosluk();
})();

