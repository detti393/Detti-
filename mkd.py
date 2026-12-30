s=open('p2/web/main.js').read()
def sl(a,b):
    i=s.index(a);return s[i:s.index(b,i)]
base=s[:s.index('const sky=')].replace('fireM,ext}','fireM,ext,shades,headset}')
fx=sl("const puffs=[]","const roll=")+sl("const at=","const blinkL")+sl("const level=","function talk")
ov=sl("const o=document","const COL=");ovc=sl("const LEN=","function overlay")
open('dn/web/main.js','w').write(base.replace('fireM,ext}','fireM,ext,shades,headset}')+open('dn/set.js').read().replace('/*FX*/',fx)+"\n"+ov+open('dn/ov1.js').read()+ovc+open('dn/ov2.js').read())
