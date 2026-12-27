require('./play.js')(async pg=>{
  pg.on('console',m=>{ if(m.text().startsWith('FILL')) console.log(m.text()); });
  await pg.reload(); await pg.waitForFunction('window.sim',null,{timeout:400000});
  console.log(await pg.evaluate(()=>window.T.nr(-169,148)));
},{w:640,h:300,dpr:1});
