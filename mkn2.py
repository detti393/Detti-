s=open('p2/web/main.js').read();a=open('a8/set.js').read();r=open('p3/set.js').read()
def sl(x,p,q):
    i=x.index(p);return x[i:x.index(q,i)]
base=s[:s.index("// ---- Darsteller")].replace('fireM,ext}','fireM,ext,shades,headset}').replace("Köln ↑","Zuhause ↑").replace("'A3'","'A8'")
i=base.index("const sky=");j=base.index("X.add(sky);",i)
sky='''const skU={m:{value:0}};const sky=new THREE.Mesh(new THREE.SphereGeometry(400,32,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:skU,vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 d;uniform float m;void main(){vec3 n=normalize(d);vec3 c=mix(vec3(.36,.20,.52),vec3(.05,.06,.24),smoothstep(-.02,.45,n.y));gl_FragColor=vec4(mix(c,vec3(.05,.01,.12),m),1.);}`}));'''
base=base[:i]+sky+base[j:]
fx=sl(s,"const puffs=[]","const roll=")+sl(s,"const at=","const blinkL")+sl(s,"const level=","function talk")
a1=a[:a.index("function scene3d")].replace('/*FX*/',fx)
extra=sl(r,"const dot=","const lamp=")+"const snow=mat('#dfe6fb',{roughness:1}),wood=mat('#a8703f',{roughness:.7});\n"+sl(r,"// ---- Haus","const thrust")
sc=open('nj2/scene.js').read()
s2=a1+"\n"+extra+"\n"+sc
ov=sl(s,"const o=document","const COL=");ovc=sl(s,"const LEN=","function overlay")
open('nj2/web/main.js','w').write(base+s2+"\n"+ov+open('nj2/ov1.js').read()+ovc+open('nj2/ov2.js').read())
