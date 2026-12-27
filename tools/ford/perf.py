p='web/index.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),n,a[:140]); s=s.replace(a,b)
# ---- the ford's extra work is compiled only into what lies at the ford: elsewhere the ground and water are as cheap as before
ga="float fk=uFord.w*smoothstep(uFord.z,uFord.z-5.,max(abs(vW.x-uFord.x),abs(vW.z-uFord.y))), fwet=0., fpud=0., bake=1., under=uLevel-vW.y;"
rep(ga,"#ifdef FORD\n    float fk=uFord.w*smoothstep(uFord.z,uFord.z-5.,max(abs(vW.x-uFord.x),abs(vW.z-uFord.y)));\n#else\n    const float fk=0.;\n#endif\n    float fwet=0., fpud=0., bake=1., under=uLevel-vW.y;")
wa="float fk=uFord.w*smoothstep(uFord.z,uFord.z-6.,max(abs(p.x-uFord.x),abs(p.y-uFord.y))), rockFoam=0., ripple=0.;"
rep(wa,"#ifdef FORD\n    float fk=uFord.w*smoothstep(uFord.z,uFord.z-6.,max(abs(p.x-uFord.x),abs(p.y-uFord.y)));\n#else\n    const float fk=0.;\n#endif\n    float rockFoam=0., ripple=0.;")
rep("for(let cz=0;cz<CHZ;cz++) for(let cx=0;cx<CHX;cx++){","""const groundFordMat=new THREE.ShaderMaterial({fog:true,uniforms:groundMat.uniforms,vertexShader:groundMat.vertexShader,fragmentShader:groundMat.fragmentShader,defines:{FORD:''}});
const atFord=(x0,x1,z0,z1)=>x0<FORD.x+22&&x1>FORD.x-22&&z0<FORD.z+22&&z1>FORD.z-22;
for(let cz=0;cz<CHZ;cz++) for(let cx=0;cx<CHX;cx++){""")
rep("const m=new THREE.Mesh(g,groundMat); m.renderOrder=1;","const S_=PER*CELL, m=new THREE.Mesh(g,atFord(cx*S_+X0,(cx+1)*S_+X0,cz*S_-HALF,(cz+1)*S_-HALF)?groundFordMat:groundMat); m.renderOrder=1;")
rep("const m=new THREE.Mesh(g,mat_); m.frustumCulled=false; m.renderOrder=0; scene.add(m); return m;",
    "const m=new THREE.Mesh(g,mat_); m.frustumCulled=false; m.renderOrder=0; scene.add(m);\n  m.userData.mats=[mat_,new THREE.ShaderMaterial({fog:true,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1,uniforms:mat_.uniforms,vertexShader:mat_.vertexShader,fragmentShader:mat_.fragmentShader,defines:{FORD:''}})];\n  return m;")
rep("    if(patchGround.visible) groundMat.uniforms.uPatch.value.set(cx,cz,PATCH); else","    patchGround.material=patchGround.userData.mats[atFord(cx-PATCH,cx+PATCH,cz-PATCH,cz+PATCH)?1:0];\n    if(patchGround.visible) groundMat.uniforms.uPatch.value.set(cx,cz,PATCH); else")
rep("{ cull(FORD.x,FORD.z,0); const eye=","{ cull(FORD.x,FORD.z,0); patchGround.material=patchGround.userData.mats[1]; const eye=") # (also gets the patch's ford shader built during loading)
# water: only sheets that reach the ford
rep("uniforms:uni,vertexShader:waterVS,fragmentShader:waterFS}));",
    "uniforms:uni,vertexShader:waterVS,fragmentShader:waterFS,defines:pos.some((v,i)=>i%3===0&&Math.abs(v-FORD.x)<30&&Math.abs(pos[i+2]-FORD.z)<30)?{FORD:''}:{}}));")
# ---- speed test: the phone itself says what is dear
rep("#fpsb{right:calc(140px","#spdb{right:calc(270px + env(safe-area-inset-right));width:104px;z-index:4;top:calc(248px + env(safe-area-inset-top))}\nbody:not(.more) #spdb,body:not(.play) #spdb{visibility:hidden}\n#spd{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:9;background:rgba(20,16,12,.92);color:#fff;border-radius:14px;padding:12px 18px;font-size:14px;line-height:1.55;white-space:pre;text-align:left}\n#spd[hidden]{display:none}\n#fpsb{right:calc(140px")
rep('<button class="top drop" id="fpsb">Show FPS: off</button>\n','<button class="top drop" id="fpsb">Show FPS: off</button>\n<button class="top drop" id="spdb">Speed test</button>\n<div id="spd" hidden></div>\n')
rep("#restart,#fpsb')) document.body.classList.remove('more')","#restart,#fpsb,#spdb')) document.body.classList.remove('more')")
rep("$('fpsb').onclick=$('fps2').onclick=","""let testing=false;
async function speedTest(){
  if(testing) return; testing=true; document.body.classList.remove('more');
  const box_=$('spd'), next=()=>new Promise(requestAnimationFrame), wait=async ms=>{ const t=performance.now(); let n=0; while(performance.now()-t<ms){ await next(); n++; } return n*1000/(performance.now()-t); };
  const hide=list=>{ for(const o of list) o.traverse(c=>c.layers.set(3)); return ()=>{ for(const o of list) o.traverse(c=>c.layers.set(0)); }; };
  const tries=[
    ['As it is',()=>()=>{}],
    ['Half resolution',()=>{ const r=ratio; ratio=r*.5; resize(); return ()=>{ ratio=r; resize(); }; }],
    ['Without ground',()=>hide([patchGround,...chunks.flatMap(c=>[c.hi,c.lo])])],
    ['Without grass',()=>hide([debris.hold,...clumps.map(c=>c.grass).filter(Boolean),...flowerCells.map(c=>c.m)])],
    ['Without trees',()=>hide(treeCells.flatMap(c=>[...c.near,...c.far]))],
    ['Without water',()=>hide(waters.map(w=>w.mesh))],
    ['As it is, again',()=>()=>{}]];
  const out=['Screen '+R.domElement.width+'×'+R.domElement.height];
  box_.hidden=false;
  for(let i=0;i<tries.length;i++){ const [name,on]=tries[i]; box_.textContent='Speed test '+(i+1)+'/'+tries.length+'\\nplease don’t touch';
    const off=on(); box_.hidden=true; await wait(900); const f=await wait(2200); off(); box_.hidden=false; out.push(name+': '+Math.round(f)+' fps'); }
  box_.textContent=out.join('\\n')+'\\n\\nTake a screenshot, then tap here'; testing=false;
}
$('spdb').onclick=speedTest; $('spd').onclick=()=>{ if(!testing) $('spd').hidden=true; };
$('fpsb').onclick=$('fps2').onclick=""")
rep("if(!window.sim.lock){\n      if(rest>0) rest--;","if(!window.sim.lock&&!testing){\n      if(rest>0) rest--;")
open(p,'w').write(s)
