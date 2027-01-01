import sys,subprocess,numpy as np
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
m=WhisperModel('medium.en',device='cpu',compute_type='int8',cpu_threads=2)
for f in sys.argv[1:]:
    s,_=m.transcribe(rd(f),word_timestamps=True);s=list(s)
    print(f,''.join(x.text for x in s));w=[w for x in s for w in x.words]
    print('  ',' '.join(f'{x.word.strip()}@{x.start:.2f}' for x in w),'| low:',[(x.word,round(x.probability,2)) for x in w if x.probability<.5])
