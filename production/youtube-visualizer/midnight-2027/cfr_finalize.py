"""Normalize the 30 fps nominal output to exact 30 fps constant frame rate without audio re-encoding."""
import pathlib as P,sys,subprocess as s,concurrent.futures,json
R=P.Path('nye2027/final'); v=R/'Visualizers'
def convert(f):
 m=next(x for x in json.loads((R/'Source/manifest.json').read_text()) if f.name.startswith(x['id']+'_'))
 tmp=f.with_suffix('.cfr.mp4')
 s.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-i',str(f),'-map','0:v:0','-map','0:a:0','-vf','fps=30,tpad=stop_mode=clone:stop_duration=0.1','-t',str(m['duration']),'-c:v','libx264','-preset','ultrafast','-crf','21','-threads','2','-pix_fmt','yuv420p','-r','30','-fps_mode','cfr','-c:a','copy','-movflags','+faststart',str(tmp)],check=True)
 tmp.replace(f);print(f.name,f.stat().st_size,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(convert,[f for f in v.glob('*.mp4') if f.name[:2] in sys.argv[1:] and not f.name.endswith('.cfr.mp4')]))
