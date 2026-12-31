import torch,soundfile as sf,time,sys,json,os
torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32 if '--f' in sys.argv else torch.bfloat16,attn_implementation="sdpa"); print('charge',flush=True)
for j in json.load(open(sys.argv[1])):
    f=f"vx/{j['id']}.wav"
    if os.path.exists(f): continue
    t=time.time(); torch.manual_seed(j['seed']); w,sr=m.generate_voice_design(text=j['text'],language="French",instruct=j['style']); sf.write(f,w[0],sr); print('OK',j['id'],round(len(w[0])/sr,1),'s en',round(time.time()-t),flush=True)
