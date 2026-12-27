require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  for(const d of [1,-1]) console.log('lap',d,JSON.stringify(await pg.evaluate(d=>window.T.lap(d,8),d)));
  for(const i of [0,2,4,5,6,7,8,9,10,11]) console.log('rev',i,JSON.stringify(await pg.evaluate(i=>window.T.back2(i,8),i)));
},{w:640,h:300,dpr:1});
