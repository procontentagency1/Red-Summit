p='web/index.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),n,a[:150]); s=s.replace(a,b)
rep("IMG.veg=await images.loadAsync('tex/veg.webp');","IMG.veg=await images.loadAsync('tex/veg.webp');\n  [IMG.ford_ab,IMG.ford_c]=await Promise.all([images.loadAsync('tex/ford_ab.jpg'),images.loadAsync('tex/ford_c.webp')]);")

# --- the ford: one spot by the village painted and lit ahead of time
rep("const smear={value:new THREE.Vector2()}, clock={value:0};","""const smear={value:new THREE.Vector2()}, clock={value:0};
/* ---------- the ford below the village, the showpiece: detail maps baked for this very ground, better water, real stones ---------- */
const FORD=(()=>{ const [x,z]=FOREST.at(667), [dx,dz]=FOREST.dir(667), at=(du,off)=>[x+dx*du-dz*off,z+dz*du+dx*off];
  return {x,z,dx,dz,at,half:22,level:riverAt(x,z).level,rocks:[[-4,6.6,.8],[3,8,1.05],[8,-7,.65],[-6,-8,.9],[2,-10.5,.75],[10,8.6,.7]].map(([du,off,k])=>{ const [a,b]=at(du,off); return {x:a,z:b,k}; })}; })();
const fordU={value:new THREE.Vector4(FORD.x,FORD.z,FORD.half,1)};
const fordMap=(img,srgb)=>{ const t=new THREE.Texture(img); t.flipY=false; t.anisotropy=8; if(srgb) t.colorSpace=THREE.SRGBColorSpace; t.needsUpdate=true; return t; };""")
rep("lightT:{value:shadowRT.texture},trackT:{value:trackRT.texture},skyT:{value:sky}}),",
    "lightT:{value:shadowRT.texture},trackT:{value:trackRT.texture},skyT:{value:sky},uFord:fordU,uLevel:{value:FORD.level},fordAB:{value:fordMap(IMG.ford_ab)},fordC:{value:fordMap(IMG.ford_c,true)}}),")
rep("uniform float uPOM; uniform sampler2D turfT,hT,redT,dryT,mudT,rockT,nDry,nMud,nRock,maskT,lightT,trackT,skyT;",
    "uniform float uPOM; uniform sampler2D turfT,hT,redT,dryT,mudT,rockT,nDry,nMud,nRock,maskT,lightT,trackT,skyT,fordAB,fordC;\n  uniform vec4 uFord; uniform float uLevel;")
rep("float md=0., damp=0., tr=0., hh=.5;",
    "float md=0., damp=0., tr=0., hh=.5;\n    float fk=uFord.w*smoothstep(uFord.z,uFord.z-5.,max(abs(vW.x-uFord.x),abs(vW.z-uFord.y))), fwet=0., fpud=0., bake=1., under=uLevel-vW.y;\n    vec2 fslope=vec2(0.);")
rep("      vec3 bump=vec3(nt.x*.75+fine.x*.9+tx*2.,0.,nt.y*.75+fine.y*.9+tz*2.);\n      n=normalize(G+bump*(1.-steep));","""      if(fk>0.){ // the showpiece: what the baked maps say about this very spot
        vec2 fu=(p-uFord.xy)/(2.*uFord.z)+.5;
        if(under>0.) fu+=vec2(sin(p.y*5.+uTime*2.1),cos(p.x*4.3+uTime*1.7))*.0008*min(under*5.,1.); // seen through moving water
        vec2 fx=dpx*(.55/(2.*uFord.z)), fy=dpy*(.55/(2.*uFord.z)), third=vec2(1.,.6666667);
        vec3 fa=textureGrad(fordAB,fu*third,fx*third,fy*third).xyz;
        vec3 fb=textureGrad(fordAB,vec2(fu.x,.6666667+fu.y*.3333333),fx*vec2(1.,.3333333),fy*vec2(1.,.3333333)).xyz;
        vec4 fc=textureGrad(fordC,fu,fx,fy);
        fwet=fb.x*fk; fpud=fb.y*fk;
        alb=mix(alb,mix(vec3(dot(fc.rgb,vec3(.3,.55,.15))),fc.rgb,.8)*vec3(.96,.95,.9),fc.a*fk);
        alb*=mix(vec3(1.),vec3(.5,.45,.42),fwet*(1.-step(0.,under)*.45));
        if(under>0.) alb*=mix(vec3(1.),vec3(.7,.62,.5),fk*smoothstep(0.,.2,under));
        fslope=(fa.xy-.5)*3.2*fk; bake=mix(1.,fa.z*1.25,fk);
      }
      vec3 bump=vec3(nt.x*.75+fine.x*.9+tx*2.,0.,nt.y*.75+fine.y*.9+tz*2.)*(1.-.45*fk)-vec3(fslope.x,0.,fslope.y)*1.55;
      n=normalize(G+bump*(1.-steep));""")
rep("vec3 col=alb*(amb*vAo*lm.g+SUNC*max(dot(n,L),0.)*shade)*near;\n    float wet=max(md,max(damp*.55,tr*m.g*.5))*(1.-steep);",
    """vec3 col=alb*(amb*vAo*lm.g+SUNC*max(dot(n,L),0.)*shade)*near*bake;
    if(fk>0.&&under>0.){ // the net of light the ripples throw on the bed
      float c1=textureGrad(hT,p*.21+vec2(.031,.022)*uTime,dpx*.21,dpy*.21).g, c2=textureGrad(hT,p*.29-vec2(.025,.034)*uTime,dpx*.29,dpy*.29).g;
      col+=SUNC*alb*pow(max(0.,1.-abs(c1-c2)*2.6),6.)*.6*shade*fk*smoothstep(0.,.08,under)*smoothstep(1.,.25,under); }
    float wet=max(max(md,max(damp*.55,tr*m.g*.5)),fwet*.75)*(1.-steep);""")
rep("    if(water>.001){\n","    water=max(water,smoothstep(.25,.7,fpud)*(1.-steep));\n    if(water>.001){\n")
rep("col=mix(col,col*.55+sk*vec3(.48,.36,.3)*fr*mix(.45,1.,shade),water*.85);",
    "col=mix(col,col*.55+sk*mix(vec3(.48,.36,.3),vec3(.8,.8,.82),fk)*fr*mix(.45,1.,shade),water*.85);")

# --- water
rep("stir:{value:0},paint:{value:new THREE.Color(0.05,0.17,0.19)}};",
    "stir:{value:0},paint:{value:new THREE.Color(0.05,0.17,0.19)},\n  uFord:fordU,fordE:{value:null},uRocks:{value:FORD.rocks.map(r=>new THREE.Vector3(r.x,r.z,r.k*.85))},fordFlow:{value:new THREE.Vector2(0,.5)}};")
rep("  varying float vD, vRim; varying vec3 vW;\n  float slab(",
    "  varying float vD, vRim; varying vec3 vW;\n  uniform vec4 uFord; uniform samplerCube fordE; uniform vec3 uRocks[6]; uniform vec2 fordFlow;\n  float slab(")
rep("vec2 slope=(a.xy-.5)*.15+(b.xy-.5)*.11;","""vec2 slope=(a.xy-.5)*.15+(b.xy-.5)*.11;
    float fk=uFord.w*smoothstep(uFord.z,uFord.z-6.,max(abs(p.x-uFord.x),abs(p.y-uFord.y))), rockFoam=0., ripple=0.;
    if(fk>0.){ // water that goes somewhere: down the river, parting round each boulder
      vec2 U=fordFlow, v=U, Un=normalize(U);
      for(int i=0;i<6;i++){ vec2 d=p-uRocks[i].xy; float k=uRocks[i].z, r2=dot(d,d)+.001, rr=sqrt(r2);
        if(rr<k*7.){ v-=min(k*k/r2,1.)*(2.*d*dot(U,d)/r2-U);
          float ring=smoothstep(k*1.9,k*.9,rr)*(.6-.4*dot(d/rr,Un));
          float back=dot(d,Un), side=abs(d.x*Un.y-d.y*Un.x);
          float wake=smoothstep(k*(1.+back*.25),0.,side)*smoothstep(k*5.,k,back)*step(0.,back);
          rockFoam=max(rockFoam,max(ring,wake*.7)); } }
      float t=uTime*.45, h0=fract(t), h1=fract(t+.5), w0=1.-abs(2.*h0-1.);
      vec3 f0=texture2D(nT,p*.27-v*(h0-.5)*.9).xyz, f1=texture2D(nT,p*.27-v*(h1-.5)*.9+.43).xyz, fl=mix(f1,f0,w0);
      ripple=fl.z;
      slope=mix(slope,(a.xy-.5)*.1+(fl.xy-.5)*.27,fk);
    }""")
rep("    if(r<12.){ // the jeep in the water","""    if(fk>0.){ // a sharper mirror taken right here: the mill, the trees, the sky
      vec3 o2=vW-vec3(uFord.x,vW.y+1.3,uFord.y); float b2=dot(o2,R), c2=dot(o2,o2)-46.*46.;
      vec3 sharp=min(textureCube(fordE,o2+R*(sqrt(max(b2*b2-c2,0.))-b2),churn*3.).rgb,vec3(1.6)); float l=dot(sharp,vec3(.3,.55,.15));
      refl=mix(refl,max(mix(vec3(l),sharp,1.7),0.)*vec3(.93,.88,.76)*mix(.3,.64,smoothstep(.02,.45,R.y)),fk); }
    if(r<12.){ // the jeep in the water""")
rep("body+=vec3(.09,.075,.045)","cover*=1.-.12*fk*(1.-max(silt,churn)); body=mix(body,body*vec3(.78,.86,.62),fk*.75); F*=1.-.2*fk; // clearer here: one sees the stones\n    body+=vec3(.09,.075,.045)")
rep("col=mix(col,vec3(.62,.5,.4),foam); alpha=max(alpha,foam);","""col=mix(col,vec3(.62,.5,.4),foam); alpha=max(alpha,foam);
    if(fk>0.){ float white=rockFoam*smoothstep(.52,.82,ripple*.35+froth*.55+b.z*.2)*fk*smoothstep(0.,.05,vD)*.75;
      col=mix(col,vec3(.86,.85,.8),white); alpha=max(alpha,white*.95);
      float sun=pow(max(dot(n,normalize(${S3}-V)),0.),160.)*fk*smoothstep(0.,.1,vD); col+=vec3(1.5,1.2,.8)*sun*.16; alpha=max(alpha,min(1.,sun*.16)); }""")

# --- stones one can see the sides of, and the mirror photograph
rep("const crags=[];\n","""const crags=[];
const fordStones=(()=>{ // real stones in and along the ford; the big ones are solid
  let seed_=5; const r=()=>(seed_=(seed_*16807)%2147483647)/2147483647, list=[], solid=[];
  const lay=(name,x,z,k,y,tint,tall=.95)=>list.push({geo:SCAN[name],region:'scan',x,z,y,kx:k,k,sy:k*tall,kz:k*.9,yaw:r()*6.3,tint,seen:1});
  for(const q of FORD.rocks){ const y=Math.max(height(q.x,q.z)+q.k*.35,FORD.level+q.k*.18); lay(r()<.5?'a0':'b0',q.x,q.z,q.k,y,[.8,.76,.7],1.15); solid.push({x:q.x,y,z:q.z,r:q.k*.66});
    for(let i=0;i<5;i++){ const a=r()*6.3, d=q.k*(1+r()*.9), x=q.x+Math.cos(a)*d, z=q.z+Math.sin(a)*d, k=.14+r()*.22; lay(r()<.5?'a1':'b1',x,z,k,Math.max(height(x,z)+k*.25,FORD.level-k*.55),[.9,.86,.76]); } }
  for(let i=0,n=0;i<6000&&n<320;i++){ const [x,z]=FORD.at((r()-.5)*36,(r()<.5?-1:1)*(2.9+r()*r()*11)), h=height(x,z), d=h-FORD.level;
    if(d>.28||(d<-.32&&r()<.85)) continue; n++; const k=.065+r()*r()*.19; lay(r()<.5?'a2':'b2',x,z,k,h+k*.08,d<.05?[1.0,.95,.84]:[1.3,1.14,.96]); }
  const wetMat=scanMat(false); wetMat.defines={WET:''};
  return {mesh:weld(list,wetMat,rockLow),solid};
})();
""")
rep("function photographMirrors(){","""const fordRT=new THREE.WebGLCubeRenderTarget(256,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});
waterU.fordE.value=fordRT.texture;
waterU.fordFlow.value.set(...(()=>{ let best=0, bd=1e9; RIVER.forEach((q,i)=>{ const d=Math.hypot(q.x-FORD.x,q.z-FORD.z); if(d<bd){ bd=d; best=i; } }); const a=RIVER[best-3], b=RIVER[best+3], l=Math.hypot(b.x-a.x,b.z-a.z); return [(b.x-a.x)/l*.55,(b.z-a.z)/l*.55]; })());
let fordOn=true;
function setFord(on){ fordOn=on; fordU.value.w=on?1:0; fordStones.mesh.visible=on; for(const c of fordColliders) c.setEnabled(on); raysStale=true; $('demo').textContent=on?'Ford: new look':'Ford: old look'; }
$('demo').onclick=()=>setFord(!fordOn);
function photographMirrors(){""")
rep("  R.setRenderTarget(null); for(const o of hidden) o.visible=true;\n}",
    "  { cull(FORD.x,FORD.z,0); const eye=new THREE.CubeCamera(0.6,900,fordRT); eye.position.set(FORD.x,FORD.level+1.3,FORD.z); eye.update(R,scene); }\n  R.setRenderTarget(null); for(const o of hidden) o.visible=true;\n}")

# --- the switch, shown only near the ford
rep('<button id="winch" hidden>Winch</button>','<button id="winch" hidden>Winch</button>\n<button class="top" id="demo" hidden>Ford: new look</button>')
rep('</style>','#demo{left:calc(10px + env(safe-area-inset-left));top:calc(108px + env(safe-area-inset-top));background:rgba(214,130,40,.92);z-index:4}\n#demo[hidden]{display:none}\n</style>')
rep("  cull(ax,az,ayaw);\n  brakeMat.opacity","  { const show=!(stage==='play'&&zone==='canyon'&&Math.hypot(ax-FORD.x,az-FORD.z)<45); if($('demo').hidden!==show) $('demo').hidden=show; }\n  cull(ax,az,ayaw);\n  brakeMat.opacity")
rep("for(const t of stones) if(t.k>0.5&&!t.seen) world.createCollider(RAPIER.ColliderDesc.ball(t.k*0.62).setTranslation(t.x,t.y,t.z));",
    "for(const t of stones) if(t.k>0.5&&!t.seen) world.createCollider(RAPIER.ColliderDesc.ball(t.k*0.62).setTranslation(t.x,t.y,t.z));\nconst fordColliders=fordStones.solid.map(q=>world.createCollider(RAPIER.ColliderDesc.ball(q.r).setTranslation(q.x,q.y,q.z)));")
rep("    light+=vec3(.10,.10,.15)*max(dot(n,vec3(-.62,.3,-.72)),0.);",
    "  #ifdef WET\\n    { float g_=dot(alb,vec3(.3,.55,.15)); alb=mix(alb,vec3(g_)*vec3(1.02,.98,.92),.85)*mix(.5,1.15,smoothstep(${(FORD.level-.07).toFixed(3)},${(FORD.level+.05).toFixed(3)},vW.y)); }\\n  #endif\\n    light+=vec3(.10,.10,.15)*max(dot(n,vec3(-.62,.3,-.72)),0.);")
open(p,'w').write(s)

# ---- lighter, same picture: the hardware picks the mip itself (a bias keeps it as sharp) and filtering is less greedy
_s=open('web/index.html').read()
for _a,_b in [
 ("vec3 fa=textureGrad(fordAB,fu*third,fx*third,fy*third).xyz;","vec3 fa=texture2D(fordAB,fu*third,-.85).xyz;"),
 ("vec3 fb=textureGrad(fordAB,vec2(fu.x,.6666667+fu.y*.3333333),fx*vec2(1.,.3333333),fy*vec2(1.,.3333333)).xyz;","vec3 fb=texture2D(fordAB,vec2(fu.x,.6666667+fu.y*.3333333),-.85).xyz;"),
 ("vec4 fc=textureGrad(fordC,fu,fx,fy);","vec4 fc=texture2D(fordC,fu,-.85);"),
 ("        vec2 fx=dpx*(.55/(2.*uFord.z)), fy=dpy*(.55/(2.*uFord.z)), third=vec2(1.,.6666667);\n","        const vec2 third=vec2(1.,.6666667);\n"),
 ("if(under>0.) fu+=vec2(sin(p.y*5.+uTime*2.1),cos(p.x*4.3+uTime*1.7))*.0008*min(under*5.,1.);","fu+=vec2(sin(p.y*5.+uTime*2.1),cos(p.x*4.3+uTime*1.7))*.0008*clamp(under*5.,0.,1.);"),
 ("float c1=textureGrad(hT,p*.21+vec2(.031,.022)*uTime,dpx*.21,dpy*.21).g, c2=textureGrad(hT,p*.29-vec2(.025,.034)*uTime,dpx*.29,dpy*.29).g;",
  "float c1=texture2D(hT,p*.21+vec2(.031,.022)*uTime).g, c2=texture2D(hT,p*.29-vec2(.025,.034)*uTime).g;"),
 ("t.flipY=false; t.anisotropy=8;","t.flipY=false; t.anisotropy=2;"),
]:
    assert _s.count(_a)==1,(_s.count(_a),_a); _s=_s.replace(_a,_b)
open('web/index.html','w').write(_s)
