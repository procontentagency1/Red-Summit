require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  const run=(f,a)=>pg.evaluate(f,a), say=(n,r)=>console.log(n,JSON.stringify(r));
  say('lapBack',await run(()=>window.T.lap(-1,9)));
  // trees, house and boards must stop the jeep: drive straight at them
  say('solid',await run(()=>window.T.bump()));
  say('load',await run(()=>window.T.mill()));
},{w:400,h:200});
