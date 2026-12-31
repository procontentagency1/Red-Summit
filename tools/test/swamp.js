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
    sim.R.render=(scene,cam)=>{ if(!cam.isPerspectiveCamera) return; const l=spdLabel.textContent; if(l.includes('/')&&!drawn.has(l)){ drawn.add(l); order.push([l,...['grass','trees','water','ground'].map(k=>SW.parts[k][0].layers.mask)]); } };
    const state=()=>JSON.stringify([sim.body.translation(),sim.body.rotation(),sim.body.linvel(),sim.body.angvel(),sim.box,sim.camera(),sim.game.zone(),
      localStorage.getItem('rs-save'),sim.game.save(),sim.R.domElement.width,SW.trackRT.texture.uuid,SW.lastDry,[...SW.parts.trees,...SW.parts.grass].map(m=>m.layers.mask),
      sim.game.truck().body.translation(),sim.game.job().items.map(i=>[i.state,i.health,i.strain])]);
    const before=state(), raf=window.requestAnimationFrame; let now=performance.now(), stop=true;
    window.requestAnimationFrame=cb=>{ if(stop&&spdLabel.textContent.includes('No grass')){ stop=false; spdClose.click(); }
      queueMicrotask(()=>cb(now+=1000/(spdLabel.textContent.includes('No grass')?33:30))); };
    try{
      await swampb.onclick(); const cancel=state(), cancelled=!stop&&!spd.open;
      order.length=0; drawn.clear();
      await swampb.onclick();
      return {before,cancel,after:state(),cancelled,shown,order,report:spdOut.value};
    }finally{ window.requestAnimationFrame=raf; }
  });
  assert(!result.shown&&result.cancelled);
  assert.equal(result.before,result.cancel); assert.equal(result.before,result.after);
  assert.equal(result.order.length,60);
  for(const [label,...masks] of result.order) ['No grass','No trees','No water','No ground'].forEach((mode,i)=>assert.equal(!(masks[i]&1),label.endsWith(mode),label));
  assert(!/NaN|Infinity/.test(result.report));
  for(const p of ['Gate','Meadow','Boardwalk']) assert(result.report.includes(p+' | As played 30.0 FPS | grass 3.03 ms | trees 0.00 ms | water 0.00 ms | ground 0.00 ms'),result.report);
  const m=result.report.match(/Boardwalk · As played\n[^]*?\| ([\d.]+) m\/run/); assert(+m[1]>8,m&&m[1]);
  console.log('Boardwalk',m[1],'m/run'); console.log(result.report.split('\n\n')[0]);
  await pg.click('#spdCopy'); assert.equal(await pg.innerText('#spdCopy'),'Copied'); await pg.click('#spdClose');
  passed=true; console.log('PASS: swamp order, looks, cancel, cargo, truck, save, tracks, copy');
},{w:740,h:360,dpr:1}).then(()=>{ if(!passed) process.exitCode=1; });
