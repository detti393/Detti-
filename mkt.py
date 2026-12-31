s=open('p2/web/main.js').read();a=open('a8/set.js').read()
def sl(x,p,q):
    i=x.index(p);return x[i:x.index(q,i)]
base=s[:s.index("// ---- Darsteller")].replace('fireM,ext}','fireM,ext,shades,headset}').replace("'A3'","'A8'")
fx=sl(s,"const puffs=[]","const roll=")+sl(s,"const at=","const blinkL")+sl(s,"const level=","function talk")
a1=a[:a.index("function scene3d")].replace('/*FX*/',fx)
open('tv/web/main.js','w').write(base+a1+"\n"+open('tv/scene.js').read()+"\n"+sl(s,"const o=document","const COL=")+open('tv/ov1.js').read()+sl(s,"const LEN=","function overlay")+open('tv/ov2.js').read())
