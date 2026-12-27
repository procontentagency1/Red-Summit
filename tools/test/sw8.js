require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const snap=async n=>{ await pg.waitForTimeout(2600); await pg.screenshot({path:`u_${n}.png`}); };
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  await run(()=>window.T.hold(200,false,false));
  console.log('offers',await run(()=>!!window.sim.game.offers()));
  await run(()=>{ const g=window.sim.game; g.loadUp(g.offers().find(o=>o.to==='camp')); window.T.hold(30,false,false); });
  const items=()=>run(()=>window.sim.game.job()?.items.filter(t=>t.state==='on').length);
  console.log('loaded',await items());
  await run(()=>window.sim.game.travel('swamp')); await run(()=>window.T.hold(60,false,false)); console.log('after gate',await items());
  const r=[[-86,-3],[-68,-12],[-46,18],[-12,32],[16,9],[30,-30],[62,-44],[84,-34],[90,-22]].map(([x,z])=>[2000+x,z]);
  console.log(JSON.stringify(await run(r=>window.T.drive(r,6,180),r)));
  await run(()=>window.T.hold(90,false,true)); await run(()=>window.T.hold(120,false,false)); await snap('f_camp');
  console.log('job left',await items(),'coins',await run(()=>window.sim.game.save().coins));
  await run(()=>window.sim.game.menu()); await snap('f_menu'); await pg.click('#play'); await pg.waitForTimeout(800); console.log('after continue',await run(()=>window.sim.game.zone()+' '+window.sim.game.stageOf()));
  await pg.click('#more'); await snap('f_more');
},{w:800,h:360,dpr:1.4});
