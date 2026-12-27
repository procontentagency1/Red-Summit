require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  console.log(await pg.evaluate(()=>window.T.grid(-169,148,1,0)));
  console.log(await pg.evaluate(()=>window.T.grid(-185,143,1,0)));
},{w:640,h:300,dpr:1});
