require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  const run=(f,a)=>pg.evaluate(f,a), say=(n,r)=>console.log(n,JSON.stringify(r));
  say('trail',await run(()=>window.T.fork(5,4,2000,9)));
  say('trailBack',await run(()=>window.T.back2(5,9)));
  for(const i of [1,2,6,7,8,9,10,11]) say('fork'+i,await run(i=>{ const r=window.T.fork(i,4,2000,8); return {stuck:r.stuck,sec:r.sec,done:r.done}; },i));
  say('lap',await run(()=>window.T.lap(1,9)));
  say('lapBack',await run(()=>window.T.lap(-1,9)));
},{w:400,h:200});
