require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  const t0=Date.now(); await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  console.log('load-to-play ms',Date.now()-t0);
  await run(()=>{ window.sim.lock=true; });
  for(const i of (process.argv[2]||'6,7,8,9,10,11').split(',').map(Number)) console.log(i,JSON.stringify(await run(i=>window.T.fork(i,4,2000,8),i)));
},{w:800,h:360,dpr:1});
