# Cheaper ground: plain texture lookups with a sharpening bias, no shine sums on dry earth,
# and a speed test row that puts the old way back so the phone itself can tell the difference.
import re
p='web/index.html'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),n,a); s=s.replace(a,b)
a=s.index('const groundMat=new THREE.ShaderMaterial'); f=s.index('fragmentShader:`',a); e=s.index('}`});',f)
g=s[f:e]
def sub(pat,fn,n):
    global g
    g,k=re.subn(pat,fn,g); assert k==n,(k,n,pat)
# level ground
sub(r'textureGrad\((hT|redT|dryT|mudT|nDry|nMud|turfT),([^,()]+),(gx\*[.\d]+),(gy\*[.\d]+)\)',lambda m:'TEX(%s,%s,%s,%s,-.95)'%m.groups(),9)
# the walls
sub(r'textureGrad\((rockT|nRock),(wz|wx),(zdx|xdx),(zdy|xdy)\)',lambda m:'TEX(%s,%s,%s,%s,-1.15)'%m.groups(),4)
sub(r'textureGrad\(rockT,fw\*5\.3\+\.31,fx_\*5\.3,fy_\*5\.3\)',lambda m:'TEX(rockT,fw*5.3+.31,fx_*5.3,fy_*5.3,-.85)',1)
sub(r'textureGrad\(rockT,sq,(vec2\(\(d3x\.x\+d3x\.z\)\*\.0045,d3x\.y\*\.062\)),(vec2\(\(d3y\.x\+d3y\.z\)\*\.0045,d3y\.y\*\.062\))\)',lambda m:'TEX(rockT,sq,%s,%s,0.)'%m.groups(),1)
sub(r'textureGrad\(skyT,u,vec2\(0\.\),vec2\(0\.\)\)',lambda m:'textureLod(skyT,u,0.)',1)
assert 'textureGrad' not in g
g=g.replace('fragmentShader:`#include <common>','''fragmentShader:`#ifdef OLDGRAD
  #define TEX(t,uv,dx,dy,b) textureGrad(t,uv,dx,dy)
  #else
  #define TEX(t,uv,dx,dy,b) texture2D(t,uv,b)
  #endif
  #include <common>''',1)
s=s[:f]+g+s[e:]
rep("col+=SUNC*pow(max(dot(n,h),0.),2./(rough*rough))*shade*wet*.22*(1.-steep);","if(wet>.002){ col+=SUNC*pow(max(dot(n,h),0.),2./(rough*rough))*shade*wet*.22*(1.-steep);")
a=s.index("col+=vec3(.30,.32,.48)*pow(1.-max(dot(-V,n),0.),4.)*wet*.5;"); e=s.index('\n',a)
s=s[:e]+'\n    }'+s[e:]
rep("    ['Without ground',","""    ['Physics, old way',()=>{ oldRays=true; return ()=>{ oldRays=false; }; }],
    ['Ground, old way',()=>{ const all=[groundMat,groundFordMat,...patchGround.userData.mats], set=old=>{ for(const m of all){ m.defines=Object.assign({},m.defines); if(old) m.defines.OLDGRAD=''; else delete m.defines.OLDGRAD; m.needsUpdate=true; } }; set(true); return ()=>set(false); }],
    ['Without ground',""")
open(p,'w').write(s)
