const tag=process.env.TAG;
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  for(const [n,u] of [['a',655],['b',648]]){ await run(u=>{ window.T.at(5,u); window.T.hold(30,false,false); },u); await pg.waitForTimeout(2800); await pg.screenshot({path:`u_${tag}_${n}.png`}); }
},{w:800,h:360,dpr:1.6});
