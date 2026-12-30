import re,json,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder
S=__import__('os').environ['NFW_DIR']+'/'
SC=json.load(open(S+'work/scripts.json'))
k=Kokoro(S+'models/kokoro-v1.0.onnx',S+'models/voices-v1.0.bin')
SR=44100
def align(a24,words):
    a=resample_poly(a24,2,3); pcm=(np.clip(a/np.abs(a).max()*.8,-1,1)*32767).astype(np.int16).tobytes()
    d=Decoder(samprate=16000,loglevel='FATAL')
    for w,ph in EXTRA.items():
        if d.lookup_word(w) is None: d.add_word(w,ph,True)
    miss=[w for w in words if d.lookup_word(w) is None]
    if miss: print('MISSING',miss); return None
    d.set_align_text(' '.join(words)); d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
    return [(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0]not in'<[(']
EXTRA={'iphone':'AY F OW N',"you'd":'Y UW D'}
only=sys.argv[1:]
for name,(body,first) in SC.items():
    if only and name not in only: continue
    text=body+' '+first
    a,sr=k.create(text,voice='am_michael',speed=1.15,lang='en-us')
    clean=lambda t:re.sub(r"\([^)]*\)",'',t)
    W=[w.strip("'") for w in re.sub(r"[^a-z' ]",' ',text.lower().replace('-',' ')).split()]
    nb=len(re.sub(r"[^a-z' ]",' ',body.lower().replace('-',' ')).split())
    seg=align(a,W)
    if seg is None: continue
    if len(seg)!=len(W): print(name,'ALIGN MISMATCH',len(seg),len(W)); 
    env=np.array([np.sqrt(np.mean(a[i:i+240]**2)) for i in range(0,len(a)-240,240)]) # 10ms
    th=env.max()*.02; q=env<th
    # silent runs
    runs=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            runs.append((i/100,j/100)); i=j
        else:i+=1
    cut=seg[nb][1]
    # snap the cut to the silence run nearest
    cand=[r for r in runs if r[1]-r[0]>=.03 and (abs(r[1]-cut)<.12 or r[0]<=cut<=r[1])]
    print(name,'cut',cut,'runs near',cand)
    if not cand:
        i0=int((cut-.08)*100);i1=int((cut+.05)*100);b=(i0+int(np.argmin(env[i0:i1])))/100;cand=[(b,b+.01)];print('min-energy cut',b)
    r=min(cand,key=lambda r:abs(r[1]-cut)) if cand else (cut,cut)
    end=min(r[0]+.02,r[1])
    st=next(r for r in runs)[1] if runs and runs[0][0]==0 else 0
    keep=[];pos=max(0,st-.02)
    for s,e in runs:
        if s<=pos or e>=end: continue
        L=e-s; 
        if L>.16:
            m=.15; keep.append((pos,s+m/2)); pos=e-m/2
    keep.append((pos,end))
    out=[];mp=[];t=0
    for s,e in keep:
        c=a[int(s*sr):int(e*sr)].copy(); n=min(72,len(c)//2); c[:n]*=np.linspace(0,1,n); c[-n:]*=np.linspace(1,0,n)
        out.append(c); mp.append((s,e,t)); t+=len(c)/sr
    def m(x):
        for s,e,t0 in mp:
            if x<s: return t0
            if x<=e: return t0+x-s
        return t
    out.append(np.zeros(int(.1*sr))); y=np.concatenate(out)
    y=resample_poly(y,147,80)
    sf.write(S+f'work/{name}_v.wav',y,SR)
    ws=[(w,round(m(s),2),round(m(e),2)) for w,s,e in seg[:nb]]
    json.dump({'dur':len(y)/SR,'words':ws},open(S+f'work/{name}.json','w'))
    print(name,'words',nb,'dur',round(len(y)/SR,2)); print(' '.join(f'{w}@{s}' for w,s,e in ws))
