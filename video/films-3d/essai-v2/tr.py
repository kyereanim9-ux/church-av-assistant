import sys,json,glob,os,numpy as np,subprocess
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.; a=a.astype(np.float32)
    W=[w for s in m.transcribe(a,language='fr',word_timestamps=True)[0] for w in s.words]
    n=len(a)//333; e=np.sqrt(np.array([np.mean(a[i*333:i*333+500]**2) for i in range(n)])); e/=np.percentile(e,95)+1e-6
    json.dump(dict(mots=[(w.word,float(w.start),float(w.end)) for w in W],env=[round(float(x),3) for x in np.minimum(e,1.2)]),open(f[:-4]+'.json','w'))
    print(os.path.basename(f),round(len(a)/16000,1),'|',''.join(f"{w.word}[{w.start:.1f}]" for w in W),flush=True)
