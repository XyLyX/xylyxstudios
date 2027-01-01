import json, pathlib as P, subprocess as sp, concurrent.futures, math, re, csv
from PIL import Image, ImageOps
R=P.Path('nye2027/final');O=P.Path('nye2027/promos');M=json.loads((R/'Source/manifest.json').read_text())
STARTS=[88.0,89.0,20.0,47.0,226.0,1009.0];D=24.0
FONT='/usr/share/fonts/truetype/artifacts/montserrat'
def tim(t):
 q=max(0,int(round(t*100)));return f'{q//360000}:{q//6000%60:02}:{q//100%60:02}.{q%100:02}'
def ac(hex):return '&H00'+''.join(reversed(re.findall('..',hex)))+'&'
def ev(a,b,x,y,size,txt,color,bold=1,align=8):
 txt=txt.replace('{','').replace('}','').replace('\\','').replace('\n',r'\N')
 return f'Dialogue: 0,{tim(a)},{tim(b)},Default,,0,0,0,,'+r'{\an'+str(align)+r'\pos('+str(x)+','+str(y)+r')\fs'+str(size)+r'\b'+str(bold)+r'\c'+ac(color)+'}'+txt
HEADER='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Montserrat,32,&H00FFFFFF,&H00FFFFFF,&H90000000,&HA0000000,0,0,0,0,100,100,0,0,1,2,1,8,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
def render(i):
 m=M[i]; st=STARTS[i]; end=st+D; p=m['palette'];n=m['id']+'_'+m['title'].replace(' ','_');art=R/'Artworks'/(n+'.png');name=n+'_Promo_24s'
 # Vertical crop of the approved artwork's subject: no new generated images or music.
 im=Image.open(art).convert('RGB');w,h=im.size;cw=int(h*9/16);right=min(w,int(w*.98));left=right-cw;im=im.crop((left,0,right,h));im=ImageOps.fit(im,(1120,1990));im.save(O/'Source'/(n+'_crop.jpg'),quality=95)
 title=m['title'];title=title.replace('Tonight We Come Alive','Tonight We\nCome Alive').replace('We Own The Night','We Own\nThe Night').replace('Beyond The Sky','Beyond\nThe Sky')
 lines=[ev(0,D,540,255,32,'M I D N I G H T   /   2 0 2 7',p[3]),ev(0,D,540,340,79,title,p[4]),ev(0,D,540,550 if '\n' in title else 465,35,m['subtitle'],p[3]),ev(0,D,540,1535,36,'FULL TRACK ON YOUTUBE',p[4]),ev(0,D,540,1610,28,'XYLYX STUDIOS  •  SONGWRITER: NAVVYN',p[4],0),ev(0,D,540,1660,26,'THE PARTY NEVER ENDS',p[3])]
 # Current vocals only; never display the following line early.
 for l in m['lyrics']:
  for a,b in l['intervals']:
   a=max(a,st)-st;b=min(b,end)-st
   if b>a:lines.append(ev(a,b,540,1410, min(53, max(30,int(53*28/max(len(l['text']),1)))),l['text'],p[4]))
 if i==5:
  for sec in m['mix_sections']:
   a=max(st,sec['start'])-st;b=min(end,sec['end'])-st
   if a<b:lines.append(ev(a,b,540,600,33,'NOW PLAYING: '+sec['title'],p[3]))
 ass=O/'Source'/(n+'.ass');ass.write_text(HEADER+'\n'.join(lines))
 # Audio-reactive spectrum; preserve source excerpt timing; use stereo AAC for delivery.
 vf=f"[0:v]scale=1120:1990,loop=loop=-1:size=1:start=0,settb=expr=1/30,setpts=N,crop=1080:1920:x='20+17*sin(t/7)':y='35+30*sin(t/9)',setsar=1,format=yuv420p[art];[2:v]format=rgba[matte];[art][matte]overlay=0:0[bg];[1:a]aformat=channel_layouts=mono,showfreqs=s=920x105:mode=bar:fscale=log:ascale=log:colors=0x{p[3]}:r=30,format=rgba[sp];[bg][sp]overlay=80:1725:shortest=1,ass={ass}:fontsdir={FONT}[v]"
 src=P.Path(m['source']);out=O/'Videos'/(name+'.mp4')
 cmd=['ffmpeg','-nostdin','-y','-v','error','-filter_complex_threads','1','-framerate','30','-i',str(O/'Source'/(n+'_crop.jpg')),'-ss',str(st),'-t',str(D),'-i',str(src),'-framerate','30','-i',str(O/'Source/gradient.png'),'-filter_complex',vf,'-map','[v]','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','23','-threads','2','-pix_fmt','yuv420p','-r','30','-fps_mode','cfr','-c:a','aac','-b:a','192k','-ar','48000','-t',str(D),'-movflags','+faststart',str(out)]
 sp.run(cmd,check=True)
 sp.run(['ffmpeg','-v','error','-ss','5','-i',str(out),'-frames:v','1','-vf','scale=360:640','-y',str(O/'QA'/(name+'.jpg'))],check=True)
 print('DONE',out,flush=True)
 return {'file':out.name,'start_s':st,'duration_s':D,'title':m['title'],'source':m['source'],'palette':p}
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:res=list(e.map(render,range(6)))
 (O/'Source/manifest.json').write_text(json.dumps(res,indent=2))
