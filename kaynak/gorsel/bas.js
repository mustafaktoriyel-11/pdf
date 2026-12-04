// node kaynak/gorsel/bas.js girdi.html cikti.png  -> 1200x630 ekran görüntüsü
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [inp,out]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto('file://'+path.resolve(inp));
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out,type:out.endsWith('.jpg')?'jpeg':'png',...(out.endsWith('.jpg')?{quality:88}:{})});await b.close()})();
