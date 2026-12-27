require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  console.log(JSON.stringify(await run(()=>{ window.sim.lock=true; window.T.at(5,300); const w=window.G.world, W={n:w.colliders.len(),bodies:w.bodies.len()};
    const time=(f,n=120)=>{ f(); const a=performance.now(); for(let i=0;i<n;i++) f(); return +((performance.now()-a)/n).toFixed(2); };
    W.step=time(()=>w.step()); W.queryRebuild=time(()=>w.queryPipeline.update(w.colliders));
    const q=w.queryPipeline, real=q.update; q.update=()=>{}; W.stepWithout=time(()=>w.step()); q.update=real; return W; })));
},{w:400,h:200,dpr:1});
