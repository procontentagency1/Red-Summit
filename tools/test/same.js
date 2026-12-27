// the same drive in the old and the new build must end in the very same places
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  const r=await run(()=>{ window.sim.lock=true; const out={}; const T=window.T;
    out.trail=T.fork(5,4,400,9); out.after=T.hold(30,true,false); out.canyon=T.fork(0,4,200,8); out.after2=T.hold(30,true,false);
    out.bump=T.bump(); return out; });
  console.log(process.env.PAGE,JSON.stringify(r));
},{w:400,h:200,dpr:1});
