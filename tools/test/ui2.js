require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2000); await pg.screenshot({path:`u_${n}.png`}); };
  await snap('menu');
  await pg.click('#play'); await pg.click('#skip'); await snap('offers');
  await pg.evaluate(()=>{ const g=window.sim.game; g.save().coins=3000; g.wallet(); g.openShop(); });
  await pg.click('#goods .row button:nth-child(2)'); await snap('shop_falcon');
  await pg.click('#goods .card button'); await pg.click('#done');
  await pg.evaluate(()=>window.T.run(150,0,false)); await snap('again'); await pg.click('#cards button:nth-child(3)'); await pg.waitForTimeout(2500); await pg.evaluate(()=>window.T.run(60*4,8,false)); await snap('falcon_log');
},{w:800,h:360,dpr:1.8});
