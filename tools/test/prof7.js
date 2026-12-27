require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), tag=process.env.PAGE;
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  for(const spot of (process.env.SPOTS||'start,ford').split(',')){
    if(spot==='ford') await run(()=>{ window.T.at(5,650); }); if(spot==='canyon') await run(()=>{ window.T.at(0,120); }); if(spot==='wall') await run(()=>{ window.T.at(1,60); });
    await pg.waitForTimeout(6000); await pg.screenshot({path:`u_${tag}_${spot}.png`});
    const r=await run(async()=>{ const next=()=>new Promise(requestAnimationFrame); const d=[]; await next(); let p=performance.now(); for(let i=0;i<21;i++){ await next(); const n=performance.now(); d.push(n-p); p=n; } d.sort((a,b)=>a-b); return Math.round(d[10]); });
    console.log(tag,spot,r,'ms');
  }
},{w:800,h:360,dpr:1.6});
