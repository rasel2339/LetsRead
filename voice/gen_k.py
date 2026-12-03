import os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[os.path.join(ROOT,"content"),os.path.join(ROOT,"voice")]
import json, re, os, sys, hashlib, subprocess, base64, wave
import numpy as np
from multiprocessing import Pool
key = lambda t: re.sub(r'\s+',' ', re.sub(r"[^a-z0-9' ]+",' ', t.lower())).strip()
D=json.load(open(os.path.join(ROOT,'content','data.json')))
CORE=["Great job!","Awesome!","You did it!","Super speller!","Fantastic!","Way to go!","Amazing!","You're a star!",
 "Round complete! Wonderful work!","Hi friend! Let's learn together!","Hello! I can help you spell and read.","cat"]
levels={}
for l in map(str,range(1,7)):
    items=list(D['sent'][l])
    for s in D['sent'][l]: items+=[re.sub(r"[^a-zA-Z']","",w) for w in s.split()]
    levels[l]=items
allph={}
for t in CORE+[x for l in levels for x in levels[l]]:
    k=key(t)
    if k and k not in allph: allph[k]=t
os.makedirs(os.path.join(ROOT,'voice','cache'),exist_ok=True)
path=lambda k: os.path.join(ROOT,'voice','cache','')+hashlib.md5(k.encode()).hexdigest()+'.mp3'
K=None; CAR=None
def init():
    global K,CAR
    os.environ.setdefault("OMP_NUM_THREADS","1")
    from kokoro_onnx import Kokoro
    K=Kokoro(os.environ.get("KOKORO_MODEL","kokoro-v1.0.onnx"),os.environ.get("KOKORO_VOICES","voices-v1.0.bin"))
    CAR=K.tokenizer.phonemize("Okay.","en-us").rstrip(".")
def synth(ph,speed):
    a,sr=K.create(ph,voice="af_heart",speed=speed,lang="en-us",is_phonemes=True,trim=False); return np.asarray(a,float),sr
def cut(a,sr):
    n=int(sr*0.01); q=np.array([np.sqrt(np.mean(a[i:i+n]**2))<0.006 for i in range(0,len(a)-n,n)])
    # skip leading silence, then first silent run >=120ms after 0.25s of speech-time
    start=np.argmax(~q); i=start+25
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=12 and j<len(q):
                s=max(0,j*n-int(0.02*sr)); seg=a[s:].copy(); f=int(0.004*sr); seg[:f]*=np.linspace(0,1,f); return seg
            i=j
        else: i+=1
    return None
def work(item):
    k,t=item; m=path(k)
    if os.path.exists(m): return (k,'cached')
    if K is None: init()
    speed=0.85 if len(t.split())<=2 else 0.9
    ph=K.tokenizer.phonemize(t,"en-us")
    out=None
    for _ in range(3):
        a,sr=synth(CAR+"—— "+ph,speed); seg=cut(a,sr)
        if seg is not None and len(seg)>0.2*sr: out=seg; break
    status='ok'
    if out is None: out,sr=synth(ph,speed); status='plain'
    out=out/max(1e-6,np.abs(out).max())*0.9
    w=m+'.wav'
    with wave.open(w,'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((out*32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af',
      'silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-55dB,areverse,apad=pad_dur=0.06',
      '-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','40k',m],check=True)
    os.remove(w); return (k,status)
if __name__=='__main__':
    todo=list(allph.items()); print('phrases',len(todo),flush=True); plain=[]
    lim=int(sys.argv[1]) if len(sys.argv)>1 else None
    if lim: todo=todo[:lim]
    with Pool(2) as p:
        for i,(k,st) in enumerate(p.imap_unordered(work,todo,chunksize=4)):
            if st=='plain': plain.append(k)
            if i%100==0: print(i,flush=True)
    print('plain fallback:',plain,flush=True)
    if lim: sys.exit()
    b64=lambda k: base64.b64encode(open(path(k),'rb').read()).decode()
    corek={key(t) for t in CORE}
    json.dump({k:b64(k) for k in corek},open(os.path.join(ROOT,'content','core_k.json'),'w'),separators=(',',':'))
    for l in levels:
        d={key(t):b64(key(t)) for t in levels[l] if key(t) and key(t) not in corek}
        json.dump(d,open(fos.path.join(ROOT,'app','audio','level{l}.json'),'w'),separators=(',',':'))
        print('level',l,len(d),os.path.getsize(fos.path.join(ROOT,'app','audio','level{l}.json'))//1024,'KB',flush=True)
    print('ALL DONE',flush=True)
