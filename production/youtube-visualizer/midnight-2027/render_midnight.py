"""MIDNIGHT 2027 adaptation of recovered XYLYX full-bleed renderer.
Requires ffmpeg, numpy, scipy, PIL. Run from project workspace.
"""
import sys, json, math, subprocess as sp, pathlib as P, concurrent.futures, re, bisect, shutil
import numpy as np
from scipy.signal import stft
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageColor
ROOT=P.Path('nye2027/final'); SRC=P.Path('nye2027/source/NYE2027')
F=ROOT/'Source'; W,H,FPS=1920,1080,30
TRACKS=[
('01','Tonight We Come Alive','Midnight Explosion Mix',['100B20','7028E4','B66CFF','FFC857','FFF0C2'],'A midnight celebration of being alive together.','Festival-club build • driving dance pulse • celebratory vocal hook'),
('02','We Own The Night','After Midnight Club Mix',['050D20','123B9E','0066FF','00D9FF','C2F5FF'],'Keep moving long after the clock strikes midnight.','After-hours groove • bass-driven momentum • anthem hook'),
('03','Beyond The Sky','Club Trance Fusion',['170B29','6418A8','AD38F5','F42FAE','FFC4F0'],'A night of escape, connection and euphoric release.','Trance-inspired lift • electronic dance pulse • soaring hook'),
('04','Lose Control','Underground Club Mix',['100607','530C17','C41230','FF451C','FFAA55'],' surrender to the rhythm of the underground.'.strip().capitalize(),'Underground club pulse • insistent rhythm • chant-like hook'),
('05','Never Stop','The Grand Finale Mix',['061912','007A54','00E59B','EAB94F','FFF1C5'],'One last drop, one more dance, no goodbyes.','Finale energy • club groove • repeated vocal hook'),
('06','MIDNIGHT 2027','Non-Stop Club Mix',['090913','7028E4','00D9FF','FFC857','FFF0C2'],'Five originals. One continuous journey through the night.','Beat-matched club journey • five distinct moods')]
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(p)]))
def name(t):return t[0]+'_'+t[1].replace(' ','_')
def source(t):return P.Path('upload/MIDNIGHT 2027 - Non-Stop Club Mix(1).mp3') if t[0]=='06' else SRC/f'{t[1]} — {t[2]}.mp4'
def duration(t):
 a=next(x for x in probe(source(t))['streams'] if x['codec_type']=='audio')
 return float(a['duration'])
def rgb(s):return tuple(bytes.fromhex(s))
def acol(s):return '&H00'+''.join(reversed(re.findall('..',s)))+'&'
def ass_time(t):
 q=max(0,int(round(t*100)));return f'{q//360000}:{q//6000%60:02}:{q//100%60:02}.{q%100:02}'
def ass_escape(t):return t.replace('\\','').replace('{','').replace('}','').replace('\n',r'\N')
def lyric_lines(words):
 rows=[]; texts=[]; times=[]
 def flush():
  if texts and times:
   txt=''.join(texts).strip()
   if txt:
    intervals=[]
    for a,b in times:
     if intervals and a-intervals[-1][1]<.65:intervals[-1][1]=b
     else:intervals.append([a,b])
    rows.append({'text':txt,'start':times[0][0],'end':times[-1][1],'intervals':intervals})
  texts.clear();times.clear()
 for w in words:
  for i,p in enumerate(w['word'].split('\n')):
   if i:flush()
   if p:
    texts.append(p)
    if p.strip() and w['success']:times.append((w['start_s'],w['end_s']))
 flush()
 return rows
def prepare():
 align=json.loads((F/'alignment.json').read_text())
 mm=json.loads((ROOT/'QA/mix_matches.json').read_text())
 maps=[]
 for rows in mm:
  score,mt,ratio,st=np.array(rows).T
  a,b=np.polyfit(st,mt,1);maps.append({'offset':float(b),'scale':float(a),'mean_match':float(score.mean())})
 starts=[0]+[m['offset'] for m in maps[1:]]
 manifest=[]
 for i,t in enumerate(TRACKS):
  d=duration(t); lines=lyric_lines(align[i]['words']) if i<5 else []
  manifest.append({'id':t[0],'title':t[1],'subtitle':t[2],'palette':t[3],'duration':d,'source':str(source(t)),'description':t[4],'highlights':t[5],'lyrics':lines})
 manifest[-1]['mix_sections']=[dict(m,start=starts[i],end=starts[i+1] if i<4 else manifest[-1]['duration'],title=TRACKS[i][1]) for i,m in enumerate(maps)]
 for i,m in enumerate(maps):
  for line in manifest[i]['lyrics']:
   for a,b in line['intervals']:
    s=max(starts[i],m['offset']+a*m['scale']);e=min(starts[i+1] if i<4 else manifest[-1]['duration'], m['offset']+b*m['scale'])
    if e>s:manifest[-1]['lyrics'].append({'text':line['text'],'start':s,'end':e,'intervals':[[s,e]],'track':i})
 # Resolve overlapping model word spans at each newly sung line's onset.
 for track in manifest:
  rows=sorted([(a,b,l) for l in track['lyrics'] for a,b in l['intervals']],key=lambda r:(r[0],r[1]))
  for l in track['lyrics']:l['intervals']=[]
  for k,(a,b,l) in enumerate(rows):
   if k+1<len(rows):b=min(b,rows[k+1][0])
   if b-a>=.035:l['intervals'].append([a,b])
  for l in track['lyrics']:
   if l['intervals']:l['start']=l['intervals'][0][0];l['end']=l['intervals'][-1][1]
  track['lyrics']=[l for l in track['lyrics'] if l['intervals']]
 (F/'manifest.json').write_text(json.dumps(manifest,indent=2));return manifest
def events(m):
 d=m['duration']; pal=m['palette']; events=[]
 def add(a,b,x,y,sz,txt,hex,bold=0,align=7,layer=0):
  if b<=a:return
  tags=r'{\an'+str(align)+r'\pos('+str(x)+','+str(y)+r')\fs'+str(sz)+r'\b'+str(bold)+r'\c'+acol(hex)+'}'
  events.append(f'Dialogue: {layer},{ass_time(a)},{ass_time(b)},Default,,0,0,0,,{tags}{ass_escape(txt)}')
 # static typography; wrap title for 50% left artwork.
 title=m['title']; words=title.split()
 if len(title)>19:
  if title.startswith('Tonight'):title='Tonight We\nCome Alive'
  elif title.startswith('We Own'):title='We Own\nThe Night'
 title_y=170
 add(0,d,93,75,28,'M I D N I G H T   /   2 0 2 7',pal[3],1)
 add(0,d,88,title_y,82,title,pal[4],1)
 sub_y=350 if '\n' in title else 290
 add(0,d,95,sub_y,36,m['subtitle'],pal[3],1)
 add(0,d,95,sub_y+72,30,m['description'],pal[4])
 add(0,d,95,sub_y+112,25,m['highlights'],pal[3])
 add(0,d,95,550,19,'L Y R I C S',pal[3],1)
 add(0,d,95,1001,23,'Songwriter: Navvyn  |  XYLYX Studios',pal[4],1)
 add(0,d,1820,1001,23,'THE PARTY NEVER ENDS',pal[4],1,9)
 if m['id']=='06':
  for r in m['mix_sections']:
   i=m['mix_sections'].index(r); add(r['start'],r['end'],95,440,32,f'NOW PLAYING  /  {i+1:02}   {r["title"]}',TRACKS[i][3][3],1)
 for l in m['lyrics']:
  palette=TRACKS[l['track']][3] if 'track' in l else pal
  txt=l['text']; sz=44
  if len(txt)>33: sz=max(28,int(44*33/len(txt)))
  for a,b in l['intervals']:
   add(a,b,115,645,sz,txt,palette[4],1,7,1)
 # No inactive upcoming lyrics: unsung lines cannot highlight.
 header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Montserrat,32,&H00FFFFFF,&H00FFFFFF,&H50000000,&H50000000,0,0,0,0,100,100,0,0,1,1,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
 (F/(m['id']+'.ass')).write_text(header+'\n'.join(events))
def thumbnail(m):
 t=TRACKS[int(m['id'])-1]; art=ROOT/'Artworks'/f'{name(t)}.png'
 im=ImageOps.fit(Image.open(art).convert('RGB'),(1280,720));d=ImageDraw.Draw(im)
 path='/usr/share/fonts/truetype/artifacts/montserrat/'
 def f(s,b=0):return ImageFont.truetype(path+('Montserrat_700Bold.ttf' if b else 'Montserrat_400Regular.ttf'),s)
 p=m['palette']; x=58; d.text((x,62),'MIDNIGHT 2027',font=f(28,1),fill='#'+p[3])
 title=m['title']
 if len(title)>17:
  k=len(title.split())//2;title=' '.join(title.split()[:k])+'\n'+' '.join(title.split()[k:])
 size=70
 while max(d.textlength(z,font=f(size,1)) for z in title.split('\n'))>660:size-=1
 d.multiline_text((x,190),title,font=f(size,1),fill='#'+p[4],spacing=2,stroke_width=1,stroke_fill='#'+p[0])
 y=190+len(title.split('\n'))*(size+15)+26
 d.text((x,y),m['subtitle'],font=f(29,1),fill='#'+p[3])
 d.text((x,641),'XYLYX STUDIOS',font=f(25,1),fill='#'+p[4])
 im.save(ROOT/'Thumbnails'/(name(t)+'.jpg'),quality=95,subsampling=0)
def render(m):
 i=int(m['id'])-1;t=TRACKS[i]; base=ROOT/'Artworks'/f'{name(t)}.png';out=ROOT/'Visualizers'/(name(t)+'.mp4')
 if not base.exists():raise FileNotFoundError(base)
 events(m);thumbnail(m)
 src=source(t);d=m['duration'];frames=math.ceil(d*FPS)
 audio=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(src),'-vn','-ac','1','-ar','8000','-f','f32le','-']),dtype='<f4')
 freq,ts,spec=stft(audio,8000,nperseg=512,noverlap=256)
 centers=np.geomspace(52,3800,80)
 mag=np.abs(spec);del spec
 amp=np.array([mag[np.argmin(abs(freq-c))] for c in centers])
 amp=np.clip((amp/np.maximum(np.percentile(amp,97,axis=1)[:,None],.001))**.7,0,1.1)
 # Dynamic overlay in a 480x270 RGBA plane, 30fps, then bicubic upscale.
 # Audio-derived spectrum and subtle bass-linked beams; moving particles. Overall progress.
 pal=m['palette']; mix=m.get('mix_sections',[]); starts=[x['start'] for x in mix]
 f=F/(m['id']+'.ass'); fontdir='/usr/share/fonts/truetype/artifacts/montserrat'
 filt=f"[0:v]scale=1984:1116:flags=bilinear,loop=loop=-1:size=1:start=0,setpts=N/{FPS}/TB,crop=1920:1080:x='32+28*sin(t/19)':y='18+14*sin(t/31)',setsar=1,format=yuv420p[art];[1:v]scale=1920:1080:flags=bilinear,format=yuva420p[fx];[art][fx]overlay=0:0:shortest=1,ass={f}:fontsdir={fontdir}[v]"
 cmd=['ffmpeg','-y','-nostdin','-v','error','-filter_complex_threads','1','-framerate','30','-i',str(base),'-f','rawvideo','-pix_fmt','rgba','-s','480x270','-r','30','-i','-','-i',str(src),'-filter_complex',filt,'-map','[v]','-map','2:a:0','-c:v','libx264','-preset','ultrafast','-crf','23','-threads','2','-pix_fmt','yuv420p','-c:a',('copy' if i<5 else 'aac'),*(['-b:a','320k','-ar','48000'] if i==5 else []),'-t',str(d),'-movflags','+faststart',str(out)]
 rng=np.random.default_rng(2027+i);particles=rng.uniform([248,10,0.5,0.5],[480,205,3,1.7],(23,4))
 print('START',m['title'],d,flush=True)
 with open(ROOT/'QA'/(m['id']+'.log'),'w') as log,sp.Popen(cmd,stdin=sp.PIPE,stderr=log) as proc:
  for k in range(frames):
   tm=k/FPS;j=min(amp.shape[1]-1,round(tm*8000/256));v=amp[:,j];pulse=float(np.mean(v[:9]))
   p=pal
   if mix:
    ix=max(0,bisect.bisect_right(starts,tm)-1);p=TRACKS[ix][3]; fade=min(1,max(0,(tm-starts[ix])/3))
    if ix and fade<1:p=[''.join('%02x'%round(a*(1-fade)+b*fade) for a,b in zip(rgb(x),rgb(y))) for x,y in zip(TRACKS[ix-1][3],p)]
   c=rgb(p[3]);c2=rgb(p[2]);im=Image.new('RGBA',(480,270));dd=ImageDraw.Draw(im)
   # Dark transparent footer and quiet foreground light beams.
   dd.rectangle((0,222,479,269),fill=(8,8,15,210))
   for n in range(3):
    xx=305+36*n+22*math.sin(tm*.09+n); 
    dd.line((xx,0,445-25*n,182),fill=(*c2,round(10+18*pulse)),width=1)
   for x,y,s,vel in particles:
    py=(y-tm*vel)%212;px=x+4*math.sin(tm*.18+y);dd.ellipse((px,py,px+s/2,py+s/2),fill=(*c,40+int(26*pulse)))
   for q,value in enumerate(v):
    x=24+q*5.4;hh=1+int(min(1,value)*19)
    color=tuple(round(a+(b-a)*q/79) for a,b in zip(c2,c))
    dd.rounded_rectangle((x,242-hh,x+2.8,241),radius=1,fill=(*color,245))
   dd.rectangle((24,248,455,249),fill=(*c,65)); x=24+431*tm/d;dd.rectangle((24,248,x,249),fill=(*c,255));dd.ellipse((x-1.5,247,x+1.5,250),fill=(*rgb(p[4]),255))
   proc.stdin.write(im.tobytes())
   if k%3000==0:print(m['id'],round(tm),flush=True)
  proc.stdin.close();rc=proc.wait()
  if rc:raise RuntimeError((m['id'],rc))
 print('DONE',m['title'],out.stat().st_size,flush=True)
if __name__=='__main__':
 m=prepare()
 if len(sys.argv)>1 and sys.argv[1]=='prepare':sys.exit()
 chosen=[a for a in m if len(sys.argv)==1 or a['id'] in sys.argv[1:]]
 chosen.sort(key=lambda a:a['id']!='06')
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(render,chosen))
