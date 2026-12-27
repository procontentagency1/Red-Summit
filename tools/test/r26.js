require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  for(const [x,z] of [[-28,17],[-24,14],[-32,20]]) console.log(x,z,JSON.stringify(await pg.evaluate(([x,z])=>window.T.near(x,z),[x,z])));
  console.log((await pg.evaluate(()=>window.T.dbg(-23,10,-31,21))).join('\n'));
},{w:400,h:200});
