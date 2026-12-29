from PIL import Image, ImageDraw
from io import BytesIO
import glob,subprocess,os
from pathlib import Path
names=['Gharq','Raabta','Khalish','Justuju','Sukoon','Aks','Rind','Alvida']
y_offsets=[10,0,240,120,250,25,250,260]
for i,n in enumerate(names):
 if n=='Raabta':
  p=glob.glob('chat_files/*/*.mp4')[0]
  dat=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
  im=Image.open(BytesIO(dat)).convert('RGB').crop((73,166,971,671))
 else:
  p=glob.glob('work/release/*/Videos/*_'+n+'_*.mp4')[0]
  dat=subprocess.check_output(['ffmpeg','-v','error','-ss','5','-i',p,'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
  a=Image.open(BytesIO(dat)).convert('RGB');x=575;w=1920-x;h=round(w*9/16);y=y_offsets[i]
  im=a.crop((x,y,1920,y+h))
 im.save('work/art/'+n+'.jpg',quality=96)
grid=Image.new('RGB',(1280,4*360))
for i,n in enumerate(names):
 im=Image.open('work/art/'+n+'.jpg').resize((640,360));grid.paste(im,(i%2*640,i//2*360))
grid.save('work/art-contact.jpg')
