require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  await run(()=>{ window.sim.go(0); window.T.hold(60,false,false); }); await snap('k_start');
  await run(()=>{ window.sim.go(522); window.T.hold(60,false,false); }); await snap('k_mid');
  await run(()=>{ window.T.at(9,120); }); await snap('k_ridge');
  await run(async()=>{ window.sim.lock=false; await window.sim.game.travel('swamp'); }); await pg.waitForTimeout(3000); await run(()=>{ window.sim.lock=true; window.T.hold(60,false,false); }); await snap('k_swamp');
},{w:800,h:360,dpr:1.4});
