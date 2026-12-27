require('./play.js')(async pg=>{
  await pg.click('#play'); await pg.click('#skip'); await pg.waitForTimeout(1500);
  await pg.addStyleTag({content:'body>*:not(canvas),#map{display:none!important}'});
  await pg.evaluate(()=>{ window.sim.lock=true; window.T.at(5,612); });
  await pg.waitForTimeout(1500);
  await pg.evaluate(()=>{ window.T.hold(90,false,false); const t=window.sim.body.translation(), q=window.sim.body.rotation();
    const f={x:1-2*(q.y*q.y+q.z*q.z),z:2*(q.x*q.z-q.w*q.y)}, l={x:f.z,z:-f.x};
    window.FIXCAM=[{x:t.x+f.x*5.3+l.x*3.9,y:t.y+1.7,z:t.z+f.z*5.3+l.z*3.9},{x:t.x,y:t.y+0.35,z:t.z}]; });
  await pg.waitForTimeout(3500); await pg.screenshot({path:'u_icon.png'});
},{w:512,h:512,dpr:1});
