/* Soru bankası kitaplığı. Sayfadaki bağlantılar (a.kk) kalır; dolap görünümü bunlardan kurulur. Betik çalışmazsa kitap ızgarası görünür. */
(function(){
var TABAN='https://pdf.mustafaktoriyel.com/kitaplik/';
/* kısa sesler: yalnız dokununca çalar; çalamazsa sayfa aynen işler */
var ses=null,ham={},cozulen={};
['ac','kapak','kapa'].forEach(function(ad){if(window.fetch)ham[ad]=fetch(TABAN+ad+'.mp3?v=2').then(function(r){return r.ok?r.arrayBuffer():null}).catch(function(){return null});});
function cal(ad,gecikme){
 try{var C=window.AudioContext||window.webkitAudioContext;if(!C||!ham[ad])return;if(!ses)ses=new C();if(ses.state!=='running')ses.resume();
  var an=ses.currentTime+(gecikme||0);
  if(!cozulen[ad])cozulen[ad]=ham[ad].then(function(b){return b&&new Promise(function(t,h){ses.decodeAudioData(b.slice(0),t,h)})});
  cozulen[ad].then(function(b){if(!b)return;var k=ses.createBufferSource();k.buffer=b;k.connect(ses.destination);k.start(Math.max(an,ses.currentTime));}).catch(function(){});
 }catch(e){}
}
function kur(kok){
 if(kok.getAttribute('data-hazir'))return;kok.setAttribute('data-hazir','1');
 var raf=kok.querySelector('.kt-raf'),kk=[].slice.call(kok.querySelectorAll('a.kk'));if(!raf||!kk.length||!document.body.animate)return;
 var soru=0,sirt='';
 kk.forEach(function(a,i){soru+=+a.getAttribute('data-n')||0;
  if(i%9===0)sirt+=(i?'</span>':'')+'<span class="ks-sira">';
  sirt+='<span class="sk" style="height:'+[178,170,184,174,180,168,182,172,176][i%9]+'px"><img alt="" src="'+TABAN+'s/'+a.getAttribute('data-k')+'.webp"></span>';});
 sirt+='</span>';
 var d=document.createElement('button');d.type='button';d.className='ks-dolap';d.setAttribute('aria-expanded','false');
 d.innerHTML='<span class="ks-bas"><b>Soru Bankası Kütüphanesi</b><small>'+kk.length+' kitap · '+soru+' soru · açmak için dokun</small></span>'+sirt;
 var ac=document.createElement('div');ac.className='ks-acik';ac.hidden=true;
 ac.innerHTML='<div class="ks-zemin"></div><div class="ks-bas"><b>Soru Bankası Kütüphanesi</b><button type="button" class="ks-kapa">Rafa kaldır ↑</button></div>';
 ac.appendChild(raf);kok.appendChild(d);kok.appendChild(ac);
 var zemin=ac.querySelector('.ks-zemin'),kapa=ac.querySelector('.ks-kapa'),sk=[].slice.call(d.querySelectorAll('.sk')),oynuyor=false,mesgul=false,ANAHTAR='mf-kutuphane:'+location.pathname;
 function az(){return matchMedia('(prefers-reduced-motion: reduce)').matches;}
 function goster(on){d.style.cssText=on?'display:none':'';ac.hidden=!on;d.setAttribute('aria-expanded',on);sk.forEach(function(s){s.style.visibility='';});try{sessionStorage.setItem(ANAHTAR,on?'1':'')}catch(e){}}
 function yer(e){var r=e.getBoundingClientRect();return{x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height};}
 function ucur(acilis){
  if(acilis)ac.classList.add('ucus');
  d.style.cssText='display:block;position:absolute;z-index:5;pointer-events:none;margin:0;width:'+(acilis?d.offsetWidth:ac.offsetWidth)+'px;opacity:'+(acilis?1:0);
  ac.hidden=false;d.style.left=ac.offsetLeft+'px';d.style.top=ac.offsetTop+'px';
  var dr=yer(d),ar=yer(ac),c=kk.map(yer),SURE=acilis?720:600,ARA=acilis?30:18,toplam=SURE+ARA*(kk.length-1),hepsi=[];
  var sahne=document.createElement('div');sahne.className='mf-kitaplik-ucus';document.body.appendChild(sahne);
  kk.forEach(function(k,i){
   var C=c[i],u=document.createElement('div');u.style.cssText='position:absolute;left:'+C.x+'px;top:'+C.y+'px;width:'+C.w+'px;height:'+C.h+'px;will-change:transform';
   var asil=k.querySelector('img'),kapak=asil.cloneNode(),img=sk[i].querySelector('img'),s=img.cloneNode(),sr=yer(img);
   kapak.style.cssText='position:absolute;left:'+asil.offsetLeft+'px;top:'+asil.offsetTop+'px;width:'+asil.offsetWidth+'px;height:'+asil.offsetHeight+'px;transform-origin:'+(C.w/2-asil.offsetLeft)+'px '+(C.h/2-asil.offsetTop)+'px;will-change:transform,opacity';
   s.className='sirt';s.style.cssText='left:'+((C.w-sr.w)/2)+'px;top:'+((C.h-sr.h)/2)+'px;width:'+sr.w+'px;height:'+sr.h+'px;will-change:transform,opacity';
   u.appendChild(kapak);u.appendChild(s);sahne.appendChild(u);
   var dx=(sr.x+sr.w/2)-(C.x+C.w/2),dy=(sr.y+sr.h/2)-(C.y+C.h/2),oy=sr.h/C.h,ox=sr.w/C.w,egim=((i%3)-1)*7+((i%2)?2:-2);
   function P(o){return acilis?o:o.slice().reverse().map(function(f){var g={},a;for(a in f)g[a]=f[a];g.offset=1-f.offset;return g;});}
   var yol=P([{transform:'translate('+dx+'px,'+dy+'px) rotate(0deg)',offset:0},{transform:'translate('+dx+'px,'+(dy-26)+'px) rotate(0deg)',offset:.18},{transform:'translate('+(dx*.4)+'px,'+(dy*.4-44)+'px) rotate('+egim+'deg)',offset:.6},{transform:'translate(0px,0px) rotate(0deg)',offset:1}]);
   var on=P([{transform:'scale('+ox+','+oy+')',opacity:0,offset:0},{transform:'scale('+ox+','+oy+')',opacity:0,offset:.18},{transform:'scale('+(ox+(1-ox)*.35)+','+(oy+(1-oy)*.35)+')',opacity:1,offset:.38},{transform:'scale(1,1)',opacity:1,offset:.82},{transform:'scale(1,1)',opacity:1,offset:1}]);
   var yan=P([{transform:'scale(1,1)',opacity:1,offset:0},{transform:'scale(1,1)',opacity:1,offset:.22},{transform:'scale('+(1+(1/ox-1)*.35)+','+(1+(1/oy-1)*.35)+')',opacity:0,offset:.42},{transform:'scale('+(1/ox)+','+(1/oy)+')',opacity:0,offset:1}]);
   var o={duration:SURE,delay:ARA*(acilis?i:kk.length-1-i),fill:'both',easing:'cubic-bezier(.42,0,.2,1)'};
   hepsi.push(u.animate(yol,o),kapak.animate(on,o),s.animate(yan,o));
  });
  sk.forEach(function(e){e.style.visibility='hidden';});kk.forEach(function(e){e.style.visibility='hidden';});
  var oran='scaleY('+Math.min(1,dr.h/ar.h)+')';
  hepsi.push(zemin.animate([{transform:acilis?oran:'scaleY(1)'},{transform:acilis?'scaleY(1)':oran}],{duration:acilis?700:600,delay:acilis?0:toplam-600,fill:'both',easing:'cubic-bezier(.4,0,.2,1)'}));
  hepsi.push(d.animate([{opacity:acilis?1:0},{opacity:acilis?0:1}],{duration:acilis?380:360,delay:acilis?90:toplam-420,fill:'both',easing:'ease-in-out'}));
  var bekleyen=hepsi.length;
  function son(){if(--bekleyen)return;kk.forEach(function(e){e.style.visibility='';});goster(acilis);hepsi.forEach(function(a){a.cancel();});sahne.remove();ac.classList.remove('ucus');oynuyor=false;}
  hepsi.forEach(function(a){a.pause();a.onfinish=son;});
  requestAnimationFrame(function(){requestAnimationFrame(function(){hepsi.forEach(function(a){a.play();});
   if(acilis)setTimeout(function(){ac.classList.remove('ucus');},toplam*.28);else ac.classList.add('ucus');});});
 }
 d.addEventListener('click',function(){if(oynuyor)return;if(az()){goster(true);return;}oynuyor=true;cal('ac');ucur(true);});
 kapa.addEventListener('click',function(){if(oynuyor)return;if(az()){goster(false);return;}oynuyor=true;
  d.style.cssText='display:block;position:absolute;visibility:hidden;margin:0;width:'+ac.offsetWidth+'px';var kisalma=ac.offsetHeight-d.offsetHeight;d.style.cssText='display:none';
  var sinir=Math.max(0,document.documentElement.scrollHeight-kisalma-innerHeight);
  if(scrollY>sinir+1){scrollTo({top:sinir,behavior:'smooth'});cal('kapa',.42);setTimeout(function(){ucur(false);},420);}else{cal('kapa');ucur(false);}});
 /* kitaba dokununca: ortaya gelir, kapağı açılır, sayfaya gider */
 kk.forEach(function(a){a.addEventListener('click',function(e){
  if(e.ctrlKey||e.metaKey||e.shiftKey||az())return;e.preventDefault();if(mesgul||oynuyor)return;mesgul=true;
  var r=a.getBoundingClientRect(),img=a.querySelector('img'),o=document.createElement('div'),k=document.createElement('div');
  o.className='mf-kitaplik-ort';k.className='mf-kitaplik-ac';
  k.style.cssText='left:'+r.left+'px;top:'+r.top+'px;width:'+r.width+'px;height:'+r.height+'px';
  k.innerHTML='<div class="ic"><b></b></div><div class="kapak"></div>';k.querySelector('b').textContent=a.getAttribute('data-t');
  var i2=img.cloneNode();i2.style.cssText='margin:0;max-width:none;border-radius:0;left:'+img.offsetLeft+'px;top:'+img.offsetTop+'px;width:'+img.offsetWidth+'px;height:'+img.offsetHeight+'px';k.querySelector('.kapak').appendChild(i2);
  document.body.appendChild(o);document.body.appendChild(k);a.style.visibility='hidden';void k.offsetWidth;
  var s=Math.min(2,innerWidth*.58/r.width);o.style.opacity=1;
  k.style.transform='translate('+(innerWidth/2-r.width*s/2-r.left)+'px,'+((innerHeight-r.height*s)/2-r.top)+'px) scale('+s+')';
  cal('kapak',.43);
  setTimeout(function(){k.classList.add('ac');},430);
  function sil(){o.remove();k.remove();a.style.visibility='';mesgul=false;}
  setTimeout(function(){location.href=a.href;setTimeout(sil,900);},1250);
  window.addEventListener('pageshow',function(ev){if(ev.persisted)sil();},{once:true});
 });});
 /* kitap sayfasından geri dönen, kütüphaneyi açık bulur */
 try{if(sessionStorage.getItem(ANAHTAR))goster(true)}catch(e){}
 [].forEach.call(kok.querySelectorAll('img'),function(i){i.decode&&i.decode().catch(function(){});});
}
[].forEach.call(document.querySelectorAll('.mf-kitaplik'),kur);
})();
