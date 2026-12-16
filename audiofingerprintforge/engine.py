import numpy as np, scipy.signal as sig, subprocess as s
rate=8000; hop=400; step=hop/rate
def features(path):
 p=s.Popen(['ffmpeg','-v','error','-threads','1','-i',str(path),'-map','0:a:0','-vn','-ac','1','-ar',str(rate),'-f','s16le','-'],stdout=s.PIPE); out=[]; carry=np.empty(0,np.float32); win=np.hanning(800).astype(np.float32)
 while True:
  raw=p.stdout.read(1600000)
  if not raw:break
  x=np.concatenate((carry,np.frombuffer(raw,dtype='<i2').astype(np.float32)/32768)); n=max(0,(len(x)-800)//hop+1)
  if n:
   z=np.lib.stride_tricks.sliding_window_view(x,800)[::hop][:n]; power=np.abs(np.fft.rfft(z*win))**2; bands=np.stack([np.log1p(power[:,lo:hi].mean(axis=1)) for lo,hi in zip(range(4,380,12),range(16,392,12))],axis=1); bands-=bands.mean(axis=1,keepdims=True); bands/=np.maximum(np.linalg.norm(bands,axis=1,keepdims=True),1e-8);out.append(bands.astype(np.float32));carry=x[n*hop:]
  else:carry=x
 assert p.wait()==0;return np.concatenate(out)
def match(ref,tgt,start,n=240):
 q=ref[start:start+n]; scores=sum(sig.correlate(tgt[:,k],q[:,k],mode='valid',method='fft') for k in range(q.shape[1]))/len(q); i=int(np.argmax(scores)); score=float(scores[i]); scores[max(0,i-60):i+61]=-np.inf;return i,score,float(score-np.max(scores))
