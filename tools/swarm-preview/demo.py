from PIL import Image,ImageDraw,ImageFont
import subprocess,math,random,wave,struct,pathlib
ROOT=pathlib.Path(__file__).parent
W,H=720,1280
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
reg='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def f(s,bold=True):return ImageFont.truetype(font if bold else reg,s)
def frame(t):
 s=min(3,int(t//3)); p=(t%3)/3; ease=1-(1-min(1,p*3))**3
 palettes=[('#e8e6dd','#23282c','#c09a60'),('#24292c','#eee4d3','#dabb79'),('#e2b875','#262c30','#fbf1da'),('#252a2d','#f1ede2','#e0ad5f')]
 bg,fg,a=palettes[s];im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 d.text((45,43),'FORM / STUDY',font=f(24),fill=fg);d.text((545,43),f'0{s+1} / 04',font=f(23,False),fill=fg)
 d.line((45,92,675,92),fill=fg,width=2);y=int(230+70*(1-ease))
 if s==0:
  for i in range(8):
   x=86+i*76; r=22+16*math.sin(i*.65+p*3);d.ellipse((x-r,650-r,x+r,650+r),fill=a)
  d.text((45,y),'FORM',fill=fg,font=f(133));d.text((45,y+143),'STUDY',fill=fg,font=f(118));d.text((48,830),'An experiment in motion',fill=fg,font=f(29,False))
 elif s==1:
  for i in range(7):
   h=44+i*53; x=54+i*89; d.rounded_rectangle((x,930-h*ease,x+64,930),radius=4,fill=a if i%2 else fg)
  d.text((45,y),'Structure',font=f(103),fill=fg);d.text((49,390),'One shape, many possibilities',font=f(27,False),fill=fg)
 elif s==2:
  for i in range(4):
   for j in range(4):
    x=110+i*164;y2=550+j*143; r=25+32*(.5+.5*math.sin(t*2+i+j));d.ellipse((x-r,y2-r,x+r,y2+r),fill=fg if (i+j)%2 else a)
  d.text((45,y),'Rhythm',font=f(117),fill=fg);d.text((49,390),'Order in movement',font=f(28,False),fill=fg)
 else:
  d.rectangle((44,220,675,950),outline=a,width=3);d.text((75,y+105),'Made',font=f(122),fill=fg);d.text((75,y+235),'to move.',font=f(97),fill=fg);d.line((80,800,80+int(505*ease),800),fill=a,width=10)
 d.line((45,1120,675,1120),fill=fg,width=2);d.text((45,1150),'DESIGN IN MOTION',font=f(22),fill=fg);d.text((45,1192),'ORIGINAL PROCEDURAL STUDY',font=f(17,False),fill=fg)
 return im
def main():
 tmp=ROOT/'demo-silent.mp4';cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-preset','fast','-crf','23',str(tmp)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(288):proc.stdin.write(frame(i/24).tobytes())
 proc.stdin.close();assert proc.wait()==0
 # Non-musical original edit clicks: short filtered noise bursts, no melodies.
 rng=random.Random(93); path=ROOT/'clicks.wav'
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,24000,0,'NONE','not compressed')); b=bytearray();last=0
  for n in range(12*24000):
   t=n/24000;phase=t%3; env=math.exp(-phase*55) if phase<.14 else 0;v=rng.uniform(-1,1);last=.65*last+.35*v;b.extend(struct.pack('<h',int(last*15000*env)))
  w.writeframes(b)
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(tmp),'-i',str(path),'-c:v','copy','-c:a','aac','-shortest',str(ROOT/'demo.mp4')],check=True)
 tmp.unlink();path.unlink()
if __name__=='__main__':main()
