const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const [inp,out]=process.argv.slice(2);
const html=fs.readFileSync(inp,'utf8');const m=html.match(/<meta name="ust-yazi" content="([^"]*)"/);
const ust=m?m[1]:'';const ustRenk=/<meta name="tema" content="turuncu"/.test(html)?'#b85a1c':/<meta name="tema" content="lgs"/.test(html)?'#007A91':/<meta name="tema" content="merakli"/.test(html)?'#A61E45':'#1e3fd8';const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'logo-ikon.png')).toString('base64');const logoTam='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'logo-tam.png')).toString('base64');
const f='font-family:DejaVu Sans,sans-serif;-webkit-print-color-adjust:exact;';
const k=1.333;const px=v=>(v*k).toFixed(2)+'px';
const head=`<div style='${f}width:210mm;padding:0 12.2mm;display:flex;justify-content:space-between;align-items:flex-start;padding-top:0.4mm'><img src='${logoTam}' style='display:block;width:${px(65.24)};height:${px(20.0)};margin-left:${px(-0.83)};margin-top:${px(-1.5)}'><div style='font-size:${px(6.5)};color:${ustRenk};margin-top:7px'>${ust}</div></div>`;
const foot=`<div style='${f}width:210mm;font-size:${px(6.6)};color:#727272;padding-top:${process.env.MF_QR?'0':'7px'}'><div style='border-top:1px solid #ccc;padding:${px(3.5)} 12.2mm 0;display:flex;justify-content:space-between;align-items:center'><span style='display:flex;align-items:center;gap:${px(3)}'><img src='${logo}' style='width:${px(9)};height:${px(9)};margin-left:${px(-0.75)}'>mustafaktoriyel</span>${process.env.MF_QR?`<span style='display:flex;align-items:center;gap:${px(4)};color:#4a5280'>Sınıfta çoğaltıp dağıtabilirsiniz • mustafaktoriyel.com<img src='${process.env.MF_QR}' style='width:${px(34)};height:${px(34)}'></span>`:''}<span>Sayfa <span class="pageNumber"></span> / <span class="totalPages"></span></span></div></div>`;
const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(inp));await p.waitForLoadState('load');
await p.pdf({path:out,format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:head,footerTemplate:foot,
margin:{top:'21.9mm',bottom:'14mm',left:'12.2mm',right:'12.2mm'}});
await b.close()})();
