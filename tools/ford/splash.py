p='web/index.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),n,a[:150]); s=s.replace(a,b)
rep("let wading=0, fallWait=0;\n","""let wading=0, fallWait=0;
/* ---------- flying water and mud: drops drawn out along their flight, and torn clumps of them ---------- */
const flingTex=(()=>{ // four torn splashes of 128 each: red = body, green = where the light catches it
  const [c,g]=canvas(256); let seed_=23; const r=()=>(seed_=(seed_*16807)%2147483647)/2147483647;
  g.fillStyle='#000'; g.fillRect(0,0,256,256); g.globalCompositeOperation='lighter';
  const blot=(x,y,rx,ry,a,col,soft)=>{ g.save(); g.translate(x,y); g.rotate(a); g.scale(rx,ry); const gr=g.createRadialGradient(0,0,0,0,0,1); gr.addColorStop(0,col); gr.addColorStop(soft,col); gr.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=gr; g.beginPath(); g.arc(0,0,1,0,7); g.fill(); g.restore(); };
  for(let cell=0;cell<4;cell++){ const cx=64+(cell%2)*128, cy=64+(cell>>1)*128;
    for(let i=0;i<18;i++){ const a=r()*6.283, d=r()*20; blot(cx+Math.cos(a)*d*1.2,cy+Math.sin(a)*d*.8,9+r()*11,7+r()*8,a,'rgb(140,0,0)',.6); }
    for(let i=0;i<120;i++){ const a=r()*6.283, d=10+Math.pow(r(),.9)*42, big=Math.pow(r(),3), rad=.9+big*9*(1-d/70), stretch=1+r()*1.8*(d/52);
      const x=cx+Math.cos(a)*d, y=cy+Math.sin(a)*d*.85; blot(x,y,rad*stretch,rad*.75,a,'rgb(150,0,0)',.55); if(rad>1.6) blot(x-rad*.25,y-rad*.3,rad*.4,rad*.35,a,'rgb(0,230,0)',.3); }
    for(let i=0;i<8;i++){ const a=r()*6.283, d=18+r()*18; blot(cx+Math.cos(a)*d,cy+Math.sin(a)*d*.85,10+r()*9,3.5+r()*3.5,a,'rgb(130,0,0)',.6); } } // tongues
  const t=new THREE.CanvasTexture(c); t.flipY=false; return t; })();
function flung(count,torn,mud){ // torn: a whole clump per point; mud: opaque and brown, otherwise clear and bright
  const pos=new Float32Array(count*3).fill(-99), vel=new Float32Array(count*3), ds=new Float32Array(count*3); // ds: size, alpha, seed
  const g=new THREE.BufferGeometry();
  for(const [k,a] of [['position',pos],['vel',vel],['ds',ds]]) g.setAttribute(k,new THREE.BufferAttribute(a,3).setUsage(THREE.DynamicDrawUsage));
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,defines:Object.assign({},torn?{TORN:''}:{},mud?{MUD:''}:{}),uniforms:{map:{value:flingTex},px},
    vertexShader:`attribute vec3 vel,ds; uniform float px; varying float a,stretch; varying vec2 dir,cell; varying float spin;
      void main(){ vec4 p=modelViewMatrix*vec4(position,1.); gl_Position=projectionMatrix*p;
        vec2 v=(mat3(viewMatrix)*vel).xy; float l=length(v); dir=l>.01?vec2(v.x,v.y)/l:vec2(0.,1.); stretch=min(l*.24,2.6);
        a=ds.y*smoothstep(1.2,3.5,-p.z); spin=ds.z*40.; float k=floor(ds.z*3.99); cell=vec2(mod(k,2.),floor(k/2.))*.5;
        #ifdef MUD
        gl_PointSize=min(ds.x*(1.+stretch*.45)*px/-p.z,200.);
      #else
        gl_PointSize=min(ds.x*(1.+stretch*.9)*px/-p.z,200.);
      #endif
      }`,
    fragmentShader:`uniform sampler2D map; varying float a,stretch; varying vec2 dir,cell; varying float spin;
      void main(){ vec2 q=gl_PointCoord-.5; q.y=-q.y;
        vec2 f=vec2(dot(q,dir),dot(q,vec2(-dir.y,dir.x))); // drawn out along its flight
      #ifdef MUD
        f.y*=1.+stretch*.75;
      #else
        f.y*=1.+stretch*2.2;
      #endif
      #ifdef TORN
        vec2 uv=f*.95+.5; if(any(lessThan(uv,vec2(.02)))||any(greaterThan(uv,vec2(.98)))) discard;
        vec4 t=texture2D(map,cell+uv*.5);
      #ifdef MUD
        float body=smoothstep(.34,.52,t.r), lit=t.g*.6;
      #else
        float body=smoothstep(.1,.62,t.r), lit=t.g;
      #endif
      #else
        #ifdef MUD
        float wob=1.+.34*sin(atan(f.y,f.x)*3.+spin)+.22*sin(atan(f.y,f.x)*5.+spin*2.);
      #else
        float wob=1.+.08*sin(atan(f.y,f.x)*3.+spin);
      #endif
        float r=length(f)*2.1/wob, body=smoothstep(1.,.62,r), lit=smoothstep(.42,.08,length(f*vec2(1.,1.)-vec2(.04,.1)));
      #endif
        if(body*a<.03) discard;
      #ifdef MUD
        vec3 col=mix(vec3(.018,.008,.003),vec3(.11,.056,.026),clamp(q.y*1.5+.45,0.,1.))+vec3(.24,.19,.15)*pow(lit,4.)*.45; // wet: dark, with a sharp glint
        gl_FragColor=vec4(col,min(1.,body*1.35)*a);
      #else
        float edge=1.-smoothstep(.35,.95,body);                                        // water is clearest through its middle
        vec3 col=mix(vec3(.55,.53,.47),vec3(.9,.94,.97),clamp(q.y+.5,0.,1.))+vec3(.7)*lit+vec3(.15)*edge;
        #ifdef TORN
        gl_FragColor=vec4(col,min(1.,body*a*(.38+.75*lit+.3*edge)));
      #else
        gl_FragColor=vec4(col,body*a*(.55+.4*lit+.2*edge));
      #endif
      #endif
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`});
  const pts=new THREE.Points(g,m); pts.frustumCulled=false; pts.renderOrder=4; scene.add(pts);
  const life=new Float32Array(count).fill(99), span=new Float32Array(count).fill(1), floor=new Float32Array(count), s0=new Float32Array(count), s1=new Float32Array(count), a0=new Float32Array(count);
  let next=0, alive=false;
  return {
    add(x,y,z,vx,vy,vz,from,to,time,strength,ground){ const k=next++%count; pos.set([x,y,z],k*3); vel.set([vx,vy,vz],k*3); ds[k*3+2]=Math.random(); life[k]=0; span[k]=time; s0[k]=from; s1[k]=to; a0[k]=strength; floor[k]=ground; alive=true; },
    tick(dt){
      if(!alive) return; alive=false;
      const drag=torn?1.7:.35, grav=torn?7.5:9.8;
      for(let k=0;k<count;k++){
        life[k]+=dt; const t=life[k]/span[k];
        if(t>=1||(vel[k*3+1]<0&&pos[k*3+1]<floor[k])){ life[k]=span[k]; ds[k*3]=0; ds[k*3+1]=0; continue; } // back into the river, or down on the ground
        alive=true; vel[k*3+1]-=grav*dt;
        for(let a=0;a<3;a++){ vel[k*3+a]*=1-drag*dt; pos[k*3+a]+=vel[k*3+a]*dt; }
        ds[k*3]=s0[k]+(s1[k]-s0[k])*Math.sqrt(t); ds[k*3+1]=a0[k]*Math.min(1,t*14)*(mud?1-t**6:1-t*t);
      }
      for(const k of ['position','vel','ds']) g.attributes[k].needsUpdate=true;
    }
  };
}
const spray=flung(1100,false,false), surge=flung(130,true,false), muck=flung(700,false,true), slop=flung(90,true,true);
""")
# --- water: a fan from each wheel
a=s.index("      if(makeMud&&fast>1.5){ const side=(i&1)?1:-1, k=Math.min(1,fast/15), y=c.y+deep;")
b=s.index("    else if(m>0.3){",a)
s=s[:a]+"""      if(makeMud&&fast>1.2){ const side=(i&1)?1:-1, k=Math.min(1,fast/14), y=c.y+deep;
        const fling=(out,along,up)=>[fz*side*out+fx*speed*along+rf(-.5,.5), up, -fx*side*out+fz*speed*along+rf(-.5,.5)];
        for(let j=0,n=5+k*11|0;j<n;j++) spray.add(c.x+rf(-.35,.35)+fz*side*.2,y+rf(0,.15),c.z+rf(-.35,.35)-fx*side*.2, ...fling(rf(.9,2.4+fast*.38),rf(.25,.9),rf(1.4,2.4+fast*.36)), rf(.06,.18),.04, rf(.45,.95), 1, y-.04);
        if(Math.random()<.45+k*.55) surge.add(c.x+fz*side*.45,y+.12,c.z-fx*side*.45, ...fling(rf(.8,1.6+fast*.16),rf(.35,.75),rf(1,1.6+fast*.17)), .4+.25*k,1.2+1.1*k, rf(.3,.55), .6+.3*k, y-.3);
        if(i>1) for(let j=0,n=k*5|0;j<n;j++) spray.add(c.x-fx*.35+rf(-.2,.2),y+.1,c.z-fz*.35+rf(-.2,.2), ...fling(rf(-.8,.8),rf(-.15,.25),rf(2.5,3+fast*.45)), rf(.08,.22),.05, rf(.55,1), 1, y-.04); // the tail thrown up behind
        if(Math.random()<.18+k*.3) dust.add(c.x+fz*side*.5,y+.2,c.z-fx*side*.5, fz*side*rf(.5,1.8)+fx*speed*.35, rf(.5,1.4), -fx*side*rf(.5,1.8)+fz*speed*.35, .45,1.5+k, rf(.45,.8), .14+.12*k, FOAM);
        if(i<2&&speed>3&&Math.random()<.5) surge.add(c.x+fx*.6,y+.05,c.z+fz*.6, fx*speed*rf(1.05,1.3)+fz*side*.7, rf(.6,1.4), fz*speed*rf(1.05,1.3)-fx*side*.7, .3,1.1+k, rf(.3,.5), .55, y-.2); // the bow wave
      }
    }
"""+s[b:]
# --- mud
a=s.index("      if(makeMud&&fast>2.5){\n        for(let k=0;k<3;k++) clods.add(")
b=s.index("    } else if(makeDust&&i>1&&fast>3){",a)
s=s[:a]+"""      if(makeMud&&fast>2){ const k=Math.min(1,fast/14), back=()=>-dir*rf(0,fast*.28);
        for(let j=0,n=2+k*5|0;j<n;j++) muck.add(c.x+rf(-.25,.25),c.y+.18,c.z+rf(-.25,.25), fx*back()+rf(-2,2), rf(1.6,2.8+fast*.28), fz*back()+rf(-2,2), (u=>.06+u*u*.34)(Math.random()),.07, rf(.6,1.2), 1, c.y-.1);
        for(let j=0;j<5;j++) muck.add(c.x+rf(-.3,.3),c.y+.12,c.z+rf(-.3,.3), fx*back()+rf(-2.6,2.6), rf(1,2.4+fast*.2), fz*back()+rf(-2.6,2.6), rf(.02,.08),.02, rf(.4,.8), 1, c.y-.1);
        if(i>1&&Math.random()<.35+k*.45) slop.add(c.x-fx*dir*.5,c.y+.25,c.z-fz*dir*.5, fx*back()+rf(-1.2,1.2), rf(1,2+fast*.14), fz*back()+rf(-1.2,1.2), .24,.5+.35*k, rf(.3,.55), 1, c.y-.3);
      }
"""+s[b:]
# going in fast: one big burst
rep("    if(!wading&&fast>2) SFX.splash(Math.min(1,fast/12));","""    if(!wading&&fast>2) SFX.splash(Math.min(1,fast/12));
    if(!wading&&fast>4){ const p=car.position, y=p.y+waterAt(p.x,p.y,p.z); // going in fast: one great burst at the nose
      for(let j=0;j<110;j++){ const a=rf(-1.7,1.7), sp=rf(1,2+fast*.35), dx=fx*Math.cos(a)-fz*Math.sin(a), dz=fz*Math.cos(a)+fx*Math.sin(a); spray.add(p.x+fx*2,y,p.z+fz*2, dx*sp+fx*speed*.3, rf(1.5,3+fast*.4), dz*sp+fz*speed*.3, rf(.05,.16),.04, rf(.6,1.1), 1, y-.05);
        if(j<14) surge.add(p.x+fx*2+rf(-.8,.8),y+.2,p.z+fz*2+rf(-.8,.8), dx*sp*.6+fx*speed*.3, rf(1.2,2.8), dz*sp*.6+fz*speed*.3, .5,2.4, rf(.45,.75), .75, y-.4); } }""")
rep("vec4 mvPosition=modelViewMatrix*vec4(p,1.); gl_Position=projectionMatrix*mvPosition;\n    #include <fog_vertex>\n  }`,\n  fragmentShader:`#include <common>\n  #include <fog_pars_fragment>\n  uniform sampler2D nT; uniform float uTime,power; varying vec2 u;",
    "p.y*=.8; vec4 mvPosition=modelViewMatrix*vec4(p,1.); gl_Position=projectionMatrix*mvPosition; // only a low skirt now: the drops do the rest\n    #include <fog_vertex>\n  }`,\n  fragmentShader:`#include <common>\n  #include <fog_pars_fragment>\n  uniform sampler2D nT; uniform float uTime,power; varying vec2 u;")
rep("*fade*min(1.,power*1.8)*.85);","*fade*min(1.,power*1.8)*.68);")
rep("  dust.tick(dt,-0.15,0.9); clods.tick(dt,11,0.2);\n","  dust.tick(dt,-0.15,0.9); clods.tick(dt,11,0.2);\n  spray.tick(dt); surge.tick(dt); muck.tick(dt); slop.tick(dt);\n")
rep("float froth=texture2D(nT,p*.62-uTime*vec2(.04,.075)).z;",
    "float froth=texture2D(nT,p*.53-uTime*vec2(.04,.075)).z*.55+texture2D(nT,mat2(.8,.6,-.6,.8)*p*.217+uTime*vec2(.05,-.03)).z*.45;")
rep("churn*smoothstep(.54,.74,froth*.7+b.z*.3+churn*.14)*.9);","churn*smoothstep(.55,.72,froth*.92+b.z*.08+churn*.1)*.75);")
open(p,'w').write(s)
