require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log(JSON.stringify(await pg.evaluate(()=>window.T.prof(8,4,112))));
  console.log(await pg.evaluate(()=>window.T.grid(-24,-105,-0.9,0.4)));
},{w:640,h:300,dpr:1});
