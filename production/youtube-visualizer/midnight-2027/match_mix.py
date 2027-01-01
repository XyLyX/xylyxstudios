import numpy as np, subprocess, scipy.signal as s, pathlib, json
p=pathlib.Path('nye2027/source/NYE2027')
src=[next(p.glob(x+'*mp4')) for x in ['Tonight','We Own','Beyond','Lose','Never']]
mix=pathlib.Path('upload/MIDNIGHT 2027 - Non-Stop Club Mix(1).mp3')
def features(path):
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ac','1','-ar','8000','-f','f32le','-']),dtype='<f4')
 f,t,z=s.stft(x,8000,nperseg=2048,noverlap=1248)
 a=np.abs(z)**2
 edges=np.geomspace(60,3900,45)
 out=np.array([np.log10(1e-9+a[(f>=a0)&(f<a1)].mean(axis=0)) for a0,a1 in zip(edges[:-1],edges[1:]) if ((f>=a0)&(f<a1)).any()])
 out=out-s.savgol_filter(out,31,1,axis=1)
 out/=np.maximum(out.std(axis=1,keepdims=True),.12)
 return out.astype('float32')
M=features(mix);results=[]
for file in src:
 A=features(file); rows=[]
 for start in [25,60,100,140,180,220,260]:
  i=start*10
  if i+180>A.shape[1]:continue
  w=A[:,i:i+180]; best=[]
  for ratio in np.arange(.86,1.141,.004):
   v=np.array([np.interp(np.arange(0,w.shape[1],ratio),np.arange(w.shape[1]),a) for a in w],dtype='float32')
   v-=v.mean(axis=1,keepdims=True); v/=max(np.linalg.norm(v),.0001)
   score=np.sum(s.fftconvolve(M,v[:,::-1],mode='valid',axes=1),axis=0)
   energy=np.sqrt(np.maximum(s.fftconvolve(np.sum(M*M,axis=0),np.ones(v.shape[1]),mode='valid'),.001))
   score/=energy
   j=int(score.argmax()); best.append((float(score[j]),j/10,float(ratio),start))
  rows.append(max(best))
 print(file.name,rows,flush=True);results.append(rows)
json.dump(results,open('nye2027/final/QA/mix_matches.json','w'),indent=2)
