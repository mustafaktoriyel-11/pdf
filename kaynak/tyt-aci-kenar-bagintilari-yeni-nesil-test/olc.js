// uret.py yardimcisi: her SVG'nin icerik kutusunu olcer, yaziya degen cizgi / yazi bulur.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const svgs=JSON.parse(fs.readFileSync(process.argv[2]));
const b=await chromium.launch(),p=await b.newPage();
await p.setContent('<body>'+svgs.map(s=>s.replace('class="sk" data-n="0"','width="600" height="600" style="overflow:visible"')).join('')+'</body>');
const r=await p.evaluate(()=>[...document.querySelectorAll('body>svg')].map(s=>{
 const k=s.getBBox(),sorun=[];
 const inv=s.getScreenCTM().inverse();
 const map=(el,x,y)=>{const m=inv.multiply(el.getScreenCTM());return [m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]};
 const T=[...s.querySelectorAll('text')].filter(t=>t.textContent!=='.').map(t=>{const q=t.getBBox();return {s:t.textContent,x0:q.x+.5,x1:q.x+q.width-.5,y0:q.y+q.height*.2,y1:q.y+q.height*.8}});
 for(const el of s.querySelectorAll('line,path,polygon,polyline,circle,rect,ellipse')){
  const st=el.getAttribute('stroke'),fl=el.getAttribute('fill');
  const cizgi=st&&st!=='none';if(!cizgi&&(!fl||fl==='none'))continue;
  const w=cizgi?+(el.getAttribute('stroke-width')||1)/2:0;const L=el.getTotalLength();
  for(const t of T){for(let d=0;d<=L;d+=.7){const q=el.getPointAtLength(d),[x,y]=map(el,q.x,q.y);
    if(x>t.x0-w&&x<t.x1+w&&y>t.y0-w&&y<t.y1+w){sorun.push(t.s+' <- '+el.tagName+' '+(st||fl));break}}}}
 for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],c=T[j];if(a.x0<c.x1&&c.x0<a.x1&&a.y0<c.y1&&c.y0<a.y1)sorun.push('yazi-yazi '+a.s+' / '+c.s)}
 return {kutu:[k.x,k.y,k.width,k.height],sorun:[...new Set(sorun)]}}));
console.log(JSON.stringify(r));await b.close()})();
