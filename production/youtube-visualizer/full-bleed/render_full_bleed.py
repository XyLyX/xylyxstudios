"""Full-bleed thumbnail visualizer: right-hand original artwork, left-hand integrated lyric overlay."""
import argparse, json, math, subprocess, bisect
from functools import lru_cache
from pathlib import Path
from io import BytesIO
import numpy as np
from scipy.signal import stft
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageColor

W,H,FPS=1920,1080,24
def secstr(s):
    s=int(s);return f'{s//60}:{s%60:02d}'
@lru_cache(maxsize=64)
def font(path,size):return ImageFont.truetype(str(path),size)
def active_at(lines,t):
    i=bisect.bisect_right([l['start'] for l in lines],t)-1
    return max(0,i), i>=0 and t<lines[i]['end']
def main():
    p=argparse.ArgumentParser()
    p.add_argument('manifest',type=Path);p.add_argument('master',type=Path);p.add_argument('backdrop',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--offset',type=float,default=9);p.add_argument('--duration',type=float,default=42)
    p.add_argument('--full',action='store_true');p.add_argument('--threads',type=int,default=2)
    p.add_argument('--preview',type=Path);p.add_argument('--preview-only',action='store_true')
    p.add_argument('--font-root',type=Path,default=Path('/usr/share/fonts/truetype'))
    a=p.parse_args();m=json.loads(a.manifest.read_text());lines=m['lyrics'];last=0
    if a.full:a.offset=0;a.duration=m['master_duration']
    for l in lines:
        assert last<=l['start']<l['end']<=m['master_duration'];last=l['end']
    f=a.font_root;sans=lambda n:font(f/'artifacts/montserrat/Montserrat_400Regular.ttf',n)
    bold=lambda n:font(f/'artifacts/montserrat/Montserrat_700Bold.ttf',n)
    serif=lambda n:font(f/'artifacts/playfair-display/PlayfairDisplay_400Regular.ttf',n)
    hindi=lambda n,b=False:font(f/('noto/NotoSansDevanagari-Bold.ttf' if b else 'noto/NotoSansDevanagari-Regular.ttf'),n)
    pal=m['palette'];gold=pal['gold'];ivory=pal['ivory'];muted=pal['muted'];dim=pal['dim'];rule=pal['rule']
    # Preserve the existing thumbnail composition right of x=1060. No image regeneration.
    if a.backdrop.suffix.lower() in ('.mp4','.mov'):
        data=subprocess.check_output(['ffmpeg','-v','error','-ss','5','-i',str(a.backdrop),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
        img=Image.open(BytesIO(data)).convert('RGB')
    else:img=Image.open(a.backdrop).convert('RGB')
    img=ImageOps.fit(img,(W,H),method=Image.Resampling.LANCZOS)
    art=np.asarray(img,dtype=np.float32)
    # The old baked lettering lies wholly in the opaque matte. Fade seamlessly into the photograph.
    yy,xx=np.mgrid[:H,:W];v=np.clip((xx-610)/460,0,1);v=v*v*(3-2*v)
    # base is purposefully dark, with a subtle warm gradient to avoid a flat black panel.
    b=np.array([13,10,8]);warm=np.array([29,21,14]);g=np.exp(-(((xx-420)/870)**2+((yy-490)/860)**2))*0.55
    matte=b+g[:,:,None]*(warm-b)
    base=Image.fromarray(np.uint8(art*v[:,:,None]+matte*(1-v[:,:,None])),'RGB')
    d=ImageDraw.Draw(base)
    x=96;right=915
    d.text((x,72),m['collection'],font=sans(27),fill=gold)
    title=serif(104)
    while d.textlength(m['title'],font=title)>right-x:title=serif(title.size-2)
    d.text((x-5,111),m['title'],font=title,fill=ivory)
    d.text((x,253),m['native_title'],font=hindi(40),fill=gold)
    d.text((x,324),m['track'],font=sans(23),fill=muted)
    def fit(txt,nom,face,maxwidth,minimum=18):
        fo=face(nom)
        while d.textlength(txt,font=fo)>maxwidth and fo.size>minimum:fo=face(fo.size-1)
        return fo
    d.text((x,371),m['description'],font=fit(m['description'],24,sans,right-x),fill=ivory)
    d.text((x,410),m['music_highlights'],font=fit(m['music_highlights'],22,sans,right-x),fill=gold)
    d.line((x,463,right,463),fill=rule,width=1)
    d.text((x,480),'LYRICS',font=bold(20),fill=gold)
    d.line((x,786,right,786),fill=rule,width=1)
    d.text((x,813),'AUDIO SPECTRUM',font=bold(17),fill=muted)
    # Small left-only footer ensures the right-hand artwork remains unobstructed.
    d.text((x,1005),'XYLYX STUDIOS',font=bold(23),fill=ivory)
    d.text((right,1005),'hummm.xylyxstudios.com',font=sans(18),fill=muted,anchor='ra')
    d.rounded_rectangle((x,958,right,963),3,fill=rule)
    d.text((right,971),secstr(m['master_duration']),font=sans(19),fill=muted,anchor='ra')
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(a.offset),'-i',str(a.master),'-t',str(a.duration),'-vn','-ac','1','-ar','16000','-f','f32le','-'])
    audio=np.frombuffer(raw,dtype='<f4')
    freq,ts,spec=stft(audio,16000,nperseg=1024,noverlap=768)
    centers=np.geomspace(45,7500,64);amp=np.array([np.interp(centers,freq,abs(spec[:,j])) for j in range(spec.shape[1])]).T
    amp=np.clip((amp/np.maximum(np.percentile(amp,95,axis=1)[:,None],.0001))**.65,0,1.3)
    @lru_cache(maxsize=40)
    def panel(idx,on):
        im=base.copy();dd=ImageDraw.Draw(im)
        for rel,y in [(-1,557),(0,645),(1,727)]:
            j=idx+rel
            if not 0<=j<len(lines):continue
            lit=on and rel==0;size=46 if rel==0 else 33
            fo=hindi(size,lit)
            while dd.textlength(lines[j]['text'],font=fo)>right-x-30:fo=hindi(fo.size-1,lit)
            dd.text((x+25,y),lines[j]['text'],font=fo,fill=ivory if lit else dim,anchor='lm')
            if lit:dd.rounded_rectangle((x,y-35,x+5,y+35),3,fill=gold)
        return im.crop((x-2,530,right+2,777))
    def frame(t):
        im=base.copy();master_t=a.offset+t;idx,on=active_at(lines,master_t)
        im.paste(panel(idx,on),(x-2,530));dd=ImageDraw.Draw(im)
        j=min(len(ts)-1,int(round(t*16000/256)));b=amp[:,j]
        for k,val in enumerate(b):
            px=x+5+k*(right-x-10)/63;ht=2+min(1.25,float(val))*31
            dd.rounded_rectangle((px-2.5,888-ht,px+2.5,888+ht),2,fill=gold)
        px=x+(right-x)*min(1,master_t/m['master_duration'])
        dd.rounded_rectangle((x,958,px,963),3,fill=gold);dd.ellipse((px-4,956,px+4,965),fill=ivory)
        dd.text((x,971),secstr(master_t),font=sans(19),fill=ivory)
        return im
    if a.preview:frame(min(13,a.duration-.1)).save(a.preview)
    if a.preview_only:return
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(a.offset),'-i',str(a.master),'-t',str(a.duration),'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-threads',str(a.threads),'-pix_fmt','yuv420p',*(['-c:a','copy'] if a.full else ['-c:a','aac','-b:a','256k']),'-movflags','+faststart',str(a.output)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(math.ceil(a.duration*FPS)):proc.stdin.write(frame(i/FPS).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('Render failed')
if __name__=='__main__':main()
