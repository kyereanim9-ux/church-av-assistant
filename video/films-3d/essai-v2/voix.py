import time,soundfile as sf,torch,sys,os,json
torch.set_num_threads(int(sys.argv[2]) if len(sys.argv)>2 else 3); torch.manual_seed(7)
from voxcpm import VoxCPM
J=json.load(open(sys.argv[1])); os.makedirs('vx',exist_ok=True)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
for j in J:
    f=f"vx/{j['id']}.wav"
    if os.path.exists(f): continue
    t=time.time(); torch.manual_seed(j.get('seed',7)); k=dict(reference_wav_path=f"vx/{j['ref']}.wav") if j.get('ref') else {}
    w=m.generate(text=f"({j['style']}){j['text']}",cfg_value=j.get('cfg',2.0),inference_timesteps=10,**k); sf.write(f,w,sr); print('OK',j['id'],round(len(w)/sr,1),'s en',round(time.time()-t),flush=True)
