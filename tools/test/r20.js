require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  for(const [x,z] of [[-169,148],[181,164]]){ console.log(JSON.stringify(await pg.evaluate(([x,z])=>window.T.why3(x,z),[x,z]))); console.log(await pg.evaluate(([x,z])=>window.T.nr(x,z),[x,z])); }
},{w:640,h:300,dpr:1});
