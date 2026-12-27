require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  for(const [n,x,z] of [['six',22.5,124.6],['eight',49,-107.5],['four',-12,-184],['seven',-51.5,1.8]]) console.log(n,JSON.stringify(await pg.evaluate(([x,z])=>window.T.near(x,z),[x,z])));
},{w:640,h:300,dpr:1});
