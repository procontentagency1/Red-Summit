require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  for(const r of await pg.evaluate(()=>window.T.homes([[-169,148],[-185,143],[181,164]],16))) console.log(JSON.stringify(r));
},{w:640,h:300,dpr:1});
