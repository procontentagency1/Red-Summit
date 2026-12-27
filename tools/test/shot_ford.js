const tag=process.env.TAG||'a';
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'#offers,#msg{display:none!important}'});
  const snap=async n=>{ await pg.waitForTimeout(2800); await pg.screenshot({path:`u_${tag}_${n}.png`}); };
  await run(()=>{ window.T.at(5,650); }); await snap('near');
  await run(()=>{ window.T.at(5,664); }); await snap('in');
  await run(()=>{ const d=window.T.ford(), [x0,z0]=d.road[34], [x1,z1]=d.road[60]; window.FIXCAM=[{x:x1-6,y:d.level+3.2,z:z1+4},{x:d.cx,y:d.level-0.3,z:d.cz}]; }); await snap('low');
  await run(()=>{ const d=window.T.ford(); window.FIXCAM=[{x:d.cx+13,y:d.level+11,z:d.cz+13},{x:d.cx,y:d.level,z:d.cz}]; }); await snap('high');
},{w:800,h:360,dpr:1.4});
