import os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[os.path.join(ROOT,"content"),os.path.join(ROOT,"voice")]
import os, sys, json, base64, subprocess, wave, numpy as np
from multiprocessing import Pool
import gen_k, school
def cutw(a,sr):
    # carrier "Okay——" ends within ~1.4 s of speech start: only look for the gap there
    n=int(sr*0.01); q=np.array([np.sqrt(np.mean(a[i:i+n]**2))<0.006 for i in range(0,len(a)-n,n)])
    start=int(np.argmax(~q)); i=start+25; lim=start+140
    while i<min(len(q),lim):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=12 and j<len(q):
                s=max(0,j*n-int(0.02*sr)); seg=a[s:].copy(); f=int(0.004*sr); seg[:f]*=np.linspace(0,1,f); return seg
            i=j
        else: i+=1
    return None
def speech_len(a,sr):
    n=int(sr*0.01); r=np.array([np.sqrt(np.mean(a[i:i+n]**2)) for i in range(0,len(a)-n,n)])>0.006
    idx=np.where(r)[0]; return (idx[-1]-idx[0])*0.01 if len(idx) else 0
def work(item):
    k,t=item; m=gen_k.path(k)
    if gen_k.K is None: gen_k.init()
    speed=0.85 if len(t.split())<=2 else 0.9
    ph=gen_k.K.tokenizer.phonemize(t,"en-us")
    plain,sr=gen_k.synth(ph,speed); pl=speech_len(plain,sr)
    out=None; how='plain'
    for _ in range(2):
        a,sr=gen_k.synth(gen_k.CAR+"—— "+ph,speed); seg=cutw(a,sr)
        if seg is not None and speech_len(seg,sr)>=0.88*pl: out=seg; how='carrier'; break
    if out is None: out=plain
    out=out/max(1e-6,np.abs(out).max())*0.9
    w=m+'.wav'
    with wave.open(w,'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((out*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af',
      'silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-55dB,areverse,apad=pad_dur=0.06',
      '-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','40k',m],check=True)
    os.remove(w); return (k,how)
if __name__=='__main__':
    todo={}
    for t in school.texts():
        k=gen_k.key(t)
        if k and len(t.split())>=2 and k not in todo: todo[k]=t
    print('redo',len(todo),flush=True); stats={}
    with Pool(2) as p:
        for i,(k,how) in enumerate(p.imap_unordered(work,list(todo.items()),chunksize=4)):
            stats[how]=stats.get(how,0)+1
            if i%100==0: print(i,stats,flush=True)
    print(stats)
    b64=lambda k: base64.b64encode(open(gen_k.path(k),'rb').read()).decode()
    d={gen_k.key(t):b64(gen_k.key(t)) for t in school.texts() if gen_k.key(t)}
    json.dump(d,open(os.path.join(ROOT,'app','audio','school.json'),'w'),separators=(',',':'))
    print('ALL DONE',flush=True)
