require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await pg.evaluate(()=>{window.sim.lock=true;});
  console.log('turn (deg behind)',JSON.stringify(await pg.evaluate(()=>window.T.camTurn())));
  console.log('fall (deg/y/camAbove/air)',JSON.stringify(await pg.evaluate(()=>window.T.camFall())));
  // the way back arrows
  await pg.evaluate(()=>{ window.T.put(-240,-167,2); window.T.hold(200,false,false); });
  await pg.evaluate(()=>{window.sim.lock=false;});
  await pg.waitForTimeout(6000); await pg.screenshot({path:'u_i_arrows.png'});
},{w:800,h:360,dpr:1.4});
