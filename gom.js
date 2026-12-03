/* MustaFaktoriyel PDF gömme betiği. Kullanım: <div class="mf-pdf" data-pdf="pdf-id"></div>
   Bir yazılının konu özeti + testi birlikte: <div class="mf-pdf" data-pdf="9-sinif-matematik-1-donem-2-yazili"></div> */
(function(){
  'use strict';
  var TABAN='https://pdf.mustafaktoriyel.com/';
  var liste=null,bekleyen=null;
  var CSS='.mf-pdf-kart{--a:#FAFBFF;--k:#DCE2FF;--y:#1B2147;--y2:#4A5280;--b:#EEF1FD;font-family:Roboto,system-ui,-apple-system,sans-serif;background:var(--a);color:var(--y);border:1.5px solid var(--k);border-radius:18px;margin:18px 0;overflow:hidden;box-shadow:0 2px 10px rgba(20,27,63,.08);line-height:1.4}'
  +'html.mf-gece .mf-pdf-kart{--a:#1A2150;--k:#2A3370;--y:#E6EAFB;--y2:#A9B2DA;--b:#222B66}'
  +'.mf-pdf-ust{display:flex;gap:14px;padding:14px;align-items:stretch}'
  +'.mf-pdf-kapak{width:96px;aspect-ratio:497/702;border-radius:10px;object-fit:cover;flex:none;background:var(--b);box-shadow:0 1px 6px rgba(20,27,63,.2)}'
  +'.mf-pdf-bilgi{display:flex;flex-direction:column;gap:6px;min-width:0;flex:1}'
  +'.mf-pdf-tur{align-self:flex-start;font-size:12px;font-weight:700;color:#C45E07;background:rgba(255,138,31,.14);padding:2px 10px;border-radius:999px}'
  +'html.mf-gece .mf-pdf-tur{color:#FFA855}'
  +'.mf-pdf-baslik{margin:0;font-size:18px;font-weight:900;line-height:1.25;color:var(--y)}'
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
  +'.mf-sinif-pdf{margin:8px 0 22px;font-family:Roboto,system-ui,sans-serif}'
  +'.mf-sinif-h{font-size:22px;font-weight:900;margin:0 0 4px;color:#1B2147}html.mf-gece .mf-sinif-h{color:#E6EAFB}'
  +'.mf-sinif-s{font-size:17px;font-weight:700;margin:18px 0 -6px}.mf-sinif-a{color:#1E3BD6;text-decoration:none}.mf-sinif-a:hover{text-decoration:underline}html.mf-gece .mf-sinif-a{color:#AFC0FF}'
  +'@media(max-width:420px){.mf-pdf-kapak{width:78px}.mf-pdf-baslik{font-size:16px}}';
  var IK_GOZ='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  var IK_IND='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>';
  var cerceveler=[];
  function gece(){return document.documentElement.classList.contains('mf-gece');}
  try{new MutationObserver(function(){cerceveler.forEach(function(f){try{f.contentWindow.postMessage({mfPdf:'tema',gece:gece()},'*');}catch(e){}});}).observe(document.documentElement,{attributes:true,attributeFilter:['class']});}catch(e){}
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
    b.appendChild(el('p','mf-pdf-baslik',m.baslik));
    b.appendChild(el('div','mf-pdf-alt',(m.sinif?[m.sinif+'. Sınıf',m.ders]:[m.sinav,m.ders]).concat(m.soru?[m.soru+' soru']:[],[m.sayfa+' sayfa']).join(' · ')));
    var d=el('div','mf-pdf-dugmeler');
    var g=el('button','mf-pdf-d');g.type='button';g.setAttribute('aria-expanded','false');g.innerHTML=IK_GOZ;var gy=el('span','','Göz at');g.appendChild(gy);
    var i=el('a','mf-pdf-d mf-pdf-ikinci');i.href=TABAN+m.dosya;i.setAttribute('download','');i.setAttribute('aria-label',m.baslik+' dosyasını indir');i.innerHTML=IK_IND;i.appendChild(el('span','','İndir'));
    i.addEventListener('click',function(e){indir(e,i,m);});
    d.appendChild(g);d.appendChild(i);b.appendChild(d);
    ust.appendChild(im);ust.appendChild(b);k.appendChild(ust);
    var fr=null;
    g.addEventListener('click',function(){
      if(fr){cerceveler.splice(cerceveler.indexOf(fr),1);fr.remove();fr=null;g.setAttribute('aria-expanded','false');gy.textContent='Göz at';return;}
      fr=document.createElement('iframe');fr.className='mf-pdf-cerceve';fr.loading='lazy';fr.title=m.baslik+' (PDF görüntüleyici)';
      fr.setAttribute('allowfullscreen','');fr.src=TABAN+'g/?d='+encodeURIComponent(m.id)+'&gom=1'+(gece()?'&gece=1':'');cerceveler.push(fr);
      k.appendChild(fr);g.setAttribute('aria-expanded','true');gy.textContent='Kapat';
    });
    kap.textContent='';kap.appendChild(k);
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
      var S={},sira=[];
      liste.forEach(function(p){if(p.sinif!==sinif)return;var k=sinavKim(p);if(!k)return;if(!S[k]){S[k]=[];sira.push(k);}S[k].push(p);});
      if(!sira.length)return;
      sira.sort(function(a,b){var x=/(\d+)-donem-(\d+)/.exec(a),y=/(\d+)-donem-(\d+)/.exec(b);return (y[1]*10+ +y[2])-(x[1]*10+ +x[2])||a.localeCompare(b);});
      var kut=el('section','mf-sinif-pdf');kut.id='mf-sinif-pdf';
      kut.appendChild(el('h2','mf-sinif-h',sinif+'. Sınıf Yazılıya Hazırlık PDF\'leri'));
      sira.forEach(function(k){
        var P=sinav(liste,k),p=P[0];
        var a=el('a','mf-sinif-a',p.sinif+'. Sınıf '+p.ders+' '+p.unite+'ya Hazırlık');a.href=TABAN+'k/'+k+'/';
        var h=el('h3','mf-sinif-s');h.appendChild(a);kut.appendChild(h);
        P.forEach(function(q){var c=el('div','mf-pdf');c.setAttribute('data-pdf',q.id);c.setAttribute('data-mf-hazir','1');kut.appendChild(c);kur(c,q);});
      });
      hedef.parentNode.insertBefore(kut,hedef);
    }).catch(function(){});
  }
  function basla(){
    try{sinifSayfasi();}catch(e){}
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
    }).catch(function(){
      [].forEach.call(l,function(kap){kap.textContent='';var a=el('a','mf-pdf-hata','PDF listesi yüklenemedi. PDF kataloğuna git.');a.href=TABAN;kap.appendChild(a);});
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',basla);else basla();
})();
