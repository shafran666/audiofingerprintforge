import argparse,json,subprocess,pathlib
import numpy as np
from engine import features,match,step
p=argparse.ArgumentParser(description='Experimental read-only spectral chapter alignment')
p.add_argument('--version',action='version',version='0.1.0-dev')
s=p.add_subparsers(dest='cmd',required=True);s.add_parser('selftest');a=s.add_parser('analyze');a.add_argument('reference');a.add_argument('target');a.add_argument('--output',required=True)
x=p.parse_args()
if x.cmd=='selftest':
 r=np.random.default_rng(42).normal(size=(2400,32)).astype(np.float32);r/=np.linalg.norm(r,axis=1,keepdims=True);t=np.concatenate([np.zeros((100,32),np.float32),r[:1200],np.zeros((700,32),np.float32),r[1200:]])
 assert match(r,t,200)[0]==300 and match(r,t,1500)[0]==2300
 print('PASS: shift and insertion');raise SystemExit(0)
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-show_format','-of','json',x.reference])); rows=meta.get('chapters',[])
assert rows,'Reference chapters required'
out=pathlib.Path(x.output);assert out.suffix=='.json' and not out.exists()
A=features(x.reference);B=features(x.target);results=[]
for k,r in enumerate(rows):
 start=float(r['start_time']);title=r.get('tags',{}).get('title','Untitled'); offsets=[];scores=[];margins=[]
 if start==0:results.append(dict(title=title,target=0,status='MANUAL_INTRO'));continue
 for delta in (5,25,45):
  if start+delta+12>float(r['end_time']):continue
  i=round((start+delta)/step);lo=max(0,i-round(15/step));hi=min(len(B),i+round(375/step))
  if i+240>len(A) or hi-lo<240:continue
  j,score,margin=match(A,B[lo:hi],i);offsets.append((lo+j-i)*step);scores.append(score);margins.append(margin)
 good=len(offsets)==3 and max(offsets)-min(offsets)<=.4 and min(scores)>.75 and min(margins)>.015
 offset=float(np.median(offsets)) if offsets else None
 results.append(dict(title=title,reference=start,target=start+offset if offset is not None else None,offset=offset,status='HIGH' if good else 'REVIEW'))
 print(f'[{round((k+1)/len(rows)*100)}%]',title,flush=True)
with out.open('x') as f:json.dump(results,f,indent=2)
