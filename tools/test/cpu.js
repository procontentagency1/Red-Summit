require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a);
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  for(const [name,fork,u] of [['forest',5,300],['canyon',0,120]]){
    await run(([f,u])=>{ window.sim.lock=true; window.T.at(f,u); window.sim.lock=false; },[fork,u]);
    // 1) what one drawing costs the processor, with almost no pixels to paint
    const d=await run(async()=>{ const G=window.G, next=()=>new Promise(requestAnimationFrame), real=G.R.render.bind(G.R); G.R.setSize(16,8,false); let t=0,n=0,calls=0,tris=0;
      G.R.render=(s,c)=>{ const a=performance.now(); real(s,c); if(s===G.scene){ t+=performance.now()-a; n++; calls=G.R.info.render.calls; tris=G.R.info.render.triangles; } };
      for(let i=0;i<60;i++) await next(); G.R.render=real; return {renderMs:+(t/n).toFixed(2),calls,tris}; });
    // 2) everything else, with drawing switched off
    const cdp=await pg.context().newCDPSession(pg); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{interval:200});
    await run(()=>{ window.__real=window.G.R.render; window.G.R.render=()=>{}; window.__n=0; const c=()=>{ window.__n++; window.__c=requestAnimationFrame(c); }; c(); });
    await pg.keyboard.down('ArrowUp'); await cdp.send('Profiler.start'); await pg.waitForTimeout(6000);
    const {profile}=await cdp.send('Profiler.stop'); await pg.keyboard.up('ArrowUp');
    const frames=await run(()=>{ cancelAnimationFrame(window.__c); window.G.R.render=window.__real; return window.__n; });
    const self={}, byId=new Map(profile.nodes.map(x=>[x.id,x])); for(let i=0;i<profile.samples.length;i++){ const x=byId.get(profile.samples[i]).callFrame, k=(x.functionName||'(anon)')+' '+x.url.split('/').pop()+':'+x.lineNumber; self[k]=(self[k]||0)+profile.timeDeltas[i]/1000; }
    const busy=Object.entries(self).filter(([k])=>!/^\(idle\)|^\(program\)/.test(k)).sort((a,b)=>b[1]-a[1]);
    console.log(name,JSON.stringify(d),'frames',frames,'js ms/frame',(busy.reduce((a,[,v])=>a+v,0)/frames).toFixed(2));
    for(const [k,v] of busy.slice(0,12)) console.log('   ',(v/frames).toFixed(2),k);
  }
},{w:800,h:360,dpr:1});
