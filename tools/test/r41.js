require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v));
  const where=()=>run(()=>{ const t=window.sim.body.translation(); return {x:Math.round(t.x),z:Math.round(t.z),stage:window.sim.game.stageOf(),job:!!window.sim.game.job()}; });
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  say('start',await where());
  await run(()=>{ window.sim.go(300); }); await pg.waitForTimeout(1500); say('away',await where());
  await pg.click('#more'); await pg.waitForTimeout(600); await pg.screenshot({path:'u_more.png'});
  await pg.click('#restart'); await pg.waitForTimeout(3000); say('after',await where());
  await run(()=>window.sim.go(300)); await pg.waitForTimeout(800);
  await pg.click('#more'); await pg.click('#tomenu'); await pg.waitForTimeout(1500); await pg.screenshot({path:'u_menu3.png'});
  await pg.click('#restart2'); await pg.waitForTimeout(3000); say('from menu',await where());
  await run(async()=>{ await window.sim.game.travel('swamp'); }); await pg.waitForTimeout(4000); say('swamp',await where());
  await pg.click('#more'); await pg.click('#restart'); await pg.waitForTimeout(6000); say('from swamp',await where());
},{w:800,h:360,dpr:1});
