// share of the frame each part costs (software renderer: pixel work dominates, like on a weak phone GPU)
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  for(const spot of (process.env.SPOTS||'start,ford').split(',')){
    if(spot==='ford') await run(()=>{ window.T.at(5,650); });
    await pg.waitForTimeout(3000);
    const r=await run(async()=>{ const next=()=>new Promise(requestAnimationFrame), G=window.G();
      const ms=async()=>{ await next(); await next(); const d=[]; let p=performance.now(); for(let i=0;i<9;i++){ await next(); const n=performance.now(); d.push(n-p); p=n; } d.sort((a,b)=>a-b); return Math.round(d[4]); };
      const out={}; out.all=await ms();
      for(const [k,list] of Object.entries(G)){ for(const o of list) o.traverse(c=>c.layers.set(3)); out['no '+k]=await ms(); for(const o of list) o.traverse(c=>c.layers.set(0)); }
      out.again=await ms(); return out; });
    console.log(spot,JSON.stringify(r));
  }
},{w:800,h:360,dpr:1});
