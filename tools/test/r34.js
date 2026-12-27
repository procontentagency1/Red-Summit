require('./playp.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log('before-village fork0',JSON.stringify(await pg.evaluate(()=>window.T.fork(0,4,2000,8).stuck)));
},{w:400,h:200});
