require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log((await pg.evaluate(()=>window.T.grades())).filter((_,i)=>i>5).join('\n'));
  for(const i of [6,7,8,9,10,11,5,4,3,2,0]) console.log(i,JSON.stringify(await pg.evaluate(i=>{const r=window.T.fork(i,4,2000,8); return r;},i)));
},{w:640,h:300,dpr:1});
