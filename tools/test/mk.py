# make a test copy of the game with a driver that runs the physics without drawing
import sys
s=open('web/index.html').read(); a="window.sim={game:"
assert s.count(a)==1
hook="""window.T={
  run(n,top,log){ const out={pull:[],jolt:[],falls:0,time:0,arrived:false};
    for(let i=0;i<n;i++){ const t=body.translation(); way=1; const want=courseYaw(t.x,t.z), yaw=yawOf(body.rotation()), off=wrap(want-yaw);
      stick=THREE.MathUtils.clamp(-off*2.2,-1,1); const v=veh.currentVehicleSpeed(), near_=job?dist2(PLACES[job.to]):99, lim=near_<7?0:near_<26?2.6:Math.min(top,Math.max(3,top-Math.abs(off)*14));
      key.g=v<lim; key.b=v>lim+1.5&&v>0.6;
      step(); car.position.copy(is.p); car.quaternion.copy(is.q); car.updateMatrixWorld(); sway(STEP,v); const had=job?job.items.filter(x=>x.state==='fallen').length:0;
      cargo(STEP); if(job&&job.items.filter(x=>x.state==='fallen').length>had) out.falls++;
      if((i&7)===0) jobs(); frameNo++;
      if(job){ out.pull.push(Math.hypot(grav.x-smoothA.x,grav.z-smoothA.z)); out.jolt.push(Math.abs(smoothA.y)); }
      if(Math.abs(offTrack(t.x,t.z))>20){ upright(); }
      stuck=new THREE.Vector3(0,1,0).applyQuaternion(is.q).y<0.35?stuck+STEP:0; if(stuck>2){ stuck=0; upright(); }
      jammed=key.g&&lim>1&&Math.abs(v)<0.6?jammed+STEP:0; if(jammed>2){ jammed=0; upright(); }
      out.time=i/60; if(!job&&log){ out.arrived=true; break; } }
    key.g=key.b=false; stick=0;
    const q_=(a,p)=>a.length?+a.slice().sort((x,y)=>x-y)[Math.floor((a.length-1)*p)].toFixed(2):0;
    const at=body.translation(); return {sec:+out.time.toFixed(1),falls:out.falls,arrived:out.arrived,left:job?job.items.filter(x=>x.state==='on').length:-1,
      pull:[q_(out.pull,.5),q_(out.pull,.9),q_(out.pull,.99),q_(out.pull,1)], jolt:[q_(out.jolt,.5),q_(out.jolt,.9),q_(out.jolt,.99),q_(out.jolt,1)], s:Math.round(nearest(at.x,at.z).s)}; },
  why:()=>({stage,job:!!job,carryGrace,d:dist2(PLACES.base),v:Math.hypot(body.linvel().x,body.linvel().z),result:$('result').hidden,offers:$('offers').hidden,n:offers&&offers.length}),
  tick(v){ car.position.copy(is.p); car.quaternion.copy(is.q); car.updateMatrixWorld(); sway(STEP,v); cargo(STEP); if((frameNo&7)===0) jobs(); worldTick(STEP,frameNo/60); frameNo++; },
  drive(points,top,limit){ let i_=0, k=0; for(;k<limit*60&&i_<points.length;k++){ const t=body.translation(), [wx,wz]=points[i_], d=Math.hypot(wx-t.x,wz-t.z); if(d<5){ i_++; continue; }
      const want=Math.atan2(-(wz-t.z),wx-t.x), off=wrap(want-yawOf(body.rotation())), v=veh.currentVehicleSpeed(); stick=THREE.MathUtils.clamp(-off*2,-1,1); key.g=v<top; key.b=v>top+1.5&&v>0.6; step(); this.tick(v); }
    key.g=key.b=false; stick=0; const t=body.translation(); return {reached:i_,sec:+(k/60).toFixed(1),x:+(t.x-(t.x>1000?SWX:0)).toFixed(1),z:+t.z.toFixed(1),y:+t.y.toFixed(2),zone}; },
  hold(n,g,b){ for(let k=0;k<n;k++){ key.g=g; key.b=b; step(); this.tick(veh.currentVehicleSpeed()); } key.g=key.b=false; const t=body.translation(); return {x:+(t.x-(t.x>1000?SWX:0)).toFixed(1),z:+t.z.toFixed(1),y:+t.y.toFixed(2),v:+veh.currentVehicleSpeed().toFixed(2),winch:winch.on,tow:winch.tow,towed,coins:save.coins}; },
  put(lx,lz,yaw){ place(zone==='swamp'?SWX+lx:lx,lz,yaw); camYaw=yaw; this.tick(0); return height(zone==='swamp'?SWX+lx:lx,lz); },
  gateS:()=>GATE.s,
  why2:()=>{ const t=body.translation(), up=new THREE.Vector3(0,1,0).applyQuaternion(q.copy(body.rotation())); return {up:+up.y.toFixed(2),fromRoad:+Math.abs(offTrack(t.x,t.z)).toFixed(1),winchable:!!bestAnchor()}; },
  drops(){ const out=[]; for(let a=20;a<LEN;a+=6) for(const side of [1,-1]){ const [x,z]=onTrack(a,side*(halfW(a)-1)), [ex,ez]=onTrack(a,side*(halfW(a)+12)), drop=height(x,z)-height(ex,ez); out.push({a:Math.round(a),drop:+drop.toFixed(1),x,z,yaw:Math.atan2(-(ez-z),ex-x)}); }
    out.sort((p,q_)=>q_.drop-p.drop); const pick=[]; for(const o of out){ if(pick.every(p=>Math.abs(p.a-o.a)>80)) pick.push(o); if(pick.length>3) break; } return pick; },
  back(){ const t=body.translation(); let best=null, bd=1e9; for(let a=0;a<LEN;a+=5){ const [x,z]=onTrack(a), d=Math.hypot(x-t.x,z-t.z); if(height(x,z)<t.y+2&&d<bd){ bd=d; best=[x,z]; } } return best; },
  up(){ place(body.translation().x,body.translation().z,yawOf(body.rotation())); },
  fork(i,from,to,top){ const B=FORKS[i]; { const [x,z]=B.at(from), [x2,z2]=B.at(from+5); this.put(x,z,Math.atan2(-(z2-z),x2-x)); }
    const pts=[]; for(let u=from+8;u<=to;u+=7) pts.push(B.at(u)); const out={len:Math.round(B.len),stuck:[]}; let i_=0, k=0, last=0, since_=0;
    while(i_<pts.length&&k<60*240){ const t=body.translation(), [wx,wz]=pts[i_], d=Math.hypot(wx-t.x,wz-t.z); if(d<6){ i_++; since_=0; continue; }
      if(++since_>60*7){ out.stuck.push({u:Math.round(from+8+i_*7),y:+t.y.toFixed(1),up:+new THREE.Vector3(0,1,0).applyQuaternion(q.copy(body.rotation())).y.toFixed(2)}); const [x,z]=pts[i_], [x2,z2]=pts[Math.min(pts.length-1,i_+1)]; place(x,z,Math.atan2(-(z2-z),x2-x)); since_=0; if(out.stuck.length>6) break; continue; }
      const want=Math.atan2(-(wz-t.z),wx-t.x), off=wrap(want-yawOf(body.rotation())), v=veh.currentVehicleSpeed(); stick=THREE.MathUtils.clamp(-off*2,-1,1); key.g=v<top; key.b=v>top+1.5&&v>0.6; step(); this.tick(v); k++; }
    key.g=key.b=false; stick=0; out.sec=Math.round(k/60); out.done=i_+'/'+pts.length; return out; },
  at(i,u,dy){ const B=FORKS[i], [x,z]=B.at(u), [x2,z2]=B.at(u+5); this.put(x,z,Math.atan2(-(z2-z),x2-x)); this.hold(50,false,false); return {x:Math.round(x),z:Math.round(z),y:+body.translation().y.toFixed(1)}; },
  prof(i,from,to){ const B=FORKS[i], out=[]; for(let u=from;u<=Math.min(to,B.len);u+=3){ const [x,z]=B.at(u), [tx,tz]=B.dir(u), n=nearest(x,z); out.push([u,+height(x,z).toFixed(1),+(height(x+tz*2.5,z-tx*2.5)-height(x,z)).toFixed(1),+(height(x-tz*2.5,z+tx*2.5)-height(x,z)).toFixed(1),n.br, 'main', +nearMain(x,z).e.toFixed(1), +roadH(nearMain(x,z).s).toFixed(1), 'own', +B.h(u).toFixed(1)].join(' ')); } return out; },
  climb(grade,v0){ const a=Math.atan(grade), q_=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,0,1),a), L=40;
    const flat=world.createCollider(RAPIER.ColliderDesc.cuboid(20,1,6).setTranslation(-20,299,100).setFriction(1));
    const up=world.createCollider(RAPIER.ColliderDesc.cuboid(L/2,1,6).setTranslation(Math.cos(a)*L/2+Math.sin(a),300+Math.sin(a)*L/2-Math.cos(a),100).setRotation(q_).setFriction(1));
    place(-12,100,0); body.setTranslation({x:-12,y:301.2,z:100},true); snap(); this.hold(90,false,false); if(v0) body.setLinvel({x:v0,y:0,z:0},true);
    let best=0; for(let k=0;k<60*9;k++){ key.g=true; step(); this.tick(veh.currentVehicleSpeed()); best=Math.max(best,body.translation().x); } key.g=false;
    world.removeCollider(flat,true); world.removeCollider(up,true); return +best.toFixed(1); },
  grades(){ return FORKS.map((B,i)=>{ let up=0, at=0; for(let u=2;u<B.len-4;u+=2){ const [x,z]=B.at(u), [x2,z2]=B.at(u+3), d=Math.hypot(x2-x,z2-z)||1, g=Math.abs(height(x2,z2)-height(x,z))/d; if(g>up){ up=g; at=u; } } return i+' '+B.name+' len '+Math.round(B.len)+' max '+up.toFixed(2)+' at '+at; }); },
  trace(i,from,to){ const B=FORKS[i]; { const [x,z]=B.at(from), [x2,z2]=B.at(from+5); this.put(x,z,Math.atan2(-(z2-z),x2-x)); }
    const pts=[]; for(let u=from+8;u<=to;u+=7) pts.push(B.at(u)); let j=0, k=0; const out=[];
    while(j<pts.length&&k<60*14){ const t=body.translation(), [wx,wz]=pts[j], d=Math.hypot(wx-t.x,wz-t.z); if(d<6){ j++; continue; }
      const off=wrap(Math.atan2(-(wz-t.z),wx-t.x)-yawOf(body.rotation())), v=veh.currentVehicleSpeed(); stick=THREE.MathUtils.clamp(-off*2,-1,1); key.g=v<8; key.b=v>9.5; step(); this.tick(v); k++;
      if(k%45===0){ let bu=0,bd=1e9; for(let u=0;u<=B.len;u++){ const [x,z]=B.at(u), e=Math.hypot(x-t.x,z-t.z); if(e<bd){bd=e;bu=u;} } out.push([bu,+bd.toFixed(1),+(t.y-height(t.x,t.z)).toFixed(1),+t.y.toFixed(1),+v.toFixed(1),+t.x.toFixed(1),+t.z.toFixed(1)].join(' ')); } }
    key.g=key.b=false; stick=0; return out; },
  near(x,z){ const out=[]; world.forEachCollider(c=>{ const t=c.translation(), d=Math.hypot(t.x-x,t.z-z); const ty=c.shapeType(); if(ty===RAPIER.ShapeType.TriMesh||d>6) return; out.push([ty,+t.x.toFixed(1),+t.y.toFixed(1),+t.z.toFixed(1),+d.toFixed(1),+height(t.x,t.z).toFixed(1),c.shape.radius?+c.shape.radius.toFixed(2):c.shape.halfExtents?JSON.stringify(c.shape.halfExtents):''].join(' ')); }); return out; },
  grid(x,z,dx,dz){ const out=[]; for(let k=-3;k<=4;k++){ const row=[]; for(let j=-3;j<=3;j++){ const px=x+dx*k*1.5-dz*j*1.5, pz=z+dz*k*1.5+dx*j*1.5, n=nearest(px,pz); row.push(height(px,pz).toFixed(1)+(n.br<0?'M':':'+n.br)+(mudAt(px,pz)>0.4?'~':'')); } out.push(k+' | '+row.join(' ')); } return out.join(String.fromCharCode(10)); },
  back2(i,top){ const B=FORKS[i]; { const [x,z]=B.at(B.len-4), [x2,z2]=B.at(B.len-9); this.put(x,z,Math.atan2(-(z2-z),x2-x)); }
    const pts=[]; for(let u=B.len-12;u>3;u-=7) pts.push(B.at(u)); const stuck=[]; let j=0,k=0,since=0;
    while(j<pts.length&&k<60*240){ const t=body.translation(), [wx,wz]=pts[j], d=Math.hypot(wx-t.x,wz-t.z); if(d<6){ j++; since=0; continue; }
      if(++since>60*7){ stuck.push({u:Math.round(B.len-12-j*7),y:+t.y.toFixed(1)}); const [x,z]=pts[j], [x2,z2]=pts[Math.min(pts.length-1,j+1)]; place(x,z,Math.atan2(-(z2-z),x2-x)); since=0; if(stuck.length>5) break; continue; }
      const off=wrap(Math.atan2(-(wz-t.z),wx-t.x)-yawOf(body.rotation())), v=veh.currentVehicleSpeed(); stick=THREE.MathUtils.clamp(-off*2,-1,1); key.g=v<top; key.b=v>top+1.5&&v>0.6; step(); this.tick(v); k++; }
    key.g=key.b=false; stick=0; return {stuck,sec:Math.round(k/60)}; },
  lap(dir,top){ const pts=[]; for(let s=0;s<LEN-6;s+=7) pts.push(onTrack(dir>0?s+8:LEN-s-8)); { const [x,z]=onTrack(dir>0?0:LEN), [x2,z2]=onTrack(dir>0?5:LEN-5); this.put(x,z,Math.atan2(-(z2-z),x2-x)); }
    const stuck=[]; let j=0,k=0,since=0;
    while(j<pts.length&&k<60*500){ const t=body.translation(), [wx,wz]=pts[j], d=Math.hypot(wx-t.x,wz-t.z); if(d<7){ j++; since=0; continue; }
      if(++since>60*8){ stuck.push({s:Math.round(dir>0?j*7+8:LEN-j*7-8),y:+t.y.toFixed(1),x:Math.round(t.x),z:Math.round(t.z)}); const [x,z]=pts[j], [x2,z2]=pts[Math.min(pts.length-1,j+1)]; place(x,z,Math.atan2(-(z2-z),x2-x)); since=0; if(stuck.length>8) break; continue; }
      const off=wrap(Math.atan2(-(wz-t.z),wx-t.x)-yawOf(body.rotation())), v=veh.currentVehicleSpeed(); stick=THREE.MathUtils.clamp(-off*2,-1,1); key.g=v<top; key.b=v>top+1.5&&v>0.6; step(); this.tick(v); k++; }
    key.g=key.b=false; stick=0; return {len:Math.round(LEN),stuck,sec:Math.round(k/60),done:j+'/'+pts.length}; },
  traps(UP,UPR){ const G=2.5, C=Math.floor(WIDE/G)+1, Rr=Math.floor(SIZE/G)+1, N_=C*Rr, h_=new Float32Array(N_), blk=new Uint8Array(N_), seed=new Uint8Array(N_);
    for(let j=0;j<Rr;j++) for(let i=0;i<C;i++){ const k=j*C+i, x=X0+i*G, z=-HALF+j*G; h_[k]=height(x,z); if(i<2||j<2||i>C-3||j>Rr-3) blk[k]=1; for(const [cx,cz,rad] of towers) if(Math.hypot(x-cx,z-cz)<rad*0.95+0.8) blk[k]=1; if(!blk[k]&&nearest(x,z).e<5) seed[k]=1; }
    const D=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]];
    const flood=(up,back)=>{ const got=new Uint8Array(N_), q=[]; for(let k=0;k<N_;k++) if(seed[k]){ got[k]=1; q.push(k); }
      for(let n=0;n<q.length;n++){ const a=q[n], ai=a%C, aj=(a/C)|0; for(const [di,dj] of D){ const i=ai+di, j=aj+dj; if(i<0||j<0||i>=C||j>=Rr) continue; const b=j*C+i; if(got[b]||blk[b]) continue; const d=G*Math.hypot(di,dj), rise=back?h_[a]-h_[b]:h_[b]-h_[a]; if(rise/d<=up){ got[b]=1; q.push(b); } } } return got; };
    const good=flood(UP,true), reach=flood(UPR,false), seen=new Uint8Array(N_), groups=[];
    for(let k=0;k<N_;k++) if(reach[k]&&!good[k]&&!seen[k]){ const q=[k]; seen[k]=1; for(let n=0;n<q.length;n++){ const a=q[n], ai=a%C, aj=(a/C)|0; for(const [di,dj] of D){ const i=ai+di,j=aj+dj, b=j*C+i; if(i<0||j<0||i>=C||j>=Rr||seen[b]||!reach[b]||good[b]) continue; seen[b]=1; q.push(b); } }
        const xs=q.map(a=>X0+(a%C)*G), zs=q.map(a=>-HALF+((a/C)|0)*G); groups.push({n:q.length,x:Math.round(xs.reduce((a,b)=>a+b)/q.length),z:Math.round(zs.reduce((a,b)=>a+b)/q.length),y:Math.round(h_[q[0]])}); }
    let r=0,t=0; for(let k=0;k<N_;k++){ if(reach[k]) r++; if(reach[k]&&!good[k]) t++; }
    { const i=180, j=147, k=j*C+i; window.TRAPDBG=[h_[k].toFixed(2),good[k],reach[k],blk[k],D.map(([di,dj])=>{const b=k+dj*C+di; return [di,dj,h_[b].toFixed(1),good[b],reach[b],blk[b]].join(',');}).join(' ')].join(' | '); }
    return {reach:r,trap:t,groups:groups.length,big:groups.sort((a,b)=>b.n-a.n).slice(0,14)}; },
  why3(x,z){ const out=[]; for(let k=0;k<24;k++){ const a=k/24*6.283; let prev=height(x,z), ok=1, at=0; for(let d=2.5;d<=80;d+=2.5){ const px=x+Math.cos(a)*d, pz=z+Math.sin(a)*d, h=height(px,pz); if((h-prev)/2.5>0.42){ ok=0; at=d; break; } if(towers.some(([cx,cz,r])=>Math.hypot(px-cx,pz-cz)<r*0.95)){ ok=2; at=d; break; } if(nearest(px,pz).e<5){ ok=3; at=d; break; } prev=h; } out.push(k*15+':'+['steep','clear','tower','ROAD'][ok]+at+'@'+prev.toFixed(0)); } return {h:height(x,z).toFixed(1),out:out.join(' '),near:towers.map(([cx,cz,r])=>[Math.round(cx),Math.round(cz),Math.round(r),Math.round(Math.hypot(x-cx,z-cz))]).filter(t=>t[3]<60)}; },
  nr(x,z){ const n=nearest(x,z), a=nearMain(x,z); return [n.e.toFixed(1),n.br,a.e.toFixed(1),a.d.toFixed(1),a.s.toFixed(0)].join(' '); },
  homes(spots,random){ const G=2.5, C=Math.floor(WIDE/G)+1, Rr=Math.floor(SIZE/G)+1, N_=C*Rr, h_=new Float32Array(N_), blk=new Uint8Array(N_);
    for(let j=0;j<Rr;j++) for(let i=0;i<C;i++){ const k=j*C+i, x=X0+i*G, z=-HALF+j*G; h_[k]=height(x,z); if(i<2||j<2||i>C-3||j>Rr-3) blk[k]=1; for(const [cx,cz,rad] of towers) if(Math.hypot(x-cx,z-cz)<rad*0.95+1.5) blk[k]=1; }
    for(const t of forestTrees){ const i=Math.round((t.x-X0)/G), j=Math.round((t.z+HALF)/G); if(i>=0&&j>=0&&i<C&&j<Rr) blk[j*C+i]=1; }
    const D=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
    const best=new Float32Array(N_*8).fill(1e9), par=new Int32Array(N_*8).fill(-1), heap=[];
    const push=(c,k)=>{ let i=heap.length; heap.push(0); while(i){ const p=(i-1)>>1; if(heap[p][0]<=c) break; heap[i]=heap[p]; i=p; } heap[i]=[c,k]; };
    const pop=()=>{ const top=heap[0], last=heap.pop(); if(heap.length){ let i=0; for(;;){ let c=2*i+1; if(c>=heap.length) break; if(c+1<heap.length&&heap[c+1][0]<heap[c][0]) c++; if(heap[c][0]>=last[0]) break; heap[i]=heap[c]; i=c; } heap[i]=last; } return top; };
    for(let j=0;j<Rr;j++) for(let i=0;i<C;i++){ const k=j*C+i; if(!blk[k]&&nearest(X0+i*G,-HALF+j*G).e<5) for(let d=0;d<8;d++){ best[k*8+d]=0; push(0,k*8+d); } }
    while(heap.length){ const [cost,s_]=pop(); if(cost>best[s_]) continue; const a=(s_/8)|0, da=s_%8, ai=a%C, aj=(a/C)|0; // backwards: from a to the cell b before it
      for(let d=0;d<8;d++){ const turn=Math.min((d-da+8)%8,(da-d+8)%8); if(turn>2) continue; const i=ai-D[d][0], j=aj-D[d][1]; if(i<0||j<0||i>=C||j>=Rr) continue; const b=j*C+i; if(blk[b]) continue;
        const len=G*Math.hypot(...D[d]), grade=(h_[a]-h_[b])/len; if(grade>0.42) continue; const c=cost+len*(1+8*Math.max(0,grade-0.2))+turn*turn*3, t=b*8+d; if(c<best[t]){ best[t]=c; par[t]=s_; push(c,t); } } }
    let sd=spots.length*911+7; const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
    const from=k=>{ let t=-1, m=1e9; for(let d=0;d<8;d++) if(best[k*8+d]<m){ m=best[k*8+d]; t=k*8+d; } return t; };
    for(let n=0,t=0;n<random&&t<6000;t++){ const k=(r()*N_)|0, f=from(k); if(f<0||best[f]<25) continue; spots.push([X0+(k%C)*G,-HALF+((k/C)|0)*G]); n++; }
    return spots.map(([x,z])=>{ let t=from(Math.round((z+HALF)/G)*C+Math.round((x-X0)/G)); if(t<0) return {x,z,none:1}; const pts=[]; for(;t>=0;t=par[t]){ const c=(t/8)|0; pts.push([X0+(c%C)*G,-HALF+((c/C)|0)*G]); }
      if(pts.length<3) return {x,z,onroad:1};
      place(pts[0][0],pts[0][1],Math.atan2(-(pts[2][1]-pts[0][1]),pts[2][0]-pts[0][0])); this.hold(80,false,false); const y0=body.translation().y;
      let at=0, k_=0, far=0, since=0, back=0, tries=0;
      while(k_<60*150){ const t_=body.translation(); if(nearest(t_.x,t_.z).e<4.5&&k_>60) break;
        for(let q_=at;q_<Math.min(pts.length,at+6);q_++) if(Math.hypot(pts[q_][0]-t_.x,pts[q_][1]-t_.z)<3.6) at=q_;
        const [wx,wz]=pts[Math.min(pts.length-1,at+2)], off=wrap(Math.atan2(-(wz-t_.z),wx-t_.x)-yawOf(body.rotation())), v=veh.currentVehicleSpeed();
        if(at>far){ far=at; since=0; } else since++;
        if(since>60*4&&back<=0){ back=110; since=0; tries++; if(tries>14) break; }
        if(back>0){ back--; stick=THREE.MathUtils.clamp(off*2,-1,1); key.g=false; key.b=v>-4; }
        else { stick=THREE.MathUtils.clamp(-off*2,-1,1); const top=Math.abs(off)>0.8?3.5:7.5; key.g=v<top; key.b=v>top+1.5&&v>0.6; }
        step(); this.tick(v); k_++; }
      key.g=key.b=false; stick=0; const t_=body.translation(), road=+nearest(t_.x,t_.z).e.toFixed(1);
      return {x:Math.round(x),z:Math.round(z),from:+y0.toFixed(0),to:+t_.y.toFixed(0),len:Math.round(pts.length*2.8),home:road<7?1:0,road,frac:+(at/pts.length).toFixed(2),sec:Math.round(k_/60),backs:tries}; }); },
  camErr(){ const b=body.translation(); return Math.round(Math.abs(wrap(camYaw-yawOf(body.rotation())))*57.3); },
  camTurn(){ const [x,z]=onTrack(300), [x2,z2]=onTrack(305); this.put(x,z,Math.atan2(-(z2-z),x2-x)); const out=[]; const run=(n,g,st,tag)=>{ for(let k=0;k<n;k++){ stick=st; key.g=g; step(); this.tick(veh.currentVehicleSpeed()); follow(STEP,body.translation().x,body.translation().y,body.translation().z,yawOf(body.rotation()),veh.currentVehicleSpeed()); if(k%30===29) out.push(tag+this.camErr()); } key.g=false; stick=0; };
    run(90,true,0,'go '); run(240,true,1,'turn '); run(120,true,0,'after '); return out; },
  camFall(){ const [x,z]=onTrack(300), [x2,z2]=onTrack(305); this.put(x,z,Math.atan2(-(z2-z),x2-x)); this.hold(30,false,false); const t=body.translation(); body.setTranslation({x:t.x+8,y:t.y+30,z:t.z+8},true); body.setRotation(q.setFromAxisAngle(new THREE.Vector3(0,1,0),yawOf(body.rotation())+2.2),true); body.setLinvel({x:6,y:0,z:5},true); snap(); const out=[];
    for(let k=0;k<330;k++){ step(); this.tick(veh.currentVehicleSpeed()); const p=body.translation(); follow(STEP,p.x,p.y,p.z,yawOf(body.rotation()),veh.currentVehicleSpeed()); if(k%30===29) out.push([this.camErr(),Math.round(p.y),Math.round(cam.position.y-p.y),airTime.toFixed(1)].join('/')); } return out; },
  mill(){ const inv=new THREE.Matrix4().makeRotationY(-MILL.yaw); const g=[]; for(const z of [-4,0,4]) g.push([-5,0,3.6,5,6.5].map(x=>{ const p=new THREE.Vector3(x,0,z).applyMatrix4(new THREE.Matrix4().makeRotationY(MILL.yaw)); return +(height(MILL.px+p.x,MILL.pz+p.z)-MILL.y).toFixed(2); }));
    const rv=riverAt(MILL.px,MILL.pz), road=new THREE.Vector3(MILL.x-MILL.px,0,MILL.z-MILL.pz).applyMatrix4(inv); return {u:Math.round(MILL.u),yaw:+MILL.yaw.toFixed(3),y:+MILL.y.toFixed(2),level:+MILL.level.toFixed(2),px:Math.round(MILL.px),pz:Math.round(MILL.pz),river:+rv.d.toFixed(1),road:[+road.x.toFixed(1),+road.z.toFixed(1)],sun:SUN.clone().applyMatrix4(inv).toArray().map(v=>+v.toFixed(3)),ground:g}; },
  millCam(dx,dz,h,a){ const c=Math.cos(MILL.yaw), sn=Math.sin(MILL.yaw), W=(x,y,z)=>new THREE.Vector3(MILL.px+x*c+z*sn,MILL.y+y,MILL.pz-x*sn+z*c); window.FIXCAM=[W(dx,h,dz),W(0,a,0)]; },
  bump(){ const out={}; const go=(name,tx,tz,from,dir)=>{ const x=tx-Math.cos(dir)*from, z=tz+Math.sin(dir)*from; place(x,z,dir); this.hold(60,false,false); for(let k=0;k<200;k++){ key.g=true; step(); this.tick(veh.currentVehicleSpeed()); } key.g=false; const t=body.translation(); out[name]={left:+Math.hypot(t.x-tx,t.z-tz).toFixed(1),past:+((t.x-tx)*Math.cos(dir)-(t.z-tz)*Math.sin(dir)).toFixed(1)}; };
    const near=forestTrees.filter(t=>{ const e=nearest(t.x,t.z).e; return e>10&&e<13&&Math.abs(height(t.x+6,t.z)-height(t.x-6,t.z))<1; }).slice(0,3); near.forEach((t,i)=>go('tree'+i,t.x,t.z,7,0));
    const c=Math.cos(MILL.yaw), s=Math.sin(MILL.yaw); go('house',MILL.px,MILL.pz,12,Math.atan2(c,-s)); return out; },
  where(){ const h=[]; for(let q=0;q<=10;q++) h.push(Math.round(roadH(LEN*q/10))); const f=[]; for(let q=0;q<=6;q++) f.push(Math.round(FOREST.h(FOREST.len*q/6))); return {start:[Math.round(START[0]),Math.round(START[1]),+roadH(0).toFixed(1)],mainLoop:h,forest:f,river:RIVER.filter((p,i)=>i%25===0).map(p=>+p.level.toFixed(1)),top:Math.round(Math.max(...Array.from({length:300},(_,i)=>roadH(LEN*i/300)))),low:Math.round(Math.min(...Array.from({length:300},(_,i)=>roadH(LEN*i/300)))),lake:[LAKE.x,LAKE.z,LAKE.level],mill:[MILL.px,MILL.pz,MILL.y].map(Math.round),fork:[Math.round(FOREST.at(0)[0]),Math.round(FOREST.at(0)[1])]}; },
  topmap(){ const S=2, W=840*S, H=440*S, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d'), d=g.createImageData(W,H);
    for(let j=0;j<H;j++) for(let i=0;i<W;i++){ const x=-620+i/S, z=-220+j/S, h=height(x,z), sh=Math.max(0.45,Math.min(1.35,1+(height(x-1,z-1)-h)*-0.22)), k=(j*W+i)*4, t=Math.max(0,Math.min(1,h/60));
      let R_=70+150*t, G_=110+40*t, B_=70+50*t; if(riverAt(x,z).d<5){ R_=60; G_=130; B_=210; } const n=nearest(x,z); if(n.e<0.5){ R_=225; G_=200; B_=150; } if(mudAt(x,z)>0.4){ R_*=0.55; G_*=0.45; B_*=0.4; }
      d.data[k]=R_*sh; d.data[k+1]=G_*sh; d.data[k+2]=B_*sh; d.data[k+3]=255; }
    g.putImageData(d,0,0); g.font='bold 22px sans-serif'; const lab=(t,x,z,col)=>{ const u=(x+620)*S, v=(z+220)*S; g.fillStyle=col||'#fff'; g.strokeStyle='#000'; g.lineWidth=4; g.beginPath(); g.arc(u,v,6,0,7); g.fill(); g.strokeText(t,u+9,v+7); g.fillText(t,u+9,v+7); };
    FORKS.forEach((B,i)=>{ const [x,z]=B.at(B.len*0.5); lab(i+' '+B.name,x,z,'#ffe27a'); });
    lab('START now',START[0],START[1],'#ff5050'); lab('MILL',MILL.px,MILL.pz,'#50ffff'); const [sx,sz]=onTrack(SUMMIT_S); lab('SUMMIT h'+Math.round(height(sx,sz)),sx,sz,'#ff80ff');
    return {png:c.toDataURL(), mill:{u:MILL.u,h:+MILL.y.toFixed(1)}, forest:Array.from({length:30},(_,i)=>{ const u=FOREST.len*i/29,[x,z]=FOREST.at(u); return [Math.round(u),Math.round(x),Math.round(z),Math.round(FOREST.h(u))]; }), summit:[Math.round(sx),Math.round(sz),SUMMIT_S,Math.round(LEN)]}; },
  vsite(){ const F=FOREST, rows=[]; for(let u=560;u<=690;u+=10){ const [x,z]=F.at(u), [tx,tz]=F.dir(u); const off=k=>{ const [a,b]=F.side(u,k); return [Math.round(height(a,b)*10)/10, Math.round(riverAt(a,b).d), Math.round(Math.hypot(a-MILL.px,b-MILL.pz))]; };
      rows.push([u,+x.toFixed(1),+z.toFixed(1),+F.h(u).toFixed(1),+tx.toFixed(2),+tz.toFixed(2),'L14',off(14),'L24',off(24),'R14',off(-14),'R24',off(-24)].join(' ')); }
    const millSide=(()=>{ const u=MILL.u,[x,z]=F.at(u),[tx,tz]=F.dir(u); return Math.sign((MILL.px-x)*tz-(MILL.pz-z)*tx); })();
    return {rows,millSide,mill:[MILL.u,MILL.px,MILL.pz,MILL.y],cross:CROSS.map(c=>[Math.round(c.u),c.ford]),sun:[SUN.x,SUN.y,SUN.z],forks:FORKS.map(B=>Math.round(B.len)),P39:POINT(39),P18:POINT(18),LEN,SUMMIT_S,w:F.w, ridgeStart:(()=>{const R_=FORKS[9]; const [x,z]=R_.at(0); let b=0,bd=1e9; for(let u=0;u<F.len;u++){const [a,c]=F.at(u),d=Math.hypot(a-x,c-z); if(d<bd){bd=d;b=u;}} return b;})()}; },
  woods(){ const why={mud:0,road:0,steep:0,high:0,noise:0,ok:0}; let n=0; for(let x=-200;x<210;x+=7) for(let z=-210;z<210;z+=7){ n++; const h=height(x,z); if(mudAt(x,z)>0.05) why.mud++; else if(nearest(x,z).e<9.6) why.road++; else if(Math.hypot(height(x+1.5,z)-height(x-1.5,z),height(x,z+1.5)-height(x,z-1.5))/3>1.9) why.steep++; else if(h>38) why.high++; else if(greenAt(x,z,h)<0.3) why.noise++; else why.ok++; }
    return {trees:canyonTrees.length, west:forestTrees.length, n, why, h:[[-150,150],[-60,150],[60,160],[150,120],[-120,-120],[0,-150],[-20,60],[-100,40]].map(([x,z])=>Math.round(height(x,z)))}; },
  solids(){ const out={}; for(const b of VILLAGE.builds){ const [rx,rz]=FOREST.at(b.u), dx=b.x-rx, dz=b.z-rz, l=Math.hypot(dx,dz), dir=Math.atan2(-dz,dx); place(rx-dx/l*1,rz-dz/l*1,dir); this.hold(60,false,false); for(let k=0;k<260;k++){ key.g=veh.currentVehicleSpeed()<8; step(); this.tick(veh.currentVehicleSpeed()); } key.g=false; const t=body.translation(); out[b.kind+b.u]={short:+(l-((t.x-rx)*dx+(t.z-rz)*dz)/l).toFixed(1),up:+new THREE.Vector3(0,1,0).applyQuaternion(q.copy(body.rotation())).y.toFixed(2)}; } return out; },
  nearFork_(i,u){ const [x,z]=FORKS[i].at(Math.min(u,FORKS[i].len)); return {x:Math.round(x),z:Math.round(z),len:Math.round(FORKS[i].len),col:this.near(x,z),trees:canyonTrees.filter(t=>Math.hypot(t.x-x,t.z-z)<9).map(t=>+Math.hypot(t.x-x,t.z-z).toFixed(1))}; },
  deliver(type){ const before=save.coins; document.querySelector('#result').hidden=true; place(PLACES.base.x,PLACES.base.z,startYaw); this.hold(120,false,false); carryGrace=-1; jobs(); if(!offers) return {noOffers:true,d:dist2(PLACES.base)}; const o=offers.find(o=>o.type===type); loadUp(o); const P=PLACES[o.to]; if(o.to!=='camp'){ place(P.x,P.z,0); this.hold(150,false,false); carryGrace=-1; cargo(0.1); } return {to:P.title,pay:o.pay,got:save.coins-before,job:!!job}; },
  ford(){ const u0=667, [cx,cz]=FOREST.at(u0), S=44, road=[]; for(let u=u0-34;u<=u0+34;u+=0.5){ const [x,z]=FOREST.at(u); road.push([x,z,height(x,z)]); }
    const N=177, h=[], lv=[], rd=[]; for(let j=0;j<N;j++) for(let i=0;i<N;i++){ const x=cx-S/2+i*S/(N-1), z=cz-S/2+j*S/(N-1), r=riverAt(x,z); h.push(+height(x,z).toFixed(3)); rd.push(+r.d.toFixed(2)); }
    let best=null; for(const p of RIVER){ const d=Math.hypot(p.x-cx,p.z-cz); if(!best||d<best.d) best={d,i:RIVER.indexOf(p)}; }
    const a=RIVER[best.i-3], b=RIVER[best.i+3]; return {cx,cz,S,N,h,rd,road,level:RIVER[best.i].level,flow:[b.x-a.x,b.z-a.z],sun:[SUN.x,SUN.y,SUN.z]}; },
  mudSpots(i){ const F=FORKS[i], out=[]; for(let u=4;u<F.len-20;u+=6){ const [x,z]=F.at(u); if(mudMask(x,z)>.55) out.push(Math.round(u)); } return out.slice(0,20); },
  cross(){ return CROSS.map(c=>({u:Math.round(c.u),ford:c.ford,level:+c.level.toFixed(2),x:Math.round(c.x),z:Math.round(c.z)})); },
  info:()=>({LEN,SUMMIT_S,coins:save.coins,jeep:ride.id}),
  go:s=>{ window.sim.go(s); },
};
"""
assert s.count('R.render(scene,cam);')==1
s=s.replace('R.render(scene,cam);','if(window.FIXCAM){ cam.position.copy(window.FIXCAM[0]); cam.lookAt(window.FIXCAM[1]); cam.updateMatrixWorld(); } R.render(scene,cam);')
open('web/_t.html','w').write(s.replace(a,hook+a))
