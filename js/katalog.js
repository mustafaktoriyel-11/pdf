(function(){
  'use strict';
  mfTemaDugme(document.getElementById('tema'));
  var izgara=document.getElementById('izgara'),bos=document.getElementById('bos'),hata=document.getElementById('hata'),
      ara=document.getElementById('ara'),durum=document.getElementById('durum'),cipler=document.getElementById('cipler');
  var liste=[],sinif='';
  function tr(s){return String(s||'').toLocaleLowerCase('tr');}
  function boyut(kb){return kb>=1024?(kb/1024).toLocaleString('tr',{maximumFractionDigits:1})+' MB':kb+' KB';}
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function kart(p){
    var li=el('li','kart');
    var a=el('a','kart-ac');a.href='g/?d='+encodeURIComponent(p.id);a.setAttribute('aria-label',p.baslik+' dosyasını aç');
    var r=el('div','kart-r'),im=new Image();im.src=p.kapak;im.alt=p.baslik+' kapak sayfası';im.loading='lazy';im.width=497;im.height=702;r.appendChild(im);
    var g=el('div','kart-g');
    g.appendChild(el('span','kart-t',p.tur));
    g.appendChild(el('h2','kart-b',p.baslik));
    g.appendChild(el('div','kart-s',p.sinif+'. Sınıf · '+p.sinav+' · '+p.unite));
    var m=el('div','kart-m');if(p.soru)m.appendChild(el('span','',p.soru+' soru'+(p.sure_dk?' · '+p.sure_dk+' dk':'')));m.appendChild(el('span','',p.sayfa+' sayfa'));m.appendChild(el('span','',boyut(p.boyut_kb)));g.appendChild(m);
    a.appendChild(r);a.appendChild(g);li.appendChild(a);
    var d=el('a','dgm dgm-c kart-i');d.href=p.dosya;d.setAttribute('download','');d.setAttribute('aria-label',p.baslik+' dosyasını indir');
    d.innerHTML='<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>';
    d.appendChild(document.createTextNode('İndir'));li.appendChild(d);
    return li;
  }
  function ciz(){
    var q=tr(ara.value.trim()),n=0;
    izgara.textContent='';
    liste.forEach(function(p){
      if(sinif&&String(p.sinif)!==sinif)return;
      if(q){var h=tr([p.baslik,p.unite,p.ders,p.tur].concat(p.bolumler||[]).join(' '));if(h.indexOf(q)<0)return;}
      izgara.appendChild(kart(p));n++;
    });
    bos.hidden=n>0;bos.textContent=liste.length?'Aramana uygun PDF bulunamadı.':'Henüz PDF eklenmedi.';
    durum.textContent=n+' PDF listeleniyor';
  }
  cipler.addEventListener('click',function(e){
    var b=e.target.closest('.cip');if(!b)return;
    sinif=b.dataset.s;
    [].forEach.call(cipler.children,function(c){c.setAttribute('aria-pressed',c===b?'true':'false');});
    ciz();
  });
  ara.addEventListener('input',ciz);
  fetch('liste.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){
    liste=(j.pdfler||[]).slice().sort(function(a,b){return String(b.eklenme).localeCompare(String(a.eklenme));});ciz();
  }).catch(function(){hata.hidden=false;});
})();
