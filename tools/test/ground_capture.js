// After HANDOFF section 6, run once per input. No changes to index.html.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const [source,folder]=process.argv.slice(2);
assert(['_o2','_t2'].includes(source)&&folder,'Usage: node ground_capture.js _t2 output-directory');
const web=path.resolve(__dirname,'../web'), base=fs.readFileSync(path.join(web,source+'.html'),'utf8');
const marker='window.sim={game:';
assert(base.includes(marker)&&base.includes('window.T={')&&!base.includes('R.setAnimationLoop(frame);'));
function capture(site){
  const random=Math.random, now=performance.now, render=R.render;
  let seed=19;
  Math.random=()=> (seed=seed*16807%2147483647)/2147483647;
  performance.now=()=>12500;
  try{
    sim.play(); sim.lock=true;
    const close=site==='ruts';
    groundMat.uniforms.uPOM.value=close?1:0;
    T.at(5,64); frameNo=0;
    if(close){
      for(let i=0;i<35;i++){ T.hold(4,true,false); ruts(); }
      T.hold(55,false,false); snap();
    }
    last=12484; acc=0; camSnap=true; cam.fov=50; cam.updateProjectionMatrix();
    R.render=()=>{}; frame(12500); R.render=render;
    const {x,y,z}=car.position, yaw=yawOf(car.quaternion);
    if(close){
      cam.position.set(x-Math.cos(yaw)*6,y+1.55,z+Math.sin(yaw)*6);
      cam.lookAt(x-Math.cos(yaw)*2,y+.14,z+Math.sin(yaw)*2);
    }
    groundMat.uniforms.uPOM.value=0;
    cam.updateMatrixWorld(); cull(x,z,yaw,cam.position);
    const patch=groundMat.uniforms.uPatch.value, grid=patchGround.material.uniforms.uGrid?.value;
    const start=patch.clone(), initial=grid?.clone(), shots={};
    function take(label){ R.render(scene,cam); shots[label]=R.domElement.toDataURL(); }
    take('original'); take('repeat');
    patch.x-=.3125; if(grid) grid.x-=.3125;
    take('step');
    if(grid){
      grid.copy(initial);
      patch.set(grid.x-FINE*.5+.0005,grid.y,start.z); take('edge0');
      grid.x-=FINE; patch.x-=.001; take('edge1');
      grid.copy(initial);
    }
    patch.copy(start);
    return shots;
  }finally{ R.render=render; Math.random=random; performance.now=now; }
}
const name='_ground_'+process.pid, file=path.join(web,name+'.html');
process.env.PAGE=name;
fs.mkdirSync(folder,{recursive:true});
fs.writeFileSync(file,base.replace(marker,()=>'window.captureGround='+capture.toString()+';\n'+marker),{flag:'wx'});
let passed=false;
require('./play.js')(async pg=>{
  for(const site of ['mud','ruts']){
    const result=await pg.evaluate(s=>window.captureGround(s),site);
    for(const [label,url] of Object.entries(result)){
      fs.writeFileSync(path.join(folder,site+'-'+label+'.png'),Buffer.from(url.split(',')[1],'base64'));
    }
    console.log(site,Object.keys(result).join(', '));
  }
  passed=true;
},{w:1100,h:494,dpr:1}).finally(()=>{
  fs.unlinkSync(file);
  if(!passed) process.exitCode=1;
});
