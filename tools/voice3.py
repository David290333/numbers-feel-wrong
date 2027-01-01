"""Join one or more takes into a voice track with word times, capped pauses and a loop cut.
usage: voice3.py NAME CAP GAP SPEED   (reads work/parts.json: {NAME: [[wav, text], ...]}; in the LAST part text may hold '||': what follows is the repeated opening and is cut off)
Writes work/NAME_v.wav and work/NAME.json. CAP = longest pause inside a part, GAP = pause between parts."""
import re,json,sys,os,numpy as np,soundfile as sf,subprocess
from scipy.signal import resample_poly
from pocketsphinx import Decoder
S=os.environ['NFW_DIR']+'/';name=sys.argv[1];CAP,GAP,SPEED=map(float,sys.argv[2:5])
EXTRA={'facebook':'F EY S B UH K',"they're":'DH EH R',"it's":'IH T S',"you're":'Y UH R'}
sp=lambda x:[w.strip("'") for w in re.sub(r"[^a-z' ]",' ',x.lower().replace('-',' ')).split()]
sr=24000;out=[];ws=[];T=0
parts=json.load(open(S+'work/parts.json'))[name]
for k,(wav,txt) in enumerate(parts):
    last=k==len(parts)-1;body,_,first=txt.partition('||')
    raw=subprocess.run(['ffmpeg','-v','error','-i',S+'cb/'+wav,'-af',f'atempo={SPEED},highpass=f=60','-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,np.float32).copy();W=sp(body+' '+first);nb=len(sp(body))
    x=resample_poly(a,2,3);pcm=(x/np.abs(x).max()*.8*32767).astype(np.int16).tobytes()
    d=Decoder(samprate=16000,loglevel='FATAL')
    for w,p in EXTRA.items():
        if d.lookup_word(w) is None:d.add_word(w,p,True)
    miss=[w for w in W if d.lookup_word(w) is None];assert not miss,miss
    d.set_align_text(' '.join(W));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0] not in '<[('];assert len(seg)==len(W),(len(seg),len(W))
    h=sr//100;env=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]);q=env<env.max()*.025
    runs=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]:j+=1
        if q[i]:runs.append((i/100,j/100))
        i=j
    if first:
        cut=seg[nb][1];near=[r for r in runs if abs(r[1]-cut)<.15 or r[0]<=cut<=r[1]]
        if near:r=min(near,key=lambda r:0 if r[0]<=cut<=r[1] else abs(r[1]-cut));end=min(r[0]+.03,r[1])
        else:i0=int((cut-.08)*100);end=(i0+int(np.argmin(env[i0:i0+13])))/100;print('NO SILENCE AT LOOP CUT')
    else:end=runs[-1][0]+.03 if runs and runs[-1][1]*100>=len(q)-3 else len(a)/sr
    st=runs[0][1]-.02 if runs and runs[0][0]<.05 else 0
    keep=[];pos=max(0,st)
    for s,e in runs:
        if s<=pos or e>=end:continue
        if e-s>CAP:keep.append((pos,s+CAP/2));pos=e-CAP/2
    keep.append((pos,end));mp=[]
    for s,e in keep:
        c=a[int(s*sr):int(e*sr)].copy();n=72;c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);out.append(c);mp.append((s,e,T));T+=len(c)/sr
    def m(x):
        for s,e,t0 in mp:
            if x<s:return t0
            if x<=e:return t0+x-s
        return T
    ws+=[(w,round(m(s),2),round(m(e),2)) for w,s,e in seg[:nb]]
    g=.1 if last else GAP;out.append(np.zeros(int(g*sr)));T+=int(g*sr)/sr
y=resample_poly(np.concatenate(out),147,80);sf.write(S+f'work/{name}_v.wav',y,44100)
json.dump({'dur':len(y)/44100,'words':ws},open(S+f'work/{name}.json','w'))
print(name,'dur',round(len(y)/44100,2));print(' '.join(f'{w}@{s}' for w,s,e in ws))
