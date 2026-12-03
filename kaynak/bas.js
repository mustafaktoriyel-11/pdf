const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [inp,out]=process.argv.slice(2);
const html=fs.readFileSync(inp,'utf8');const m=html.match(/<meta name="ust-yazi" content="([^"]*)"/);
const ust=m?m[1]:'';const logo='data:image/svg+xml;base64,'+fs.readFileSync(path.join(__dirname,'logo.svg')).toString('base64');
const f='font-family:DejaVu Sans,sans-serif;-webkit-print-color-adjust:exact;';
const k=1.333;const px=v=>(v*k).toFixed(2)+'px';
const head=`<div style='${f}width:210mm;padding:0 12.2mm;display:flex;justify-content:space-between;align-items:flex-start;padding-top:0.4mm'><div style='display:flex;align-items:center;gap:3px'><img src='${logo}' style='width:25px;height:25px'><div><div style='font-size:${px(7.5)};font-weight:700;color:#0b1a7a;line-height:${px(8)}'>mustafaktoriyel</div><div style='width:${px(9)};height:1px;background:#ff8a1f;margin:1px 0'></div><div style='font-size:${px(3.6)};color:#3a4a8a'>YKS • LGS  Matematik / Geometri</div></div></div><div style='font-size:${px(6.5)};color:#1e3fd8;margin-top:7px'>${ust}</div></div>`;
const foot=`<div style='${f}width:210mm;font-size:${px(6.6)};color:#727272;padding-top:7px'><div style='border-top:1px solid #ccc;padding:${px(3.5)} 12.2mm 0;display:flex;justify-content:space-between;align-items:center'><span style='display:flex;align-items:center;gap:${px(3)}'><img src='${logo}' style='width:${px(12)};height:${px(12)}'>mustafaktoriyel</span><span>Sayfa <span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;
const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(inp));await p.waitForLoadState('load');
await p.pdf({path:out,format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:head,footerTemplate:foot,
margin:{top:'21.9mm',bottom:'14mm',left:'12.2mm',right:'12.2mm'}});
await b.close()})();
