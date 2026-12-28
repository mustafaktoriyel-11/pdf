/* MustaFaktoriyel PDF gömme betiği. Kullanım: <div class="mf-pdf" data-pdf="pdf-id"></div>
   Bir yazılının konu özeti + testi birlikte: <div class="mf-pdf" data-pdf="9-sinif-matematik-1-donem-2-yazili"></div>
   Ana sayfada (/) en yeni PDF'ler "Son eklenenler" bölümünde kendiliğinden çıkar (temada #mf-yeni-pdf varsa oraya, yoksa #mf-siniflar altına). */
(function(){
  'use strict';
  var TABAN='https://pdf.mustafaktoriyel.com/';
  var liste=null,bekleyen=null;
  var CSS='.mf-pdf-kart{--a:#FAFBFF;--k:#DCE2FF;--y:#1B2147;--y2:#4A5280;--b:#EEF1FD;font-family:Roboto,system-ui,-apple-system,sans-serif;background:var(--a);color:var(--y);border:1.5px solid var(--k);border-radius:16px;margin:18px 0;overflow:hidden;box-shadow:0 2px 10px rgba(20,27,63,.08);line-height:1.4}'
  +'html.mf-gece .mf-pdf-kart{--a:#1A2150;--k:#2A3370;--y:#E6EAFB;--y2:#A9B2DA;--b:#222B66}'
  +'.mf-pdf-ust{display:flex;gap:14px;padding:14px;align-items:stretch}'
  +'.mf-pdf-kapak{align-self:flex-start;width:96px;aspect-ratio:497/702;border-radius:12px;object-fit:cover;flex:none;background:var(--b);box-shadow:0 1px 6px rgba(20,27,63,.2)}'
  +'.mf-pdf-bilgi{display:flex;flex-direction:column;gap:6px;min-width:0;flex:1}'
  +'.mf-pdf-tur{align-self:flex-start;font-size:12px;font-weight:700;color:#C45E07;background:rgba(255,138,31,.14);padding:2px 10px;border-radius:999px}'
  +'html.mf-gece .mf-pdf-tur{color:#FFA855}'
  +'.mf-pdf-baslik{margin:0;font-size:18px;font-weight:900;line-height:1.25;color:var(--y)}'
  +'.mf-pdf-bl{color:inherit;text-decoration:none}.mf-pdf-bl:hover{color:#1E3BD6;text-decoration:underline}html.mf-gece .mf-pdf-bl:hover{color:#AFC0FF}'
  +'.mf-pdf-tum{margin:-6px 0 18px;font-family:Roboto,system-ui,sans-serif;font-size:15px;font-weight:700}.mf-pdf-tum a{color:#1E3BD6;text-decoration:none}.mf-pdf-tum a:hover{text-decoration:underline}html.mf-gece .mf-pdf-tum a{color:#AFC0FF}'
  +'.mf-pdf-yeni{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;background:#FFF3E6;border-left:5px solid #FF8A1F;border-radius:12px;padding:12px 16px;margin:0 0 18px;font:500 15.5px/1.4 Roboto,system-ui,sans-serif;color:#1B2147}'
  +'.mf-pdf-yeni b{color:#A84F05}.mf-pdf-yeni a{color:#1E3BD6;font-weight:700;text-decoration:none}.mf-pdf-yeni a:hover{text-decoration:underline}'
  +'html.mf-gece .mf-pdf-yeni{background:#2A2232;color:#E6EAFB}html.mf-gece .mf-pdf-yeni b{color:#FFA855}html.mf-gece .mf-pdf-yeni a{color:#AFC0FF}'
  +'.mf-kart-g.mf-kart-pdf{background:linear-gradient(135deg,#E2E8FF,#EEF1FD);padding:14px 0 0;align-items:flex-start}html.mf-gece .mf-kart-g.mf-kart-pdf{background:linear-gradient(135deg,#222B63,#1A2150)}'
  +'.mf-kart-g img.mf-kart-kapak{width:62%;max-width:190px;height:auto;aspect-ratio:497/702;object-fit:cover;object-position:top;border-radius:8px 8px 0 0;box-shadow:0 4px 14px rgba(20,27,63,.22)}'
  +'@media(max-width:720px){.mf-kart-g.mf-kart-pdf{padding:8px 0 0}.mf-kart-g img.mf-kart-kapak{width:70%}}'
  +'a.mf-kart-g.mf-kart-pdf.mf-kart-ktp{display:flex;align-items:center;justify-content:center;padding:0}'
  +'a.mf-kart-g.mf-kart-ktp img.mf-kart-kapak{width:auto;max-width:92%;height:92%;aspect-ratio:auto;object-fit:contain;border-radius:0;box-shadow:none;background:none}'
  +'.mf-pdf-alt{font-size:13px;color:var(--y2)}'
  +'.mf-pdf-dugmeler{display:flex;gap:8px;flex-wrap:wrap;margin-top:auto;padding-top:6px}'
  +'.mf-pdf-d{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:40px;padding:0 16px;border-radius:999px;border:1.5px solid #1E3BD6;font:700 14px Roboto,system-ui,sans-serif;text-decoration:none;cursor:pointer;background:#1E3BD6;color:#fff;box-sizing:border-box}'
  +'.mf-pdf-d:hover{background:#2346F5;color:#fff}'
  +'.mf-pdf-d.mf-pdf-ikinci{background:var(--b);color:#1E3BD6;border-color:var(--k)}'
  +'html.mf-gece .mf-pdf-d.mf-pdf-ikinci{color:#C9D3FF}'
  +'.mf-pdf-d:focus-visible{outline:3px solid #FF8A1F;outline-offset:2px}'
  +'.mf-pdf-d svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}'
  +'.mf-pdf-cerceve{display:block;width:100%;height:80vh;border:0;border-top:1.5px solid var(--k);background:transparent}'
  +'.mf-pdf-hata{padding:14px;font-family:Roboto,system-ui,sans-serif;font-size:14px;color:#4A5280}'
  +'.mf-ypdf{font-family:Roboto,system-ui,-apple-system,sans-serif;min-width:0;--a:var(--kart,#FAFBFF);--k:var(--kenar,#DCE2FF);--y:var(--metin,#1B2147);--y2:var(--metin2,#4A5280);--b:var(--mavi-z,#EEF1FD)}'
  +'html.mf-gece .mf-ypdf{--a:var(--kart,#1A2150);--k:var(--kenar,#2A3370);--y:var(--metin,#E6EAFB);--y2:var(--metin2,#A9B2DA);--b:var(--mavi-z,#222B66)}'
  +'.mf-ypdf.mf-ypdf-tek{margin:8px 0 26px}'
  +'.mf-ypdf-tek .mf-baslik-satir{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:0 0 12px}'
  +'.mf-ypdf-tek .mf-baslik-satir h2{margin:0;font-size:22px;font-weight:900;color:var(--y)}'
  +'.mf-ypdf-tek .mf-baslik-satir a{font-weight:700;font-size:14px;color:#1E3BD6;text-decoration:none}'
  +'.mf-ypdf-l{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin:0;padding:0;list-style:none}'
  +'.mf-ypdf-l li{margin:0;padding:0;min-width:0}'
  +'.mf-ypdf-k{display:flex;gap:14px;align-items:center;padding:14px;background:var(--a);border:1px solid var(--k);border-radius:16px;text-decoration:none;color:var(--y);box-shadow:var(--golge,0 2px 10px rgba(20,27,63,.06));height:100%;box-sizing:border-box}'
  +'.mf-ypdf-k:hover{color:var(--y);border-color:var(--vurgu,#1E3BD6)}.mf-ypdf-k:focus-visible{outline:3px solid #FF8A1F;outline-offset:2px}'
  +'.mf-ypdf-k img{width:58px;height:auto;aspect-ratio:497/702;border-radius:7px;object-fit:cover;flex:none;background:var(--b);box-shadow:0 1px 5px rgba(20,27,63,.2)}'
  +'.mf-ypdf-m{display:flex;flex-direction:column;gap:4px;min-width:0}'
  +'.mf-ypdf-e{align-self:flex-start;font-size:11px;font-weight:700;color:#C45E07;background:rgba(255,138,31,.14);padding:1px 9px;border-radius:999px}html.mf-gece .mf-ypdf-e{color:#FFA855}'
  +'.mf-ypdf-t{font-size:15.5px;font-weight:900;line-height:1.25;color:var(--y)}'
  +'.mf-ypdf-a{font-size:13px;color:var(--y2)}'
  +'@media(max-width:720px){.mf-ypdf-l{display:flex;overflow-x:auto;gap:12px;scroll-snap-type:x mandatory;padding-bottom:6px;margin-top:12px}.mf-ypdf-l li{flex:0 0 80%;scroll-snap-align:start}}'
  +'@media(max-width:560px){.mf-pdf-ciz{order:2}}@media(max-width:420px){.mf-pdf-kapak{width:78px}.mf-pdf-d{padding:0 13px}.mf-pdf-baslik{font-size:16px}}';
  var IK_GOZ='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  var IK_YAZ='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z"/></svg>';
  var FARE=!!(window.matchMedia&&matchMedia('(pointer:fine)').matches);
  /* Yazdır: PDF fetch ile alınır, aynı kökenli blob gizli çerçevede açılıp yazdırma penceresi çağrılır.
     Telefonlarda gösterilmez (tarayıcılar sayfa içinden PDF yazdıramıyor). Olmazsa PDF yeni sekmede açılır. */
  function yazdir(a,m){
    if(a.getAttribute('aria-busy'))return;
    var y=a.querySelector('span'),eski=y.textContent;a.setAttribute('aria-busy','true');y.textContent='Hazırlanıyor…';
    var tm=setTimeout(bitti,8000);
    function bitti(){clearTimeout(tm);a.removeAttribute('aria-busy');y.textContent=eski;}
    fetch(TABAN+m.dosya).then(function(r){if(!r.ok)throw new Error('pdf');return r.blob();}).then(function(bl){
      var u=URL.createObjectURL(new Blob([bl],{type:'application/pdf'})),f=document.createElement('iframe');
      f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';f.setAttribute('aria-hidden','true');
      f.onload=function(){setTimeout(function(){try{f.contentWindow.focus();f.contentWindow.print();}catch(e){window.open(u,'_blank');}bitti();
        setTimeout(function(){f.remove();URL.revokeObjectURL(u);},120000);},300);};
      f.src=u;document.body.appendChild(f);
    }).catch(function(){bitti();window.open(TABAN+m.dosya,'_blank');});
  }
  var IK_IND='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>';
  var cerceveler=[],kurulan=[];
  function gece(){return document.documentElement.classList.contains('mf-gece');}
  try{new MutationObserver(function(){cerceveler.forEach(function(f){try{f.contentWindow.postMessage({mfPdf:'tema',gece:gece()},'*');}catch(e){}});}).observe(document.documentElement,{attributes:true,attributeFilter:['class']});}catch(e){}
  /* Ortaokul (LGS) ve lise PDF'leri karışmaz: tema ortaokul sayfalarında <html>'e mf-oo sınıfını koyar. */
  function ortaPdf(p){return p.sinav==='LGS'||/^[5-8]\. Sınıf$/.test(p.sinav||'');}
  function ortaSayfa(){return document.documentElement.classList.contains('mf-oo');}
  function merakliPdf(p){return p.sinav==='Meraklısına';}
  function ayni(L){var mm=document.documentElement.classList.contains('mf-mm');return L.filter(function(p){return mm?merakliPdf(p):!merakliPdf(p)&&ortaPdf(p)===ortaSayfa();});}
  /* Meraklısına menüsü: yeni konu grubu buraya eklenir, temayı yeniden yüklemek gerekmez. */
  var MERAKLI=[['trigonometri','Trigonometri'],['turev','Türev'],['integral','İntegral'],['dogrusal-cebir','Doğrusal Cebir'],['seriler','Seriler'],['egriler','Eğriler'],['sayilar-ve-cebir','Sayılar ve Cebir'],['geometri','Geometri']];
  function merakliMenu(){
    var n=document.getElementById('mf-menu-mm');if(!n)return;var son=n.querySelector('.mf-mm-pdf');
    MERAKLI.forEach(function(g){var h='/p/meraklisina.html#'+g[0];if(n.querySelector('a[href="'+h+'"]'))return;
      var a=el('a','',g[1]);a.href=h;n.insertBefore(a,son);});
  }
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function stil(){if(document.getElementById('mf-pdf-stil'))return;var s=document.createElement('style');s.id='mf-pdf-stil';s.textContent=CSS;document.head.appendChild(s);}
  function yukle(){
    if(!bekleyen)bekleyen=fetch(TABAN+'liste.json').then(function(r){if(!r.ok)throw new Error('liste');return r.json();}).then(function(j){liste=j.pdfler||[];return liste;});
    return bekleyen;
  }
  /* Başka alan adındaki dosyada tarayıcı download özniteliğini yok sayar ve PDF'i açar.
     Dosya fetch ile alınıp aynı kökenli blob bağlantısıyla indirilir; olmazsa normal bağlantı açılır. */
  function indir(e,a,m){
    if(!window.fetch||!window.URL||!URL.createObjectURL)return;
    e.preventDefault();if(a.getAttribute('aria-busy'))return;
    var y=a.querySelector('span'),eski=y.textContent;a.setAttribute('aria-busy','true');y.textContent='İndiriliyor…';
    fetch(TABAN+m.dosya).then(function(r){if(!r.ok)throw new Error('pdf');return r.blob();}).then(function(bl){
      var u=URL.createObjectURL(bl),t=document.createElement('a');t.href=u;t.download=m.dosya.split('/').pop();
      document.body.appendChild(t);t.click();t.remove();setTimeout(function(){URL.revokeObjectURL(u);},60000);
    }).catch(function(){location.href=TABAN+m.dosya;}).then(function(){a.removeAttribute('aria-busy');y.textContent=eski;});
  }
  function kur(kap,m){
    var k=el('div','mf-pdf-kart');
    var ust=el('div','mf-pdf-ust');
    var im=new Image();im.className='mf-pdf-kapak';im.src=TABAN+m.kapak;im.alt=m.baslik+' kapak sayfası';im.loading='lazy';
    var b=el('div','mf-pdf-bilgi');
    b.appendChild(el('span','mf-pdf-tur',m.tur));
    var bp=el('p','mf-pdf-baslik'),bl=el('a','mf-pdf-bl',m.baslik);bl.href=TABAN+'k/'+m.id+'/';bp.appendChild(bl);b.appendChild(bp);
    b.appendChild(el('div','mf-pdf-alt',(m.sinif?[m.sinif+'. Sınıf',m.ders]:[m.sinav,m.ders]).concat(m.soru?[m.soru+' soru']:[],[m.sayfa+' sayfa']).join(' · ')));
    var d=el('div','mf-pdf-dugmeler');
    var g=el('button','mf-pdf-d');g.type='button';g.setAttribute('aria-expanded','false');g.innerHTML=IK_GOZ;var gy=el('span','','Göz at');g.appendChild(gy);
    var i=el('a','mf-pdf-d mf-pdf-ikinci');i.href=TABAN+m.dosya;i.setAttribute('download','');i.setAttribute('aria-label',m.baslik+' dosyasını indir');i.innerHTML=IK_IND;i.appendChild(el('span','','İndir'));
    i.addEventListener('click',function(e){indir(e,i,m);});
    d.appendChild(g);
    {var czy=m.tur==='Konu özeti'?'Üzerine yaz':'Üzerinde çöz',cz=el('a','mf-pdf-d mf-pdf-ikinci mf-pdf-ciz');cz.href=TABAN+'g/?d='+encodeURIComponent(m.id)+'&ciz=1';cz.setAttribute('aria-label',m.baslik+': '+czy.toLowerCase());cz.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.2-4.6L16.4 4.2a2 2 0 0 1 2.8 0l.6.6a2 2 0 0 1 0 2.8L8.6 18.8z"/><path d="M14.5 6.1l3.4 3.4"/></svg>';cz.appendChild(el('span','',czy));d.appendChild(cz);}
    d.appendChild(i);
    if(FARE&&window.fetch&&window.URL&&URL.createObjectURL){var yz=el('button','mf-pdf-d mf-pdf-ikinci');yz.type='button';yz.setAttribute('aria-label',m.baslik+' dosyasını yazdır');yz.innerHTML=IK_YAZ;yz.appendChild(el('span','','Yazdır'));
      yz.addEventListener('click',function(){yazdir(yz,m);});d.appendChild(yz);}
    b.appendChild(d);
    ust.appendChild(im);ust.appendChild(b);k.appendChild(ust);
    var fr=null;
    g.addEventListener('click',function(){
      if(fr){cerceveler.splice(cerceveler.indexOf(fr),1);fr.remove();fr=null;g.setAttribute('aria-expanded','false');gy.textContent='Göz at';return;}
      fr=document.createElement('iframe');fr.className='mf-pdf-cerceve';fr.loading='lazy';fr.title=m.baslik+' (PDF görüntüleyici)';
      fr.setAttribute('allowfullscreen','');fr.src=TABAN+'g/?d='+encodeURIComponent(m.id)+'&gom=1&v=4'+(gece()?'&gece=1':'');cerceveler.push(fr);
      k.appendChild(fr);g.setAttribute('aria-expanded','true');gy.textContent='Kapat';
    });
    kap.textContent='';kap.appendChild(k);kurulan.push({kap:kap,m:m});
  }
  /* Eski Drive bağlantıları: yazı gövdesinde liste.json'daki "drive" kimliğine giden
     bağlantı varsa yerine kart konur. Bağlantı satırında başka bir şey yoksa satırın tamamı kalkar. */
  function driveId(h){var m=/drive\.google\.com\/(?:file\/d\/|open\?id=|uc\?(?:[^#]*&)?id=)([\w-]{20,})|docs\.google\.com\/[^#]*?\/d\/([\w-]{20,})/.exec(h||'');return m?(m[1]||m[2]):null;}
  function eskiBaglantilar(){
    var g=document.querySelectorAll('.post-body a[href], .mf-yazi a[href]'),s=[];
    [].forEach.call(g,function(a){var id=driveId(a.getAttribute('href'));if(id)s.push({a:a,id:id});});
    return s;
  }
  function bosMu(n){if(!n)return false;if(n.nodeType===3)return !n.textContent.trim();return n.nodeType===1&&n.tagName==='BR';}
  var TRH={'ç':'c','ğ':'g','ı':'i','ö':'o','ş':'s','ü':'u','Ç':'c','Ğ':'g','İ':'i','Ö':'o','Ş':'s','Ü':'u'};
  function sinavKim(p){if(!p.sinif)return null;var m=/(\d+)\. Dönem (\d+)\. Yazılı/.exec(p.unite||'');if(!m)return null;
    return p.sinif+'-sinif-'+p.ders.replace(/[çğıöşüÇĞİÖŞÜ]/g,function(c){return TRH[c];}).toLowerCase().replace(/ /g,'-')+'-'+m[1]+'-donem-'+m[2]+'-yazili';}
  function sinav(liste,id){return liste.filter(function(p){return sinavKim(p)===id;}).sort(function(a,b){return (a.tur!=='Konu özeti')-(b.tur!=='Konu özeti');});}
  function bul(liste,id){return liste.filter(function(p){return p.id===id||(p.takma||[]).indexOf(id)>-1;})[0];}
  function donustur(liste,bag){
    var bulunan={};
    [].forEach.call(document.querySelectorAll('div.mf-pdf[data-pdf]'),function(d){var m=bul(liste,d.getAttribute('data-pdf'));if(m)bulunan[m.id]=1;});
    bag.forEach(function(x){
      var m=liste.filter(function(p){return (p.drive||[]).indexOf(x.id)>-1;})[0];
      if(!m||!x.a.parentNode)return;
      if(bulunan[m.id]){var ust0=x.a.parentNode;kaldir(x.a);temizle(ust0);return;}
      bulunan[m.id]=1;
      var kap=el('div','mf-pdf');kap.setAttribute('data-pdf',m.id);kap.setAttribute('data-mf-hazir','1');
      var ust=x.a.parentNode;
      while(ust&&ust.tagName!=='DIV'&&ust.parentNode&&ust.textContent.trim()===x.a.textContent.trim()&&!ust.matches('.post-body,.mf-yazi')){x.a=ust;ust=ust.parentNode;}
      while(bosMu(x.a.nextSibling))x.a.nextSibling.remove();
      ust.replaceChild(kap,x.a);
      kur(kap,m);
    });
  }
  function kaldir(n){while(bosMu(n.nextSibling))n.nextSibling.remove();n.remove();}
  function temizle(n){if(n&&n.nodeType===1&&n.parentNode&&!n.matches('.post-body,.mf-yazi')&&!n.textContent.trim()&&!n.querySelector('img,iframe,.mf-pdf'))kaldir(n);}
  /* Sınıf etiket sayfası (/search/label/9. Sınıf): o sınıfın yazılıya hazırlık PDF'leri en üste, en yeni sınav önce. */
  function sinifSayfasi(){
    var yol;try{yol=decodeURIComponent(location.pathname);}catch(e){return;}
    var m=/\/search\/label\/(\d+)\.\s*S[ıi]n[ıi]f\/?$/i.exec(yol);if(!m)return;
    var sinif=+m[1];if(document.getElementById('mf-sinif-pdf'))return;
    var hedef=document.querySelector('.blog-posts')||document.querySelector('#Blog1')||document.querySelector('main');if(!hedef)return;
    stil();
    yukle().then(function(liste){
      /* Blogger yazısı bu sayfada zaten kart olarak listelenen sınavlar tekrar gösterilmez (çift görünmesin). */
      var var_={};[].forEach.call(document.querySelectorAll('a.mf-kart-g, .blog-posts a, #Blog1 a'),function(a){try{var u=new URL(a.href,location.href);if(u.host===location.host)var_[u.pathname]=1;}catch(e){}});
      var L=yeniKutular(liste,function(p){return p.sinif===sinif&&!!sinavKim(p);},20).filter(function(x){
        try{var u=new URL(x.u,location.href);return !(u.host===location.host&&var_[u.pathname]);}catch(e){return true;}});
      if(!L.length)return;
      L.sort(function(x,y){return y.n-x.n||x.i-y.i;});
      var kut=el('section','mf-ypdf mf-ypdf-tek');kut.id='mf-sinif-pdf';kut.setAttribute('aria-labelledby','mf-sinif-h');
      var bas=el('div','mf-baslik-satir'),h=el('h2','',sinif+'. Sınıf Yazılıya Hazırlık');h.id='mf-sinif-h';bas.appendChild(h);
      var tum=el('a','','Tüm yazılılar');tum.href=TABAN+'?s='+encodeURIComponent('Yazılı');bas.appendChild(tum);kut.appendChild(bas);
      kut.appendChild(kutuListesi(L));
      hedef.parentNode.insertBefore(kut,hedef);
    }).catch(function(){});
  }
  /* Ana sayfa: en yeni PDF'ler (yazılı sınavları ve özet+test çiftleri tek kutu). Temada
     <div id="mf-yeni-pdf"></div> varsa oraya, yoksa yazı listesinin üstüne konur. */
  var YENI_SAYI=8;
  function anaSayfa(){
    var y=location.pathname;if(y!=='/'&&y!=='')return false;
    /* Instagram, reklam gibi yerlerin eklediği izleme parametreleri (fbclid, igsh, utm…) ana sayfayı değiştirmez. */
    return !/[?&](q|updated-max|updated-min|max-results|start|label)=/.test(location.search);
  }
  function yeniKutular(liste,suz,sayi,sonBasa){
    var K={},sira=[],gor={};
    liste.forEach(function(p,i){
      if(gor[p.id]||(suz&&!suz(p)))return;
      var k=sinavKim(p),u,t,ek,ad,kp,n;
      if(k){if(K[k])return;var P=sinav(liste,k);P.forEach(function(q){gor[q.id]=1;});p=P[0];
        var m=/(\d+)\. Dönem (\d+)\. Yazılı/.exec(p.unite);n=m[1]*10+ +m[2];
        u=yaziAdresi(P,TABAN+'k/'+k+'/');ad=p.sinif+'. Sınıf '+p.ders+' '+p.unite;ek='Yazılıya hazırlık';
        t=P.map(function(q){return q.tur==='Konu özeti'?'Konu özeti':'Test'+(q.soru?' ('+q.soru+' soru)':'');}).join(' + ');
        var tarih=P.map(function(q){return q.guncelleme||q.eklenme||'';}).sort().pop();
        K[k]={u:u,ad:ad,ek:ek,alt:t,kapak:p.kapak,tarih:tarih,n:n,i:i};sira.push(K[k]);return;}
      var es=p.ilgili?bul(liste,p.ilgili):null,P2=[p].concat(es&&!gor[es.id]?[es]:[]);
      P2.forEach(function(q){gor[q.id]=1;});
      P2.sort(function(a,b){return (a.tur!=='Konu özeti')-(b.tur!=='Konu özeti');});
      var o=P2[0];
      sira.push({u:yaziAdresi(P2,TABAN+'k/'+o.id+'/'),ad:o.unite||o.baslik,ek:(o.sinav||'')+(o.ders?' '+o.ders:''),
        alt:P2.map(function(q){return q.tur+(q.soru?' ('+q.soru+' soru)':'');}).join(' + '),
        kapak:o.kapak,tarih:P2.map(function(q){return q.guncelleme||q.eklenme||'';}).sort().pop(),n:0,i:i});
    });
    /* Önce en yeni tarih; aynı günde yazılılar (en ileri sınav önce, sonra sınıf), sonra liste sırası (sonBasa: listeye en son giren önce; Meraklısına). */
    sira.sort(function(a,b){return (b.tarih>a.tarih)-(b.tarih<a.tarih)||b.n-a.n||(sonBasa?b.i-a.i:a.i-b.i);});
    return sira.slice(0,sayi||YENI_SAYI);
  }
  function kutuListesi(L){
    var ul=el('ul','mf-ypdf-l');
    L.forEach(function(x){
      var li=el('li'),a=el('a','mf-ypdf-k');a.href=x.u;
      var im=new Image();im.src=TABAN+x.kapak;im.alt='';im.loading='lazy';im.width=58;im.height=82;a.appendChild(im);
      var m=el('span','mf-ypdf-m');m.appendChild(el('span','mf-ypdf-e',x.ek));m.appendChild(el('span','mf-ypdf-t',x.ad));m.appendChild(el('span','mf-ypdf-a',x.alt));
      a.appendChild(m);li.appendChild(a);ul.appendChild(li);
    });
    return ul;
  }
  function yeniPdfler(){
    var lgs=location.pathname==='/p/lgs.html',mm=location.pathname==='/p/meraklisina.html';
    if((!anaSayfa()&&!lgs&&!mm)||document.getElementById('mf-ypdf'))return;
    /* Yer: temada #mf-yeni-pdf varsa orası; MF temasında "Sınıfına göre konular"ın altı; yoksa yazı listesinin üstü. */
    var yer=document.getElementById('mf-yeni-pdf'),sonra=yer?null:document.getElementById(lgs?'mf-lgs-siniflar':'mf-siniflar'),
        once=yer||sonra?null:(document.querySelector('.blog-posts')||document.querySelector('#Blog1')||document.querySelector('main'));
    if(!yer&&!sonra&&!once)return;
    stil();
    yukle().then(function(liste){
      var L=yeniKutular(ayni(liste),null,0,mm);if(!L.length)return;
      var kut=el('section','mf-ypdf'+(sonra?'':' mf-ypdf-tek'));kut.id='mf-ypdf';kut.setAttribute('aria-labelledby','mf-ypdf-h');
      var bas=el('div','mf-baslik-satir'),h=el('h2','','Son eklenenler');h.id='mf-ypdf-h';bas.appendChild(h);
      var tum=el('a','','Tümü');tum.href=TABAN+(lgs?'?s=LGS':mm?'?s='+encodeURIComponent('Meraklısına'):'');bas.appendChild(tum);kut.appendChild(bas);
      var ul=kutuListesi(L);
      kut.appendChild(ul);
      if(yer){yer.textContent='';yer.appendChild(kut);}
      else if(sonra){sonra.parentNode.insertBefore(kut,sonra.nextSibling);
        /* MF teması: ana sayfadaki Blogger "Son eklenenler" listesi gizlenir (yalnız PDF listesi yüklenince). */
        var bl=document.getElementById('icerik');if(bl)bl.style.display='none';
        var eski=lgs&&document.getElementById('mf-lgs-liste');if(eski)eski.parentNode.style.display='none';}
      else once.parentNode.insertBefore(kut,once);
    }).catch(function(){});
  }
  /* Yazı içindeki kartların sonuna tek "Tüm ... PDF'leri" bağlantısı (iç bağlantı). */
  function tumBaglantisi(){
    var gor=[];
    kurulan.forEach(function(x){
      var kap=x.kap.closest('.post-body,.mf-yazi');if(!kap||!kap.contains(x.kap))return;
      var g=null;for(var i=0;i<gor.length;i++)if(gor[i].kap===kap)g=gor[i];
      if(!g){g={kap:kap,son:null,m:null};gor.push(g);}
      if(!g.son||(g.son.compareDocumentPosition(x.kap)&Node.DOCUMENT_POSITION_FOLLOWING)){g.son=x.kap;g.m=x.m;}
    });
    gor.forEach(function(g){
      if(g.kap.querySelector('.mf-pdf-tum'))return;
      var s=g.m.sinif?'Yazılı':g.m.sinav,ad=g.m.sinif?'Tüm yazılıya hazırlık PDF\'leri':'Tüm '+g.m.sinav+' PDF\'leri';
      if(!s)return;
      var son=g.son;while(son.parentNode!==g.kap&&son.parentNode.closest('[data-pdf]'))son=son.parentNode.closest('[data-pdf]');
      var d=el('p','mf-pdf-tum'),a=el('a','',ad+' →');a.href=TABAN+'?s='+encodeURIComponent(s);d.appendChild(a);
      son.parentNode.insertBefore(d,son.nextSibling);
    });
  }
  /* Eski yazılı yazısı (ör. 1. yazılı) açıldığında, aynı sınıf ve dersin daha yeni sınavına
     yazının en üstünde bağlantı. Yalnız tek yazı sayfasında. */
  var BLOG='https://www.mustafaktoriyel.com';
  function yaziAdresi(P,yedek){for(var i=0;i<P.length;i++)if(P[i].yazi)return BLOG+P[i].yazi;return yedek;}
  function sinavNo(k){var m=/(\d+)-donem-(\d+)-yazili$/.exec(k);return m?m[1]*10+ +m[2]:0;}
  function yeniSinavBaglantisi(liste){
    if(!/^\/\d{4}\/\d{2}\/[^\/]+\.html$/.test(location.pathname))return;
    var gor=[];
    kurulan.forEach(function(x){
      var kap=x.kap.closest('.post-body,.mf-yazi'),k=sinavKim(x.m);if(!kap||!k||gor.indexOf(kap)>-1)return;gor.push(kap);
      if(kap.querySelector('.mf-pdf-yeni'))return;
      var on=k.replace(/-\d+-donem-\d+-yazili$/,''),en=null;
      liste.forEach(function(p){var q=sinavKim(p);if(q&&q.indexOf(on+'-')===0&&/^\d+-donem-\d+-yazili$/.test(q.slice(on.length+1))&&sinavNo(q)>sinavNo(en||k))en=q;});
      if(!en)return;
      var P=sinav(liste,en),p=P[0];
      var d=el('p','mf-pdf-yeni'),b=el('b','',p.unite.replace(/^\d+\. Dönem /,'')+'ya mı hazırlanıyorsun?'),a=el('a','',p.sinif+'. Sınıf '+p.ders+' '+p.unite+' Konu Özeti ve Test PDF →');
      a.href=yaziAdresi(P,TABAN+'k/'+en+'/');d.appendChild(b);d.appendChild(a);
      kap.insertBefore(d,kap.firstChild);
    });
  }
  /* Yazı listelerindeki görselsiz kartlar (MF teması .mf-kart-g .mf-bos): yazıya bağlı PDF'in kapağı konur. */
  function kartKapaklari(){
    var g=document.querySelectorAll('a.mf-kart-g');if(!g.length)return;
    var bos=[].filter.call(g,function(a){return a.querySelector('.mf-bos')&&!a.querySelector('img');});if(!bos.length)return;
    stil();
    /* Soru bankası yazılarının görseli kitaplıktaki cilt kapağıdır. */
    var kitap=fetch(TABAN+'kitaplik/kapaklar.json').then(function(r){return r.ok?r.json():{};}).catch(function(){return {};});
    Promise.all([yukle(),kitap]).then(function(v){
      var liste=v[0],Y={};
      Object.keys(v[1]).forEach(function(y){Y[y]={kapak:'kitaplik/k/'+v[1][y]+'.webp',kitap:1};});
      liste.forEach(function(p){if(!p.yazi||!p.kapak)return;if(!Y[p.yazi]||(Y[p.yazi].tur!=='Konu özeti'&&p.tur==='Konu özeti'))Y[p.yazi]=p;});
      bos.forEach(function(a){
        var y;try{y=new URL(a.href,location.href).pathname;}catch(e){return;}
        var p=Y[y];if(!p)return;
        var im=new Image();im.src=TABAN+p.kapak;im.alt='';im.loading='lazy';im.className='mf-kart-kapak';
        var b=a.querySelector('.mf-bos');b.parentNode.replaceChild(im,b);a.classList.add('mf-kart-pdf');if(p.kitap)a.classList.add('mf-kart-ktp');
      });
    }).catch(function(){});
  }
  /* Ana sayfalardaki satır: "… konu · … soru · hepsi ücretsiz" (Mustafa'nın isteği, 28 Aralık 2026). Kendiliğinden artar.
     konu: yazılı özetleri dışındaki konu özetleri; "Türev 1, 2, 3" tek konu sayılır.
     soru: liste.json'daki test, deneme ve yazılı soruları + sayi.json'daki soru bankası soruları (sayi.json'ı araclar/sayfalar.py yazar). */
  function sayilar(){
    var k=document.querySelector('.mf-hero-sayilar');if(!k)return;
    var eski=k.innerHTML;k.style.visibility='hidden';
    var orta=ortaSayfa(),mm=document.documentElement.classList.contains('mf-mm');
    Promise.all([yukle(),fetch(TABAN+'sayi.json').then(function(r){if(!r.ok)throw new Error('sayi');return r.json();})]).then(function(c){
      var konu={},soru=mm?0:orta?c[1].orta:c[1].lise;
      ayni(c[0]).forEach(function(p){
        if(p.tur==='Konu özeti'){if(p.sinav!=='Yazılı'&&!/yazılı/i.test(p.unite))konu[p.sinav+'|'+p.ders+'|'+p.unite.replace(/ \d+(:.*)?$/,'')]=1;}
        else soru+=p.soru||0;
      });
      function b(n){return '<b>'+n.toLocaleString('tr-TR')+'</b>';}
      k.innerHTML=b(Object.keys(konu).length)+' konu · '+b(soru)+' soru · hepsi ücretsiz';
    }).catch(function(){k.innerHTML=eski;}).then(function(){k.style.visibility='';});
  }
  function basla(){
    try{merakliMenu();}catch(e){}
    try{sayilar();}catch(e){}
    try{sinifSayfasi();}catch(e){}
    try{kartKapaklari();}catch(e){}
    try{yeniPdfler();}catch(e){}
    var l=document.querySelectorAll('div.mf-pdf[data-pdf]'),bag=eskiBaglantilar();
    if(!l.length&&!bag.length)return;
    stil();
    yukle().then(function(liste){
      if(bag.length)donustur(liste,bag);
      [].forEach.call(l,function(kap){
        if(kap.getAttribute('data-mf-hazir'))return;
        var id=kap.getAttribute('data-pdf');
        var m=bul(liste,id);
        kap.setAttribute('data-mf-hazir','1');
        var t=m?null:sinav(liste,id);
        if(m)kur(kap,m);
        else if(t.length){kap.textContent='';t.forEach(function(q){var c=el('div','mf-pdf');c.setAttribute('data-pdf',q.id);c.setAttribute('data-mf-hazir','1');kap.appendChild(c);kur(c,q);});}
        else{kap.textContent='';kap.appendChild(el('div','mf-pdf-hata','PDF bulunamadı: '+id));}
      });
      try{tumBaglantisi();}catch(e){}
      try{yeniSinavBaglantisi(liste);}catch(e){}
    }).catch(function(){
      [].forEach.call(l,function(kap){kap.textContent='';var a=el('a','mf-pdf-hata','PDF listesi yüklenemedi. PDF kataloğuna git.');a.href=TABAN;kap.appendChild(a);});
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',basla);else basla();
})();
