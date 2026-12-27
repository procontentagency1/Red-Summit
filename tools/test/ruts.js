require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  // drive through untouched ground and mud, turning, then look back at what the wheels left
  await run(()=>{ window.sim.lock=true; window.T.at(5,300); for(let k=0;k<260;k++){ window.sim.press('g',true); window.T.tick; } window.sim.press('g',false); });
  await run(()=>{ window.T.fork(5,300,345,6); });
  await pg.waitForTimeout(5000); await pg.screenshot({path:`u_${process.env.PAGE}_ruts.png`});
},{w:800,h:360,dpr:1.6});
