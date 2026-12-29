"""Render approved eight-track V3 visualizers from archived masters and official artwork."""
import argparse, json, subprocess, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
p=argparse.ArgumentParser()
p.add_argument('manifest',type=Path);p.add_argument('masters',type=Path);p.add_argument('backdrops',type=Path);p.add_argument('output',type=Path)
p.add_argument('--work',type=Path,default=Path('work/fullbleed'));p.add_argument('--workers',type=int,default=4)
a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);a.work.mkdir(parents=True,exist_ok=True)
m=json.loads(a.manifest.read_text());renderer=Path(__file__).with_name('render_full_bleed.py')
def run(item):
    i,(name,v)=item;stem=f'{i:02d}_Yaadnama_{name}'
    master,=a.masters.glob(name+'*.mp4')
    backdrop,=a.backdrops.glob(stem+'_Official_Audio_1080p.mp4')
    manifest=a.work/(stem+'.json');manifest.write_text(json.dumps(v,ensure_ascii=False))
    out=a.output/(stem+'_Visualizer_V3_1080p.mp4')
    preview=a.work/(stem+'.png')
    t=time.monotonic()
    print(f'Starting {name}',flush=True)
    result=subprocess.run(['python',str(renderer),str(manifest),str(master),str(backdrop),str(out),'--full','--threads','2','--preview',str(preview)],capture_output=True,text=True)
    print(f'{name}: exit {result.returncode} in {time.monotonic()-t:.1f}s {result.stderr}',flush=True)
    return result.returncode
with ThreadPoolExecutor(max_workers=a.workers) as ex:
    codes=list(ex.map(run,enumerate(m.items(),1)))
raise SystemExit(any(codes))
