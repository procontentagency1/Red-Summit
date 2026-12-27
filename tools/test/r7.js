require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  for(const [i,a,b] of [[6,20,60],[7,95,128],[8,4,55],[4,140,200]]){ console.log(i,JSON.stringify(await pg.evaluate(([i,a,b])=>window.T.trace(i,a,b),[i,a,b])));
    console.log(i,JSON.stringify(await pg.evaluate(([i,a,b])=>window.T.prof(i,a,b),[i,a,b]))); }
},{w:640,h:300,dpr:1});
