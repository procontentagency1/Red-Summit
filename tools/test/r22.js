require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  for(const [n,x,z] of [['j_arrows',-330,60],['j_arrows2',-60,100]]){
    await pg.evaluate(([x,z])=>{window.sim.lock=true; window.T.put(x,z,2); window.T.hold(150,false,false); window.sim.lock=false;},[x,z]);
    await pg.waitForTimeout(45000); await pg.screenshot({path:`u_${n}.png`});
    console.log(n,await pg.evaluate(([x,z])=>window.T.nr(x,z),[x,z]));
  }
},{w:800,h:360,dpr:1});
