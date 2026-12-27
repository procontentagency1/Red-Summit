window.profile=()=>{
  const gl=R.getContext(), px1=new Uint8Array(4);
  const time=(fn,n=4)=>{ fn(); gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px1); const t=performance.now(); for(let i=0;i<n;i++) fn(); gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px1); return +((performance.now()-t)/n).toFixed(1); };
  const lands=scene.children.filter(o=>o.material===groundMat), plants=clumps.flatMap(c=>[c.grass,c.rest]).filter(Boolean);
  const out={}; const draw=()=>R.render(scene,cam);
  const without=(name,off,on)=>{ off(); draw(); out[name]=time(draw); on(); };
  const hide=list=>[()=>list.forEach(o=>o.visible=false),()=>list.forEach(o=>o.visible=true)];
  draw(); out.all=time(draw); out.info={calls:R.info.render.calls,tris:R.info.render.triangles};
  without('noGround',...hide(lands));
  const flat=new THREE.MeshBasicMaterial({color:0x884433});
  without('flatGround',()=>lands.forEach(o=>o.material=flat),()=>lands.forEach(o=>o.material=groundMat));
  without('noPlants',...hide(plants));
  without('noCar',...hide([car]));
  without('noShadow',()=>{sun.castShadow=false; patch.mesh.visible=false;},()=>{sun.castShadow=true; patch.mesh.visible=true;});
  without('noSky',()=>scene.background=null,()=>scene.background=sky);
  const cpu=(fn,n=30)=>{ const t=performance.now(); for(let i=0;i<n;i++) fn(); return +((performance.now()-t)/n).toFixed(2); };
  out.cpu={step:cpu(step),particles:cpu(()=>{throwUp(1/60,15,1,0); dust.tick(1/60,-.15,.9); clods.tick(1/60,11,.2);}),camera:cpu(()=>follow(1/60,car.position.x,car.position.y,car.position.z,0,15)),ruts:cpu(ruts),shadowPatch:cpu(()=>placeShadow(car.position.x,car.position.y,car.position.z,0,1/60))};
  return out; };
window.ready=true;
