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
  const outer=chunks.flatMap(c=>[c.hi,c.lo]).map(mesh=>[mesh,mesh.material,mesh.geometry]);
  const [dx,dz]=FOREST.dir(660);
  prepareRun({at:FOREST.at(660),yaw:Math.atan2(-dz,dx),rolling:true},'Normal');
  const start=body.translation();
  last=12500; clock.value=12.5; idle=9;
  let k=0, variant;
  return {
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
      if(patchGround.material!==near[variant]) throw Error('Near patch changed');
      for(const [mesh,m,geometry] of outer){
        const ford='FORD' in m.defines, flags=mesh.material.defines;
        const flat=!ford&&mode==='Flat regular';
        if((mesh.material.fragmentShader.length<100)!==flat||mesh.geometry!==geometry||
           ('SKIP_FORD_MAPS' in flags)!==(ford&&mode==='Skip maps')||
           ('SKIP_WET_LIGHT' in flags)!==(ford&&mode==='Skip reflections')||
           ((ford?!mode.startsWith('Skip '):!flat)&&mesh.material!==m)) throw Error('Wrong terrain group');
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
  console.log('POM',pom);
  await pg.evaluate(p=>{ window.shots=startShots(p); },pom);
  for(const end of [20,52,82]){
    console.log('at',end,await pg.evaluate(n=>shots.advance(n),end));
    let control,triangles,draws;
    for(const mode of ['Normal','Skip maps','Skip reflections','Flat regular','Normal']){
      const {data,calls,tris}=await pg.evaluate(m=>shots.shot(m),mode);
      if(triangles!==undefined) assert.equal(tris,triangles);
      if(draws!==undefined) assert.equal(calls,draws);
      triangles=tris; draws=calls;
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
