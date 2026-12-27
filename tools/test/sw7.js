require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await run(()=>{ window.sim.lock=true; });
  await run(()=>{ window.T.go(100); window.T.run(100,14,false); window.sim.peek(1.3,0,1.3); });
  await pg.keyboard.down('ArrowUp'); await pg.waitForTimeout(9000); await pg.screenshot({path:'u_e_side.png'});
  await run(()=>window.sim.peek(0,0,1)); await pg.waitForTimeout(3000); await pg.screenshot({path:'u_e_back.png'}); await pg.keyboard.up('ArrowUp');
},{w:800,h:360,dpr:1.4});
