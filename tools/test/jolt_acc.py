# a copy of the page that only drives and measures: hits to the body, time in the air, safety-net jumps
import sys
s=open(sys.argv[1]).read()
tail="msg.textContent='Geser bulatan kiri buat nyetir."
assert tail in s
s=s.replace(tail,"""window.accel=()=>{ window.sim.go(8); const out=[]; let n=0, marks=[20,40,60]; press("g",true); while(n<60*14){ const s=sOf(body.translation().x,body.translation().z), [x,z]=onTrack(s+10), t=body.translation(), r=body.rotation(); const e=Math.atan2(-(z-t.z),x-t.x)-Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)); const er=Math.atan2(Math.sin(e),Math.cos(e)); press("l",er>0.08); press("r",er<-0.08); step(); n++; const v=veh.currentVehicleSpeed()*3.6; while(marks.lengthwindow.measure=(side,vmax,from=0,dist=LEN)=>{window.measure=(side,vmax,from=0,dist=LEN)=>{v>=marks[0]) out.push([marks.shift(),+(n/60).toFixed(1)]); if(n%120===0) out.push("t"+n/60+"="+Math.round(v)); } return JSON.stringify(out); };
window.measure=(side,vmax,from=0,dist=LEN)=>{ window.sim.go(from); press('g',true); let n=0, air=0, hop=0, lift=0, rot=0, nets=0, flips=0, gone=0, slow=0, prev=from, vy=0, y=body.translation().y, off=0, where=[];
  while(gone<dist&&n<60*400){ const t=body.translation(), r=body.rotation(), q0=nearest(t.x,t.z), a=q0.s, d=q0.d, m=halfW(a+9)-2.2; let lane=Math.max(-m,Math.min(m,side));
    for(const [bs,bside] of window.sim.blocks){ const u=ds(bs,a); if(u>-5&&u<17&&Math.abs(lane-bside)<3.4) lane=bside>0?-1.2:1.2; }
    const [x,z]=onTrack(a+9,lane);
    const e=Math.atan2(-(z-t.z),x-t.x)-Math.atan2(2*(r.w*r.y+r.x*r.z),1-2*(r.y*r.y+r.z*r.z)), err=Math.atan2(Math.sin(e),Math.cos(e));
    press('l',err>0.1); press('r',err<-0.1); const bend=Math.abs(along(TRK.C,a+10))*20; press('g',veh.currentVehicleSpeed()<vmax/(1+bend*1.2)); step(); n++;
    const t2=body.translation(), v2=body.linvel().y, w=body.angvel(); if(t2.y-y-v2/60>0.15) nets++; if(n>60){ hop=Math.max(hop,(v2-vy)*60); lift+=Math.abs(v2-vy); rot+=Math.hypot(w.x,w.z); } vy=v2; y=t2.y;
    let on=0; for(let i=0;i<4;i++) on+=veh.wheelIsInContact(i)?1:0; if(!on) air++; off=Math.max(off,Math.abs(d));
    if(1-2*(body.rotation().x**2+body.rotation().z**2)<0.35){ flips++; where.push(['flip',Math.round(a),+d.toFixed(1)]); upright(); }
    if(n>120&&Math.abs(veh.currentVehicleSpeed())<1){ if(++slow>120){ where.push(['stuck',Math.round(a),+d.toFixed(1)]); window.sim.go(a+8); prev=a+8; gone+=8; slow=0; continue; } } else slow=0;
    const now=nearest(t2.x,t2.z).s; gone+=ds(now,prev); prev=now; }
  return {km:+(gone/1000).toFixed(2),seconds:+(n/60).toFixed(0),airPercent:+(air/n*100).toFixed(1),hardestKick:+hop.toFixed(0),shake:+(lift/n*60).toFixed(2),pitchRoll:+(rot/n).toFixed(2),safetyNet:nets,farthestFromRoad:+off.toFixed(1),trouble:where.slice(0,8),troubles:where.length}; };
window.ready=true;
"""+tail,1)
s=s.replace("R.setAnimationLoop(frame);","")
open(sys.argv[2],'w').write(s)
