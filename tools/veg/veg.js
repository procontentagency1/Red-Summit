/* ---------- plants built from photographed branches: every card carries hundreds of needles or leaves ---------- */
function Sprig(){ const pos=[], nor=[], uv=[], ao=[], leaf=[], idx=[], N_=new THREE.Vector3();
  return {
    v(p,n,u,w,a=1,l=1,region){ pos.push(p.x,p.y,p.z); N_.copy(n).normalize(); nor.push(N_.x,N_.y,N_.z); if(region){ const [u0,v0,su,sv]=REGION[region]; uv.push(u0+su*Math.min(0.996,Math.max(0.004,u)), v0+sv*Math.min(0.996,Math.max(0.004,w))); } else uv.push(u,w); ao.push(a); leaf.push(l); return pos.length/3-1; },
    q(a,b,c,d){ idx.push(a,b,c,a,c,d); },
    geo(){ const g=new THREE.BufferGeometry(); for(const [name,a,k] of [['position',pos,3],['normal',nor,3],['uv',uv,2],['ao',ao,1],['leaf',leaf,1]]) g.setAttribute(name,new THREE.Float32BufferAttribute(a,k)); g.setIndex(idx); return g; } };
}
const V3=(x,y,z)=>new THREE.Vector3(x,y,z);
function trunkInto(S,pts,sides,region){ // pts: [x,y,z,radius], bottom to top
  let prev=null; const top=pts[pts.length-1][1], foot=pts[0][1];
  for(const [x,y,z,r] of pts){ const ring=[]; for(let i=0;i<=sides;i++){ const a=i/sides*6.2832, c=Math.cos(a), s=Math.sin(a); ring.push(S.v(V3(x+c*r,y,z+s*r),V3(c,0.12,s),i/sides,1-(y-foot)/(top-foot+0.01),0.6+0.4*Math.min(1,(y-foot)/2.5),0,region)); }
    if(prev) for(let i=0;i<sides;i++) S.q(prev[i],ring[i],ring[i+1],prev[i+1]); prev=ring; }
}
function pineGeo(seed_,H=10.4,spread=2.5,bare=1.5){
  const S=Sprig(); let sd=seed_; const r=()=>(sd=(sd*16807)%2147483647)/2147483647, rr=(a,b)=>a+(b-a)*r();
  trunkInto(S,[[0,-0.4,0,0.36],[0,0.35,0,0.25],[0.02,H*0.33,0.01,0.18],[0.05,H*0.66,0,0.1],[0.03,H*0.97,0,0.015]],7,'bark');
  const card=(x0,y0,z0,dx,dz,L,t,lift)=>{ // one bough: three points along the branch, two leaves of the card folded down from it
    const out=V3(dx,0,dz), side=V3(-dz,0,dx), W=L*rr(0.74,0.9), rows=[[0,0,0.3],[0.52,-0.17+lift*0.35,0.82],[1,-0.2+lift,1.18]], made=[];
    rows.forEach(([f,dy,a],i)=>{ const c=V3(x0+dx*L*f,y0+dy*L,z0+dz*L*f), shade=a*(0.72+0.34*t), n=out.clone().multiplyScalar(0.55).add(V3(0,0.85,0)), w=W*[0.5,0.5,0.36][i], sag=W*[0.04,0.16,0.14][i];
      made.push([-1,0,1].map(k=>S.v(c.clone().addScaledVector(side,k*w).add(V3(0,-Math.abs(k)*sag,0)), n.clone().addScaledVector(side,k*0.45), f, 0.5+k*0.42, shade*(k?0.94:0.86),1,'needles'))); });
    for(let i=0;i<2;i++) for(let k=0;k<2;k++) S.q(made[i][k],made[i+1][k],made[i+1][k+1],made[i][k+1]); };
  let turn=r()*6.3;
  for(let y=bare;y<H*0.9;y+=rr(0.5,0.68)){ const t=(y-bare)/(H*0.9-bare), n=t>0.75?3:4; turn+=2.4;
    for(let k=0;k<n;k++){ if(t<0.2&&r()<0.3) continue; const a=turn+k*6.283/n+rr(-0.35,0.35), L=(spread*(1-t*0.82))*rr(0.72,1.14); card(0,y+rr(-0.18,0.18),0,Math.cos(a),Math.sin(a),L,t,rr(-0.06,0.1)+t*0.34); } }
  for(let k=0;k<3;k++){ const a=turn+k*1.047, side=V3(Math.cos(a),0,Math.sin(a)), made=[[H*0.8,0.62],[H*1.04,0.1]].map(([y,w],i)=>[-1,0,1].map(j=>S.v(V3(side.x*j*w,y,side.z*j*w), V3(-side.z,0.7,side.x), i*0.98, 0.5+j*0.42, 1.05,1,'needles')));
    for(let j=0;j<2;j++) S.q(made[0][j],made[1][j],made[1][j+1],made[0][j+1]); }
  return S.geo();
}
function clumpInto(S,c,dir,size,a,roll,lift=0.55){ // a square of leaves facing more or less outward
  const d=dir.clone().normalize(), e1=new THREE.Vector3(0,1,0).cross(d); if(e1.lengthSq()<1e-4) e1.set(1,0,0); e1.normalize(); const e2=d.clone().cross(e1);
  const ca=Math.cos(roll)*size/2, sa=Math.sin(roll)*size/2, X=e1.clone().multiplyScalar(ca).addScaledVector(e2,sa), Y=e1.clone().multiplyScalar(-sa).addScaledVector(e2,ca), n=d.clone().add(V3(0,lift,0));
  const p=[[-1,-1,0,1],[1,-1,1,1],[1,1,1,0],[-1,1,0,0]].map(([i,j,u,w])=>S.v(c.clone().addScaledVector(X,i).addScaledVector(Y,j), n.clone().addScaledVector(X,i*0.18).addScaledVector(Y,j*0.18), u,w, a*(1+j*0.08),1,'leaves')); S.q(...p);
}
function broadGeo(seed_){
  const S=Sprig(); let sd=seed_; const r=()=>(sd=(sd*16807)%2147483647)/2147483647, rr=(a,b)=>a+(b-a)*r();
  trunkInto(S,[[0,-0.4,0,0.4],[0.02,0.45,0,0.27],[0.1,1.9,0.04,0.21],[0.02,3.3,-0.05,0.15],[0.05,4.6,0,0.04]],7,'bark2');
  for(let i=0;i<5;i++){ const a=i*2.4+rr(-0.4,0.4), y=rr(2.1,3.2), L=rr(1.5,2.3); trunkInto(S,[[0.05,y,0,0.12],[Math.cos(a)*L*0.5,y+L*0.4,Math.sin(a)*L*0.5,0.08],[Math.cos(a)*L,y+L*0.62,Math.sin(a)*L,0.02]],4,'bark2'); }
  const C=V3(0,4.75,0), Rx=2.55, Ry=2.05;
  for(let i=0;i<46;i++){ const y=1-(i+0.5)/46*1.82, rad=Math.sqrt(1-y*y), a=i*2.399, d=V3(Math.cos(a)*rad,y,Math.sin(a)*rad), far=rr(0.68,1.04);
    clumpInto(S,V3(C.x+d.x*Rx*far,C.y+d.y*Ry*far,C.z+d.z*Rx*far),d.clone().add(V3(rr(-.5,.5),rr(-.3,.5),rr(-.5,.5))),rr(1.45,2.15),(0.55+0.55*far*far)*(0.82+0.24*d.y),rr(0,6.3)); }
  for(let i=0;i<9;i++){ const d=V3(rr(-1,1),rr(-0.6,1),rr(-1,1)); clumpInto(S,C.clone().addScaledVector(d,0.8),d,rr(1.8,2.4),0.5,rr(0,6.3)); }
  return S.geo();
}
function bushGeo(seed_){
  const S=Sprig(); let sd=seed_; const r=()=>(sd=(sd*16807)%2147483647)/2147483647, rr=(a,b)=>a+(b-a)*r();
  for(let i=0;i<11;i++){ const a=i*2.399, y=rr(-0.1,1), rad=Math.sqrt(Math.max(0,1-y*y))*rr(0.55,1), d=V3(Math.cos(a)*rad,y+0.25,Math.sin(a)*rad);
    clumpInto(S,V3(Math.cos(a)*rad*0.8,0.42+y*0.42,Math.sin(a)*rad*0.8),d,rr(0.75,1.1),0.62+0.5*Math.max(0,y),rr(0,6.3),0.8); }
  return S.geo();
}
function fernGeo(seed_){
  const S=Sprig(); let sd=seed_; const r=()=>(sd=(sd*16807)%2147483647)/2147483647, rr=(a,b)=>a+(b-a)*r();
  for(let i=0;i<9;i++){ const a=i*2.399+rr(-0.3,0.3), L=rr(0.75,1.2), dx=Math.cos(a), dz=Math.sin(a), tall=rr(0.7,1.25);
    const made=[[0.02,0.02,0.05,0.55],[0.34,0.46,0.17,0.85],[0.7,0.6,0.19,1],[1.05,0.36,0.11,1.15]].map(([f,y,w,a_],k)=>[-1,1].map(j=>S.v(V3(dx*f*L-dz*w*j*L,y*L*tall,dz*f*L+dx*w*j*L), V3(dx*0.4,1,dz*0.4), 0.5+j*0.5, 1-k/3, a_,1,null)));
    for(let k=0;k<3;k++) S.q(made[k][0],made[k+1][0],made[k+1][1],made[k][1]); }
  return S.geo();
}
const bush=[{geometry:bushGeo(5),material:{name:'leaves'}}], fern=fernGeo(9);
