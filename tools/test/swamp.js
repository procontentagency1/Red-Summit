// Use the _t2 page from the exact.js comparison. Simulated clock, no drawing.
// Checks the order, the switched look and the restoration. Not a source of FPS.
const assert=require('node:assert/strict');
process.env.PAGE='_t2';
let passed=false;
require('./play.js')(async pg=>{
  assert(await pg.evaluate(()=>swampb.hidden));
  const result=await pg.evaluate(async()=>{
    sim.play(); sim.lock=true; localStorage.setItem('rs-save','{"coins":323}');
    T.hold(60,false,false); sim.game.loadUp(sim.game.offers()[0]);
    await sim.game.travel('swamp'); T.hold(120,false,false);
    const SW=sim.game.swamp(), shown=swampb.hidden, order=[], drawn=new Set();
    let scene_;
    sim.R.render=(scene,cam)=>{ if(!cam.isPerspectiveCamera) return; scene_=scene; const l=spdLabel.textContent; if(l.includes('/')&&!drawn.has(l)){ drawn.add(l); order.push([l,scene.fog.far,SW.parts.water[0].layers.mask]); } };
    const state=()=>JSON.stringify([sim.body.translation(),sim.body.rotation(),sim.body.linvel(),sim.body.angvel(),sim.box,sim.camera(),sim.game.zone(),
      localStorage.getItem('rs-save'),sim.game.save(),sim.R.domElement.width,SW.trackRT.texture.uuid,SW.lastDry,SW.parts.plants.map(m=>m.layers.mask),
      sim.game.truck().body.translation(),sim.game.job().items.map(i=>[i.state,i.health,i.strain])]);
    const before=state(), raf=window.requestAnimationFrame; let now=performance.now(), stop=true;
    window.requestAnimationFrame=cb=>{ if(stop&&spdLabel.textContent.includes('Old mist')){ stop=false; spdClose.click(); }
      queueMicrotask(()=>cb(now+=1000/(spdLabel.textContent.includes('Old mist')?33:30))); };
    try{
      await swampb.onclick(); const cancel=state(), cancelled=!stop&&!spd.open, fogA=scene_.fog.far;
      order.length=0; drawn.clear();
      await swampb.onclick();
      return {before,cancel,after:state(),cancelled,shown,fogA,fogB:scene_.fog.far,order,report:spdOut.value};
    }finally{ window.requestAnimationFrame=raf; }
  });
  assert(!result.shown&&result.cancelled);
  assert.equal(result.before,result.cancel); assert.equal(result.before,result.after);
  assert(result.fogA<100&&result.fogB<100);
  assert.equal(result.order.length,52);
  for(const [label,fog,water] of result.order){ assert.equal(fog===100,label.endsWith('Old mist'),label); assert.equal(water!==1,label.endsWith('No water'),label); }
  assert(!/NaN|Infinity/.test(result.report));
  for(const p of ['Gate','Water','Boardwalk']) assert(result.report.includes(p+' | Clear day vs Old mist -9.1% (0/6 wins) | 3.03 ms/frame'),result.report);
  const m=result.report.match(/Boardwalk · Clear day\n[^]*?\| ([\d.]+) m\/run/); assert(+m[1]>8,m&&m[1]);
  console.log('Boardwalk',m[1],'m/run'); console.log(result.report.split('\n\n')[0]);
  await pg.click('#spdCopy'); assert.equal(await pg.innerText('#spdCopy'),'Copied'); await pg.click('#spdClose');
  passed=true; console.log('PASS: swamp order, looks, cancel, cargo, truck, save, tracks, copy');
},{w:740,h:360,dpr:1}).then(()=>{ if(!passed) process.exitCode=1; });
