import fs from 'fs';import {SpessaSynthProcessor,SoundBankLoader} from 'spessasynth_core';
const [,,inp,out]=process.argv,J=JSON.parse(fs.readFileSync(inp)),sr=48000;const b=fs.readFileSync(new URL('./x_generaluser/package/GeneralUser.sf2',import.meta.url));
const s=new SpessaSynthProcessor(sr,{enableEventSystem:false});s.soundBankManager.addSoundBank(SoundBankLoader.fromArrayBuffer(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)),'main');await s.ready;
for(const[c,p]of J.prog)s.programChange(c,p);for(const[c,k,v]of J.cc)s.controllerChange(c,k,v);
const N=Math.ceil(J.dur*sr),L=new Float32Array(N),R=new Float32Array(N),ev=J.ev.sort((a,b)=>a[0]-b[0]);let i=0;const B=64;
for(let n=0;n+B<=N;n+=B){while(i<ev.length&&ev[i][0]*sr<=n){const[,k,c,a,v]=ev[i++];if(k===1)s.noteOn(c,a,v);else if(k===0)s.noteOff(c,a);else s.pitchWheel(c,a)}s.process(L,R,n,B)}
const o=new Float32Array(N*2);for(let n=0;n<N;n++){o[2*n]=L[n];o[2*n+1]=R[n]}fs.writeFileSync(out,Buffer.from(o.buffer));
