const tag=process.env.TAG||'new';
require('./play.js')(async pg=>{
  const run=(f,a)=>pg.evaluate(f,a), logs=[]; pg.on('console',m=>{ if(m.type()==='error') logs.push(m.text().slice(0,300)); });
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(800);
  await run(()=>{ window.sim.lock=true; });
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  const dash=async(n,fork,u,v,steps,side)=>{ const sp=await run(([fork,u,v,steps,side])=>{ window.FIXCAM=null; window.PAUSE=true; window.T.at(fork,u); const q=window.sim.body.rotation(); const f={x:1-2*(q.y*q.y+q.z*q.z),z:2*(q.x*q.z-q.w*q.y)};
        window.sim.body.setLinvel({x:f.x*v,y:0,z:f.z*v},true); const sp=window.G.run(steps); const t=window.sim.body.translation(), r={x:-f.z,z:f.x};
        window.FIXCAM=[{x:t.x+f.x*side[0]+r.x*side[1],y:t.y+side[2],z:t.z+f.z*side[0]+r.z*side[1]},{x:t.x,y:t.y+.1,z:t.z}]; return sp; },[fork,u,v,steps,side]);
    await pg.waitForTimeout(2500); await pg.screenshot({path:`u_${tag}_${n}.png`}); console.log(n,'speed',sp); };
  await dash('wside',5,655,11,44,[1.5,6,1.5]);
  await dash('wback',5,655,11,44,[-7,3,2.4]);
  await dash('mside',5,46,10,55,[1.5,6,1.6]);
  await dash('mback',5,46,10,55,[-6.5,2.6,2.4]);
  console.log('console errors',JSON.stringify(logs));
},{w:800,h:360,dpr:1.6});
