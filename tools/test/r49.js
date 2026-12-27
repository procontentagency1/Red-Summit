require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), say=(n,v)=>console.log(n,JSON.stringify(v));
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  say('ford off and on',await run(()=>{ window.sim.lock=true; const T=window.T, b=document.getElementById('demo'); T.at(5,655); b.click(); const a=T.fork(5,640,700,5).stuck; b.click(); const c=T.fork(5,640,700,5).stuck; return [a,c]; }));
  say('swamp',await run(async()=>{ await window.sim.game.travel('swamp'); const T=window.T, a=T.hold(60,false,false), c=T.hold(180,true,false); return [a,c]; }));
  say('back to canyon',await run(async()=>{ await window.sim.game.travel('canyon'); const T=window.T; T.at(5,300); return T.hold(180,true,false); }));
  await run(()=>{ window.sim.lock=false; });
  await pg.tap('#more'); await pg.waitForTimeout(600); await pg.tap('#spdb'); await pg.waitForFunction(()=>/screenshot/.test(document.getElementById('spd').textContent),null,{timeout:500000});
  say('speed',await run(()=>document.getElementById('spd').textContent)); await pg.screenshot({path:'u_p_speed.png'});
},{w:873,h:393,dpr:1});
