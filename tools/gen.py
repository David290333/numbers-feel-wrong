import sys,json,time,torch,soundfile as sf
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained(device='cpu')
for j in json.load(open(sys.argv[1])):
    t=time.time();torch.manual_seed(j.get('seed',1))
    w=m.generate(j['text'],audio_prompt_path=j.get('ref'),exaggeration=j['ex'],cfg_weight=j['cfg'],temperature=j.get('temp',.8))
    sf.write(j['out'],w.squeeze().numpy(),m.sr);print(j['out'],round(w.shape[-1]/m.sr,2),'s took',round(time.time()-t),flush=True)
