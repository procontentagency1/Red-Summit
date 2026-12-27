// record where the jeep is, to the last digit, at every single step of the same drive
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await run(()=>{ window.sim.play(); });
  const r=await run(()=>{ window.sim.lock=true; const T=window.T, b=window.sim.body, out=[]; const tick=T.tick.bind(T);
    T.tick=v=>{ const p=b.translation(), l=b.linvel(); out.push([p.x,p.y,p.z,l.x,l.y,l.z].join(' ')); tick(v); };
    T.fork(5,4,400,9); T.hold(30,true,false); T.fork(0,4,200,8); T.hold(30,true,false); T.fork(5,600,720,5); return out; });
  require('fs').writeFileSync(process.env.OUT,r.join('\n'));
},{w:400,h:200,dpr:1});
