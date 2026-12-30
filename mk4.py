s=open('p2/web/main.js').read()
def sl(a,b):
    i=s.index(a);return s[i:s.index(b,i)]
head=s[:s.index("const sky=")]
fx=sl("const puffs=[]","const roll=")
at=sl("const at=","const blinkL")
lev=sl("const level=","function talk")
ov=sl("const o=document","const COL=")
ovc=sl("const LEN=","function lines")
open('p4/web/main.js','w').write(head+open('p4/set.js').read().replace('/*FX*/',fx+at+lev)+"\n// Overlay\n"+ov+open('p4/ov1.js').read()+ovc+open('p4/ov2.js').read())
