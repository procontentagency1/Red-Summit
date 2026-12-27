require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  for(const t of ['drum','egg']) console.log(t,JSON.stringify(await run(t=>window.T.deliver(t),t)));
  await run(()=>{ window.sim.lock=true; document.querySelector('#result').hidden=true; window.T.at(5,612); }); await pg.waitForTimeout(2600); await pg.screenshot({path:'u_z_village.png'});
  console.log('lap',JSON.stringify(await run(()=>window.T.lap(1,9).stuck)));
  console.log('trail',JSON.stringify(await run(()=>window.T.fork(5,4,2000,9).stuck)));
},{w:800,h:360,dpr:1.4});
