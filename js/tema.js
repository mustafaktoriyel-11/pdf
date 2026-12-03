(function(){
  var h=document.documentElement;
  var IK_AY='<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var IK_GUNES='<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  function boya(b){var g=h.classList.contains('mf-gece');b.innerHTML=g?IK_GUNES:IK_AY;b.setAttribute('aria-label',g?'Gündüz temasına geç':'Gece temasına geç');b.setAttribute('aria-pressed',g?'true':'false');}
  window.mfTemaDugme=function(b){
    if(!b)return;boya(b);
    b.addEventListener('click',function(){h.classList.toggle('mf-gece');try{localStorage.setItem('mf-tema',h.classList.contains('mf-gece')?'gece':'gunduz');}catch(e){}boya(b);});
  };
})();
