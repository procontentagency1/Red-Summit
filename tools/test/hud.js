require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(1800); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await snap('h_offers');
  await pg.click('#cards button:nth-child(1)'); await pg.evaluate(()=>window.T.run(60*6,7,false)); await pg.waitForTimeout(2500); await snap('h_drive');
  await pg.evaluate(()=>{ const g=window.sim.game; g.job().items[0].strain=0.99; g.SAFE.pull=0.3; window.T.run(10,7,false); g.SAFE.pull=5.8; window.T.run(40,3,false); });
  await pg.click('#more'); await snap('h_more');
},{w:800,h:360,dpr:1.8});
