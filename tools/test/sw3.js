require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; return window.sim.game.travel('swamp'); });
  await run(()=>{ window.T.put(40,-16,Math.atan2(13,-12)); window.T.hold(40,false,false); });
  await run(()=>window.sim.peek(2.4,0,1.1)); await snap('c_truck');
  await run(()=>window.sim.game.winchPress());
  console.log('tow', JSON.stringify(await run(()=>window.T.hold(150,true,false))));
  await run(()=>window.sim.peek(3.0,1,1.4)); await snap('c_tow');
  console.log('tow more', JSON.stringify(await run(()=>window.T.drive([[2030,-30],[2016,-6],[2000,8]],6,30))));
  await run(()=>window.sim.peek(0,0,1));
  await run(()=>window.sim.game.travel('canyon'));
  await snap('c_gate');
},{w:800,h:360,dpr:1.4});
