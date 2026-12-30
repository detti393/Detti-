from st import *
import re,glob,difflib,time,json
b=glob.glob("tts/w/*/")[0]+"small-"
rec=so.OfflineRecognizer.from_whisper(encoder=b+"encoder.int8.onnx",decoder=b+"decoder.int8.onnx",tokens=b+"tokens.txt",language="de",num_threads=2)
def asr(x,sr):
    x=np.concatenate([np.zeros(int(.3*sr)),x,np.zeros(int(.5*sr))]).astype(np.float32);s=rec.create_stream();s.accept_waveform(sr,x);rec.decode_stream(s);return s.result.text
N=lambda s:re.sub(r'[^a-zäöüß0-9]','',s.lower())
def f0(x,sr):
    o=[]
    for i in range(0,len(x)-2048,960):
        w=x[i:i+2048]
        if np.sqrt((w**2).mean())<.02:continue
        a=np.correlate(w,w,'full')[2047:];lo,hi=int(sr/450),int(sr/70);k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:o.append(sr/k)
    o=np.array(o);st=12*np.log2(o/np.median(o));return np.median(o),np.percentile(st,92)-np.percentile(st,8)
