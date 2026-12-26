// Kullanım: NODE_PATH=/opt/node-tools/node_modules node kaynak/ozet-pilot-oran/tasma.js kaynak/<id>/konu-ozeti.html
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:701,height:1100}});
await p.emulateMedia({media:'print'});await p.goto('file://'+path.resolve(process.argv[2]));await p.waitForLoadState('load');
console.log('taşan sayfalar:',JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.sayfa')].map((s,i)=>{
const a=s.getBoundingClientRect().bottom;return [...s.querySelectorAll('.hata')].some(h=>h.getBoundingClientRect().bottom>a+1)?i+1:0}).filter(Boolean))));
await b.close()})();
