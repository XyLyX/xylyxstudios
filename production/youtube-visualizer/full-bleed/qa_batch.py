"""Inspect production V3 audio identity, lyric cue transitions and rendered frames."""
import argparse,json,hashlib,subprocess,math
from pathlib import Path
from io import BytesIO
from PIL import Image,ImageDraw
import numpy as np
from render_full_bleed import active_at
p=argparse.ArgumentParser()
p.add_argument('manifest',type=Path);p.add_argument('masters',type=Path);p.add_argument('backdrops',type=Path);p.add_argument('output',type=Path)
a=p.parse_args();m=json.loads(a.manifest.read_text())
def ff(*args):return subprocess.check_output(['ffmpeg','-v','error',*map(str,args)])
def audio_hash(path):return ff('-i',path,'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-').decode().strip()
def frame(path,t):
    return Image.open(BytesIO(ff('-ss',t,'-i',path,'-frames:v','1','-f','image2pipe','-vcodec','png','-'))).convert('RGB')
grid=Image.new('RGB',(1280,4*380),'#18130f');d=ImageDraw.Draw(grid);qa=[]
for i,(name,v) in enumerate(m.items(),1):
    stem=f'{i:02d}_Yaadnama_{name}';master,=a.masters.glob(name+'*.mp4');backdrop,=a.backdrops.glob(stem+'_Official_Audio_1080p.mp4')
    path=a.output/(stem+'_Visualizer_V3_1080p.mp4')
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
    video,audio=info['streams'];assert (video['width'],video['height'],video['codec_name'],video['avg_frame_rate'])==(1920,1080,'h264','24/1')
    assert audio['codec_name']=='aac';assert abs(float(audio['duration'])-v['master_duration'])<.05;assert abs(float(video['duration'])-v['master_duration'])<.08
    source_checksum=hashlib.sha256(master.read_bytes()).hexdigest();assert source_checksum==v['archive_source_sha256']
    assert audio_hash(master)==audio_hash(path),(name,'Audio mismatch')
    lines=v['lyrics']
    for k,line in enumerate(lines):
        assert active_at(lines,line['start'])==(k,True)
        assert not active_at(lines,line['end'])[1]
        if k:assert not active_at(lines,(lines[k-1]['end']+line['start'])/2)[1]
    sample=[1,lines[0]['start']+.5,(lines[0]['end']+lines[1]['start'])/2,lines[len(lines)//2]['start']+.5,min(v['master_duration']-.12,lines[-1]['end']+.5)]
    checks=[]
    for k,t in enumerate(sample):
        t=math.ceil(t*24)/24;expected=active_at(lines,t)[1]
        im=frame(path,t);rgb=np.asarray(im)[620:670,97:100].mean(axis=(0,1));detected=bool(rgb[0]>100 and rgb[1]>60)
        assert expected==detected,(name,t,expected,detected,rgb)
        checks.append({'time':round(t,3),'expected_active':expected,'detected_marker':detected})
        if k==1:
            original=frame(backdrop,5)
            image_error=float(np.abs(np.asarray(im,dtype=np.int16)[:,1070:]-np.asarray(original,dtype=np.int16)[:,1070:]).mean())
            assert image_error<8,(name,image_error)
            im.thumbnail((640,360));x=(i-1)%2*640;y=(i-1)//2*380;grid.paste(im,(x,y));d.text((x+8,y+361),f'{name} — {len(lines)} vocal-aligned lyric lines',fill='white')
    qa.append({'track':name,'file':path.name,'duration_seconds':float(audio['duration']),'video_duration':float(video['duration']),'resolution':'1920x1080','fps':24,'audio_packet_hash_exact':True,'audio_sha256':audio_hash(path),'master_file_sha256':source_checksum,'lyric_lines':len(lines),'marker_checks':checks,'right_art_mean_absolute_pixel_error':round(image_error,3),'status':'technical QA passed; full listening review pending'})
    print(name,'passed: audio unchanged, artwork retained, 5 marker checks',flush=True)
grid.save(a.output/'YAADNAMA_V3_Review_Sheet.jpg',quality=93)
(a.output/'YAADNAMA_V3_Technical_QA.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
