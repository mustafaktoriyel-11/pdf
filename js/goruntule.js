const $=id=>document.getElementById(id);
const qs=new URLSearchParams(location.search);
const ID=qs.get('d')||'';
const GOM=qs.get('gom')==='1';
mfTemaDugme($('tema'));
if(GOM)addEventListener('message',e=>{const d=e.data;if(d&&d.mfPdf==='tema')document.documentElement.classList.toggle('mf-gece',!!d.gece);});
if(GOM){document.documentElement.classList.add('gom');$('yeni').hidden=false;
  const u=new URL(location.href);u.searchParams.delete('gom');$('yeni').href=u.href;}
if(window.parent===window&&GOM)$('yeni').hidden=true;

const ADIM=.25,ZMIN=.5,ZMAX=3;
let zoom=1,pdf=null,sayfalar=[],obs=null,aktif=new Map(),kayit=null,gorevler=new Map();

function hataGoster(baslik,metin,dugmeler){
  $('sayfalar').hidden=true;$('say').textContent='';
  const h=$('hata');h.hidden=false;h.innerHTML='';
  const b=document.createElement('h2');b.textContent=baslik;h.appendChild(b);
  const p=document.createElement('p');p.textContent=metin;h.appendChild(p);
  (dugmeler||[]).forEach(d=>{const a=document.createElement('a');a.className='dgm dgm-d';a.href=d.href;a.textContent=d.ad;if(d.indir)a.setAttribute('download','');h.appendChild(a);});
  postYukseklik(true);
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
  $('baslik').textContent=m.baslik;
  const ind=$('indir');ind.href=url;ind.setAttribute('download',m.id+'.pdf');
  if(m.bolumler&&m.bolumler.length&&!GOM){
    const ul=$('bolListe');m.bolumler.forEach(b=>{const li=document.createElement('li');li.textContent=b;ul.appendChild(li);});$('bol').hidden=false;
  }
  const il=m.ilgili&&(liste.pdfler||[]).find(p=>p.id===m.ilgili);
  if(il&&!GOM){
    const d=document.createElement('div');d.className='ilgili';const a=document.createElement('a');
    a.href='?d='+encodeURIComponent(il.id);a.textContent=(il.tur==='Konu özeti'?'Konu özetine geç':'Testine geç')+' →';
    d.appendChild(a);$('bol').insertAdjacentElement('afterend',d);
  }
  $('paylas').disabled=false;
  $('paylas').addEventListener('click',()=>paylas(m));
  try{
    const lib=await import(new URL('../lib/pdfjs.min.mjs',location.href).href);
    lib.GlobalWorkerOptions.workerSrc=new URL('../lib/pdfjs.worker.min.mjs',location.href).href;
    pdf=await lib.getDocument({url}).promise;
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
  }catch(e){
    console.warn(e);
    hataGoster('PDF açılamadı','Dosya tarayıcıda gösterilemedi. Doğrudan indirip açabilirsin.',[{ad:'PDF\'i indir',href:url,indir:true},{ad:'PDF kataloğu',href:katalogHref()}]);
  }
}

function tabanGenislik(){const k=$('kap');const cs=getComputedStyle(k);const w=k.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);return Math.max(160,Math.min(w,GOM?900:960));}
function boyutla(){
  const w=Math.round(tabanGenislik()*zoom);
  sayfalar.forEach(s=>{s.w=w;s.el.style.width=w+'px';s.el.style.height=Math.round(w*s.oran)+'px';});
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
    s.el.querySelectorAll('canvas').forEach(x=>x.remove());s.el.appendChild(c);s.el.classList.remove('yuk');s.cizilen=hedef;
  }catch(e){if(!(e&&e.name==='RenderingCancelledException'))console.warn(e);}
  finally{if(s.bekle===hedef)s.bekle=0;}
}
function yenidenCiz(){
  boyutla();
  sayfalar.forEach(s=>{if(aktif.has(s))ciz(s);else{s.cizilen=0;s.bekle=0;const c=s.el.querySelector('canvas');if(c)c.remove();s.el.classList.add('yuk');}});
  guncelleSayi();
}
function guncelleSayi(){
  if(!sayfalar.length)return;
  const k=$('kap').getBoundingClientRect(),orta=k.top+Math.min(k.height,innerHeight)/2;
  let en=0;
  for(let i=0;i<sayfalar.length;i++){const r=sayfalar[i].el.getBoundingClientRect();if(r.top<=orta)en=i;else break;}
  $('say').textContent=(en+1)+' / '+sayfalar.length;
}
function zoomAyarla(z){
  z=Math.max(ZMIN,Math.min(ZMAX,Math.round(z*100)/100));if(z===zoom)return;
  const k=$('kap');const oran=k.scrollHeight>k.clientHeight?k.scrollTop/k.scrollHeight:0;
  zoom=z;yenidenCiz();k.scrollTop=oran*k.scrollHeight;
}
$('eksi').addEventListener('click',()=>zoomAyarla(zoom-ADIM));
$('arti').addEventListener('click',()=>zoomAyarla(zoom+ADIM));
$('sigdir').addEventListener('click',()=>zoomAyarla(1));
$('kap').addEventListener('scroll',()=>{if(!kayit)kayit=requestAnimationFrame(()=>{kayit=null;guncelleSayi();});},{passive:true});
let rt=null,sonW=0;
addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{const w=$('kap').clientWidth;if(w===sonW)return;sonW=w;if(sayfalar.length)yenidenCiz();},200);});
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
