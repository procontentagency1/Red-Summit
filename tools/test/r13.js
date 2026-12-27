require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  console.log(await pg.evaluate(()=>window.T.grid(-28,17,-0.45,-0.9)));
  console.log(JSON.stringify(await pg.evaluate(()=>window.T.near(-29,15))));
},{w:640,h:300,dpr:1});
