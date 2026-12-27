const tag=process.env.TAG;
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  for(const [n,fork,u] of [['v',5,625],['f',5,690],['w',5,300],['c',0,120]]){ await run(([f,u])=>{ window.T.at(f,u); window.T.hold(30,false,false); },[fork,u]); await pg.waitForTimeout(2800); await pg.screenshot({path:`u_${tag}_${n}.png`}); }
},{w:800,h:360,dpr:1.6});
