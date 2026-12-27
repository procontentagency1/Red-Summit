require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log((await pg.evaluate(()=>window.T.prof(0,29,53))).map(r=>r.split(' ').slice(0,2).join(':')).join(' '));
  for(const v of [8,5]) console.log('fork0 top',v,JSON.stringify(await pg.evaluate(v=>window.T.fork(0,4,2000,v).stuck,v)));
  console.log('fork0 back',JSON.stringify(await pg.evaluate(()=>window.T.back2(0,8).stuck)));
  console.log('lap',JSON.stringify(await pg.evaluate(()=>window.T.lap(1,9).stuck)));
},{w:400,h:200});
