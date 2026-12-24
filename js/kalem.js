/* PDF üzerinde kalem: kalem, fosforlu, silgi, geri/ileri al. Mantık MF Odak'taki kalemden uyarlandı.
   Çizgiler sayfaya oranlı (0..1) saklanır, yakınlaştırınca kaymaz. Cihazda IndexedDB'de durur. */
export function kalemKur({id,kap,sayfalar,ust,olay}){
  const RENK={k:['#141B3F','#1E3BD6','#D02A2A','#168A52'],f:['#FFD83D','#7BE38B','#FF9EC4','#8CCBFF']};
  const RAD={k:['Lacivert','Mavi','Kırmızı','Yeşil'],f:['Sarı','Yeşil','Pembe','Mavi']};
  const KAL={k:[.0017,.0028,.0046],f:[.014,.022,.034]};
  const A={arac:'k',renk:{k:1,f:0},kal:{k:1,f:1}};
  try{const o=JSON.parse(localStorage.getItem('mf-kalem-ayar'));if(o){for(const t of['k','f']){if(o.renk[t] in RENK[t])A.renk[t]=o.renk[t];if(o.kal[t] in KAL[t])A.kal[t]=o.kal[t];}}}catch(e){}
  const ayarYaz=()=>{try{localStorage.setItem('mf-kalem-ayar',JSON.stringify({renk:A.renk,kal:A.kal}));}catch(e){}};
  let N={},geri=[],ileri=[],acik=false,c=null,kalemVar=false,penT=0,parmak={},kay=null,atalet=0;
  const yuv=x=>Math.round(x*1e4)/1e4,liste=n=>N[n]||(N[n]=[]);
  const DPR=()=>Math.min(devicePixelRatio||1,2);

  /* ---- saklama ---- */
  let vt=null,yazT=0,hazir;
  const ac=()=>vt||(vt=new Promise((ok,h)=>{const r=indexedDB.open('mf-kalem',1);r.onupgradeneeded=()=>r.result.createObjectStore('cizim');r.onsuccess=()=>ok(r.result);r.onerror=()=>h(r.error);}));
  const oku=async()=>{const d=await ac();return new Promise((ok,h)=>{const r=d.transaction('cizim').objectStore('cizim').get(id);r.onsuccess=()=>ok(r.result);r.onerror=()=>h(r.error);});};
  async function yazSimdi(){clearTimeout(yazT);yazT=0;try{const d=await ac(),t=d.transaction('cizim','readwrite'),o=t.objectStore('cizim');for(const n in N)if(!N[n].length)delete N[n];if(Object.keys(N).length)o.put({v:1,t:Date.now(),s:N},id);else o.delete(id);t.onerror=uyar;}catch(e){uyar();}}
  let uyarildi=false;function uyar(){if(uyarildi)return;uyarildi=true;bildir('Çizimler bu tarayıcıda saklanamıyor. Sayfayı kapatırsan gider.');}
  function yaz(){clearTimeout(yazT);yazT=setTimeout(yazSimdi,700);durum();}
  addEventListener('pagehide',()=>{if(yazT)yazSimdi();});document.addEventListener('visibilitychange',()=>{if(document.hidden&&yazT)yazSimdi();});
  hazir=oku().then(o=>{if(o&&o.s){N=o.s;hepsi();durum();}}).catch(()=>{});

  /* ---- çizim ---- */
  function parca(x,p,q,k,W,H,w){
    const x0=p[2*k-2]*W,y0=p[2*k-1]*H,x1=p[2*k]*W,y1=p[2*k+1]*H,x2=p[2*k+2]*W,y2=p[2*k+3]*H,ax=k===1?x0:(x0+x1)/2,ay=k===1?y0:(y0+y1)/2;
    x.lineWidth=Math.max(1,w*W*(q&&q[k]||1));x.beginPath();x.moveTo(ax,ay);x.quadraticCurveTo(x1,y1,(x1+x2)/2,(y1+y2)/2);x.stroke();
  }
  function cizgi(x,s,W,H){
    const p=s.p,n=p.length/2;x.save();x.lineJoin='round';x.lineCap=s.t==='f'?'butt':'round';x.strokeStyle=s.r;x.lineWidth=Math.max(1,s.w*W);if(s.t==='f')x.globalAlpha=.5;
    if(s.t==='k'&&n>2){for(let k=1;k<n-1;k++)parca(x,p,s.q,k,W,H,s.w);x.lineWidth=Math.max(1,s.w*W*(s.q&&s.q[n-1]||1));x.beginPath();x.moveTo((p[2*n-4]+p[2*n-2])/2*W,(p[2*n-3]+p[2*n-1])/2*H);x.lineTo(p[2*n-2]*W,p[2*n-1]*H);x.stroke();}
    else{x.lineWidth=Math.max(1,s.w*W*(s.q&&s.q[0]||1));x.beginPath();x.moveTo(p[0]*W,p[1]*H);x.lineTo(n>1?p[2*n-2]*W:p[0]*W+.1,p[2*n-1]*H);x.stroke();}
    x.restore();
  }
  const gorunur=new Set();
  function katman(i){
    const s=sayfalar[i];let k=s.kal;
    if(!k){k=document.createElement('canvas');k.className='kal';s.kal=k;}
    if(k.parentNode!==s.el)s.el.appendChild(k);
    const W=Math.max(1,Math.round(s.el.clientWidth*DPR())),H=Math.max(1,Math.round(s.el.clientHeight*DPR()));
    if(k.width!==W||k.height!==H){k.width=W;k.height=H;}
    return k;
  }
  function boya(i){
    const s=sayfalar[i];if(!s)return;
    if(!gorunur.has(i)||!(N[i]&&N[i].length)){if(s.kal){s.kal.width=s.kal.height=0;s.kal.remove();s.kal=null;}return;}
    const k=katman(i),x=k.getContext('2d');x.clearRect(0,0,k.width,k.height);for(const st of N[i])cizgi(x,st,k.width,k.height);
  }
  function hepsi(){gorunur.forEach(boya);}
  const go=new IntersectionObserver(es=>es.forEach(e=>{const i=+e.target.dataset.i;if(e.isIntersecting)gorunur.add(i);else gorunur.delete(i);boya(i);}),{root:kap,rootMargin:'60% 0px'});
  sayfalar.forEach(s=>go.observe(s.el));

  /* canlı çizgi: görünen alan boyutunda iki katman (biten kısım + kalemin ucu) */
  const cv=[0,1].map(()=>{const k=document.createElement('canvas');k.className='kal-canli';k.setAttribute('aria-hidden','true');return k;});
  let murekkep=null;
  function canliKur(){
    const r=kap.getBoundingClientRect(),d=DPR(),W=Math.round(r.width*d),H=Math.round(r.height*d);
    c.x=cv.map(k=>{if(k.width!==W||k.height!==H){k.width=W;k.height=H;}k.style.cssText=`left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px`;if(!k.parentNode)document.body.appendChild(k);
      const x=k.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);x.setTransform(d,0,0,d,(c.r.left-r.left)*d,(c.r.top-r.top)*d);x.lineJoin='round';x.lineCap=c.st.t==='f'?'butt':'round';x.strokeStyle=c.st.r;return x;});
    if(c.pen&&murekkep===null&&navigator.ink&&navigator.ink.requestPresenter){murekkep=0;navigator.ink.requestPresenter({presentationArea:cv[1]}).then(p=>murekkep=p).catch(()=>{});}
    canliCiz();
  }
  function sil2(x){x.save();x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,x.canvas.width,x.canvas.height);x.restore();}
  function canliBitir(b){if(b&&b.x)b.x.forEach(sil2);}
  function plan(){if(!c.raf)c.raf=requestAnimationFrame(()=>{if(c){c.raf=0;canliCiz();}});}
  function canliCiz(){
    const [x,y]=c.x,s=c.st,p=s.p,W=c.r.width,H=c.r.height,n=p.length/2;
    if(s.t==='f'||c.duz){sil2(x);sil2(y);cizgi(x,s,W,H);return;}
    while(c.di<=n-2){parca(x,p,s.q,c.di,W,H,s.w);c.di++;}
    sil2(y);y.lineWidth=Math.max(1,s.w*W*(c.pen?c.qs:1));y.beginPath();
    if(n<2){y.moveTo(p[0]*W,p[1]*H);y.lineTo(p[0]*W+.1,p[1]*H);}
    else{y.moveTo((n>2?(p[2*n-4]+p[2*n-2])/2:p[0])*W,(n>2?(p[2*n-3]+p[2*n-1])/2:p[1])*H);y.lineTo(p[2*n-2]*W,p[2*n-1]*H);(c.tah||[]).forEach(q=>y.lineTo(q[0]*W,q[1]*H));}
    y.stroke();
  }
  const uc=e=>.6+.7*(e.pressure>0?Math.min(1,e.pressure*1.5):.6);
  const oran=e=>[(e.clientX-c.r.left)/c.r.width,(e.clientY-c.r.top)/c.r.height];
  function ekle(e){
    const p=c.st.p,[x,y]=oran(e);if(Math.abs((x-p[p.length-2])*c.r.width)+Math.abs((y-p[p.length-1])*c.r.height)<.5)return;
    p.push(yuv(x),yuv(y));if(c.pen){c.qs=c.qs*.45+uc(e)*.55;c.st.q.push(Math.round(c.qs*100)/100);}
  }
  /* uç yarım saniye durursa ve çizgi kabaca düzse cetvel çizgisine döner */
  function duzUc(q){
    const p=c.st.p,W=c.r.width,H=c.r.height;let dx=(q[0]-p[0])*W,dy=(q[1]-p[1])*H;const L=Math.hypot(dx,dy),a=Math.atan2(dy,dx),k=Math.round(a/(Math.PI/4))*Math.PI/4;
    if(Math.abs(a-k)<.07){dx=Math.cos(k)*L;dy=Math.sin(k)*L;}c.st.p=[p[0],p[1],yuv(p[0]+dx/W),yuv(p[1]+dy/H)];
  }
  function duzDene(b){
    if(c!==b||c.duz||c.st.t!=='k')return;const p=c.st.p,n=p.length,W=c.r.width,H=c.r.height,ax=p[0]*W,ay=p[1]*H,vx=p[n-2]*W-ax,vy=p[n-1]*H-ay,L=Math.hypot(vx,vy);if(n<8||L<40)return;
    let m=0,yl=0,px=ax,py=ay;for(let i=2;i<n;i+=2){const x=p[i]*W,y=p[i+1]*H;m=Math.max(m,Math.abs((x-ax)*vy-(y-ay)*vx)/L);yl+=Math.hypot(x-px,y-py);px=x;py=y;}
    if(m>Math.max(6,L*.06)||yl>L*1.2)return;
    c.duz=true;if(c.st.q){c.st.w*=c.st.q.reduce((a,b)=>a+b,0)/c.st.q.length;delete c.st.q;}duzUc([p[n-2],p[n-1]]);if(navigator.vibrate)try{navigator.vibrate(12);}catch(e){}canliCiz();
  }
  function duzIzle(e){if(!c.d0||Math.abs(e.clientX-c.d0[0])+Math.abs(e.clientY-c.d0[1])>4){c.d0=[e.clientX,e.clientY];clearTimeout(c.dT);const b=c;c.dT=setTimeout(()=>duzDene(b),550);}}

  /* ---- silgi: dokunulan çizgiyi bütün siler ---- */
  function silgi(evs){
    const L=N[c.i]||[],W=c.r.width,H=c.r.height;let d=false;
    const iz=[];for(const e of evs){const q=oran(e),x=q[0]*W,y=q[1]*H,s=c.son||[x,y],a=Math.max(1,Math.ceil(Math.hypot(x-s[0],y-s[1])/6));for(let k=1;k<=a;k++)iz.push([s[0]+(x-s[0])*k/a,s[1]+(y-s[1])*k/a]);c.son=[x,y];} // hızlı harekette ara noktalar
    for(const [qx,qy] of iz){
      for(let i=L.length-1;i>=0;i--){const p=L[i].p,y=Math.max(12,L[i].w*W/2);let v=false;
        for(let j=0;j<p.length&&!v;j+=2){const bx=p[j]*W,by=p[j+1]*H,ax=j?p[j-2]*W:bx,ay=j?p[j-1]*H:by,vx=bx-ax,vy=by-ay,l=vx*vx+vy*vy,t=l?Math.max(0,Math.min(1,((qx-ax)*vx+(qy-ay)*vy)/l)):0;v=Math.hypot(ax+t*vx-qx,ay+t*vy-qy)<=y;}
        if(v){c.sil.push({n:c.i,i,st:L.splice(i,1)[0]});d=true;}}}
    if(d)boya(c.i);
  }

  /* ---- işlem yığını ---- */
  function islem(o){geri.push(o);if(geri.length>200)geri.shift();ileri=[];yaz();}
  const say=o=>new Set(o.l.map(a=>a.n)).forEach(n=>{gorunur.has(n)&&boya(n);});
  function koy(o){for(let k=o.l.length-1;k>=0;k--){const a=o.l[k];liste(a.n).splice(a.i,0,a.st);}}
  function al(o){for(const a of o.l){const L=liste(a.n),i=L.indexOf(a.st);if(i>=0)L.splice(i,1);}}
  function geriAl(){const o=geri.pop();if(!o)return;o.ekle?al(o):koy(o);ileri.push(o);say(o);yaz();}
  function ileriAl(){const o=ileri.pop();if(!o)return;o.ekle?koy(o):al(o);geri.push(o);say(o);yaz();}
  function temizle(ns){const l=[];ns.forEach(n=>(N[n]||[]).forEach(st=>l.push({n,i:0,st})));if(!l.length)return;ns.forEach(n=>{let i=0;l.filter(a=>a.n===n).forEach(a=>a.i=0);N[n]=[];});islem({ekle:false,l});say({l});}

  /* ---- dokunuş ---- */
  const orta=()=>{const a=Object.values(parmak);return a.length?{n:a.length,x:a.reduce((t,p)=>t+p.x,0)/a.length,y:a.reduce((t,p)=>t+p.y,0)/a.length}:null;};
  function vazgec(){if(!c)return;const b=c;c=null;cancelAnimationFrame(b.raf);clearTimeout(b.dT);canliBitir(b);if(b.sil&&b.sil.length)islem({ekle:false,l:b.sil});}
  function bas(e){
    if(!acik||e.target.closest('a,button'))return;cancelAnimationFrame(atalet);menuKapat();
    const pen=e.pointerType==='pen',dok=e.pointerType==='touch';
    if(e.pointerType==='mouse'&&e.button!==0)return;
    if(pen){if(!kalemVar){kalemVar=true;kap.classList.add('kalemli');}parmak={};kay=null;if(c&&c.id!==e.pointerId)vazgec();penT=Date.now();}
    if(dok&&((c&&c.pen)||Date.now()-penT<350||(kalemVar&&Math.max(e.width||0,e.height||0)>44)))return; // avuç içi
    if(dok){
      const coklu=Object.keys(parmak).length>0;parmak[e.pointerId]={x:e.clientX,y:e.clientY};
      if(coklu||kalemVar){vazgec();const o=orta();kay={...o,t:performance.now(),vx:0,vy:0};return;}
    }
    let i=-1;for(let k=0;k<sayfalar.length;k++){const r=sayfalar[k].el.getBoundingClientRect();if(e.clientY>=r.top&&e.clientY<=r.bottom&&e.clientX>=r.left&&e.clientX<=r.right){i=k;break;}if(r.top>innerHeight)break;}
    if(i<0)return;e.preventDefault();try{kap.setPointerCapture(e.pointerId);}catch(x){}
    const r=sayfalar[i].el.getBoundingClientRect(),t=pen&&(e.buttons&34)?'s':A.arac;
    c={id:e.pointerId,i,r,pen,raf:0,di:1};
    if(t==='s'){c.sil=[];silgi([e]);return;}
    const q=oran(e);c.st={t,r:RENK[t][A.renk[t]],w:KAL[t][A.kal[t]]*(t==='k'?Math.min(1,Math.max(.62,700/r.width)):1),p:[yuv(q[0]),yuv(q[1])]};
    c.pen=pen;if(pen&&t==='k'){c.qs=uc(e);c.st.q=[Math.round(c.qs*100)/100];}else c.qs=1;if(!(pen&&t==='k'))c.pen=false;c.kalem=pen;
    canliKur();
  }
  function hareket(e){
    if(!acik)return;if(e.pointerType==='pen')penT=Date.now();
    if(parmak[e.pointerId]){parmak[e.pointerId]={x:e.clientX,y:e.clientY};
      if(!c||c.id!==e.pointerId){const o=orta();if(kay&&kay.n===1&&o.n===1){const t=performance.now(),dt=Math.max(1,t-kay.t),dx=o.x-kay.x,dy=o.y-kay.y;kap.scrollLeft-=dx;kap.scrollTop-=dy;kay={...o,t,vx:kay.vx*.6+dx/dt*.4,vy:kay.vy*.6+dy/dt*.4};}return;}}
    if(!c||c.id!==e.pointerId)return;e.preventDefault();
    let L=e.getCoalescedEvents?e.getCoalescedEvents():[];if(!L.length)L=[e];const son=L[L.length-1];
    if(c.sil){silgi(L);return;}
    if(c.st.t==='f'){const p=c.st.p,q=oran(son),dx=(q[0]-p[0])*c.r.width,dy=(q[1]-p[1])*c.r.height;c.st.p=[p[0],p[1],yuv(q[0]),Math.abs(dy)<Math.max(10,Math.abs(dx)*.12)?p[1]:yuv(q[1])];plan();return;}
    if(c.duz){duzUc(oran(son));plan();return;}
    L.forEach(ekle);duzIzle(son);
    c.tah=[];if(murekkep&&c.pen){try{murekkep.updateInkTrailStartPoint(e,{color:c.st.r,diameter:Math.max(1,c.st.w*c.r.width*c.qs)});}catch(x){murekkep=0;}}
    else if(e.getPredictedEvents)c.tah=e.getPredictedEvents().slice(0,2).map(oran);
    plan();
  }
  function birak(e){
    if(parmak[e.pointerId]){const k=kay;delete parmak[e.pointerId];const o=orta();kay=o?{...o,t:performance.now(),vx:0,vy:0}:null;
      if(k&&!o&&k.n===1&&performance.now()-k.t<60)suz(k.vx,k.vy);}
    if(!c||c.id!==e.pointerId)return;const b=c;if(b.kalem||e.pointerType==='pen')penT=Date.now();
    if(b.sil){c=null;if(b.sil.length)islem({ekle:false,l:b.sil});return;}
    cancelAnimationFrame(b.raf);clearTimeout(b.dT);
    if(e.type!=='pointercancel'&&b.st.t==='k'&&!b.duz)ekle(e);
    const st=b.st;c=null;
    if((e.type==='pointercancel'&&st.p.length<4)||(st.t==='f'&&(st.p.length<4||Math.hypot((st.p[2]-st.p[0])*b.r.width,(st.p[3]-st.p[1])*b.r.height)<6))){canliBitir(b);return;}
    const L=liste(b.i);L.push(st);gorunur.add(b.i);const k=katman(b.i);if(L.length===1)boya(b.i);else cizgi(k.getContext('2d'),st,k.width,k.height);
    canliBitir(b);islem({ekle:true,l:[{n:b.i,i:L.length-1,st}]});
  }
  function suz(vx,vy){let t0=performance.now();const f=t=>{const dt=Math.min(40,t-t0);t0=t;kap.scrollLeft-=vx*dt;kap.scrollTop-=vy*dt;const s=Math.pow(.996,dt);vx*=s;vy*=s;if(Math.hypot(vx,vy)>.03)atalet=requestAnimationFrame(f);};atalet=requestAnimationFrame(f);}
  kap.addEventListener('pointerdown',bas);kap.addEventListener('pointermove',hareket);kap.addEventListener('pointerup',birak);kap.addEventListener('pointercancel',birak);
  kap.addEventListener('contextmenu',e=>{if(acik)e.preventDefault();});
  kap.addEventListener('touchstart',e=>{if(acik&&e.touches.length===1&&!e.target.closest('a,button')&&e.cancelable)e.preventDefault();},{passive:false});

  /* ---- araç çubuğu ---- */
  const IK={k:'<path d="M4 20l1.2-4.6L16.4 4.2a2 2 0 0 1 2.8 0l.6.6a2 2 0 0 1 0 2.8L8.6 18.8z"/><path d="M14.5 6.1l3.4 3.4"/>',f:'<path d="M9 14.5l-2.5 2.5V20h4l2-2"/><path d="M9 14.5L17 5l3.5 3.5-8.5 9z"/><path d="M4 22h9"/>',s:'<path d="M8.5 19.5L3.8 14.8a2 2 0 0 1 0-2.8l8-8a2 2 0 0 1 2.8 0l5.4 5.4a2 2 0 0 1 0 2.8l-7.3 7.3z"/><path d="M8 8l8.5 8.5M8.5 19.5H20"/>',g:'<path d="M8 5L4 9l4 4"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',i:'<path d="M16 5l4 4-4 4"/><path d="M20 9H10a6 6 0 0 0 0 12h3"/>',m:'<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>'};
  const ik=k=>`<svg class="ikon" viewBox="0 0 24 24" aria-hidden="true">${IK[k]}</svg>`;
  const bar=document.createElement('div');bar.className='kal-bar';bar.hidden=true;bar.setAttribute('role','toolbar');bar.setAttribute('aria-label','Çizim araçları');
  bar.innerHTML=`<div class="kal-menu" hidden><p>Kalınlık</p><div class="kal-kl">${['İnce','Orta','Kalın'].map((a,i)=>`<button type="button" data-kl="${i}"><i style="height:${[2,4,8][i]}px"></i>${a}</button>`).join('')}</div><button type="button" data-is="i">${ik('i')}İleri al</button><button type="button" data-is="ts">Bu sayfayı temizle</button><button type="button" data-is="th">Hepsini temizle</button></div>`+
   ['k','f','s'].map((t,i)=>`<button type="button" class="kal-d" data-a="${t}" aria-label="${['Kalem','Fosforlu kalem','Silgi'][i]}" title="${['Kalem','Fosforlu kalem','Silgi'][i]}">${ik(t)}</button>`).join('')+
   `<span class="kal-r" role="group" aria-label="Renk">${[0,1,2,3].map(i=>`<button type="button" data-r="${i}"><i></i></button>`).join('')}</span><button type="button" class="kal-d" data-is="g" aria-label="Geri al" title="Geri al">${ik('g')}</button><button type="button" class="kal-d" data-is="m" aria-label="Diğer çizim seçenekleri" title="Diğer" aria-expanded="false">${ik('m')}</button>`;
  document.body.appendChild(bar);const menu=bar.querySelector('.kal-menu'),B=s=>bar.querySelector(s);
  function menuKapat(){if(menu.hidden)return;menu.hidden=true;B('[data-is=m]').setAttribute('aria-expanded','false');B('[data-is=th]').textContent='Hepsini temizle';}
  function durum(){
    bar.querySelectorAll('[data-a]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.a===A.arac));
    const t=A.arac==='s'?null:A.arac;B('.kal-r').classList.toggle('kapali',!t);
    bar.querySelectorAll('[data-r]').forEach((b,i)=>{const u=t||'k';b.disabled=!t;b.firstChild.style.background=RENK[u][i];b.setAttribute('aria-label',RAD[u][i]);b.setAttribute('aria-pressed',!!t&&A.renk[t]===i);});
    bar.querySelectorAll('[data-kl]').forEach((b,i)=>{b.disabled=!t;b.setAttribute('aria-pressed',!!t&&A.kal[t]===i);});
    B('[data-is=g]').disabled=!geri.length;B('[data-is=i]').disabled=!ileri.length;
    const i=olay.sayfa();B('[data-is=ts]').disabled=!(N[i]&&N[i].length);B('[data-is=th]').disabled=!Object.values(N).some(l=>l.length);
  }
  bar.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b)return;const d=b.dataset;
    if(d.a){if(A.arac===d.a&&d.a!=='s'){menu.hidden=!menu.hidden;}else{A.arac=d.a;menuKapat();}durum();return;}
    if(d.r){A.renk[A.arac]=+d.r;ayarYaz();durum();return;}
    if(d.kl){A.kal[A.arac]=+d.kl;ayarYaz();durum();return;}
    if(d.is==='g')geriAl();if(d.is==='i')ileriAl();
    if(d.is==='m'){const a=menu.hidden;durum();if(a){menu.hidden=false;b.setAttribute('aria-expanded','true');}else menuKapat();}
    if(d.is==='ts'){temizle([olay.sayfa()]);menuKapat();}
    if(d.is==='th'){if(b.textContent!=='Emin misin? Dokun, sil'){b.textContent='Emin misin? Dokun, sil';return;}temizle(Object.keys(N).map(Number));menuKapat();bildir('Çizimler temizlendi. Geri al ile dönebilirsin.');}
  });
  let bT=0;const bl=document.createElement('p');bl.className='kopya kal-bil';bl.hidden=true;bl.setAttribute('role','status');document.body.appendChild(bl);
  function bildir(m){bl.textContent=m;bl.hidden=false;clearTimeout(bT);bT=setTimeout(()=>bl.hidden=true,4200);}
  addEventListener('keydown',e=>{if(!acik||!(e.ctrlKey||e.metaKey)||e.key.toLowerCase()!=='z')return;e.preventDefault();e.shiftKey?ileriAl():geriAl();});
  function ayarla(a){
    acik=a;if(!a){vazgec();parmak={};kay=null;menuKapat();}kap.classList.toggle('cizim',a);document.documentElement.classList.toggle('cizimde',a);bar.hidden=!a;durum();
    if(a){try{if(!localStorage.getItem('mf-kalem-ipucu')){localStorage.setItem('mf-kalem-ipucu','1');bildir(matchMedia('(pointer:coarse)').matches?'Tek parmak ya da kalem çizer. Kaydırmak için iki parmak kullan.':'Fareyle ya da kalemle çiz, tekerlekle kaydır.');}}catch(e){}}
  }
  durum();
  return {ayarla,acikMi:()=>acik,yenile:hepsi,vazgec,hazir,sayfaDegisti:()=>{if(!menu.hidden)durum();}};
}
