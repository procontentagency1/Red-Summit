require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  const t0=Date.now(); await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  console.log('crossings',JSON.stringify(await run(()=>window.T.cross())));
  console.log('whole trail',JSON.stringify(await run(()=>window.T.fork(5,4,2000,9))));
  const c=await run(()=>window.T.cross());
  const len=await run(()=>window.T.fork(5,4,12,3).len);
  for(const [n,u] of [['g_in',60],['g_deep',300],['g_bridge',c[0].u-20],['g_ford',c[1].u-14],['g_mill',c[1].u-52],['g_bridge2',c[3].u-18],['g_climb',len-170],['g_junction',18]]){ console.log(n,JSON.stringify(await run(u=>window.T.at(5,u),u))); await snap(n); }
},{w:800,h:360,dpr:1.4});
