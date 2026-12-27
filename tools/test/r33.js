require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  for(const [i,u] of [[0,47],[8,110]]) for(const du of [-7,0,7]) console.log(i,u+du,JSON.stringify(await pg.evaluate(([i,u])=>window.T.nearFork_(i,u),[i,u+du])));
  for(const i of [0,8]) console.log('again',i,JSON.stringify(await pg.evaluate(i=>window.T.fork(i,4,2000,8).stuck,i)));
},{w:400,h:200});
