require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  for(const [n,i,u] of [['v_in',5,60],['v_deep',5,300],['v_mill',5,645]]){ console.log(n,JSON.stringify(await run(([i,u])=>window.T.at(i,u),[i,u]))); await snap(n); }
  await run(()=>window.T.put(-60,100,2)); await run(()=>window.T.hold(60,false,false)); await snap('v_canyon');
},{w:800,h:360,dpr:1.4});
