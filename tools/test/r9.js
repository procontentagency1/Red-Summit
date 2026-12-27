require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  for(const [n,x,z,dx,dz] of [['six',21.9,125.4,-0.1,-1],['eight',47.6,-108,0.9,0.43],['seven',-51.5,1.9,0.6,-0.8]]) console.log(n+'\n'+await pg.evaluate(([x,z,dx,dz])=>window.T.grid(x,z,dx,dz),[x,z,dx,dz]));
},{w:640,h:300,dpr:1});
