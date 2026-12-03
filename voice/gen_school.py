import os, sys, json, base64
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[os.path.join(ROOT,"content"),os.path.join(ROOT,"voice")]
from multiprocessing import Pool
import gen_k, school, fix_school
# Makes a recording for every phrase the School section says, then writes app/audio/school.json.
# Single words use the "Okay —" lead-in trick; longer phrases are checked so no words get cut off.
def work(item):
    k,t=item
    if os.path.exists(gen_k.path(k)): return k
    return fix_school.work(item)[0] if len(t.split())>=2 else gen_k.work(item)[0]
if __name__=='__main__':
    todo={}
    for t in school.texts():
        k=gen_k.key(t)
        if k and k not in todo: todo[k]=t
    miss=[(k,t) for k,t in todo.items() if not os.path.exists(gen_k.path(k))]
    print('phrases',len(todo),'to make',len(miss),flush=True)
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 2) as p:
        for i,_ in enumerate(p.imap_unordered(work,miss,chunksize=4)):
            if i%100==0: print(i,flush=True)
    d={k:base64.b64encode(open(gen_k.path(k),'rb').read()).decode() for k in todo}
    out=os.path.join(ROOT,'app','audio','school.json')
    json.dump(d,open(out,'w'),separators=(',',':'))
    print('school clips',len(d),os.path.getsize(out)//1024,'KB',flush=True)
    print('ALL DONE',flush=True)
