// PAGE _t2 as in HANDOFF section 6. The accelerated route uses synthetic
// timestamps and a stubbed timer. No performance measurements are produced.
const assert=require('node:assert/strict');
process.env.PAGE='_t2';
let passed=false;
require('./play.js')(async pg=>{
  const result=await pg.evaluate(async()=>{
    sim.play();
    const gl=sim.R.getContext(), original=gl.getExtension.bind(gl);
    const methods=['createQuery','beginQuery','endQuery','deleteQuery','getQueryParameter','getParameter','getExtension'];
    const saved=methods.map(k=>gl[k]);
    let enabled=false, pending=0, active=false, disjoint=true;
    const ext={TIME_ELAPSED_EXT:101010,GPU_DISJOINT_EXT:101011};
    const param=gl.getParameter.bind(gl);
    gl.getExtension=k=>k==='EXT_disjoint_timer_query_webgl2'?(enabled?ext:null):original(k);
    gl.getParameter=k=>{
      if(k!==ext.GPU_DISJOINT_EXT) return param(k);
      const bad=disjoint; disjoint=false; return bad;
    };
    gl.createQuery=()=>{ pending++; return {}; };
    gl.beginQuery=()=>{ if(active) throw Error('Nested query'); active=true; };
    gl.endQuery=()=>{ if(!active) throw Error('No active query'); active=false; };
    gl.deleteQuery=()=>{ pending--; };
    gl.getQueryParameter=(_,key)=>key===gl.QUERY_RESULT_AVAILABLE?true:7500000;
    const raf=window.requestAnimationFrame, draw=sim.R.render;
    const order=[];
    let seen='', currentScene, now=0, cancel=true, cancelRegular=false;
    const stock=new Map();
    sim.R.render=(scene,cam)=>{
      if(!cam.isPerspectiveCamera) return;
      currentScene=scene;
      const label=spdLabel.textContent;
      if(label===seen) return;
      seen=label;
      const mode=label.split(' · ').pop().replace(' (diagnostic)','');
      let patch;
      scene.traverse(m=>{ if(m.userData.mats&&m.material?.uniforms?.uInk) patch=m; });
      if(!patch) throw Error('No near patch');
      if(!patch.userData.mats.includes(patch.material)||Object.keys(patch.material.defines).some(k=>k.startsWith('SKIP_'))) throw Error('Near patch changed '+label);
      const groups=new Set();
      scene.traverse(m=>{
        if(m===patch||!m.geometry?.attributes.ao||!(m.material?.uniforms?.uInk||stock.has(m))) return;
        if(!stock.has(m)) stock.set(m,{material:m.material,geometry:m.geometry});
        const {material:original,geometry}=stock.get(m);
        const ford='FORD' in original.defines;
        groups.add(ford);
        const flags=m.material.defines;
        const flat=!ford&&mode==='Flat regular';
        if((m.material.fragmentShader.length<100)!==flat||m.geometry!==geometry||('FORD' in flags)!==ford||
           ('SKIP_FORD_MAPS' in flags)!==(ford&&mode==='Skip maps')||
           ('SKIP_WET_LIGHT' in flags)!==(ford&&mode==='Skip reflections')||
           ((ford?!mode.startsWith('Skip '):!flat)&&m.material!==original)||
           m.material.vertexShader!==original.vertexShader||(!flat&&m.material.fragmentShader!==original.fragmentShader)||
           m.material.uniforms!==original.uniforms||(!flat&&m.material.fog!==original.fog))
          throw Error('Wrong outer terrain '+label);
      });
      if(groups.size!==2) throw Error('Missing terrain group');
      if(mode==='Flat regular') cancelRegular=true;
      order.push(label);
    };
    localStorage.setItem('rs-save','{"coins":323}');
    T.hold(120,false,false);
    sim.game.loadUp(sim.game.offers()[0]);
    const state=()=>JSON.stringify([sim.body.translation(),sim.body.rotation(),sim.body.linvel(),sim.body.angvel(),
      sim.box,sim.camera(),sim.game.zone(),localStorage.getItem('rs-save'),sim.game.save(),
      sim.R.domElement.width,sim.R.domElement.height,sim.game.job().t,
      sim.game.job().items.map(i=>[i.state,i.health,i.strain])]);
    const before=state();
    function restored(){
      if(active||pending||state()!==before) throw Error('Player or GPU state leaked');
      for(const [m,original] of stock) if(m.material!==original.material||m.geometry!==original.geometry) throw Error('Outer material leaked');
      currentScene.traverse(m=>{
        if(m.userData.mats&&m.material?.uniforms?.uInk&&m.userData.mats.some(mat=>mat.fragmentShader.length<100))
          throw Error('Temporary patch leaked');
      });
    }
    window.requestAnimationFrame=cb=>{
      if(cancel&&cancelRegular) spdClose.click();
      const rate=seen.includes('Flat regular')?35:seen.includes('Skip reflections')?30:seen.includes('Skip maps')?27:25;
      queueMicrotask(()=>cb(now+=1000/rate));
    };
    try{
      await riverb.onclick();
      restored();
      if(!cancelRegular||spd.open) throw Error('Cancel failed');
      cancel=false; enabled=true; seen=''; order.length=0;
      await riverb.onclick();
      restored();
      return {report:spdOut.value,order,disjoint};
    }finally{
      window.requestAnimationFrame=raf; sim.R.render=draw;
      methods.forEach((k,i)=>gl[k]=saved[i]);
    }
  });
  assert.equal(result.disjoint,false);
  assert.equal(result.order.length,32);
  const orders=new Set();
  for(let i=4;i<28;i+=4){
    const row=result.order.slice(i,i+4).map(l=>l.split(' · ').pop().replace(' (diagnostic)',''));
    if(orders.size%2) assert.equal(row.slice().reverse().join('/'),Array.from(orders).pop());
    orders.add(row.join('/'));
    assert.deepEqual(row.sort(),['Flat regular','Normal','Skip maps','Skip reflections']);
  }
  assert.equal(orders.size,6);
  assert(!/Infinity|NaN/.test(result.report));
  assert.match(result.report,/Skip maps vs Normal 8.0% \(6\/6 wins\)/);
  assert.match(result.report,/Skip reflections vs Normal 20.0% \(6\/6 wins\)/);
  assert.match(result.report,/Skip reflections vs Normal .*Time saved 6\.67 ms/);
  assert.match(result.report,/Skip maps vs Normal .*Time saved 2\.96 ms/);
  const rows=result.report.split('\n\n').slice(1);
  assert.equal(rows.length,8);
  assert.match(result.report,/Flat regular vs Normal 40.0% \(6\/6 wins\)/);
  assert.match(rows[0],/GPU 7.50 ms, 25 samples/);
  for(const r of rows.filter(r=>r.startsWith('Crossing'))){
    assert.match(r,/GPU 7.50 ms, 78 samples/);
    const [prints,distances]=r.split('Prints ')[1].split(' | m ');
    assert.equal(new Set(prints.split(' / ')).size,1);
    assert(+prints.split(' / ')[0]>0);
    for(const d of distances.split(' / ')) assert(+d>5);
    console.log(r.split('\n')[0],prints,distances);
  }
  await pg.click('#spdCopy');
  assert.equal(await pg.innerText('#spdCopy'),'Copied');
  await pg.click('#spdClose');
  assert.equal(await pg.evaluate(()=>sim.stage()),'play');
  passed=true;
  console.log('PASS: river ordering, timer unavailable on cancel, disjoint, shader cleanup, cargo, save and copy');
},{w:740,h:360,dpr:1}).then(()=>{ if(!passed) process.exitCode=1; });
