# a copy of the page that only drives and measures: hits to the body, time in the air, safety-net jumps
import sys
s=open(sys.argv[1]).read()
tail="msg.textContent='Ada jalan pintas"
assert tail in s
s=s.replace(tail,"""window.measure=(side,vmax,from=0,dist=LEN)=>{ window.sim.go(from); press('g',true); let n=0, air=0, hop=0, lift=0, rot=0, nets=0, flips=0, gone=0, slow=0, prev=from, vy=0, y=body.translation().y, off=0, where=[];
  while(gone<dist&&n<60*400){ const t=body.translation(), r=body.rotation(), q0=nearMain(t.x,t.z), a=q0.s, d=q0.d, m=halfW(a+9)-2.2; let lane=Math.max(-m,Math.min(m,side));
    for(const [bs,bside] of window.sim.blocks){ const u=ds(bs,a); if(u>-5&&u<17&&Math.abs(lane-bside)<3.4) lane=bside>0?-1.2:1.2; }
    const [x,z]=onTrack(a+9,lane);
    const e=Math.atan2(-(z-t.z),x-t.x)-Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)), err=Math.atan2(Math.sin(e),Math.cos(e));
    press('l',err>0.1); press('r',err<-0.1); const bend=Math.abs(along(TRK.C,a+10))*20; press('g',veh.currentVehicleSpeed()<vmax/(1+bend*1.2)); step(); n++;
    const t2=body.translation(), v2=body.linvel().y, w=body.angvel(); if(t2.y-y-v2/60>0.15) nets++; if(n>60){ hop=Math.max(hop,(v2-vy)*60); lift+=Math.abs(v2-vy); rot+=Math.hypot(w.x,w.z); } vy=v2; y=t2.y;
    let on=0; for(let i=0;i<4;i++) on+=veh.wheelIsInContact(i)?1:0; if(!on) air++; off=Math.max(off,Math.abs(d));
    if(1-2*(body.rotation().x**2+body.rotation().z**2)<0.35){ flips++; where.push(['flip',Math.round(a),+d.toFixed(1)]); upright(); }
    if(n>120&&Math.abs(veh.currentVehicleSpeed())<1){ if(++slow>120){ where.push(['stuck',Math.round(a),+d.toFixed(1),+t2.x.toFixed(1),+t2.z.toFixed(1),+t2.y.toFixed(1),box.gear,on]); window.sim.go(a+8); prev=a+8; gone+=8; slow=0; continue; } } else slow=0;
    const now=nearMain(t2.x,t2.z).s; gone+=ds(now,prev); prev=now; }
  return {km:+(gone/1000).toFixed(2),seconds:+(n/60).toFixed(0),airPercent:+(air/n*100).toFixed(1),hardestKick:+hop.toFixed(0),shake:+(lift/n*60).toFixed(2),pitchRoll:+(rot/n).toFixed(2),safetyNet:nets,farthestFromRoad:+off.toFixed(1),trouble:where.slice(0,8),troubles:where.length}; };
const poly=(pts,v0,v1)=>{ let n=0, i=0, slow=0, flips=0, stuck=[], top=0, air=0, far=0; press('g',true); const t0=body.translation();
  while(i<pts.length-3&&n<60*240){ const t=body.translation(), r=body.rotation(); let best=i, bd=1e9; for(let j=i;j<Math.min(pts.length,i+14);j++){ const d=Math.hypot(pts[j][0]-t.x,pts[j][1]-t.z); if(d<bd){ bd=d; best=j; } } i=best; far=Math.max(far,bd);
    const [x,z]=pts[Math.min(pts.length-1,i+7)]; const e=Math.atan2(-(z-t.z),x-t.x)-Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)), err=Math.atan2(Math.sin(e),Math.cos(e));
    const spd=veh.currentVehicleSpeed(); press('l',err>0.1); press('r',err<-0.1); press('g',spd<14/(1+Math.abs(err)*1.5)); press('b',spd>16); step(); n++; top=Math.max(top,spd*3.6);
    let on=0; for(let k=0;k<4;k++) on+=veh.wheelIsInContact(k)?1:0; if(!on) air++;
    if(1-2*(body.rotation().x**2+body.rotation().z**2)<0.35){ flips++; (window.fl=window.fl||[]).push([i,+t.x.toFixed(1),+t.z.toFixed(1),+t.y.toFixed(1),+(height(t.x,t.z)).toFixed(1),+(spd*3.6).toFixed(0),FORKS.indexOf(FORKS[0])]); upright(); }
    if(n>150&&Math.abs(spd)<0.8){ if(++slow>150){ stuck.push([i,+t.x.toFixed(0),+t.z.toFixed(0),+t.y.toFixed(1),box.gear]); i=Math.min(pts.length-1,i+10); const [ax,az]=pts[i], [bx,bz]=pts[Math.min(pts.length-1,i+3)]; place(ax,az,Math.atan2(-(bz-az),bx-ax)); slow=0; } } else slow=0; }
  press('g',false); press('b',false); return {seconds:+(n/60).toFixed(0), left:pts.length-1-i, flips, stuck:stuck.slice(0,5), stucks:stuck.length, topKmh:+top.toFixed(0), air:+(air/n*100).toFixed(1), farthest:+far.toFixed(1)}; };
window.forks=()=>FORKS.map(B=>{ const pts=[]; for(let u=-22;u<0;u+=1.5) pts.push(onTrack(B.sa+u)); for(let u=0;u<B.len;u+=1.5) pts.push(B.at(u)); for(let u=0;u<26;u+=1.5) pts.push(onTrack(B.sb+u));
  window.sim.go(B.sa-22); return [B.name,poly(pts)]; });
window.accel=()=>{ window.sim.go(2); for(let i=0;i<90;i++) step(); press('g',true); const out={}, t0=body.translation(); let n=0, gears=[];
  while(n<60*14){ const t=body.translation(), r=body.rotation(), a=nearest(t.x,t.z).s, [x,z]=onTrack(a+10); const e=Math.atan2(-(z-t.z),x-t.x)-Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)), err=Math.atan2(Math.sin(e),Math.cos(e)); press('l',err>0.1); press('r',err<-0.1); step(); n++;
    const k=veh.currentVehicleSpeed()*3.6; for(const m of [10,20,30,40,50,60]) if(k>=m&&!out['to'+m]) out['to'+m]=+(n/60).toFixed(1); if(n%120===0) gears.push(gearName(box.gear)+':'+Math.round(k)); }
  press('g',false); out.every2s=gears.join(' '); return out; };
window.ready=true;

"""+tail,1)
s=s.replace("R.setAnimationLoop(frame);","")
open(sys.argv[2],'w').write(s)
