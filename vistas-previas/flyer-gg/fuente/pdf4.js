const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(['E','F','G','H'].map(async k=>{const p=await b.newPage();await p.goto('file://'+process.cwd()+`/op${k}.html`);await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>[...document.querySelectorAll('.h,.t,li')].filter(e=>e.clientWidth&&e.scrollWidth>e.clientWidth+1).map(e=>e.textContent));console.log(k,'overflow',o);
await p.pdf({path:`raw${k}.pdf`,preferCSSPageSize:true,printBackground:true})}));await b.close()})()
