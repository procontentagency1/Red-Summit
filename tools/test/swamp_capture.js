// Fixed views of the Misty Swamp, with draw calls and triangles of each.
// After HANDOFF section 6: node swamp_capture.js _t2 output-directory
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const [source,folder]=process.argv.slice(2);
assert(/^_\w+$/.test(source||'')&&folder,'Usage: node swamp_capture.js _t2 output-directory');
const web=path.resolve(__dirname,'../web'), base=fs.readFileSync(path.join(web,source+'.html'),'utf8');
const marker='window.sim={game:';
assert(base.includes(marker)&&base.includes('window.T={')&&!base.includes('R.setAnimationLoop(frame);'));
// Place, heading in the swamp's own measure. The last ones lift the camera.
const VIEWS={gate:[-99,0,0],route:[-46,18,-.39],bog:[-31,-24,.6],water:[16,9,1.2],camp:[74,-39,-.4],high:[-46,18,-.39,9],sun:[-12,32,-.63],away:[-12,32,2.5]};
function capture([x,z,yaw,lift]){
  const random=Math.random, now=performance.now, render=R.render;
  let seed=19; Math.random=()=>(seed=seed*16807%2147483647)/2147483647; performance.now=()=>12500;
  try{
    sim.lock=true; T.put(x,z,yaw); T.hold(60,false,false); snap();
    last=12484; acc=0; camSnap=true; cam.fov=50; cam.updateProjectionMatrix(); frameNo=1;
    R.render=()=>{}; frame(12500); R.render=render;
    if(lift) cam.position.y+=lift;
    cam.updateMatrixWorld(); cull(car.position.x,car.position.z,yaw,cam.position);
    SW.mirror(cam); const second=[R.info.render.calls,R.info.render.triangles];
    R.render(scene,cam);
    return {second,url:R.domElement.toDataURL(),calls:R.info.render.calls,triangles:R.info.render.triangles};
  }finally{ R.render=render; Math.random=random; performance.now=now; }
}
const name='_swamp_'+process.pid, file=path.join(web,name+'.html');
process.env.PAGE=name; fs.mkdirSync(folder,{recursive:true});
fs.writeFileSync(file,base.replace(marker,()=>'window.captureSwamp='+capture.toString()+';\n'+marker),{flag:'wx'});
let passed=false;
require('./play.js')(async pg=>{
  await pg.evaluate(async()=>{ sim.play(); sim.lock=true; await sim.game.travel('swamp'); });
  for(const [label,view] of Object.entries(VIEWS)){
    const r=await pg.evaluate(v=>window.captureSwamp(v),view);
    fs.writeFileSync(path.join(folder,label+'.png'),Buffer.from(r.url.split(',')[1],'base64'));
    console.log(label.padEnd(8),'calls',r.calls,'triangles',r.triangles,'mirror',...r.second);
  }
  passed=true;
},{w:1100,h:494,dpr:1}).finally(()=>{ fs.unlinkSync(file); if(!passed) process.exitCode=1; });
