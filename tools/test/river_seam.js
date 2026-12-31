// Run in an isolated _t2 page. No game assets or player saves are modified.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const web=path.resolve(__dirname,'../web'), page='_seam_'+process.pid, file=path.join(web,page+'.html');
const out=process.argv[2]||path.join(web,'seam'), marker='window.sim={game:';
const html=fs.readFileSync(path.join(web,'_t2.html'),'utf8');
assert(html.includes(marker)&&!html.includes('R.setAnimationLoop(frame);'));
function probe(){
  performance.now=()=>12500;
  let seed=19; Math.random=()=> (seed=seed*16807%2147483647)/2147483647;
  sim.play(); sim.lock=true; groundMat.uniforms.uPOM.value=0;
  testing=true;
  const restore=testDrive(), draw=R.render, stats={steps:0,physics:0,prep:0,draw:0,prints:0};
  const [dx,dz]=FOREST.dir(660);
  prepareRun({at:FOREST.at(660),yaw:Math.atan2(-dz,dx),rolling:true},'Normal');
  last=12500; clock.value=12.5; idle=9;
  R.render=function(s,...args){ if(s!==scene) return draw.call(this,s,...args); };
  try{ for(let i=1;i<=20;i++) frame(12500+i*1000/23,stats); }
  finally{ R.render=draw; }
  cam.updateMatrixWorld();
  cull(car.position.x,car.position.z,yawOf(car.quaternion),cam.position);
  const patch=patchGround.material, u=patch.uniforms, grid=u.uGrid.value, centre=u.uPatch.value;
  const origin=centre.clone(), initial=grid.clone(), gl=R.getContext();
  const trial=new THREE.Scene(); trial.fog=scene.fog;
  const meshes=[patchGround,...chunks.flatMap(c=>[c.hi,c.lo]).filter(m=>m.visible)];
  const copies=meshes.map(m=>{
    const o=new THREE.Mesh(m.geometry,m.material);
    o.renderOrder=m.renderOrder; o.frustumCulled=m.frustumCulled; trial.add(o); return o;
  });
  const paints=new Map();
  function solid(m,flat){
    const key=m.uuid+flat;
    if(!paints.has(key)){
      let vs=m.vertexShader;
      if(flat){
        if(!vs.includes('float y=v.x+fade*')) throw Error('Missing relief');
        vs=vs.replace('float y=v.x+fade*','float y=v.x+0.*');
      }
      const colour=m===patch?'0.,1.,0.':'1.,0.,0.';
      paints.set(key,new THREE.ShaderMaterial({vertexShader:vs,uniforms:m.uniforms,defines:m.defines,
        polygonOffset:m.polygonOffset,polygonOffsetFactor:m.polygonOffsetFactor,polygonOffsetUnits:m.polygonOffsetUnits,
        fragmentShader:'void main(){gl_FragColor=vec4('+colour+',1.);}'}));
    }
    return paints.get(key);
  }
  const W=1100,H=494,rows=194;
  if(gl.drawingBufferWidth!==W||gl.drawingBufferHeight!==H) throw Error('Wrong resolution');
  R.setScissor(0,0,W,rows); R.setScissorTest(true);
  return {
    info:{origin:origin.toArray(),grid:initial.toArray(),step:FINE,prints:stats.prints,car:car.position.toArray()},
    shot(mode,shift){
      const [sx,sz]=shift;
      centre.copy(origin); centre.x+=sx; centre.y+=sz;
      grid.copy(initial); grid.x=Math.round(centre.x/FINE)*FINE; grid.y=Math.round(centre.y/FINE)*FINE;
      for(let i=0;i<copies.length;i++){
        const o=copies[i], m=meshes[i].material;
        o.visible=mode==='near'?i===0:mode==='base'?i!==0:true;
        o.material=mode==='normal'?m:solid(m,i===0&&mode==='noRelief');
      }
      R.render(trial,cam);
      const png=R.domElement.toDataURL();
      if(gl.getError()!==gl.NO_ERROR) throw Error('WebGL error');
      return png;
    },
    close(){
      R.setScissorTest(false); grid.copy(initial); centre.copy(origin);
      for(const m of paints.values()) m.dispose();
      restore();testing=false;
    }
  };
}
fs.mkdirSync(out,{recursive:true});process.env.PAGE=page;
fs.writeFileSync(file,html.replace(marker,()=>'window.probe='+probe.toString()+';\n'+marker),{flag:'wx'});
let passed=false;
require('./play.js')(async pg=>{
  const meta=await pg.evaluate(()=>{window.testSeam=probe();return testSeam.info;});
  console.log(meta);
  const edge=meta.grid[0]-meta.step/2-meta.origin[0];
  const edgeZ=meta.grid[1]-meta.step/2-meta.origin[1];
  const offsets={start:[0,0],repeat:[0,0],step:[-2*meta.step,0],before:[edge+.0005,0],after:[edge-.0005,0],
    stepZ:[0,-2*meta.step],beforeZ:[0,edgeZ+.0005],afterZ:[0,edgeZ-.0005]};
  fs.writeFileSync(path.join(out,'meta.json'),JSON.stringify({...meta,offsets}));
  for(const [label,shift] of Object.entries(offsets)){
    for(const mode of ['both','near','base','noRelief','normal']){
      const url=await pg.evaluate(a=>testSeam.shot(...a),[mode,shift]);
      fs.writeFileSync(path.join(out,label+'-'+mode+'.png'),Buffer.from(url.split(',')[1],'base64'));
    }
    console.log(label,shift);
  }
  await pg.evaluate(()=>testSeam.close());
  passed=true;
},{w:1100,h:494,dpr:1}).finally(()=>{fs.unlinkSync(file); if(!passed) process.exitCode=1;});
