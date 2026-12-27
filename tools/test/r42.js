require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v));
  const state=()=>run(()=>({x:Math.round(window.sim.body.translation().x),job:!!window.sim.game.job(),label:document.getElementById('restart').textContent}));
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(2500);
  await pg.click('#offers >> text=Fuel drums'); await pg.waitForTimeout(800); say('loaded',await state());
  await run(()=>window.sim.go(300)); await pg.waitForTimeout(800);
  await pg.click('#more'); say('first tap',await run(()=>{ const b=document.getElementById('restart'); b.click(); return {job:!!window.sim.game.job(),label:b.textContent}; }));
  await run(()=>{ const b=document.getElementById('restart'); b.click(); b.click(); }); await pg.waitForTimeout(2500); say('second tap',await state());
},{w:800,h:360,dpr:1});
