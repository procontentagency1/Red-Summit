require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log('jeep',await pg.evaluate(()=>JSON.stringify([0.3,0.45,0.55,0.65,0.75,0.9].map(g=>[g,window.T.climb(g,0),window.T.climb(g,5)]))));
},{w:640,h:300,dpr:1});
