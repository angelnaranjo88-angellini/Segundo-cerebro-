const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/flyer.html');await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>[...document.querySelectorAll('h1,h2,li,p,b,.ad,.ig,.cta')].filter(e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth).map(e=>e.textContent));console.log('overflow',o);
await p.pdf({path:'raw.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()
