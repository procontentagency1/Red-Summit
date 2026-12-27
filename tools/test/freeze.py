p='web/_t.html'; s=open(p).read()
if 'window.G={R};' not in s: s=s.replace('window.sim={','window.G={R};\nwindow.sim={',1)
a='const dt=Math.max(0,Math.min((now-last)/1000,0.1)); last=now;'; assert a in s
s=s.replace(a,'const dt=window.PAUSE?0:Math.max(0,Math.min((now-last)/1000,0.1)); last=now;')
s=s.replace('throwUp(dt,frozen?0:speed,','throwUp(dt,frozen||window.PAUSE?0:speed,')
s=s.replace('window.G={R};','''window.G={R,run(n){ window.PAUSE=true; for(let k=0;k<n;k++){ key.g=true; step(); window.T.tick(veh.currentVehicleSpeed()); const s_=veh.currentVehicleSpeed(), w_=yawOf(car.quaternion); throwUp(1/60,s_,Math.cos(w_),-Math.sin(w_)); dust.tick(1/60,-0.15,0.9); clods.tick(1/60,11,0.2); if(typeof spray!=='undefined'){ spray.tick(1/60); surge.tick(1/60); muck.tick(1/60); slop.tick(1/60); } } key.g=false; return +veh.currentVehicleSpeed().toFixed(1); }};''',1)
open(p,'w').write(s)
