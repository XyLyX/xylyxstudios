import json,glob,subprocess,os,hashlib,importlib.util,math,time
from pathlib import Path
from PIL import Image,ImageDraw
from io import BytesIO
import numpy as np
spec=importlib.util.spec_from_file_location('render_album','production/youtube-visualizer/render_album.py');r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
m=json.load(open('production/youtube-visualizer/album_manifest.json'))
def ff(*a):return subprocess.check_output(['ffmpeg','-v','error',*a])
def ah(p):return ff('-i',p,'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-').decode().strip()
qa=[]
grid=Image.new('RGB',(1280,4*380),'#18130f');d=ImageDraw.Draw(grid)
for i,(n,v) in enumerate(m.items()):
 p=glob.glob('/mnt/data/YAADNAMA_Volume_I/*_'+n+'_*.mp4')[0]
 master=glob.glob('work/masters/'+n+'*.mp4')[0]
 for _ in range(120):
  pp=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  if pp.returncode==0:break
  time.sleep(2)
 else:raise RuntimeError('Output not finalized: '+p)
 j=json.loads(pp.stdout)
 vid,aud=j['streams'];assert vid['width']==1920 and vid['height']==1080 and vid['avg_frame_rate']=='24/1' and vid['codec_name']=='h264' and aud['codec_name']=='aac'
 assert abs(float(aud['duration'])-v['master_duration'])<.05
 assert abs(float(vid['duration'])-v['master_duration'])<.08
 r.validate(v)
 lines=v['lyrics']
 for k,l in enumerate(lines):
  assert r.active_at(lines,l['start'])==(k,True)
  assert not r.active_at(lines,l['end'])[1]
  if k>0:assert not r.active_at(lines,(lines[k-1]['end']+l['start'])/2)[1]
 # Read actual rendered frames across vocals and instrumental periods, inspect marker pixel at 1044,710.
 samples=[(1,False),(lines[0]['start']+1,True),((lines[0]['end']+lines[1]['start'])/2,False),(lines[len(lines)//2]['start']+.5,True),(min(v['master_duration']-.12,lines[-1]['end']+.5),False)]
 checks=[]
 for k,(t,expected) in enumerate(samples):
  actual_t=math.ceil(t*24)/24
  dat=ff('-ss',str(actual_t),'-i',p,'-frames:v','1','-f','image2pipe','-vcodec','png','-')
  im=Image.open(BytesIO(dat)).convert('RGB'); rgb=np.array(im)[698:722,1042:1047].mean(axis=(0,1)); marker=rgb[0]>100 and rgb[1]>60
  checks.append({'time':round(actual_t,3),'expected_active':expected,'detected_marker':bool(marker)})
  if k==1:
   im.thumbnail((640,360));x=i%2*640;y=i//2*380;grid.paste(im,(x,y));d.text((x+8,y+361),n+' · '+str(len(lines))+' aligned lines',fill='white')
  assert marker==expected,(n,actual_t,rgb,marker,expected)
 source_hash=ah(master);output_hash=ah(p)
 same=source_hash==output_hash
 if not same:
  # Packet-level hash can differ for last trimmed AAC packet; compare decoded waveform.
  def pcm(f):return np.frombuffer(ff('-i',f,'-vn','-ac','1','-ar','8000','-f','f32le','-'),'<f4')
  aa,bb=pcm(master),pcm(p);N=min(len(aa),len(bb));corr=float(np.corrcoef(aa[:N],bb[:N])[0,1])
  assert corr>.9999
 else:corr=1.0
 qa.append({'track':n,'source_sha256':v['archive_source_sha256'],'file':Path(p).name,'duration_seconds':float(aud['duration']),'video_duration':float(vid['duration']),'resolution':'1920x1080','fps':24,'audio_packet_hash_exact':same,'decoded_audio_correlation_if_needed':corr,'audio_sha256':output_hash,'lyric_lines':len(lines),'marker_checks':checks,'status':'technical QA passed; owner listening review pending'})
 print(n,qa[-1]['duration_seconds'], 'audio packet hash exact',same,'lines',len(lines), 'five rendered frame marker checks passed',flush=True)
grid.save('/mnt/data/YAADNAMA_Volume_I/YAADNAMA_Visualizer_Review_Sheet.jpg',quality=92)
Path('/mnt/data/YAADNAMA_Volume_I/YAADNAMA_Visualizer_Technical_QA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
