import glob,subprocess,os,concurrent.futures,json,time
from pathlib import Path
def render(p):
 n=Path(p).stem.split('_',1)[1];master=glob.glob('work/masters/'+n+'*.mp4')[0]
 out='/mnt/data/YAADNAMA_Volume_I/'+Path(p).stem+'_Visualizer_1080p.mp4'
 prev='work/'+n+'_preview.png'
 t=time.monotonic()
 result=subprocess.run(['python','production/youtube-visualizer/render_album.py',p,master,out,'--full','--artwork','work/art/'+n+'.jpg','--preview',prev],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
 print(n,result.returncode,round(time.monotonic()-t,1),result.stdout,flush=True)
 return result.returncode
paths=sorted(glob.glob('work/manifests/*.json'))
# Start approved Raabta first, then rest.
paths.insert(0,paths.pop(1))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 codes=list(pool.map(render,paths))
raise SystemExit(any(codes))
