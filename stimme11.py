"""ElevenLabs-Takes laden und in Zeilen schneiden. aufruf: schneide(statusdatei, {erstes_wort_satz: [ordner/kuerzel...]})"""
import json,subprocess,re,numpy as np,soundfile as sf,os
sr=48000
def laden(F,ziel='el'):
    os.makedirs(ziel,exist_ok=True);d=json.load(open(F));L={x['generation_id']:x for x in d['generation_links']};R={}
    for m in d['media']:
        g=m['generation_id'];p=f'{ziel}/{g}.mp3';subprocess.run(['curl','-sSLf','-m','60','-o',p,L[g]['download_url']],check=True);w=f'{ziel}/{g}.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','48000',w],check=True)
        x,_=sf.read(w);R[m['prompt'][:60]]=(x,m['words'],m['prompt'])
    return R
def zeilen(x,words,prompt):
    """teilt an [long pause]"""
    W=[w for w in words if w['type']=='word'];out=[];cur=[]
    for w in W:
        t=w['text']
        if t.startswith('[') or t.endswith(']'):
            if 'pause' in t and cur:out.append(cur);cur=[]
            continue
        cur.append(w)
    if cur:out.append(cur)
    r=[]
    for i,c in enumerate(out):
        a=max(0,c[0]['start']-.12);lo=0 if i==0 else (out[i-1][-1]['end']+.05);a=max(a,lo);b=c[-1]['end']+.25
        if i+1<len(out):b=min(b,out[i+1][0]['start']-.05)
        s=x[int(a*sr):int(b*sr)].copy();e=np.sqrt(np.convolve(s**2,np.ones(480)/480,'same'));ix=np.where(e>.035*e.max())[0];i0,i1=max(0,ix[0]-960),min(len(s),ix[-1]+2400);s=s[i0:i1];n=min(240,len(s)//4);s[:n]*=np.linspace(0,1,n);m=min(1200,len(s)//4);s[-m:]*=np.linspace(1,0,m)
        r.append((s*(.9/max(abs(s).max(),1e-6)),' '.join(w['text'] for w in c)))
    return r
