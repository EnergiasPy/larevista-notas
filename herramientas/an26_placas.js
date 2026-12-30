const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:1400},deviceScaleFactor:1});
await p.goto('file:///home/claude/an26/p.html');await p.waitForTimeout(800);
for(let i=1;i<=10;i++){await (await p.$('#s'+i)).screenshot({path:`/home/claude/an26/c${i}.jpg`,type:'jpeg',quality:92})}
await b.close()})()
