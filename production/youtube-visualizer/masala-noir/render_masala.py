"""Collection-adaptive 1080p lyric visualizer. Requires ffmpeg, NumPy, SciPy, Pillow with RAQM."""
import argparse, json, math, subprocess, bisect
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.signal import stft
from PIL import Image, ImageDraw, ImageFont, ImageOps
from io import BytesIO

W,H,FPS=1920,1080,24
def secstr(s):
    s=int(s); return f'{s//60}:{s%60:02d}'
@lru_cache(maxsize=128)
def font(path,size):
    return ImageFont.truetype(str(path),size)
def extract_art(reference):
    dat=subprocess.check_output(['ffmpeg','-v','error','-i',str(reference),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
    return Image.open(BytesIO(dat)).convert('RGB').crop((73,166,971,671))
def active_at(lines,t):
    i=bisect.bisect_right([l['start'] for l in lines],t)-1
    return (max(0,i), i>=0 and t<lines[i]['end'])
def validate(m):
    last=0
    for l in m['lyrics']:
        assert last<=l['start']<l['end']<=m['master_duration'],l
        last=l['end']
def main():
    p=argparse.ArgumentParser()
    p.add_argument('manifest',type=Path); p.add_argument('master',type=Path); p.add_argument('output',type=Path)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--reference',type=Path);g.add_argument('--artwork',type=Path)
    p.add_argument('--full',action='store_true');p.add_argument('--preview',type=Path)
    p.add_argument('--font-root',type=Path,default=Path('/usr/share/fonts/truetype'))
    args=p.parse_args();m=json.loads(args.manifest.read_text());validate(m)
    if args.full: raise ValueError('Full production requires complete, approved timing manifest for the final master.')
    offset=0 if args.full else m['pilot_offset'];duration=m['master_duration'] if args.full else m['pilot_duration'];palette=m['palette']
    f=args.font_root
    sans=lambda s:font(f/'artifacts/montserrat/Montserrat_400Regular.ttf',s)
    bold=lambda s:font(f/'artifacts/montserrat/Montserrat_700Bold.ttf',s)
    serif=lambda s:font(f/'artifacts/playfair-display/PlayfairDisplay_400Regular.ttf',s)
    hindi=lambda s,b=False:font(f/('noto/NotoSansDevanagari-Bold.ttf' if b else 'noto/NotoSansDevanagari-Regular.ttf'),s)
    gold=palette['gold']; ivory=palette['ivory']; muted=palette['muted']; dim=palette['dim']; rule=palette['rule']
    y,x=np.mgrid[:H,:W]; glow=np.exp(-(((x-750)/1000)**2+((y-360)/800)**2)*1.5)
    from PIL import ImageColor
    def spectral_color(j,v):
        a=np.array(ImageColor.getrgb(palette.get('spectrum_hot',gold))); b=np.array(ImageColor.getrgb(gold)); c=np.array(ImageColor.getrgb(palette.get('spectrum_cool',gold)))
        u=j/63
        val=a*(1-2*u)+b*2*u if u<.5 else b*(2-2*u)+c*(2*u-1)
        return tuple(np.uint8(np.clip(val,0,255)).tolist())
    base=np.array(ImageColor.getrgb(palette['base']));warm=np.array(ImageColor.getrgb(palette['warm']))
    bg=Image.fromarray(np.uint8(base+glow[:,:,None]*(warm-base)),'RGB')
    # Exact approved artwork from the prototype; alternatively use source artwork.
    art=extract_art(args.reference) if args.reference else Image.open(args.artwork).convert('RGB')
    art=ImageOps.fit(art,(898,505),method=Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(bg);d.rectangle((71,164,973,673),outline=rule,width=2);bg.paste(art,(73,166))
    d=ImageDraw.Draw(bg)
    d.text((72,40),'XYLYX STUDIOS',font=bold(29),fill=ivory)
    d.text((1848,32),'hummm',font=bold(43),fill=gold,anchor='ra')
    d.text((1848,87),'hummm.xylyxstudios.com',font=sans(22),fill=muted,anchor='ra')
    d.line((72,127,1848,127),fill=rule,width=1)
    d.text((1042,158),m['collection'],font=sans(27),fill=gold)
    d.text((1036,188),m['title'],font=serif(100),fill=ivory)
    d.text((1042,322),m['native_title'],font=hindi(48),fill=gold)
    d.text((1042,389),m['track'],font=sans(27),fill=muted)
    d.text((1042,438),m['description'],font=sans(24),fill=ivory)
    d.text((1042,476),m['music_highlights'],font=sans(22),fill=gold)
    d.line((1042,522,1848,522),fill=rule,width=1)
    d.text((1042,546),'LYRICS',font=bold(22),fill=gold)
    d.text((72,702),'AUDIO SPECTRUM',font=bold(24),fill=gold)
    d.line((72,943,1848,943),fill=rule,width=1)
    d.rounded_rectangle((72,981,1848,988),4,fill=rule)
    d.text((1848,1001),secstr(m['master_duration']),font=sans(27),fill=muted,anchor='ra')
    # Time-aligned audio spectrum computed from the actual master, not animation noise.
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(offset),'-i',str(args.master),'-t',str(duration),'-vn','-ac','1','-ar','16000','-f','f32le','-'])
    waveform=np.frombuffer(raw,dtype='<f4')
    freq,ts,spec=stft(waveform,16000,nperseg=1024,noverlap=768)
    # A low-to-high frequency display, 64 log-spaced interpolated FFT bins.
    centers=np.geomspace(45,7500,64)
    amp=np.array([np.interp(centers,freq,abs(spec[:,j])) for j in range(spec.shape[1])]).T
    normal=np.maximum(np.percentile(amp,95,axis=1),0.0001)
    amp=np.clip((amp/normal[:,None])**0.65,0,1.3)
    @lru_cache(maxsize=40)
    def lyric_panel(idx,on):
        # Render only changing lyric states once; use a compact 820×380 cached crop.
        im=bg.copy();d=ImageDraw.Draw(im)
        for rel,ypos in [(-1,606),(0,710),(1,815)]:
            j=idx+rel
            if not 0<=j<len(m['lyrics']): continue
            lit=on and rel==0
            face=hindi(43 if rel==0 else 32,lit)
            txt=m['lyrics'][j]['text']
            while d.textlength(txt,font=face)>775:face=hindi(face.size-1,lit)
            d.text((1066,ypos),txt,font=face,fill=ivory if lit else dim,anchor='lm')
            if lit:d.rounded_rectangle((1042,ypos-35,1047,ypos+35),3,fill=gold)
        return im.crop((1035,580,1850,902))
    def frame(t):
        im=bg.copy();master_t=offset+t
        idx,on=active_at(m['lyrics'],master_t)
        im.paste(lyric_panel(idx,on),(1035,580));d=ImageDraw.Draw(im)
        k=min(len(ts)-1,int(round(t*16000/256)))
        b=amp[:,k];cx,cy=153,839
        d.ellipse((cx-62,cy-62,cx+62,cy+62),outline=rule,width=1)
        d.ellipse((cx-80,cy-80,cx+80,cy+80),outline=rule,width=1)
        for j,v in enumerate(b):
            th=2*math.pi*j/len(b)-math.pi/2
            r=70+min(1.2,float(v))*20
            d.line((cx+70*math.cos(th),cy+70*math.sin(th),cx+r*math.cos(th),cy+r*math.sin(th)),fill=spectral_color(j,v),width=2)
        dot=8+int(min(1,float(np.mean(b)))*12)
        d.ellipse((cx-dot,cy-dot,cx+dot,cy+dot),fill=gold)
        for j,v in enumerate(b):
            px=275+j*10.9; ht=3+min(1.25,float(v))*63
            d.rounded_rectangle((px-3,838-ht,px+3,838+ht),3,fill=spectral_color(j,v))
        px=72+1776*min(1,master_t/m['master_duration'])
        d.rounded_rectangle((72,981,px,988),4,fill=gold);d.ellipse((px-6,978,px+6,991),fill=ivory)
        d.text((72,1001),secstr(master_t),font=sans(27),fill=ivory)
        return im
    if args.preview:frame(13).save(args.preview)
    # Keep the supplied master audio; no replacement, effects or normalization.
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(offset),'-i',str(args.master),'-t',str(duration),'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',str(args.output)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(math.ceil(duration*FPS)):
            proc.stdin.write(frame(i/FPS).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('Render failed')
if __name__=='__main__': main()
