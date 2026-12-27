require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play');
  await pg.waitForTimeout(400); await run(()=>window.sim.hold&&window.sim.hold(1.6)); await snap('x_intro');
  await pg.click('#skip'); await pg.waitForTimeout(1500);
  for(const t of ['drum','egg']) console.log(t,JSON.stringify(await run(t=>window.T.deliver(t),t)));
  await run(()=>{ window.sim.lock=true; document.querySelector('#result').hidden=true; });
  await run(()=>{ window.T.at(5,625); }); await snap('x_village');
  await run(()=>{ window.sim.go(0); window.T.hold(60,false,false); }); await snap('x_canyon');
  await run(async()=>{ window.sim.lock=false; await window.sim.game.travel('swamp'); }); await pg.waitForTimeout(3000); await run(()=>{ window.sim.lock=true; window.T.hold(60,false,false); }); await snap('x_swamp');
},{w:800,h:360,dpr:1.4});
