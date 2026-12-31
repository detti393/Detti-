s=open('p2/web/main.js').read()
def sl(a,b):
    i=s.index(a);return s[i:s.index(b,i)]
base=s[:s.index("// ---- Darsteller")].replace("Köln ↑","München ↑").replace("'A3'","'A8'")
fx=sl("const puffs=[]","const roll=")+sl("const at=","const blinkL")+sl("const level=","function talk")
ov=sl("const o=document","const COL=");ovc=sl("const LEN=","function overlay")
open('a9/web/main.js','w').write(base.replace('fireM,ext}','fireM,ext,shades,headset}')+open('a9/set.js').read().replace('/*FX*/',fx)+"\n"+ov+open('a9/ov1.js').read()+ovc+open('a9/ov2.js').read())
