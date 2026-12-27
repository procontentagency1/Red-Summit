require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log((await pg.evaluate(()=>window.T.grades()))[8]);
  console.log(8,JSON.stringify(await pg.evaluate(()=>window.T.fork(8,4,2000,8))));
},{w:640,h:300,dpr:1});
