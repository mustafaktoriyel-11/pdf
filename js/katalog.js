(function(){
  'use strict';
  mfTemaDugme(document.getElementById('tema'));
  var izgara=document.getElementById('izgara'),bos=document.getElementById('bos'),hata=document.getElementById('hata'),
      ara=document.getElementById('ara'),durum=document.getElementById('durum'),cipler=document.getElementById('cipler');
  var liste=[],filtre='';
  var GRUP={TYT:'TYT',AYT:'AYT','Yazılı':'Yazılıya hazırlık',LGS:'8. Sınıf · LGS','5. Sınıf':'5. Sınıf','6. Sınıf':'6. Sınıf','7. Sınıf':'7. Sınıf','8. Sınıf':'8. Sınıf','9. Sınıf':'9. Sınıf','10. Sınıf':'10. Sınıf','11. Sınıf':'11. Sınıf','Meraklısına':'Meraklısına'};
  /* Ortaokul: LGS (8. sınıf) ve sınıf adıyla kayıtlı konular. ?s=LGS hepsini, ?s=5. Sınıf yalnız o sınıfı gösterir. */
  function orta(s){return s==='LGS'||/^[5-8]\. Sınıf$/.test(s);}
  /* Meraklısına (müfredat dışı) üçüncü taraf: lise ve ortaokulla karışmaz. ?s=Meraklısına&k=Türev tek konu grubunu gösterir. */
  var konu='';
  function yan(s){return s==='Meraklısına'?'mm':orta(s)?'oo':'lise';}
  function tr(s){return String(s||'').toLocaleLowerCase('tr');}
  function boyut(kb){return kb>=1024?(kb/1024).toLocaleString('tr',{maximumFractionDigits:1})+' MB':kb+' KB';}
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function etiket(p){return (p.sinif?[p.sinif+'. Sınıf',p.ders]:[p.sinav,p.ders]).join(' · ');}
  function kart(p){
    var li=el('li','kart');
    var a=el('a','kart-ac');a.href='g/?d='+encodeURIComponent(p.id);a.setAttribute('aria-label',p.baslik+' dosyasını aç');
    var r=el('div','kart-r'),im=new Image();im.src=p.kapak;im.alt=p.baslik+' kapak sayfası';im.loading='lazy';im.width=497;im.height=702;r.appendChild(im);
    var g=el('div','kart-g');
    g.appendChild(el('span','kart-t',p.tur));
    g.appendChild(el('h3','kart-b',p.baslik));
    g.appendChild(el('div','kart-s',etiket(p)));
    var m=el('div','kart-m');if(p.soru)m.appendChild(el('span','',p.soru+' soru'+(p.sure_dk?' · '+p.sure_dk+' dk':'')));m.appendChild(el('span','',p.sayfa+' sayfa'));m.appendChild(el('span','',boyut(p.boyut_kb)));g.appendChild(m);
    a.appendChild(r);a.appendChild(g);li.appendChild(a);
    var d=el('a','dgm dgm-c kart-i');d.href=p.dosya;d.setAttribute('download','');d.setAttribute('aria-label',p.baslik+' dosyasını indir');
    d.innerHTML='<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>';
    d.appendChild(document.createTextNode('İndir'));li.appendChild(d);
    return li;
  }
  function ciz(){
    var q=tr(ara.value.trim()),n=0,son=null;
    izgara.textContent='';
    liste.forEach(function(p){
      if(yan(p.sinav)!==yan(filtre))return;   /* taraflar hiç karışmaz */
      if(konu&&p.ders!==konu)return;
      if(filtre&&filtre!=='LGS'&&p.sinav!==(filtre==='8. Sınıf'?'LGS':filtre))return;
      if(q){var h=tr([p.baslik,p.unite,p.ders,p.tur,p.sinav,p.sinif?p.sinif+'. sınıf':''].concat(p.bolumler||[]).join(' '));if(h.indexOf(q)<0)return;}
      var gr=yan(p.sinav)==='mm'?p.ders:p.sinav;
      if(gr!==son){son=gr;var gl=el('li','grup');gl.appendChild(el('h2','',GRUP[gr]||gr));izgara.appendChild(gl);}
      izgara.appendChild(kart(p));n++;
    });
    bos.hidden=n>0;bos.textContent=liste.length?'Aramana uygun PDF bulunamadı.':'Henüz PDF eklenmedi.';
    durum.textContent=n+' PDF listeleniyor';
  }
  cipler.addEventListener('click',function(e){
    var b=e.target.closest('button.cip');if(!b)return;
    sec(b.dataset.s);
    try{var u=new URL(location.href);if(filtre)u.searchParams.set('s',filtre);else u.searchParams.delete('s');history.replaceState(null,'',u);}catch(e){}
  });
  function sec(s){
    filtre=s||'';
    [].forEach.call(cipler.querySelectorAll('button'),function(c){c.setAttribute('aria-pressed',c.dataset.s===filtre?'true':'false');});
    ciz();
  }
  ara.addEventListener('input',ciz);
  (function(){var u=new URLSearchParams(location.search);var s=u.get('s');if(s&&GRUP[s])filtre=s;if(filtre==='Meraklısına')konu=u.get('k')||'';if(u.get('q'))ara.value=u.get('q');})();
  if(orta(filtre)){
    var ob=filtre==='LGS'?'Ortaokul · LGS PDF\'leri':filtre+' Matematik PDF\'leri';
    document.documentElement.classList.add('mf-lgs');
    /* Ortaokul tarafının kendi düğmeleri; "Lise" öbür tarafa götürür. */
    cipler.textContent='';
    [['Tümü','LGS'],['5. Sınıf','5. Sınıf'],['6. Sınıf','6. Sınıf'],['7. Sınıf','7. Sınıf'],['8. Sınıf','8. Sınıf'],['Lise','']].forEach(function(x){
      var a=el('a','cip',x[0]);a.href=x[1]?'?s='+encodeURIComponent(x[1]):'./';if(x[1]===filtre)a.setAttribute('aria-current','page');cipler.appendChild(a);
    });
    var h1=document.querySelector('main h1'),alt=document.querySelector('main .alt'),logo=document.querySelector('.logo');
    if(h1)h1.textContent=ob;
    if(alt)alt.textContent='Konu özetleri ve yeni nesil testler. Tarayıcıda oku ya da indir.';
    if(logo)logo.href='https://www.mustafaktoriyel.com/p/'+(filtre==='LGS'?'lgs':filtre.charAt(0)+'-sinif-matematik')+'.html';
    document.title=ob+' | MustaFaktoriyel';
  }
  /* Meraklısına tarafı: düğmeler listedeki konu gruplarından (Trigonometri, Türev…) kendiliğinden gelir. */
  function merakliKur(){
    var D=[['Tümü','?s='+encodeURIComponent('Meraklısına'),'']];
    liste.forEach(function(p){if(yan(p.sinav)==='mm'&&!D.some(function(x){return x[2]===p.ders;}))D.push([p.ders,'?s='+encodeURIComponent('Meraklısına')+'&k='+encodeURIComponent(p.ders),p.ders]);});
    cipler.textContent='';
    D.concat([['Lise','./',null]]).forEach(function(x){var a=el('a','cip',x[0]);a.href=x[1];if(x[2]===konu)a.setAttribute('aria-current','page');cipler.appendChild(a);});
  }
  if(yan(filtre)==='mm'){
    document.documentElement.classList.add('mf-mm');cipler.textContent='';
    var mb='Meraklısına PDF\'leri';
    document.querySelector('main h1').textContent=mb;
    document.querySelector('main .alt').textContent='Üniversite 1. sınıf ve lise programından kalkan konular. Tarayıcıda oku ya da indir.';
    document.querySelector('.logo').href='https://www.mustafaktoriyel.com/p/meraklisina.html';
    document.title=mb+' | MustaFaktoriyel';
  }
  fetch('liste.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){
    liste=j.pdfler||[];
    if(yan(filtre)==='mm')merakliKur();
    else if(!orta(filtre)&&liste.some(function(p){return yan(p.sinav)==='mm';})){var ma=el('a','cip','Meraklısına');ma.href='?s='+encodeURIComponent('Meraklısına');cipler.appendChild(ma);}
    sec(filtre);
  }).catch(function(){hata.hidden=false;});
})();
