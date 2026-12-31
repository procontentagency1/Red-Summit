// After HANDOFF section 6. Draw exactly the same frame with each test shader.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const web=path.resolve(__dirname,'../web'), name='_ford_'+process.pid, file=path.join(web,name+'.html');
const folder=process.argv[2]||path.join(web,'river-shots');
const source=fs.readFileSync(path.join(web,'_t2.html'),'utf8'), marker='window.sim={game:';
assert(source.includes(marker)&&!source.includes('R.setAnimationLoop(frame);'));
function capture(pom){
  performance.now=()=>12500;
  let seed=19;
  Math.random=()=> (seed=seed*16807%2147483647)/2147483647;
  sim.play(); sim.lock=true; groundMat.uniforms.uPOM.value=pom;
  testing=true;
  const restore=testDrive(), draw=R.render, stats={steps:0,physics:0,prep:0,draw:0,prints:0};
  const near=patchGround.userData.mats, riverTrial=makeRiverTrial();
  const outer=chunks.flatMap(c=>[c.hi,c.lo]).map(mesh=>[mesh,mesh.material]);
  // Verify every culling mask, including distant terrain and the skirt.
  riverTrial.select('Slope split');
  let checked=0;
  for(const c of chunks) for(const [lod,mesh] of [c.hi,c.lo].entries()){
    const g=mesh.geometry;
    if(!g.userData.fordRanges) continue;
    for(const [mask,ranges] of g.userData.fordRanges.entries()){
      const sorted=[[],[]], src=groundIndices[lod][mask].array;
      for(let i=0;i<src.length;i+=3){
        const tri=src.subarray(i,i+3);
        const gentle=tri.every(j=>g.attributes.normal.getY(j)>.934);
        sorted[gentle?0:1].push(...tri);
      }
      for(const [material,expected] of sorted.entries()){
        const group=ranges.find(r=>r.materialIndex===material);
        if((group?.count||0)!==expected.length||expected.some((v,i)=>v!==g.index.array[group.start+i]))
          throw Error('Lost or reordered triangle');
      }
      checked++;
    }
  }
  if(!checked) throw Error('No split geometry');
  riverTrial.select('Normal');
  const [dx,dz]=FOREST.dir(660);
  prepareRun({at:FOREST.at(660),yaw:Math.atan2(-dz,dx),rolling:true},'Normal');
  const start=body.translation();
  last=12500; clock.value=12.5; idle=9;
  let k=0, variant;
  return {
    checked,
    advance(end){
      riverTrial.select('Normal');
      R.render=function(s,...args){ if(s!==scene) return draw.call(this,s,...args); };
      try{ while(k<end){
        if(k===20) body.setLinvel({x:5*dx,y:0,z:5*dz},true);
        if(k>=20) key.g=veh.currentVehicleSpeed()<5;
        frame(12500+(++k)*1000/23,stats);
      } }
      finally{ R.render=draw; }
      cam.updateMatrixWorld();
      cull(car.position.x,car.position.z,yawOf(car.quaternion),cam.position);
      variant=patchGround.userData.mats.indexOf(patchGround.material);
      draw.call(R,scene,cam); // warm the original material and flush any pending uploads
      const pos=body.translation();
      return [Math.hypot(pos.x-start.x,pos.z-start.z),stats.prints];
    },
    shot(mode){
      riverTrial.select(mode);
      patchGround.material=patchGround.userData.mats[variant];
      if(patchGround.material!==near[variant]) throw Error('Near patch changed');
      for(const [mesh,m] of outer){
        const ford='FORD' in m.defines;
        if(mode==='Slope split'&&ford){
          const [light,full]=mesh.material;
          if(full!==m||!('LEVEL_PATCH' in light.defines)||!('FORD' in light.defines))
            throw Error('Wrong slope shader');
        }else if(mode==='Flat ford'&&ford?mesh.material.fragmentShader.length>=100:mesh.material!==m)
          throw Error('Wrong terrain group');
      }
      draw.call(R,scene,cam);
      const data=R.domElement.toDataURL(), gl=R.getContext();
      if(gl.getError()!==gl.NO_ERROR) throw Error('WebGL error');
      return {data,calls:R.info.render.calls,tris:R.info.render.triangles};
    },
    close(){riverTrial.dispose();restore();testing=false;}
  };
}
process.env.PAGE=name;
fs.mkdirSync(folder,{recursive:true});
fs.writeFileSync(file,source.replace(marker,()=>'window.startShots='+capture.toString()+';\n'+marker),{flag:'wx'});
let passed=false;
require('./play.js')(async pg=>{
  pg.on('console',m=>{if(m.type()==='error') console.error(m.text().slice(0,1600));});
  const pom=process.argv.includes('--pom')?1:0;
  console.log('POM',pom,'masks checked',await pg.evaluate(p=>{ window.shots=startShots(p); return shots.checked; },pom));
  for(const end of [20,52,82]){
    console.log('at',end,await pg.evaluate(n=>shots.advance(n),end));
    let control,triangles;
    for(const mode of ['Normal','Slope split','Flat ford','Normal']){
      const {data,calls,tris}=await pg.evaluate(m=>shots.shot(m),mode);
      if(triangles!==undefined) assert.equal(tris,triangles);
      triangles=tris;
      const png=Buffer.from(data.split(',')[1],'base64');
      const out=path.join(folder,end+'-'+mode.split(' ').pop()+'.png');
      if(mode==='Normal'&&control){
        fs.writeFileSync(path.join(folder,end+'-Repeat.png'),png);
        if(!png.equals(control)) console.warn('Check repeat RGB differences for frame',end);
      }else fs.writeFileSync(out,png);
      console.log(end,mode,calls,tris);
      if(mode==='Normal') control=png;
    }
  }
  await pg.evaluate(()=>shots.close());
  require('node:child_process').execFileSync('python3',['-I',path.join(__dirname,'ground_diff.py'),'--river',folder],{stdio:'inherit'});
  passed=true;
},{w:1100,h:494,dpr:1}).finally(()=>{ fs.unlinkSync(file); if(!passed) process.exitCode=1; });
