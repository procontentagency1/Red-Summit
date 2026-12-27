require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log((await pg.evaluate(()=>window.T.dbg(-169,148,-160,146))).join('\n'));
  console.log((await pg.evaluate(()=>window.T.near(-169,148))).join('\n'));
},{w:640,h:300,dpr:1});
