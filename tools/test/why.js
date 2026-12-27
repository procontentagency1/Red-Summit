require('./play.js')(async pg=>{
  const w=async t=>console.log(t,JSON.stringify(await pg.evaluate(()=>window.T.why())));
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(3000); await w('start');
  await pg.evaluate(()=>{ const g=window.sim.game; g.save().coins=3000; g.wallet(); g.openShop(); });
  await pg.click('#goods .row button:nth-child(2)'); await pg.click('#goods .card button'); await pg.click('#done'); await w('after shop');
  await pg.evaluate(()=>window.T.run(60*4,3,false)); await w('after a little run');
  await pg.waitForTimeout(3000); await w('a bit later');
});
