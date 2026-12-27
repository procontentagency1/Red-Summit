require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  console.log(JSON.stringify(await pg.evaluate(()=>window.T.traps(0.42,0.6))));
},{w:640,h:300,dpr:1});
