s=open('p2/web/main.js').read()
def sl(a,b):
    i=s.index(a);return s[i:s.index(b,i)]
base=s[:s.index('const sky=')].replace('fireM,ext}','fireM,ext,shades,headset,wheel}')
fx=sl("const puffs=[]","const roll=")+sl("const at=","const blinkL")+sl("const level=","function talk")
ov=sl("const o=document","const COL=");ovc=sl("const LEN=","function overlay")
open('su/web/main.js','w').write(base.replace('fireM,ext}','fireM,ext,shades,headset,wheel}')+open('su/set.js').read().replace('/*FX*/',fx)+"\n"+ov+open('su/ov1.js').read()+ovc+open('su/ov2.js').read())
