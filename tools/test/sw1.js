require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(3000); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{ window.sim.lock=true; }); await snap('w_start');
  const t0=Date.now(); await pg.evaluate(()=>window.sim.game.travel('swamp')); console.log('travel ms',Date.now()-t0);
  await snap('w_entry');
  console.log(await pg.evaluate(()=>window.T.drive([[1920,-10],[1932,-12]],8,40))); await snap('w_path');
  console.log(await pg.evaluate(()=>window.T.drive([[1954,18],[1988,32],[2012,12]],8,60))); await snap('w_mid');
},{w:800,h:360,dpr:1.4});
