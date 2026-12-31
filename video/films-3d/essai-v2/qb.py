import torch,soundfile as sf,time,sys,json,os
torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.float32,attn_implementation="sdpa"); print('charge',flush=True)
R={'M':("vx/voixM.wav","Je ne voulais pas que tu me voies comme ça."),'G':("vx/voixG.wav","Je ne veux pas avoir raison. Je te veux, toi.")}
P={k:m.create_voice_clone_prompt(ref_audio=a,ref_text=t) for k,(a,t) in R.items()}
for i,w,t in json.load(open(sys.argv[1])):
    for sd in (1,2):
        f=f"vx/f_{i}_{sd}.wav"
        if os.path.exists(f): continue
        t0=time.time(); torch.manual_seed(sd*7); x,sr=m.generate_voice_clone(text=t,language="French",voice_clone_prompt=P[w]); sf.write(f,x[0],sr); print('OK',i,sd,round(len(x[0])/sr,1),'s en',round(time.time()-t0),flush=True)
print('FINI')
