import os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[os.path.join(ROOT,"content"),os.path.join(ROOT,"voice")]
import json, re, os, sys, base64
from multiprocessing import Pool
import gen_k
from stories import STORIES
key=gen_k.key
NEWCORE=["That's right!","Not quite. Try again!","Story complete! Great reading!","You reached your goal for today!",
 "Let's practice your tricky words!","Questions time!","This word is","Let's try it again later."]
items=[]
for lvl,ss in STORIES.items():
    for s in ss:
        items.append(s["title"])
        for t in s["text"]:
            items.append(t); items+=[re.sub(r"[^a-zA-Z']","",w) for w in t.split()]
        for q in s["q"]:
            items+=q
            for o in q[1:]: items+=[re.sub(r"[^a-zA-Z']","",w) for w in o.split()]
todo={}
for t in NEWCORE+items:
    k=key(t)
    if k and k not in todo: todo[k]=t
if __name__=='__main__':
    print('phrases',len(todo),flush=True)
    with Pool(2) as p:
        for i,_ in enumerate(p.imap_unordered(gen_k.work,list(todo.items()),chunksize=4)):
            if i%100==0: print(i,flush=True)
    b64=lambda k: base64.b64encode(open(gen_k.path(k),'rb').read()).decode()
    core=json.load(open(os.path.join(ROOT,'content','core_k.json')))
    for t in NEWCORE: core[key(t)]=b64(key(t))
    json.dump(core,open(os.path.join(ROOT,'content','core_k.json'),'w'),separators=(',',':'))
    d={key(t):b64(key(t)) for t in items if key(t)}
    json.dump(d,open(os.path.join(ROOT,'app','audio','stories.json'),'w'),separators=(',',':'))
    json.dump(STORIES,open(os.path.join(ROOT,'content','stories.json'),'w'),ensure_ascii=False,separators=(',',':'))
    print('stories clips',len(d),os.path.getsize(os.path.join(ROOT,'app','audio','stories.json'))//1024,'KB')
    print('ALL DONE',flush=True)
