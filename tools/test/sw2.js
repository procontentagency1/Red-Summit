require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; return window.sim.game.travel('swamp'); });
  // a bog: drive in, then winch out
  await run(()=>window.T.put(-18,-49,Math.atan2(-6,13)));
  console.log('into bog', JSON.stringify(await run(()=>window.T.drive([[1995,-43]],7,25))));
  console.log('flat out in bog', JSON.stringify(await run(()=>window.T.hold(240,true,false))));
  await snap('b_bog');
  await run(()=>window.sim.game.winchPress()); console.log('winch', JSON.stringify(await run(()=>window.T.hold(60,true,false)))); await snap('b_winch');
  console.log('winched', JSON.stringify(await run(()=>window.T.hold(420,true,false))));
  // the truck
  await run(()=>window.T.put(40,-16,Math.atan2(-13,12))); await run(()=>window.T.hold(30,false,false)); await snap('b_truck');
  await run(()=>window.sim.game.winchPress()); 
  await run(()=>window.T.put(40,-16,Math.atan2(13,-12))); await run(()=>{ window.sim.game.winchPress(); window.sim.game.winchPress(); });
  console.log('rope', JSON.stringify(await run(()=>window.T.hold(2,false,false))));
  console.log('tow', JSON.stringify(await run(()=>window.T.hold(150,true,false))));
  await snap('b_tow');
  console.log('tow more', JSON.stringify(await run(()=>window.T.drive([[2030,-30],[2016,-6],[2000,8]],6,30))));
  // the camp
  await run(()=>window.T.put(76,-20,0)); await run(()=>window.T.hold(90,false,false)); await snap('b_camp');
  // back through the gate
  await run(()=>window.T.put(-101,0,Math.PI)); console.log('to gate', JSON.stringify(await run(()=>window.T.drive([[1891,0]],6,20))));
  await pg.waitForTimeout(3500); console.log('zone after gate', await run(()=>window.sim.game.zone())); await snap('b_back');
},{w:800,h:360,dpr:1.4});
