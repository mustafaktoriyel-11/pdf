const {chromium}=require('playwright');
(async()=>{const html=process.argv[2], out=process.argv[3];const b=await chromium.launch();
const p=await b.newPage({deviceScaleFactor:3,viewport:{width:800,height:1100}});
await p.goto('file://'+html);await p.waitForTimeout(500);
const s=await p.$$('svg');let n=0;
for(const e of s){const bb=await e.boundingBox();if(!bb||bb.width<60||bb.height<40)continue;
n++;await e.screenshot({path:out+'-svg'+n+'.png'});}
console.log(out, n);await b.close();})();
