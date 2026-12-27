const treeCells=[];
{
  const HEAD=`#include <common>
  #include <fog_pars_vertex>
  attribute float leaf, ao; uniform float uTime; varying vec2 u; varying vec3 c;`;
  const FRAG=`#include <common>
    #include <fog_pars_fragment>
    uniform sampler2D map; uniform vec2 size; varying vec2 u; varying vec3 c;
    void main(){
      vec2 s=u*size, dx=dFdx(s), dy=dFdy(s); float lod=max(0.,.5*log2(max(dot(dx,dx),dot(dy,dy))));
      vec4 t=texture2D(map,u); t.a*=1.+lod*.3; // far off, thin needles must not melt away
      if(t.a<.4) discard;
      gl_FragColor=vec4(t.rgb*c,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`;
  const uni=(map,w,h)=>Object.assign(THREE.UniformsUtils.clone(THREE.UniformsLib.fog),{map:{value:map},uTime:wind,size:{value:new THREE.Vector2(w,h)}});
  const nearMat=new THREE.ShaderMaterial({fog:true,side:THREE.DoubleSide,uniforms:uni(atlas,2048,2048),
    vertexShader:HEAD+`
    void main(){ u=uv; vec4 w=instanceMatrix*vec4(position,1.); vec3 n=normalize(mat3(instanceMatrix)*normal);
      float d=dot(n,${S3}), up=n.y*.5+.5, face=mix(max(d,0.), max(d*.62+.38,0.), leaf);
      vec3 tint=mix(vec3(.95), instanceColor, leaf), V=normalize(w.xyz-cameraPosition);
      c=(vec3(.30,.27,.24)+vec3(.16,.30,.46)*up+vec3(1.75,1.36,.93)*face)*ao*tint;
      c+=leaf*vec3(1.1,1.05,.35)*pow(max(dot(V,${S3}),0.),4.)*ao*tint; // the sun shines through the edge of the crown
      w.xz+=vec2(sin(uTime*1.7+w.x*.23+w.z*.19), cos(uTime*1.3+w.z*.21))*.012*position.y*ao*leaf;
      vec4 mvPosition=viewMatrix*w; gl_Position=projectionMatrix*mvPosition;
      #include <fog_vertex>
    }`, fragmentShader:FRAG});
  // far off a tree is one card that always faces us: a picture of the very same tree, taken once, now
  const portrait=(geo,px)=>{
    geo.computeBoundingBox(); const b=geo.boundingBox, hw=Math.max(b.max.x,-b.min.x,b.max.z,-b.min.z)*0.94, y0=b.min.y, y1=b.max.y;
    const rt=new THREE.WebGLRenderTarget(px,Math.min(512,Math.round(px*(y1-y0)/(hw*2)/16)*16),{colorSpace:THREE.SRGBColorSpace,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,samples:0});
    const stage_=new THREE.Scene(), eye=new THREE.OrthographicCamera(-hw,hw,y1,y0,1,80), m=new THREE.InstancedMesh(geo,nearMat,1);
    m.setMatrixAt(0,new THREE.Matrix4()); m.setColorAt(0,new THREE.Color(1,1,1)); m.frustumCulled=false; stage_.add(m); eye.position.set(0,0,40);
    const was=R.getClearColor(new THREE.Color()), wasA=R.getClearAlpha(); R.setClearColor(new THREE.Color(0.035,0.055,0.02),0); R.setRenderTarget(rt); R.clear(); R.render(stage_,eye); R.setRenderTarget(null); R.setClearColor(was,wasA);
    const card=new THREE.BufferGeometry(); card.setAttribute('position',new THREE.Float32BufferAttribute([-0.5,0,0, 0.5,0,0, 0.5,1,0, -0.5,1,0],3)); card.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,1,1,0,1],2)); card.setIndex([0,1,2,0,2,3]);
    card.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,(y0+y1)/2,0),Math.hypot(hw,(y1-y0)/2));
    const mat_=new THREE.ShaderMaterial({fog:true,side:THREE.DoubleSide,uniforms:Object.assign(uni(rt.texture,px,rt.height),{box:{value:new THREE.Vector3(hw*2,y1-y0,y0)}}),
      vertexShader:`#include <common>
      #include <fog_pars_vertex>
      uniform vec3 box; varying vec2 u; varying vec3 c;
      void main(){ u=uv; c=instanceColor; vec3 base=instanceMatrix[3].xyz; float sx=length(instanceMatrix[0].xyz), sy=length(instanceMatrix[1].xyz);
        vec2 h=normalize(cameraPosition.xz-base.xz); vec3 w=base+vec3(h.y,0.,-h.x)*position.x*box.x*sx+vec3(0.,(box.z+position.y*box.y)*sy,0.);
        vec4 mvPosition=viewMatrix*vec4(w,1.); gl_Position=projectionMatrix*mvPosition;
        #include <fog_vertex>
      }`, fragmentShader:FRAG});
    return {card,mat_};
  };
  const KINDS={pine:{geo:pineGeo(11,10.4,2.45,1.6),px:128}, pine2:{geo:pineGeo(47,11.8,2.0,2.6),px:128}, broad:{geo:broadGeo(23),px:256}};
  for(const k in KINDS) Object.assign(KINDS[k],portrait(KINDS[k].geo,KINDS[k].px));
  const CELLT=46, cells=new Map();
  for(const t of forestTrees.concat(canyonTrees)){ const i=Math.floor((t.x-X0)/CELLT), j=Math.floor((t.z+HALF)/CELLT), key=i+','+j; if(!cells.has(key)) cells.set(key,{x:X0+(i+0.5)*CELLT,z:(j+0.5)*CELLT-HALF,pine:[],pine2:[],broad:[]}); cells.get(key)[t.kind].push(t); }
  const M=new THREE.Matrix4(), Q=new THREE.Quaternion(), Y=new THREE.Vector3(0,1,0), col=new THREE.Color();
  for(const c of cells.values()){ const near=[], far=[];
    for(const kind in KINDS){ const list=c[kind]; if(!list.length) continue; const K=KINDS[kind];
      [[K.geo,nearMat,near],[K.card,K.mat_,far]].forEach(([geo,mat_,into])=>{ const m=new THREE.InstancedMesh(geo,mat_,list.length);
        list.forEach((t,i)=>{ const sun=0.5+0.5*sunOnLand(t.x,t.z);
          m.setMatrixAt(i,M.compose(new THREE.Vector3(t.x,height(t.x,t.z)-0.1,t.z),Q.setFromAxisAngle(Y,t.yaw),new THREE.Vector3(t.k,t.k*t.tall,t.k)));
          m.setColorAt(i,col.setRGB(t.tint[0]*sun,t.tint[1]*sun,t.tint[2]*sun)); });
        m.computeBoundingSphere(); m.matrixAutoUpdate=false; scene.add(m); into.push(m); }); }
    treeCells.push({x:c.x,z:c.z,near,far}); }
  for(const t of forestTrees) world.createCollider(RAPIER.ColliderDesc.cylinder(1.4,0.26*t.k).setTranslation(t.x,height(t.x,t.z)+1.2,t.z));
}

