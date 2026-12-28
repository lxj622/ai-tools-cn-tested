# 用法：python3 run_whisper.py tiny|base|small   （faster-whisper，CPU，int8，2 线程，语言固定中文）
import sys,json,time,resource,soundfile as sf
from faster_whisper import WhisperModel
name=sys.argv[1]
cases=json.load(open('cases.json'))
t=time.time(); m=WhisperModel(name,device='cpu',compute_type='int8',cpu_threads=2); load=time.time()-t
out=open(f'outp/whisper_{name}.tsv','w')
tot=0
for c in cases:
    f='wav/'+c['file']; dur=c['samples']/16000
    t=time.time(); segs,_=m.transcribe(sf.read(f,dtype='float32')[0],language='zh',beam_size=5,vad_filter=False,initial_prompt='以下是普通话的句子。'); txt=''.join(s.text for s in segs); el=time.time()-t
    out.write(f"{c['file']}\t{dur:.3f}\t{el:.3f}\t{txt.strip()}\n"); out.flush()
print(name,'load',round(load,2),'maxrss_MB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
