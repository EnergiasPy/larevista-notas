const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file:///home/claude/v3d/scene.html');await p.waitForTimeout(1500);
for(const t of process.argv.slice(2)){await p.evaluate(t=>setT(+t),t);await p.screenshot({path:`f_${t}.jpg`,type:'jpeg',quality:80});}
await b.close()})();
