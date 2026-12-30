import re,json,sys,numpy as np,soundfile as sf,subprocess,shutil
from scipy.signal import resample_poly
from pocketsphinx import Decoder
S=__import__('os').environ['NFW_DIR']+'/'
SC=json.load(open(S+'work/scripts.json'));CAP=.24
name,wav,speed=sys.argv[1],sys.argv[2],float(sys.argv[3])
t='/tmp/v_%s.wav'%name;subprocess.run(['ffmpeg','-v','error','-y','-i',S+'cb/'+wav,'-af',f'atempo={speed},highpass=f=60','-ar','24000','-ac','1',t],check=True)
a,sr=sf.read(t);body,first=SC[name]
sp=lambda x:[w.strip("'") for w in re.sub(r"[^a-z' ]",' ',x.lower().replace('-',' ')).split()]
W=sp(body+' '+first);nb=len(sp(body))
x=resample_poly(a,2,3);pcm=(x/np.abs(x).max()*.8*32767).astype(np.int16).tobytes()
d=Decoder(samprate=16000,loglevel='FATAL');d.set_align_text(' '.join(W));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0] not in '<[(']
assert len(seg)==len(W),(len(seg),len(W))
h=240;env=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]);q=env<env.max()*.025
runs=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    if q[i]:runs.append((i/100,j/100))
    i=j
cut=seg[nb][1];near=[r for r in runs if abs(r[1]-cut)<.12 or r[0]<=cut<=r[1]]
if near:r=min(near,key=lambda r:0 if r[0]<=cut<=r[1] else abs(r[1]-cut));end=min(r[0]+.03,r[1])
else:i0=int((cut-.08)*100);end=(i0+int(np.argmin(env[i0:i0+13])))/100
st=runs[0][1]-.02 if runs and runs[0][0]<.05 else 0
keep=[];pos=max(0,st)
for s,e in runs:
    if s<=pos or e>=end:continue
    if e-s>CAP:keep.append((pos,s+CAP/2));pos=e-CAP/2
keep.append((pos,end));out=[];mp=[];T=0
for s,e in keep:
    c=a[int(s*sr):int(e*sr)].copy();n=72;c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);out.append(c);mp.append((s,e,T));T+=len(c)/sr
def m(x):
    for s,e,t0 in mp:
        if x<s:return t0
        if x<=e:return t0+x-s
    return T
out.append(np.zeros(int(.1*sr)));y=resample_poly(np.concatenate(out),147,80)
sf.write(S+f'work/{name}n_v.wav',y,44100)
ws=[(w,round(m(s),2),round(m(e),2)) for w,s,e in seg[:nb]];json.dump({'dur':len(y)/44100,'words':ws},open(S+f'work/{name}n.json','w'))
print(name,'dur',round(len(y)/44100,2),'cut',cut,near,'end',end);print(' '.join(f'{w}@{s}' for w,s,e in ws))
