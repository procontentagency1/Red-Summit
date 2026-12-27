require('./play.js')(async pg=>{
  const snap=async n=>{ await pg.waitForTimeout(2500); await pg.screenshot({path:`u_${n}.png`}); };
  await snap('menu');
  await pg.click('#play'); await pg.click('#skip'); await snap('offers');
  await pg.click('#cards button:nth-child(1)'); await pg.waitForTimeout(3000); await snap('loaded');
  await pg.evaluate(()=>{ const g=window.sim.game; window.T.run(60*9,8,false); const j=g.job(); if(j){ const a=j.items[0]; a.strain=0.99; j.items[1].strain=0.7; } g.SAFE.pull=0.5; window.T.run(12,8,false); g.SAFE.pull=5.8; window.T.run(60,3,false); });
  await snap('fallen');
  await pg.evaluate(()=>{ const g=window.sim.game; document.getElementById('drop').click(); g.save().coins=2600; g.wallet(); window.T.go(0); g.openShop(); }); await snap('shop_rusty');
  const pick=async(sel)=>{ await pg.click(sel); };
  await pick('#goods .row button:nth-child(3)'); await snap('shop_rhino');
  await pick('#goods .card button'); await pick('#tabs button[data-tab=extras]'); for(const i of [1,2,3,4]) await pick(`#goods .item:nth-child(${i})`); await snap('rhino_extras');
  await pick('#tabs button[data-tab=jeeps]'); await pick('#goods .row button:nth-child(2)'); await pick('#goods .card button'); await snap('shop_falcon');
  await pick('#tabs button[data-tab=paint]'); await pick('#goods .item:nth-child(6)'); await pick('#goods .wide'); await pick('#tabs button[data-tab=rim]'); await pick('#goods .item:nth-child(3)'); await pick('#goods .wide'); await pick('#tabs button[data-tab=stripe]'); await pick('#goods .item:nth-child(2)'); await snap('paint');
  console.log(await pg.evaluate(()=>JSON.stringify(window.sim.game.save())));
  await pg.click('#done'); await snap('back');
  await pg.click('#cards button:nth-child(3)'); await pg.waitForTimeout(3500); await pg.evaluate(()=>window.T.run(60*4,8,false)); await snap('falcon_log');
},{w:800,h:360,dpr:1.8});
