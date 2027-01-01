import json,pathlib as P,subprocess as sp, numpy as np, math, hashlib, concurrent.futures
from scipy.signal import stft, correlate
from PIL import Image
R=P.Path('nye2027/final'); M=json.loads((R/'Source/manifest.json').read_text()); QA=R/'QA'
def ff(*a):return sp.check_output(['ffmpeg','-nostdin','-v','error',*map(str,a)])
def probe(f):return json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)]))
def raw(f,r=8000):return np.frombuffer(ff('-i',f,'-vn','-ac','1','-ar',r,'-f','f32le','-'),dtype='<f4')
def audhash(f):return ff('-i',f,'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-').decode().strip()
def tempo(x):
 f,t,z=stft(x,8000,nperseg=512,noverlap=432)
 # low-frequency onset strength; maximum autocorrelation in plausible club BPM range.
 a=np.log1p(3000*np.abs(z[(f>=31)&(f<=250)])); o=np.maximum(np.diff(a,axis=1),0).mean(axis=0);o-=o.mean()
 c=correlate(o,o,mode='full',method='fft')[len(o)-1:];l=round(6000/155);h=round(6000/108)
 k=l+np.argmax(c[l:h+1]);delta=.5*(c[k-1]-c[k+1])/(c[k-1]-2*c[k]+c[k+1]+1e-9)
 return round(6000/(k+delta),2)
def one(m):
 n=m['id']+'_'+m['title'].replace(' ','_');f=R/'Visualizers'/(n+'.mp4');s=P.Path(m['source'])
 p=probe(f);v=next(x for x in p['streams'] if x['codec_type']=='video');a=next(x for x in p['streams'] if x['codec_type']=='audio')
 duration=float(p['format']['duration']); vd=float(v['duration']);ad=float(a['duration']);x=raw(s);y=raw(f); u=min(len(x),len(y))
 same=audhash(s)==audhash(f) if m['id']!='06' else None
 sim=float(np.corrcoef(x[:u],y[:u])[0,1]);rms=lambda x:float(20*np.log10(max(1e-10,np.sqrt(np.mean(x*x)))))
 intervals=sorted((a,b) for l in m['lyrics'] for a,b in l['intervals'])
 checks={'1080p30':v['width']==1920 and v['height']==1080 and v['avg_frame_rate']=='30/1','H264_AAC_48k_stereo':v['codec_name']=='h264' and a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2,'duration_match':abs(ad-m['duration'])<.07 and abs(vd-m['duration'])<.1,'master_preserved':same if same is not None else sim>.99,'lyric_intervals_nonoverlap':not any(q[1]>w[0] for q,w in zip(intervals,intervals[1:])),'thumbnail':Image.open(R/'Thumbnails'/(n+'.jpg')).size==(1280,720)}
 # Decode every compressed stream; ffmpeg returns nonzero on any errors.
 sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-threads','2','-i',str(f),'-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
 checks['full_decode']=True
 times=[1,m['duration']/2,m['duration']-1]
 if intervals:times.append((intervals[len(intervals)//3][0]+intervals[len(intervals)//3][1])/2)
 if m['id']=='06':
  times += [s['start']+shift for s in m['mix_sections'][1:] for shift in [-.5,4]]
 for k,t in enumerate(times):
  ff('-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=960:540','-y',QA/f'{m["id"]}_{k:02d}_{t:.2f}.jpg')
 ans={'id':m['id'],'title':m['title'],'duration':duration,'video_duration':vd,'audio_duration':ad,'source_duration':m['duration'],'size_bytes':f.stat().st_size,'audio_packet_exact':same,'decoded_audio_correlation':sim,'source_rms_dbfs':rms(x),'output_rms_dbfs':rms(y),'estimated_bpm':tempo(x),'checks':checks,'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest()}
 print(n,ans,flush=True);(QA/(m['id']+'_verified.json')).write_text(json.dumps(ans,indent=2));return ans
if __name__=='__main__':
 import sys
 chosen=[m for m in M if not sys.argv[1:] or m['id'] in sys.argv[1:]]
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:list(e.map(one,chosen))
