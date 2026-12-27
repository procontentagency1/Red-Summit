require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log((await pg.evaluate(()=>window.T.grades())).filter((_,i)=>i>5).join('\n'));
  console.log(8,JSON.stringify(await pg.evaluate(()=>window.T.trace(8,4,70))));
  console.log('8b',JSON.stringify(await pg.evaluate(()=>window.T.trace(8,60,98))));
  console.log(10,JSON.stringify(await pg.evaluate(()=>window.T.trace(10,70,105))));
},{w:640,h:300,dpr:1});
