import subprocess,glob,numpy as np,re
from PIL import Image
fs=sorted(glob.glob('../out/*.mp4'))
for k,f in enumerate(fs):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,480,270,3).astype(np.int16)
    df=np.array([np.abs(a[i+1]-a[i]).mean() for i in range(len(a)-1)]);still=0;mx=0;at=0
    for i,v in enumerate(df):
        still=still+1 if v<.12 else 0
        if still>mx:mx,at=still,i
    e=subprocess.run(['ffmpeg','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    i=re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1];pk=re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
    print(f[7:],len(a),'loopdiff mean',round(np.abs(a[0]-a[-1]).mean(),3),'max',np.abs(a[0]-a[-1]).max(),'longest still',round(mx/30,2),'@',round(at/30,1),'LUFS',i,'TP',pk,pr)
    n=len(a);im=Image.new('RGB',(270*12,480*2))
    for q in range(24):im.paste(Image.fromarray(a[min(n-1,round(q*(n-1)/23))].astype(np.uint8)),((q%12)*270,(q//12)*480))
    im.resize((2160,640)).save(f'fin{k}.png')
__import__('sys').exit()
ims=[Image.open(f'fin{k}.png') for k in range(len(fs))]
for h in(0,3):
    o=Image.new('RGB',(2160,1920));[o.paste(ims[h+j],(0,640*j)) for j in range(3)];o.save(f'F{h}.png')
