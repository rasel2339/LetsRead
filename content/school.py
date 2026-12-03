# Year 1 School practice: 100 questions per lesson.
# Topics follow Cambridge Primary English Stage 1 and the English Year 1 spelling rules.
# Every question is original; story questions are about the plots in our own words.
import random, re, json, itertools
from wordfreq import zipf_frequency
random.seed(2026)
N = 100

def spk(t):
    return t.replace("___","blank").replace(" + "," and ").replace(" =",", makes")
def real(w):  # is this a real, reasonably common word? (used to keep fake spellings fake)
    return zipf_frequency(w, "en") >= 2.0

PIC = {"ant":"🐜","apple":"🍎","arm":"💪","axe":"🪓","baby":"👶","bag":"🎒","ball":"⚽","banana":"🍌","bat":"🦇","bear":"🐻","bed":"🛏️",
 "bee":"🐝","bell":"🔔","bike":"🚲","bird":"🐦","boat":"⛵","bone":"🦴","book":"📖","box":"📦","boy":"👦","bread":"🍞","bus":"🚌",
 "cake":"🎂","car":"🚗","carrot":"🥕","cat":"🐱","chair":"🪑","cheese":"🧀","chick":"🐥","clock":"🕐","cloud":"☁️","coat":"🧥",
 "coin":"🪙","cow":"🐮","crab":"🦀","crown":"👑","cup":"☕","deer":"🦌","dog":"🐶","doll":"🪆","door":"🚪","drum":"🥁","duck":"🦆",
 "eagle":"🦅","ear":"👂","egg":"🥚","elephant":"🐘","eye":"👁️","fan":"🪭","farm":"🚜","fish":"🐟","flag":"🚩","foot":"🦶","fork":"🍴",
 "fox":"🦊","frog":"🐸","gift":"🎁","girl":"👧","goat":"🐐","grapes":"🍇","guitar":"🎸","hand":"✋","hat":"🎩","hen":"🐔","horse":"🐴",
 "house":"🏠","ice":"🧊","igloo":"🛖","jam":"🍯","jet":"✈️","juice":"🧃","kangaroo":"🦘","key":"🔑","king":"🤴","kite":"🪁","koala":"🐨",
 "ladder":"🪜","lamp":"🪔","leaf":"🍃","lemon":"🍋","lion":"🦁","lips":"👄","lock":"🔒","log":"🪵","map":"🗺️","milk":"🥛","monkey":"🐒",
 "moon":"🌙","mouse":"🐭","mug":"☕","nest":"🪺","net":"🥅","nose":"👃","nut":"🥜","octopus":"🐙","onion":"🧅","orange":"🍊","owl":"🦉",
 "panda":"🐼","pen":"🖊️","pencil":"✏️","penguin":"🐧","phone":"📱","pie":"🥧","pig":"🐷","pizza":"🍕","queen":"👸","rabbit":"🐰",
 "rain":"🌧️","rainbow":"🌈","ring":"💍","robot":"🤖","rock":"🪨","rocket":"🚀","rose":"🌹","sheep":"🐑","shell":"🐚","ship":"🚢",
 "shoe":"👟","snail":"🐌","snake":"🐍","snow":"❄️","sock":"🧦","spoon":"🥄","star":"⭐","sun":"☀️","swan":"🦢","taxi":"🚕","tent":"⛺",
 "tiger":"🐯","tooth":"🦷","train":"🚂","tree":"🌳","truck":"🚚","turtle":"🐢","umbrella":"☂️","van":"🚐","violin":"🎻","volcano":"🌋",
 "watch":"⌚","web":"🕸️","whale":"🐋","wheel":"🛞","witch":"🧙","wolf":"🐺","worm":"🪱","yak":"🐃","yoyo":"🪀","zebra":"🦓","zip":"🤐",
 "zoo":"🦁","shirt":"👕","shark":"🦈","dolphin":"🐬","chicken":"🐔","cookie":"🍪","pear":"🍐","peach":"🍑","corn":"🌽","egg2":"🥚",
 "glove":"🧤","sink":"🚰","skunk":"🦨","toy":"🧸","boot":"👢","cube":"🧊","night":"🌃","light":"💡","tie":"👔","sea":"🌊","road":"🛣️",
 "snowman":"⛄","cupcake":"🧁","football":"⚽","sunflower":"🌻","seed":"🌱","feather":"🪶","fire":"🔥","heart":"❤️","bucket":"🪣"}

def mcq(q, opts, pic=None, clock=None, big=False, say=None, show=None, v=None):
    d={"t":"mcq","q":q,"o":list(opts)}
    if not len(set(d["o"]))==len(d["o"])>=2: return None
    if pic: d["p"]=pic
    if clock is not None: d["c"]=clock
    if big: d["big"]=1
    if say: d["s"]=say
    if show: d["d"]=show
    if v: d["v"]=v            # what the voice reads (parts), when not the question text itself
    return d
def build(word, q="Spell the word.", pic=None):
    pool=[c for c in "abcdefghilmnoprstuw" if c not in word]
    return {"t":"build","q":q if (pic or PIC.get(word)) else "Listen and spell the word.","w":word,"p":pic or PIC.get(word,""),"x":random.sample(pool,2)}
def order(sentence, q="Put the words in the right order."):
    return {"t":"order","q":q,"w":sentence.split()}
def seq(items, q="Put these in the right order."):
    return {"t":"seq","q":q,"i":list(items)}
def others(pool, exclude, k):
    c=[x for x in dict.fromkeys(pool) if x not in exclude]; return random.sample(c,k)
def fill(qs, gens, n=N):
    """Fill a lesson up to n questions by cycling through generator functions (no exact repeats)."""
    seen={json.dumps(q,sort_keys=True,ensure_ascii=False) for q in qs}; tries=0
    while len(qs)<n and tries<20000:
        tries+=1
        q=random.choice(gens)()
        if q is None: continue
        k=json.dumps({**q,"o":sorted(q.get("o",[]))},sort_keys=True,ensure_ascii=False)
        if k in seen: continue
        seen.add(k); qs.append(q)
    assert len(qs)>=n, (len(qs), gens)
    return qs[:n]
def lesson(id,title,e,qs,sub="",n=N):
    assert len(qs)==n, (id,len(qs))
    return {"id":id,"title":title,"e":e,"sub":sub,"q":qs}

# ======================================================================= word banks
NOUNS_PIC=[w for w in PIC if w.isalpha() and w not in ("egg2",)]
BOYS=["Sam","Tom","Ben","Max","Leo","Adam","Omar","Ryan","Jack","Ali","Zayn","Dan"]
GIRLS=["Mia","Ann","Lily","Sara","Emma","Aisha","Zara","Lucy","Ella","Maya","Nora","Amy"]
NOUN_W=["dog","cat","ball","tree","book","girl","boy","house","apple","car","bird","school","fish","chair","bed","cake","sun","hat",
 "duck","frog","pen","cup","door","bag","shoe","teacher","garden","park","milk","box","egg","cow","train","boat","star","moon"]
VERB_W=["run","jump","eat","sing","swim","read","sleep","play","clap","hop","walk","sit","kick","draw","write","cook","dance","climb",
 "throw","catch","wash","drink","fly","dig","push","pull","smile","cry","laugh","shout"]
ADJ_W=["big","small","red","happy","soft","tall","hot","cold","funny","fast","slow","sad","wet","dry","loud","quiet","long","short",
 "green","blue","old","new","kind","yummy","fluffy","shiny","little","sleepy","clean","dirty"]
# subject phrases for templated sentences: (text, number) s=single p=plural
ANIMALS=["cat","dog","frog","duck","pig","hen","cow","fox","bird","fish","goat","sheep","horse","rabbit","mouse","bee"]

# ======================================================================= ENGLISH SKILLS
E=[]
# 1 First sounds
def g_first():
    w=random.choice(NOUNS_PIC); f=w[0]
    if random.random()<0.55:
        return mcq("What sound does this word start with?",[f]+others("abcdefghjklmnoprstvwz",[f],2),pic=PIC[w],big=True,say=w)
    letter=f; pics=[x for x in NOUNS_PIC if x[0]!=letter]
    wrong=random.sample(pics,2)
    if PIC[w] in (PIC[wrong[0]],PIC[wrong[1]]): return None
    return mcq(f"Which picture starts with {letter}?",[PIC[w]]+[PIC[x] for x in wrong],big=True,v=["Which picture starts with",letter])
E.append(lesson("e-sounds","First Sounds","🔤",fill([],[g_first]),"Hear the first letter"))

# 2 Capitals and full stops
SENTS=["the dog is big","we like to play","my hat is red","the sun is hot","i can run fast","the cat sat on the mat","we go to school",
 "the bird can fly","mum is at home","dad has a car","the frog is green","i like apples","the bus is late","my bag is blue","the fish can swim",
 "we can see the moon","the baby is asleep","i have a pet","the tree is tall","it is raining"]
def cap(s): return s[0].upper()+s[1:]
def g_cap1():
    s=random.choice(SENTS); good=cap(s).replace(" i "," I ")+"."
    if good.startswith("I "): pass
    bad1=s.replace(" i "," I ")+"."; bad2=cap(s).replace(" i "," I ")
    if bad1==good: return None
    return mcq("Which sentence is written correctly?",[good,bad1,bad2])
def g_cap2():
    n=random.choice(BOYS+GIRLS); s=random.choice([f"My friend is {n.lower()}.",f"{n.lower()} has a red ball.",f"I play with {n.lower()}.",f"This is {n.lower()}.",f"We like {n.lower()}."])
    words=[w.strip(".") for w in s.split()]
    opts=[n.lower()]+others([w for w in words if w!=n.lower() and w[0].islower()],[],2) if sum(1 for w in words if w[0].islower() and w!=n.lower())>=2 else None
    if not opts: return None
    return mcq(f"Which word needs a capital letter? {s}",opts,v=["Which word needs a capital letter?",s])
def g_cap3():
    d=random.choice(["monday","tuesday","wednesday","thursday","friday","saturday","sunday"])
    s=random.choice([f"Today is {d}.",f"We swim on {d}.",f"See you on {d}.",f"It was hot on {d}."])
    opts=[d]+others([w.strip(".") for w in s.split() if w.strip(".")!=d],[],2)
    return mcq(f"Which word needs a capital letter? {s}",opts,v=["Which word needs a capital letter?",s])
def g_cap4():
    s=cap(random.choice(SENTS)).replace(" i "," I ")
    return mcq(f"What goes at the end of this sentence? {s}",[".","?",","],big=True,v=["What goes at the end of this sentence?",s])
FACTS=[("Every sentence starts with a…",["capital letter","full stop","number"]),("Every telling sentence ends with a…",["full stop","capital letter","comma"]),
 ("Which word is always a capital letter?",["I","a","the"]),("Names of people start with a…",["capital letter","small letter","full stop"]),
 ("Days of the week start with a…",["capital letter","small letter","question mark"]),("Which name is written correctly?",["Ben","ben","bEN"]),
 ("Which name is written correctly?",["Aisha","aisha","AISHA"]),("Which name is written correctly?",["Lily","lily","liLy"])]
def g_cap5():
    q,o=random.choice(FACTS); return mcq(q,o)
E.append(lesson("e-capitals","Capital Letters and Full Stops","🅰️",fill([],[g_cap1,g_cap1,g_cap2,g_cap3,g_cap4,g_cap5]),"Start and finish a sentence"))

# 3 Questions
QS=[f"Where is my {x}" for x in ["bag","hat","cat","shoe","book","pen","ball","cup"]]+[f"Can you {x}" for x in ["swim","jump","sing","read","skip","count to ten"]]+\
   [f"Do you like {x}" for x in ["cake","milk","dogs","rain","school","apples"]]+["What is your name","How old are you","Who is your teacher",
   "When is lunch","Why are you sad","Is it hot today","Are you happy","Can I play too","What time is it","Where do you live"]
STS=[f"My {x} is here" for x in ["bag","hat","cat","shoe","book","pen"]]+[f"I can {x}" for x in ["swim","jump","sing","read","skip","hop"]]+\
   [f"I like {x}" for x in ["cake","milk","dogs","rain","school","apples"]]+["My name is Sam","I am six","It is hot today","We are happy","The cat is black"]
def g_q1():
    if random.random()<0.5:
        s=random.choice(QS); return mcq(f"What goes at the end? {s}",["?","."],big=True,v=["What goes at the end?",s+"?"])
    s=random.choice(STS); return mcq(f"What goes at the end? {s}",[".","?"],big=True,v=["What goes at the end?",s+"."])
def g_q2():
    return mcq("Which one is a question?",[random.choice(QS)+"?"]+[x+"." for x in random.sample(STS,2)])
def g_q3():
    w=random.choice(["Who","What","Where","When","Why","How"]); return mcq("Which word starts a question?",[w]+random.sample(["The","And","Big","Under","Then","Dog","Is not","My"],2))
def g_q4():
    return mcq("Which one is a telling sentence?",[random.choice(STS)+"."]+[x+"?" for x in random.sample(QS,2)])
E.append(lesson("e-questions","Asking Questions","❓",fill([],[g_q1,g_q1,g_q2,g_q3,g_q4]),"Question marks and question words"))

# 4-6 Nouns, verbs, adjectives
TPL=[("The {a} {n} can {v}.","s"),("My {a} {n} likes to {v}.","s"),("A {a} {n} will {v}.","s")]
VS={"dog":["run","jump","bark","sleep","eat"],"cat":["run","jump","sleep","eat","climb"],"frog":["jump","swim","hop"],"duck":["swim","fly","eat"],
 "bird":["fly","sing","eat"],"fish":["swim","eat"],"horse":["run","jump","eat"],"rabbit":["hop","eat","sleep"],"monkey":["climb","jump","eat"],
 "baby":["sleep","cry","laugh","eat"],"girl":["run","sing","read","swim"],"boy":["run","sing","read","kick"]}
AJ=["big","small","little","happy","sleepy","fast","funny","fluffy","tall","hungry"]
def sent():
    n=random.choice(list(VS)); v=random.choice(VS[n]); a=random.choice(AJ); t,_=random.choice(TPL)
    return t.format(a=a,n=n,v=v),n,v,a
def g_n1(): return mcq("Which word is a naming word? A naming word is a noun.",[random.choice(NOUN_W),random.choice(VERB_W),random.choice(ADJ_W)])
def g_n2(): s,n,v,a=sent(); return mcq(f"Which word is the noun? {s}",[n,v,a],v=["Which word is the noun?",s])
def g_n3():
    if random.random()<0.5:
        w=random.choice([x for x in NOUNS_PIC if x in NOUN_W or len(x)<=5]); return mcq("Is this word a noun?",["Yes","No"],pic=PIC[w],show=w,v=["Is this word a noun?",w])
    w=random.choice(VERB_W+ADJ_W); return mcq("Is this word a noun?",["No","Yes"],show=w,v=["Is this word a noun?",w])
E.append(lesson("e-nouns","Naming Words (Nouns)","🏷️",fill([],[g_n1,g_n1,g_n2,g_n2,g_n3]),"People, places and things"))
def g_v1(): return mcq("Which word is a doing word? A doing word is a verb.",[random.choice(VERB_W),random.choice(NOUN_W),random.choice(ADJ_W)])
def g_v2(): s,n,v,a=sent(); return mcq(f"Which word is the verb? {s}",[v,n,a],v=["Which word is the verb?",s])
def g_v3():
    who=random.choice(BOYS+GIRLS); v=random.choice(["kicks","runs","jumps","sings","reads","eats","claps","hops","swims","draws"])
    s=f"{who} {v} every day."; return mcq(f"Which word is the doing word? {s}",[v,who,"day"],v=["Which word is the doing word?",s])
E.append(lesson("e-verbs","Doing Words (Verbs)","🏃",fill([],[g_v1,g_v1,g_v2,g_v3]),"Words for actions"))
DESC=[("fire","hot",["cold","wet"]),("ice","cold",["hot","loud"]),("snail","slow",["fast","tall"]),("elephant","big",["tiny","short"]),
 ("ant","tiny",["huge","tall"]),("lemon","sour",["sweet","soft"]),("feather","soft",["hard","heavy"]),("rock","hard",["soft","fluffy"]),
 ("sun","bright",["dark","wet"]),("snow","white",["black","hot"]),("rainbow","colourful",["grey","sad"]),("cake","yummy",["loud","wet"]),
 ("rocket","fast",["slow","soft"]),("giraffe","tall",["short","tiny"]),("tooth","white",["blue","fluffy"]),("panda","fluffy",["sharp","wet"])]
DPIC={"giraffe":"🦒"}
def g_a1(): return mcq("Which word is a describing word? It tells us what something is like.",[random.choice(ADJ_W),random.choice(NOUN_W),random.choice(VERB_W)])
def g_a2(): s,n,v,a=sent(); return mcq(f"Which word describes the {n}? {s}",[a,n,v],v=[f"Which word describes the {n}?",s])
def g_a3(): o,a,w=random.choice(DESC); return mcq(f"Which word best describes this?",[a]+w,pic=PIC.get(o) or DPIC.get(o),v=["Which word best describes this?"])
E.append(lesson("e-adjectives","Describing Words (Adjectives)","🎨",fill([],[g_a1,g_a1,g_a2,g_a3]),"Words that tell what things are like"))

# 7 Plurals
REG=["cat","dog","pen","hat","cup","book","bed","bag","car","tree","star","frog","duck","egg","sock","shoe","door","girl","boy","pig","hen",
 "cow","ant","bee","kite","cake","boat","coat","ring","bell","toy","key","apple","pencil","rabbit","flower","chair","horse","snake","train"]
ES=["box","fox","bus","dish","brush","glass","dress","wish","witch","watch","match","bench","peach","lunch","kiss","class","beach","fish2"]
ES=[w for w in ES if w!="fish2"]
def plural(w): return w+"es" if re.search(r"(s|x|z|sh|ch)$",w) else w+"s"
def g_pl():
    w=random.choice(REG+ES); p=plural(w); wrong=[w+"es" if p.endswith("s") and not p.endswith("es") else w+"s", w]
    if wrong[0]==p: wrong[0]=w+"ss"
    return mcq(f"One {w}, two…",[p]+wrong,pic=PIC.get(w),v=["One",w,"two"])
def g_pl2():
    w=random.choice(REG+ES); p=plural(w); return mcq(f"Do we add s or es? {w}",["es" if p.endswith("es") else "s","s" if p.endswith("es") else "es"],big=True,show=w,v=["Do we add s or es?",w])
E.append(lesson("e-plurals","One and More Than One","👯",fill([],[g_pl,g_pl,g_pl2]),"Adding s or es"))

# 8 Rhymes
FAM={"at":["cat","hat","bat","mat","rat","sat","fat","pat"],"an":["can","fan","man","pan","van","ran"],"ig":["pig","big","dig","wig","jig"],
 "en":["hen","pen","ten","men","den"],"et":["jet","net","pet","wet","get","vet"],"og":["dog","log","frog","fog","jog"],"ug":["bug","hug","jug","mug","rug","dug"],
 "un":["sun","run","fun","bun","gun"],"op":["top","hop","mop","pop","shop","stop"],"ot":["hot","pot","dot","not","got","lot"],"in":["pin","bin","win","tin","fin","chin"],
 "ake":["cake","lake","make","bake","take","snake"],"ay":["day","play","say","way","may","tray","hay"],"ee":["bee","tree","see","free","three","knee"],
 "ing":["ring","king","sing","wing","swing","thing"],"all":["ball","tall","wall","call","fall","hall"],"ell":["bell","shell","well","tell","sell","smell"],
 "ight":["night","light","right","bright","kite"],"ock":["sock","rock","lock","clock","block"],"ack":["back","sack","pack","black","track"],
 "oon":["moon","spoon","soon","noon"],"ox":["box","fox"],"ed":["bed","red","fed","led"],"ain":["rain","train","main","pain","brain"],"ar":["car","star","jar","far"]}
FAM["ight"]=["night","light","right","bright","fight","sight"]
def g_rh():
    f=random.choice(list(FAM)); a,b=random.sample(FAM[f],2)
    others_=[w for g,ws in FAM.items() if g!=f for w in ws]
    wr=random.sample(others_,2)
    return mcq(f"Which word rhymes with {a}?",[b]+wr,pic=PIC.get(a),v=["Which word rhymes with",a])
def g_rh2():
    f=random.choice(list(FAM)); a,b=random.sample(FAM[f],2); g=random.choice([x for x in FAM if x!=f]); c=random.choice(FAM[g])
    return mcq(f"Do these words rhyme? {a}, {b}",["Yes","No"],v=["Do these words rhyme?",a,b]) if random.random()<0.5 else mcq(f"Do these words rhyme? {a}, {c}",["No","Yes"],v=["Do these words rhyme?",a,c])
E.append(lesson("e-rhymes","Rhyming Words","🎵",fill([],[g_rh,g_rh,g_rh2]),"Words that sound the same at the end"))

# 9 Opposites
OPP=[("hot","cold"),("big","small"),("up","down"),("happy","sad"),("day","night"),("open","shut"),("fast","slow"),("wet","dry"),("in","out"),
 ("old","new"),("tall","short"),("full","empty"),("hard","soft"),("light","dark"),("loud","quiet"),("near","far"),("push","pull"),("top","bottom"),
 ("yes","no"),("on","off"),("clean","dirty"),("first","last"),("left","right"),("give","take"),("come","go"),("thick","thin"),("heavy","light"),
 ("long","short"),("sweet","sour"),("rich","poor"),("awake","asleep"),("inside","outside"),("love","hate"),("win","lose"),("before","after"),
 ("high","low"),("front","back"),("sit","stand"),("laugh","cry"),("start","finish"),("boy","girl"),("black","white"),("young","old"),("over","under"),
 ("morning","evening"),("summer","winter"),("strong","weak"),("good","bad"),("easy","hard"),("buy","sell")]
ALLOPP=[w for p in OPP for w in p]
def g_op():
    a,b=random.choice(OPP)
    if random.random()<0.5: a,b=b,a
    bad=[x for x in ALLOPP if x not in (a,b) and (a,x) not in OPP and (x,a) not in OPP]
    return mcq(f"What is the opposite of {a}?",[b]+random.sample(bad,2),v=["What is the opposite of",a])
E.append(lesson("e-opposites","Opposites","↔️",fill([],[g_op]),"Words that mean the other way"))

# 10 Building sentences
def g_ord():
    t=random.choice(["{S} can {v}.","I can see a {n}.","{S} has a {a} {n}.","Look at the {a} {n}.","The {n} is {a}.","We like to {v}.","My {n} is {a}.","{S} likes to {v}."])
    n=random.choice(["dog","cat","frog","ball","hat","bag","bike","kite","duck","fish","car","cake"]); a=random.choice(["big","red","small","blue","new","funny","green"])
    S=random.choice(BOYS+GIRLS+["Mum","Dad","The cat","The dog","My friend"]); v=random.choice(["run","jump","swim","sing","read","play","hop","skip"])
    s=t.format(S=S,n=n,a=a,v=v)
    if len(s.split())<3 or len(s.split())>6: return None
    return order(s)
E.append(lesson("e-sentences","Building Sentences","🧱",fill([],[g_ord]),"Put words in order"))

# 11 Joining with and
PAIRS=[("I like apples","I like pears"),("Sam ran","Sam jumped"),("I have a cat","I have a dog"),("The sun is hot","The sun is bright"),
 ("Mia can sing","Mia can dance"),("We ate cake","We drank milk"),("The dog barked","The dog ran"),("I saw a cow","I saw a pig")]
def g_and1():
    x,y=random.choice(PAIRS); rest=" ".join(y.split()[1:]) if y.split()[0]==x.split()[0] else y
    s=f"{x} ___ {rest}."; return mcq(f"Which word joins the ideas? {s}",["and","the","is"],v=["Which word joins the ideas?",spk(s)])
def g_and2():
    a,b=random.sample(["milk","bread","jam","apples","eggs","cake","rice","fish","peas","cheese"],2); who=random.choice(BOYS+GIRLS+["I","We"])
    v="likes" if who not in("I","We") else "like"; return order(f"{who} {v} {a} and {b}.")
def g_and3():
    a,b=random.sample(BOYS+GIRLS,2); v=random.choice(["play","sing","run","read","swim","skip"])
    return mcq("Which sentence uses and?",[f"{a} and {b} {v}.",f"{a} can {v}.",f"{b} is six."])
E.append(lesson("e-and","Joining with And","🔗",fill([],[g_and1,g_and2,g_and3]),"Making longer sentences"))

# 12 Story words
NF=["how volcanoes work","real sharks","the planets in space","how to grow beans","farm animals","the human body","how trains work","bees and honey",
 "the weather","dinosaur bones","how to brush your teeth","life in the sea","big cities","the seasons","how plants grow","polar bears"]
FI=["a talking pig","a dragon who bakes cakes","a magic hat","a mouse who can fly","a robot that tells jokes","a giant who loves flowers",
 "a cat who goes to school","a dancing tree","a princess and a frog","a monster under the bed","a car that can swim","a bear who loses his hat"]
SET=["a dark forest","a big castle","a busy town","a sunny beach","a farm","a school","a jungle","a space ship","a little house","under the sea"]
CHAR=["a brave girl","a clever fox","a sleepy bear","a kind king","a naughty cat","a happy dog","a little boy","a grumpy troll"]
EVT=["a big jump","the end","page one","a loud bang","a bright light"]
def g_st1():
    if random.random()<0.5: t=random.choice(NF); return mcq(f"A book about {t} is…",["non-fiction","fiction"],v=[f"A book about {t} is"])
    t=random.choice(FI); return mcq(f"A made-up story about {t} is…",["fiction","non-fiction"],v=[f"A made-up story about {t} is"])
def g_st2(): return mcq("Which one could be a setting?",[random.choice(SET),random.choice(CHAR),random.choice(EVT)])
def g_st3(): return mcq("Which one could be a character?",[random.choice(CHAR),random.choice(SET),random.choice(EVT)])
STF=[("The people or animals in a story are the…",["characters","pages","titles"]),("Where a story happens is the…",["setting","ending","title"]),
 ("Which words often start a fairy tale?",["Once upon a time","The end","Thank you"]),("Which words often end a story?",["The end","Once upon a time","Chapter one"]),
 ("The name of a book is the…",["title","author","page"]),("The person who writes a book is the…",["author","reader","title"]),
 ("The person who draws the pictures is the…",["illustrator","author","reader"]),("A story has a beginning, a middle and an…",["end","title","author"]),
 ("Facts are true. Facts are found in…",["non-fiction books","fairy tales","poems only"]),("A list of what is in a book is the…",["contents page","cover","title"])]
def g_st4(): q,o=random.choice(STF); return mcq(q,o)
E.append(lesson("e-stories","Story Words","📚",fill([],[g_st1,g_st1,g_st2,g_st3,g_st4]),"Characters, setting, fiction and non-fiction"))

# 13 Instructions
PROC=[["Put toothpaste on the brush.","Brush your teeth.","Rinse your mouth.","Put the brush away."],
 ["Get two slices of bread.","Spread on the jam.","Put the slices together.","Eat your sandwich."],
 ["Dig a hole.","Put in the seed.","Cover it with soil.","Water the seed."],
 ["Put on your socks.","Put on your shoes.","Tie your laces.","Go outside."],
 ["Turn on the tap.","Wet your hands.","Rub on some soap.","Rinse your hands.","Dry your hands."],
 ["Get a cup.","Pour in the milk.","Drink the milk.","Wash the cup."],
 ["Open the book.","Read the page.","Turn the page.","Close the book."],
 ["Fill the bath.","Get in the bath.","Wash yourself.","Dry yourself with a towel."],
 ["Peel the banana.","Eat the banana.","Put the peel in the bin."],
 ["Get some paper.","Draw a picture.","Colour it in.","Show your teacher."],
 ["Get into bed.","Read a story.","Turn off the light.","Go to sleep."],
 ["Take a plate.","Put on some rice.","Eat your lunch.","Wash the plate."]]
def g_in1():
    p=random.choice(PROC); idx=sorted(random.sample(range(len(p)),3)); return seq([p[i] for i in idx],"Put the steps in order.")
IMP=["Wash your hands.","Sit on the mat.","Close the door.","Open your book.","Line up quietly.","Put your hand up.","Pick up the pen.","Clap three times.","Stand up.","Look at the board."]
STM=["I like cake.","The sky is blue.","My cat is black.","The door is shut.","It is sunny.","The book is open.","Dad is tall.","We are at school."]
def g_in2(): return mcq("Which one is an instruction?",[random.choice(IMP)]+random.sample(STM,2))
def g_in3():
    q,o=random.choice([("Which word do we use for the first step?",["First","Last","Finally"]),("Which word do we use for the last step?",["Finally","First","Next"]),
      ("Which word can come after first?",["Next","Finally","Once"]),("Instructions tell us…",["how to do something","a made-up story","a joke"])])
    return mcq(q,o)
E.append(lesson("e-instructions","Instructions","📋",fill([],[g_in1,g_in1,g_in2,g_in3]),"First, next, then, last"))

# 14 ABC order
AL="abcdefghijklmnopqrstuvwxyz"
def g_ab1():
    i=random.randrange(25); return mcq(f"Which letter comes after {AL[i]}?",[AL[i+1]]+others(AL,[AL[i+1],AL[i]],2),big=True,v=["Which letter comes after",AL[i]])
def g_ab2():
    i=random.randrange(1,26); return mcq(f"Which letter comes before {AL[i]}?",[AL[i-1]]+others(AL,[AL[i-1],AL[i]],2),big=True,v=["Which letter comes before",AL[i]])
WD=sorted({w for w in NOUNS_PIC if len(w)<=6})
def g_ab3():
    ws=random.sample(WD,3)
    if len({w[0] for w in ws})<3: return None
    return mcq("Which word comes first in ABC order?",[min(ws)]+[w for w in ws if w!=min(ws)])
def g_ab4():
    ws=random.sample(WD,3)
    if len({w[0] for w in ws})<3: return None
    return seq(sorted(ws),"Put these words in ABC order.")
E.append(lesson("e-abc","ABC Order","🔡",fill([],[g_ab1,g_ab2,g_ab3,g_ab4]),"Alphabetical order"))

# 15 Pronouns
def g_pr():
    k=random.random()
    if k<0.25: n=random.choice(BOYS); s=f"{n} is a boy. ___ is {random.choice(['six','kind','tall','funny','happy'])}."; a,o=["He",["She","They"]]
    elif k<0.5: n=random.choice(GIRLS); s=f"{n} is a girl. ___ {random.choice(['likes to sing','is seven','can run fast','has a cat'])}."; a,o=["She",["He","They"]]
    elif k<0.75: n=random.choice(["The ball","The cake","The dog","The box","The car","The tree","The sun"]); s=f"{n} is {random.choice(['red','big','here','nice'])}. ___ is {random.choice(['round','new','mine','great'])}."; a,o=["It",["She","They"]]
    else:
        a1,b1=random.sample(BOYS+GIRLS,2); s=random.choice([f"{a1} and {b1} are friends. ___ play together.",f"The birds sing. ___ are happy.",f"{a1} and {b1} are at school. ___ like to read."]); a,o=["They",["He","It"]]
    return mcq(f"Choose the right word. {s}",[a]+o,v=["Choose the right word.",spk(s)])
E.append(lesson("e-pronouns","He, She, It, They","👥",fill([],[g_pr]),"Words that take the place of names"))

# 16 a / an
VOW=["apple","egg","ant","owl","elephant","orange","umbrella","igloo","octopus","insect","arm","eye","ear","eagle","ice cream","onion","axe","oven","island","alligator","astronaut","envelope","engine","uncle"]
CON=[w for w in NOUNS_PIC if w[0] not in "aeiou" and w not in ("hour","unicorn")][:80]
def g_an():
    w=random.choice(VOW+CON); a="an" if w in VOW else "a"
    return mcq(f"Choose a or an. ___ {w}",[a,"a" if a=="an" else "an"],pic=PIC.get(w.split()[0]) or ("🍦" if w=="ice cream" else None),big=True,v=["Choose a or an.","blank",w])
E.append(lesson("e-a-an","A or An","🍎",fill([],[g_an]),"Before a vowel sound, use an"))
ENG={"id":"english","title":"English Skills","sub":"Student's Book 1","e":"✏️","color":"#ff9500","lessons":E}

# ======================================================================= WORKBOOK PRACTICE
W=[]
CVC=["cat","bat","hat","mat","rat","can","fan","man","pan","van","bag","rag","tag","cap","map","tap","jam","dad","bed","red","hen","pen","ten","net","jet",
 "wet","pet","leg","peg","web","big","dig","pig","wig","bin","pin","tin","fin","lip","zip","hip","sit","kit","box","fox","dog","log","hop","mop","pop","top",
 "hot","pot","dot","cot","bus","bug","hug","jug","mug","rug","cup","pup","sun","run","bun","nut","cut","hut","tub","cub","mud","bud","gum","rub","fit",
 "six","mix","wax","yes","fun","tug","dug","yum","kid","rib","rob","sob","job","nod","rod","god","fog","jog","hum","mum","sad","had","pad","lid","hid",
 "rip","dip","sip","tip","nap","lap","gap","ham","ram","yak","wag","nag"]
CVC=[w for w in CVC if w not in ("god","gun")]
def g_mid():
    w=random.choice(CVC); v=w[1]
    return mcq("Which letter is missing?",[v]+others("aeiou",[v],2),pic=PIC.get(w),big=True,say=w,show=f"{w[0]} _ {w[2]}")
def g_end():
    w=random.choice(CVC); c=w[2]
    return mcq("Which letter is missing?",[c]+others("bdgmnpstx",[c],2),pic=PIC.get(w),big=True,say=w,show=f"{w[0]} {w[1]} _")
def g_beg():
    w=random.choice(CVC); c=w[0]
    return mcq("Which letter is missing?",[c]+others("bcdfghjlmnprstvw",[c],2),pic=PIC.get(w),big=True,say=w,show=f"_ {w[1]} {w[2]}")
W.append(lesson("w-missing","Missing Letters","🧩",fill([],[g_mid,g_mid,g_end,g_beg]),"Find the missing sound"))
BW=CVC+["frog","duck","fish","ship","drum","crab","flag","nest","tent","hand","milk","sock","bell","ring","star","tree","moon","coat"]
def g_bw(): return build(random.choice(BW))
W.append(lesson("w-build","Spell the Picture","🖼️",fill([],[g_bw]),"Build words"))
SIGHT_A=["the","a","do","to","today","of","said","says","are","were","was","is","his","has","I","you","your","they","be","he","me","she","we","no",
 "go","so","by","my","here","there","where","love","come","some","one","once","ask","friend","school","put","push","pull","full","house","our","all","and","said2"]
SIGHT_A=[w for w in SIGHT_A if w!="said2"][:50]
SIGHT_B=["what","when","who","why","this","that","with","them","then","from","have","like","little","look","made","make","many","more","now","oh",
 "old","out","over","people","play","saw","see","their","time","too","two","very","want","went","will","help","could","would","should","because",
 "after","again","any","every","eye","many2","water","again2","ball","call"]
SIGHT_B=[w for w in SIGHT_B if not w[-1].isdigit()][:50]
def fake(w):
    vs="aeiou"; out=set()
    for i,c in enumerate(w):
        if c in vs:
            for v in vs:
                if v!=c: out.add(w[:i]+v+w[i+1:])
    if len(w)>2: out.add(w[1]+w[0]+w[2:]); out.add(w[:-2]+w[-1]+w[-2])
    out.add(w+w[-1]); out=[x for x in out if x!=w]
    return out
def sight_gen(pool):
    def g():
        w=random.choice(pool)
        look=[x for x in pool if x!=w and (x[0]==w[0] or abs(len(x)-len(w))<=1)]
        cand=fake(w)+look
        cand=[c for c in dict.fromkeys(cand) if c.lower()!=w.lower()]
        if len(cand)<2: return None
        return mcq("Listen. Tap the word you hear.",[w]+random.sample(cand,2),say=w,big=True)
    return g
W.append(lesson("w-sight1","Tricky Words 1","👀",fill([],[sight_gen(SIGHT_A)]),"Words to know by sight"))
W.append(lesson("w-sight2","Tricky Words 2","👁️",fill([],[sight_gen(SIGHT_B)]),"More words to know by sight"))
SING=["The cat","The dog","My mum","The sky","The cake","Dad","The tree","My bag","The sun","The ball","The water","This book","The baby","The car","My hat"]
PLUR=["The cats","The dogs","My shoes","The birds","We","They","You","The apples","My friends","The cars","The trees","The children","My hands","The boys","The girls"]
PRED=["big","happy","red","here","at school","in the box","on the table","very nice","outside","tired","hungry","ready","green","small","clean"]
def g_isare():
    if random.random()<0.5: s=f"{random.choice(SING)} ___ {random.choice(PRED)}."; return mcq(f"Choose the right word. {s}",["is","are"],big=True,v=["Choose the right word.",spk(s)])
    s=f"{random.choice(PLUR)} ___ {random.choice(PRED)}."; return mcq(f"Choose the right word. {s}",["are","is"],big=True,v=["Choose the right word.",spk(s)])
W.append(lesson("w-isare","Is or Are","⚖️",fill([],[g_isare]),"One thing or many things"))
PRED2=["happy","at the park","sick","late","very kind","hungry","at home","in the garden","tired","sleepy","outside","at the zoo","so funny","wet","cold"]
def g_was():
    if random.random()<0.5: s=f"{random.choice(['I','He','She','It','The cat','My dad','The dog','Mum'])} ___ {random.choice(PRED2)} yesterday."; return mcq(f"Choose the right word. {s}",["was","were"],big=True,v=["Choose the right word.",spk(s)])
    s=f"{random.choice(['We','They','You','The birds','My friends','The kids','The dogs'])} ___ {random.choice(PRED2)} yesterday."; return mcq(f"Choose the right word. {s}",["were","was"],big=True,v=["Choose the right word.",spk(s)])
W.append(lesson("w-waswere","Was or Were","⏪",fill([],[g_was]),"Talking about the past"))
EDV=["jump","play","help","kick","walk","look","cook","paint","climb","wash","call","pull","push","jump2","laugh","open","rain","clean","fill","kiss",
 "pick","lift","milk","land","print","rest","smell","spell","talk","thank","wish","work","yell","melt","hunt","count","plant","crawl","float","shout"]
EDV=[v for v in EDV if v!="jump2"]
def g_ed():
    v=random.choice(EDV); t=random.choice(["Yesterday I ___ .","Last week we ___ .","Yesterday she ___ ."])
    return mcq(f"{t} ({v})",[v+"ed",v+"s" if "she" not in t else v+"ing",v+"ing" if "she" not in t else v],v=[spk(t.replace(" ."," ")),v])
W.append(lesson("w-past","Yesterday Words (-ed)","📅",fill([],[g_ed]),"Doing words in the past"))
NUMW=["one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen","twenty"]
CNT="🍎🍌🐟🐱⭐🎈🚗🐞🍪🌸"
def g_nw1(): i=random.randrange(20); return mcq(f"Which word says {i+1}?",[NUMW[i]]+others(NUMW,[NUMW[i]],2),show=str(i+1),v=["Which word says",NUMW[i]])
def g_nw2(): i=random.randrange(20); return mcq(f"Which number is {NUMW[i]}?",[str(i+1)]+others([str(x) for x in range(1,21)],[str(i+1)],2),big=True,v=["Which number is",NUMW[i]])
def g_nw3():
    i=random.randrange(1,10); e=random.choice(list(CNT.replace("🍎","🍎"))) if False else random.choice(["🍎","🍌","🐟","🐱","⭐","🎈","🚗","🐞","🍪","🌸"])
    return mcq("How many are there?",[NUMW[i]]+others(NUMW[:11],[NUMW[i]],2),pic=e*(i+1))
W.append(lesson("w-numbers","Number Words","🔢",fill([],[g_nw1,g_nw2,g_nw3]),"one to twenty"))
COLS=[("red","🍎"),("red","🍓"),("red","❤️"),("yellow","🍌"),("yellow","🌻"),("yellow","🍋"),("green","🍃"),("green","🐸"),("green","🥦"),("orange","🥕"),
 ("orange","🍊"),("purple","🍇"),("blue","🫐"),("blue","🐳"),("white","☁️"),("white","🥛"),("black","🎩"),("brown","🪵"),("brown","🐻"),("pink","🌸"),("pink","🐷"),("grey","🐘")]
CN=["red","yellow","green","orange","purple","blue","white","black","brown","pink","grey"]
def g_c1(): c,p=random.choice(COLS); return mcq("What colour is this?",[c]+others(CN,[c],2),pic=p)
def g_c2(): c=random.choice(CN); return mcq("Which word is a colour?",[c]+random.sample(["dog","run","big","cup","sit","hat","jump","tree","soft"],2))
def g_c3():
    q,a=random.choice([("What colour is the sky on a sunny day?","blue"),("What colour is grass?","green"),("What colour is snow?","white"),("What colour is a banana?","yellow"),
      ("What colour is a fire truck?","red"),("What colour is a carrot?","orange"),("What colour is coal?","black"),("What colour is chocolate?","brown")])
    return mcq(q,[a]+others(CN,[a],2))
W.append(lesson("w-colours","Colour Words","🌈",fill([],[g_c1,g_c2,g_c3]),"Read colour names"))
QW=[("___ is the {n}?","Where",["bag","cat","ball","shoe","book","park","toilet","teacher"]),("___ is your {n}?","Who",["teacher","best friend","sister","brother"]),
 ("___ is your {n}?","When",["birthday","lunch","bedtime","swimming lesson","holiday"]),("___ is your {n}?","What",["name","favourite colour","favourite food","pet's name"]),
 ("___ are you {n}?","Why",["sad","late","crying","laughing","wet"])]
def g_qw1():
    t,a,ns=random.choice(QW); s=t.format(n=random.choice(ns))
    if a=="Where" and "teacher" in s: return None
    return mcq(f"Choose the right word. {s}",[a]+others(["Who","What","Where","When","Why"],[a],2),v=["Choose the right word.",spk(s)])
def g_qw2():
    q,o=random.choice([("Which word asks about a person?",["Who","When","What"]),("Which word asks about a place?",["Where","Who","Why"]),("Which word asks about time?",["When","Where","Who"]),
      ("Which word asks for a reason?",["Why","Where","Who"]),("Which word asks about a thing?",["What","Who","When"])])
    return mcq(q,o)
W.append(lesson("w-qwords","Question Words","🙋",fill([],[g_qw1,g_qw1,g_qw2]),"Who, what, where, when, why"))
WB={"id":"workbook","title":"Workbook Practice","sub":"Workbook 1","e":"📒","color":"#ffcc00","lessons":W}

# ======================================================================= SPELLING SKILLS
S=[]
def pattern_lesson(id,title,e,words,pats,alts,sub,others_pool=None):
    """4 question kinds per word: build, pick spelling, fill gap, find the word with the pattern."""
    words=list(dict.fromkeys(words))
    def which_pat(w): return next((p for p in sorted(pats,key=len,reverse=True) if p in w),None)
    def g_b(): return build(random.choice(words))
    def g_s():
        w=random.choice(words); p=which_pat(w)
        if not p: return None
        wrong=[w.replace(p,a,1) for a in alts if a!=p]
        wrong=[x for x in dict.fromkeys(wrong) if x!=w and not real(x)]
        if len(wrong)<2:
            extra=[w[:-1] if len(w)>3 else w+"e", w+w[-1]]; wrong+= [x for x in extra if x!=w and not real(x) and x not in wrong]
        if len(wrong)<2: return None
        return mcq("Listen. Which spelling is right?",[w]+random.sample(wrong,2),pic=PIC.get(w),say=w,big=True)
    def g_g():
        w=random.choice(words); p=which_pat(w)
        if not p: return None
        blank=w.replace(p,"_"*len(p),1); opts=list(dict.fromkeys([p]+[a for a in alts if a!=p]))
        if len(opts)<3: opts=list(dict.fromkeys(opts+[a for a in ["a","e","o","u","i"] if a!=p]))
        return mcq("Which letters fill the gap?",opts[:3] if p in opts[:3] else [p]+opts[1:3],pic=PIC.get(w),say=w,big=True,show=" ".join(blank))
    def g_f():
        w=random.choice(words); p=which_pat(w); pool=others_pool or [x for x in OTHERS if not any(q in x for q in pats)]
        if not p: return None
        return mcq(f"Which word has {p}?",[w]+random.sample(pool,2),v=["Which word has"," ".join(p)])
    return lesson(id,title,e,fill([],[g_b,g_s,g_s,g_g,g_f]),sub)
OTHERS=["dog","sun","cup","man","pig","run","red","hat","map","bus","top","jam","pen","log","fun","bed","sit","box","web","rug","lip","ten","fan","hop","mud"]
SPL=[
 ("s-ff","ff, ll, ss, zz","🐝",["bell","hill","doll","kiss","mess","dress","buzz","fizz","puff","cliff","shell","well","fell","tell","spell","smell","yell","ball",
   "tall","wall","fall","call","grass","glass","class","cross","miss","boss","less","huff","off","stuff","cuff","jazz","fuzz","fill","will","spill","still","doll"],
   ["ff","ll","ss","zz"],["f","l","s","z"],"Double letters at the end"),
 ("s-ck","ck","🦆",["duck","sock","back","kick","lock","neck","truck","rock","chick","sick","pick","lick","tick","black","clock","pack","sack","track","snack",
   "stuck","luck","deck","peck","dock","block","quick","brick","stick","trick","shock","knock","jacket","pocket","rocket","ticket"],["ck"],["k","c","kk"],"ck after a short sound"),
 ("s-nk","nk","🦨",["bank","pink","wink","sink","honk","think","drink","skunk","trunk","tank","thank","blank","drank","sank","link","mink","blink","stink",
   "ink","bunk","junk","sunk","chunk","plank","spank","shrink","clink","dunk","hunk","monk"],["nk"],["ngk","nc","ng"],"Words ending in nk"),
 ("s-ng","ng","💍",["ring","king","sing","long","song","swing","hang","wing","thing","bring","sting","spring","string","bang","sang","rang","gang","fang",
   "lung","rung","sung","hung","strong","wrong","along","going","morning","evening","pong","ding"],["ng"],["n","nk","ngg"],"Words ending in ng"),
 ("s-tch","tch","🧙",["catch","match","fetch","patch","witch","ditch","hutch","pitch","stitch","switch","watch","notch","sketch","stretch","itch","hatch",
   "latch","batch","snatch","scratch","clutch","crutch","kitchen","butcher","hitch"],["tch"],["ch","sh","tsh"],"tch after a short sound"),
 ("s-ve","ve","🧤",["have","live","give","love","glove","five","dive","above","drive","hive","alive","shove","dove","wave","cave","save","gave","brave",
   "stove","move","sleeve","twelve","solve","olive","curve"],["ve"],["v","f","ff"],"Words never end in v"),
]
for id,t,e,ws,ps,al,sub in SPL: S.append(pattern_lesson(id,t,e,ws,ps,al,sub))
S.append(pattern_lesson("s-ai","ai and ay","🚂",["rain","wait","train","paint","snail","tail","sail","mail","nail","pain","chain","brain","main","plain","day","play","say",
  "tray","away","way","may","stay","pray","clay","hay","pay","spray","today","Sunday","birthday"],["ai","ay"],["ay","ai","a","ae"],"The long a sound"))
S.append(pattern_lesson("s-ee","ee and ea","🐑",["see","tree","green","sheep","bee","sea","dream","beach","team","leaf","feet","seed","weed","need","week","sleep",
  "jeep","keep","teeth","queen","eat","seat","heat","cream","bean","clean","read","peach","speak","teach"],["ee","ea"],["ea","ee","e","ie"],"The long e sound"))
S.append(pattern_lesson("s-igh","igh, ie and y","🌃",["night","light","bright","right","high","sight","fight","might","tight","flight","tie","pie","lie","die",
  "cried","tried","my","fly","cry","sky","dry","try","shy","why","spy","fry"],["igh","ie","y"],["ie","igh","i","y"],"The long i sound"))
S.append(pattern_lesson("s-oa","oa, ow and oe","⛵",["boat","coat","road","goat","soap","toad","load","float","coach","toast","snow","slow","grow","show","blow",
  "glow","flow","bow","row","window","yellow","pillow","toe","goes","doe","hoe","foe","woe"],["oa","ow","oe"],["ow","oa","o","oe"],"The long o sound"))
S.append(pattern_lesson("s-oo","oo","🌙",["moon","food","zoo","spoon","book","look","foot","good","cook","boot","roof","pool","room","soon","tooth","broom","hook",
  "wood","took","wool","hood","shook","noon","cool","tool","stool"],["oo"],["u","ew","ou"],"Long and short oo"))
S.append(pattern_lesson("s-ar","ar","⭐",["car","star","park","farm","jar","shark","card","garden","arm","art","bark","dark","hard","yard","barn","cart","part",
  "start","smart","march","party","scarf","sharp","harp","far","tar"],["ar"],["a","or","er"],"The ar sound"))
S.append(pattern_lesson("s-or","or, aw and ore","🐴",["fork","horse","born","sort","corn","short","storm","sport","north","fort","jaw","claw","draw","straw",
  "saw","yawn","lawn","crawl","dawn","more","shore","store","snore","core","score","before","wore","tore"],["or","aw","ore"],["aw","or","ore","oor"],"The or sound"))
S.append(pattern_lesson("s-ur","er, ir and ur","🐦",["her","better","letter","sister","after","under","winter","bird","girl","first","shirt","skirt","third","dirt",
  "stir","burn","turn","nurse","hurt","church","curl","fur","purple","surf","Thursday"],["er","ir","ur"],["ir","ur","er"],"The ur sound"))
S.append(pattern_lesson("s-ow","ou and ow","🐮",["out","house","cloud","mouth","shout","loud","proud","round","sound","found","ground","count","mouse","cow",
  "now","town","brown","down","owl","crown","frown","clown","gown","how","wow","flower","tower"],["ou","ow"],["ow","ou","o","oo"],"The ow sound"))
S.append(pattern_lesson("s-oi","oi and oy","🧸",["coin","oil","point","boil","soil","join","noise","voice","spoil","foil","toilet","moist","joint","boy","toy",
  "enjoy","joy","annoy","royal","oyster","destroy","cowboy","loyal","employ"],["oi","oy"],["oy","oi","o","ou"],"The oy sound"))
def magic_lesson(id,title,e,pairs,vowel,sub):
    words=[b for _,b in pairs]
    def g1():
        a,b=random.choice(pairs); return mcq(f"Add magic e to {a}. What word do you get?",[b,a+"a",a+"y"],pic=PIC.get(b),big=True,v=["Add magic e to",a,"What word do you get?"])
    def g2(): return build(random.choice(words))
    def g3():
        a,b=random.choice(pairs)
        wrong=[x for x in [a+"e"[0:0]+"", b[:-1]+"ee"] if x!=b]
        opts=[b,a,b[0]+{"a":"ai","i":"igh","o":"oa","u":"oo"}[vowel]+b[2:-1]]
        if len(set(opts))<3: return None
        return mcq("Listen. Which spelling is right?",opts,pic=PIC.get(b),say=b,big=True)
    def g4():
        a,b=random.choice(pairs)
        if random.random()<0.5: return mcq(f"Which word has a magic e?",[b,a,random.choice(OTHERS)])
        return mcq(f"Does {a} have a magic e?",["No","Yes"],v=["Does",a,"have a magic e?"])
    return lesson(id,title,e,fill([],[g1,g2,g3,g3,g4]),sub)
S.append(magic_lesson("s-ae","a-e","🎂",[("cap","cape"),("tap","tape"),("can","cane"),("mad","made"),("hat","hate"),("pan","pane"),("man","mane"),("plan","plane"),
  ("van","vane"),("rat","rate"),("fad","fade"),("gap","gape"),("at","ate"),("past","paste"),("", "cake"),("","game"),("","name"),("","gate"),("","lake"),("","snake"),
  ("","face"),("","wave"),("","cave"),("","plate"),("","shape")][:14]+[(w[:-1] if False else w[:-2]+w[-2], w) for w in []],"a","Magic e makes a say its name"))
S.append(magic_lesson("s-ie","i-e","🪁",[("kit","kite"),("pin","pine"),("bit","bite"),("hid","hide"),("rid","ride"),("dim","dime"),("fin","fine"),("rip","ripe"),
  ("slid","slide"),("spin","spine"),("twin","twine"),("win","wine")],"i","Magic e makes i say its name"))
S.append(magic_lesson("s-oe","o-e and u-e","🦴",[("hop","hope"),("not","note"),("rob","robe"),("cub","cube"),("tub","tube"),("rod","rode"),("cod","code"),
  ("glob","globe"),("slop","slope"),("us","use"),("cut","cute"),("dun","dune")],"o","Magic e makes o and u say their names"))
for l in S:
    if l["id"]=="s-oe":
        for q in l["q"]:
            if q["t"]=="mcq" and q["q"]=="Listen. Which spelling is right?" and q.get("s","").startswith(("c","t","u","d")) and q["s"] in ("cube","tube","use","cute","dune"):
                w=q["s"]; q["o"]=[w,w[:-1],w[0]+"oo"+w[2:-1]]
KW=["kit","kid","skin","kite","key","king","kick","kettle","keep","kiss","kitten","sky","skip","ink","tank","kennel","kind","kiwi","Kevin","koala"]
CW=["cat","cot","cup","cub","cap","can","cake","cow","cold","cut","cook","car","coat","coin","cub","camel","comb","corn","cute","cart"]
def g_k():
    if random.random()<0.5:
        w=random.choice([x for x in KW if x[0]=="k"]); wrong="c"+w[1:]
        return mcq("Listen. Which spelling is right?",[w,wrong],pic=PIC.get(w),big=True,say=w)
    w=random.choice(CW); wrong="k"+w[1:]
    return mcq("Listen. Which spelling is right?",[w,wrong],pic=PIC.get(w),big=True,say=w)
def g_k2():
    w=random.choice(KW+CW); a="k" if w in KW else "c"
    if w.startswith("s") or w.startswith("i") or w.startswith("t") or w=="Kevin": return None
    return mcq("Which letter starts the word?",[a,"c" if a=="k" else "k"],pic=PIC.get(w),big=True,say=w,show="_ "+" ".join(w[1:]))
def g_k3(): return mcq("Before e, i and y we usually use…",["k","c"],big=True)
def g_k4():
    k=random.choice([x for x in KW if x[0]=="k"]); c1,c2=random.sample(CW,2)
    return mcq("Which word starts with k?",[k,c1,c2],v=["Which word starts with","k"])
def g_k5():
    c=random.choice(CW); k1,k2=random.sample([x for x in KW if x[0]=="k"],2)
    return mcq("Which word starts with c?",[c,k1,k2],v=["Which word starts with","c"])
def g_k6(): return build(random.choice([x for x in KW+CW if x.islower() and len(x)<=5]))
S.append(lesson("s-kc","k or c","🔑",fill([],[g_k,g_k,g_k2,g_k2,g_k3,g_k4,g_k5,g_k6]),"Use k before e, i and y"))
def g_spl():
    w=random.choice(REG+ES); p=plural(w); wr=[w+"es" if not p.endswith("es") else w+"s"]
    return mcq(f"Add s or es. One {w}, two…",[p]+wr,pic=PIC.get(w),v=["Add s or es.","One",w,"two"])
S.append(lesson("s-plural","Adding s and es","➕",fill([],[g_spl,g_pl2]),"es after s, x, z, sh, ch"))
INGV=["help","jump","sing","play","cook","look","hunt","read","eat","kick","walk","fish","paint","climb","wash","push","pull","drink","sleep","rain","shout","talk","work","yell","melt"]
EDV2=["help","jump","play","cook","look","hunt","kick","walk","fish","paint","climb","wash","push","pull","rain","shout","talk","work","yell","melt","fill","land"]
def g_ing():
    v=random.choice(INGV); return mcq(f"Add ing to {v}.",[v+"ing",v+v[-1]+"ing",v+"eing"],v=["Add i n g to",v])
def g_ed2():
    v=random.choice(EDV2); return mcq(f"Add ed to {v}.",[v+"ed",v+"d" if not v.endswith("e") else v+"ed2",v+v[-1]+"ed"],v=["Add e d to",v])
def g_now():
    v=random.choice(EDV2)
    if random.random()<0.5: return mcq("Which word means it is happening now?",[v+"ing",v+"ed"],v=["Which word means it is happening now?"])
    return mcq("Which word means it happened yesterday?",[v+"ed",v+"ing"],v=["Which word means it happened yesterday?"])
def g_ingb():
    v=random.choice([x for x in EDV2 if len(x)<=4]); w=v+random.choice(["ing","ed"])
    return build(w)
S.append(lesson("s-inged","Adding -ing and -ed","🏃",fill([],[g_ing,g_ed2,g_now,g_ingb]),"No change to the root word"))
ADJ_ER=["tall","fast","small","quick","long","cold","high","short","old","loud","soft","dark","kind","young","rich","deep","neat","clean","slow","warm","smart","strong","bright","light","sweet","cool","thick","weak","sharp","proud","low","hard","near","fresh","calm","quiet","clear"]
def g_er():
    a=random.choice(ADJ_ER); k=random.random()
    if k<0.4: return mcq(f"Add er to {a}.",[a+"er",a+"r",a+a[-1]+"er"],v=["Add e r to",a])
    if k<0.8: return mcq(f"Add est to {a}.",[a+"est",a+"st",a+a[-1]+"est"],v=["Add e s t to",a])
    return mcq(f"Which word means the most {a}?",[a+"est",a+"er",a],v=["Which word means the most",a])
def g_erb(): a=random.choice([x for x in ADJ_ER if len(x)<=5]); return build(a+random.choice(["er","est"]))
S.append(lesson("s-erest","Adding -er and -est","🏆",fill([],[g_er,g_er,g_erb]),"Comparing things"))
UNW=["happy","kind","lock","do","tie","pack","well","safe","fair","fit","lucky","tidy","zip","wrap","load","fold","true","even","like","seen","wise","dress","plug","sure","friendly","cover","button","hook","able","afraid","clear","done","real","usual","healthy","paid","cut"]
def g_un():
    w=random.choice(UNW); k=random.random()
    if k<0.4: return mcq(f"Add un to {w}.",["un"+w,"on"+w,"un"+w[:-1] if len(w)>3 else "unn"+w],v=["Add u n to",w])
    if k<0.75: return mcq(f"What does un{w} mean?",[f"not {w}" if w in("happy","kind","well","safe","fair","fit","lucky","tidy","true","even","wise","sure","friendly","seen","able","afraid","clear","done","real","usual","healthy","paid","cut") else f"the opposite of {w}",f"very {w}",f"{w} again"],v=["What does",f"un{w}","mean?"])
    return mcq(f"What is the opposite of {w}?",["un"+w,"re"+w,"dis"+w],v=["What is the opposite of",w])
def g_unb(): return build("un"+random.choice([x for x in UNW if len(x)<=4]))
S.append(lesson("s-un","Adding un-","🔓",fill([],[g_un,g_un,g_unb]),"un- means not"))
CMP=[("foot","ball"),("sun","shine"),("rain","bow"),("snow","man"),("bed","room"),("cup","cake"),("play","ground"),("farm","yard"),("sun","flower"),("star","fish"),
 ("pan","cake"),("tooth","brush"),("hand","bag"),("bath","room"),("pop","corn"),("butter","fly"),("lady","bird"),("dog","house"),("fire","man"),("mail","box"),
 ("rain","coat"),("tea","pot"),("bed","time"),("week","end"),("some","one"),("in","side"),("out","side"),("black","board"),("lip","stick"),("sea","shell")]
def g_cm1():
    a,b=random.choice(CMP); w=a+b; return mcq(f"{a} + {b} =",[w,a+b[:-1] if len(b)>3 else a+b+b[-1],a[:-1]+b if len(a)>2 else a+a[-1]+b],pic=PIC.get(w),v=[a,"and",b,"makes"])
def g_cm2():
    a,b=random.choice(CMP); w=a+b; c,d=random.choice([x for x in CMP if x!=(a,b)])
    return mcq(f"Which two words make {w}?",[f"{a} + {b}",f"{c} + {b}" if c!=a else f"{a} + {d}",f"{a} + {d}" if d!=b else f"{c} + {d}"],v=["Which two words make",w])
S.append(lesson("s-compound","Compound Words","🧩",fill([],[g_cm1,g_cm2]),"Two words make one"))
DAYS=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
MONTHS=["January","February","March","April","May","June","July","August","September","October","November","December"]
BADS={"Monday":["Munday","Mondy"],"Tuesday":["Tusday","Teusday"],"Wednesday":["Wensday","Wednsday"],"Thursday":["Thirsday","Thursdy"],"Friday":["Fryday","Fridy"],
 "Saturday":["Saterday","Satarday"],"Sunday":["Sonday","Sundy"]}
def g_d1(): i=random.randrange(7); return mcq(f"Which day comes after {DAYS[i]}?",[DAYS[(i+1)%7]]+others(DAYS,[DAYS[(i+1)%7],DAYS[i]],2),v=["Which day comes after",DAYS[i]])
def g_d2(): i=random.randrange(7); return mcq(f"Which day comes before {DAYS[i]}?",[DAYS[i-1]]+others(DAYS,[DAYS[i-1],DAYS[i]],2),v=["Which day comes before",DAYS[i]])
def g_d3(): d=random.choice(DAYS); return mcq("Listen. Which spelling is right?",[d]+BADS[d],say=d,big=True)
def g_d4(): i=random.randrange(5); return seq(DAYS[i:i+3],"Put the days in order.")
def g_d5(): i=random.randrange(11); return mcq(f"Which month comes after {MONTHS[i]}?",[MONTHS[i+1]]+others(MONTHS,[MONTHS[i+1],MONTHS[i]],2),v=["Which month comes after",MONTHS[i]])
def g_d6():
    q,o=random.choice([("How many days are in a week?",["seven","five","ten"]),("Days of the week start with a…",["capital letter","small letter","number"]),
      ("Which two days are the weekend?",["Saturday and Sunday","Monday and Friday","Tuesday and Thursday"]),("How many months are in a year?",["twelve","seven","ten"])])
    return mcq(q,o)
S.append(lesson("s-days","Days and Months","📅",fill([],[g_d1,g_d2,g_d3,g_d4,g_d5,g_d6]),"Spell and order the days"))
S.append(pattern_lesson("s-wh","wh and ph","🐬",["when","which","wheel","white","whale","what","where","why","whip","whisper","wheat","whisk","while",
  "phone","dolphin","alphabet","elephant","photo","graph","phonics","trophy","Sophie"],["wh","ph"],["w","f","v"],"wh and ph sounds"))
ORDER=["s-ff","s-ck","s-nk","s-ng","s-tch","s-ve","s-plural","s-inged","s-erest","s-un","s-compound","s-ai","s-ee","s-igh","s-oa","s-oo","s-ar","s-or","s-ur","s-ow","s-oi","s-ae","s-ie","s-oe","s-wh","s-kc","s-days"]
S=sorted(S,key=lambda x:ORDER.index(x["id"]))
SPELL={"id":"spelling","title":"Spelling Skills","sub":"Pupil Book 1","e":"🐝","color":"#af52de","lessons":S}

# ======================================================================= STORY BOOKS
def story_lessons(prefix, facts, tf, events, extra_gens, titles):
    """facts: (question, [right, wrong, wrong]); tf: (statement, True/False); events: story in order."""
    def g_fact(): q,o=random.choice(facts); return mcq(q,o)
    def g_tf():
        s,t=random.choice(tf); return mcq(f"True or false? {s}",["True","False"] if t else ["False","True"],v=["True or false?",s])
    def g_seq():
        idx=sorted(random.sample(range(len(events)),3)); return seq([events[i] for i in idx],"Put the story in order.")
    def g_first():
        a,b=sorted(random.sample(range(len(events)),2)); return mcq("Which happens first in the story?",[events[a],events[b]])
    def g_last():
        a,b=sorted(random.sample(range(len(events)),2)); return mcq("Which happens later in the story?",[events[b],events[a]])
    L1=lesson(prefix+"-who",titles[0][0],titles[0][1],fill([],[g_fact,g_fact,g_tf,g_tf,g_first,g_last]),titles[0][2])
    L2=lesson(prefix+"-what",titles[1][0],titles[1][1],fill([],[g_seq,g_seq,g_seq,g_first,g_last,g_tf]),titles[1][2])
    L3=lesson(prefix+"-more",titles[2][0],titles[2][1],fill([],extra_gens),titles[2][2])
    return [L1,L2,L3]
def rhyme_gen(words):
    fams={f:ws for f,ws in FAM.items()}
    def g():
        w=random.choice(words); f=next((k for k,ws in FAM.items() if w in ws),None)
        if not f: return None
        b=random.choice([x for x in FAM[f] if x!=w]); wr=random.sample([x for g_,ws in FAM.items() if g_!=f for x in ws],2)
        return mcq(f"Which word rhymes with {w}?",[b]+wr,pic=PIC.get(w),v=["Which word rhymes with",w])
    return g

GR_FACTS=[("Who walks in the deep, dark wood?",["a mouse","a cat","a bear"]),("Which animal does the mouse meet first?",["a fox","an owl","a snake"]),
 ("Which animal does the mouse meet second?",["an owl","a fox","a snake"]),("Which animal does the mouse meet third?",["a snake","an owl","a fox"]),
 ("What do the fox, owl and snake want to do?",["eat the mouse","play with the mouse","sing to the mouse"]),("Where does the snake live?",["in a log pile","in a treetop","under the ground"]),
 ("Where does the owl live?",["in a treetop","in a log pile","in the sea"]),("Where does the fox live?",["under the ground","in a treetop","in a boat"]),
 ("Who does the mouse make up to scare the animals?",["the Gruffalo","a lion","a giant"]),("Is the Gruffalo real at first?",["No, the mouse made him up","Yes"]),
 ("Who does the mouse really meet in the wood?",["the Gruffalo","a dragon","a wolf"]),("What does the Gruffalo want to eat?",["the mouse","a cake","some leaves"]),
 ("Who walks behind the mouse through the wood?",["the Gruffalo","the fox","the owl"]),("Why do the animals run away at the end?",["They see the Gruffalo","They hear thunder","They are tired"]),
 ("Who is scared of the mouse at the end?",["the Gruffalo","the nut","the tree"]),("What does the mouse eat at the end?",["a nut","a cake","a fish"]),
 ("Which word best describes the mouse?",["clever","lazy","grumpy"]),("Which word best describes the wood?",["deep and dark","sunny and bright","wet and sandy"]),
 ("What colour are the Gruffalo's eyes?",["orange","blue","green"]),("What colour are the prickles on his back?",["purple","yellow","red"]),
 ("What colour is the Gruffalo's tongue?",["black","pink","white"]),("What does the Gruffalo have on his nose?",["a wart","a hat","a flower"]),
 ("Is the Gruffalo big or small?",["big","small"]),("Who is the smallest animal in the story?",["the mouse","the fox","the Gruffalo"]),
 ("Who is the biggest animal in the story?",["the Gruffalo","the mouse","the owl"])]
GR_TF=[("The mouse meets a fox.",True),("The mouse meets a lion.",False),("The owl lives in a treetop.",True),("The snake lives in a treetop.",False),
 ("The mouse is clever.",True),("The fox wants to be the mouse's friend.",False),("The Gruffalo has orange eyes.",True),("The Gruffalo is tiny.",False),
 ("The animals are scared of the Gruffalo.",True),("The mouse is scared at the end.",False),("The mouse eats a nut at the end.",True),("The story happens in a wood.",True),
 ("The story happens at the beach.",False),("The mouse made up the Gruffalo.",True),("The Gruffalo runs away from the mouse.",True),("The snake invites the mouse for a feast.",True),
 ("The mouse is bigger than the fox.",False),("The Gruffalo has purple prickles.",True),("The owl eats the mouse.",False),("The Gruffalo is real.",True)]
GR_EV=["The mouse walks into the deep, dark wood.","The mouse meets the fox.","The mouse meets the owl.","The mouse meets the snake.",
 "The mouse meets the real Gruffalo.","The mouse and the Gruffalo walk through the wood.","The animals run away.","The Gruffalo runs away.","The mouse eats a nut."]
HOMES=[("Where does a bird live?",["in a nest","in a pond","in a hole"]),("Where does a fish live?",["in water","in a tree","in a cave"]),
 ("Where does a bee live?",["in a hive","in a nest","in the sea"]),("Where does a rabbit live?",["in a burrow","in a tree","in a pond"]),
 ("Where does a spider live?",["on a web","in the sea","in a hive"]),("Where does a bear sleep in winter?",["in a cave","in a nest","in a pond"]),
 ("Where does a dog sleep?",["in a kennel","in a hive","in a web"]),("Where does a horse live?",["in a stable","in a nest","in a hive"])]
def g_home(): q,o=random.choice(HOMES); return mcq(q,o)
def g_animal():
    a,b,c=random.sample(["mouse","fox","owl","snake","bear","cat","dog","frog","duck","rabbit","horse","sheep","lion","tiger","monkey","whale"],3)
    return mcq("Which animal is this?",[a,b,c],pic=PIC.get(a),big=False) if PIC.get(a) else None
GRUF={"id":"gruffalo","title":"The Gruffalo","sub":"Story questions","e":"🐭","color":"#a2845e","lessons":story_lessons("g",GR_FACTS,GR_TF,GR_EV,
  [rhyme_gen(["mouse","fox","log","tree","wood","cake","snake","night","rock","moon"]),g_home,g_animal,g_animal],
  [("Who Is in the Story?","🌲","Characters, setting and details"),("What Happens?","💭","Story order"),("Animals and Rhymes","🦊","Animal homes and rhyming words")])}
GRUF["lessons"][2]["q"]=GRUF["lessons"][2]["q"]

CT_FACTS=[("Who tells the story?",["a boy","the fish","the mother"]),("What is the name of the boy's sister?",["Sally","Sam","Sue"]),
 ("Why are the children inside?",["It is raining","They are sick","It is night"]),("Who comes into the house?",["the Cat in the Hat","a dog","their friend"]),
 ("Which pet says the Cat should go?",["the fish","the bird","the cat"]),("What are the two little creatures called?",["Thing One and Thing Two","Big and Small","Red and Blue"]),
 ("Where is the children's mother?",["She is out for the day","She is asleep","She is in the garden"]),("What colours are the Cat's hat?",["red and white","green and blue","black"]),
 ("What does the Cat want to do?",["have fun","go to sleep","read a book"]),("What do Thing One and Thing Two fly in the house?",["kites","planes","balloons"]),
 ("Does the fish like what the Cat does?",["No","Yes"]),("Who catches Thing One and Thing Two with a net?",["the boy","the mother","the fish"]),
 ("How does the Cat clean up the mess?",["with a machine","with a mop","he doesn't"]),("Who comes home at the end?",["the mother","the father","the teacher"]),
 ("What is the weather like in the story?",["rainy","sunny","snowy"]),("What does the Cat wear around his neck?",["a bow tie","a scarf","a necklace"]),
 ("What does the Cat bring in with Thing One and Thing Two?",["a big box","a bike","a bag of apples"]),("How do the children feel about the mess?",["worried","sleepy","hungry"]),
 ("What would be the kind thing to do after a mess?",["clean it up","hide it","blame the fish"]),("Where does the fish live?",["in a bowl","in a tree","in a box"])]
CT_TF=[("It is a rainy day.",True),("It is a sunny day.",False),("The Cat wears a tall hat.",True),("The fish likes the Cat's games.",False),("Thing One and Thing Two fly kites.",True),
 ("The house gets very messy.",True),("The mother is home all day.",False),("The Cat cleans up before the mother comes home.",True),("The boy has a sister called Sally.",True),
 ("The Cat is a dog.",False),("The fish lives in a bowl.",True),("The children go to the park.",False),("Thing One and Thing Two come out of a box.",True),
 ("The boy catches the Things with a net.",True),("The Cat has a bow tie.",True),("Thing One and Thing Two are big.",False),
 ("The Things shake hands with the children.",True),("The children have nothing to do at the start.",True),("There is snow in the story.",False),("The Cat falls down.",True),("The story has lots of rhyming words.",True),("The Cat brings a big box.",True),("The fish wants the Cat to stay.",False),("The mother comes home at the end.",True)]
CT_EV=["The children sit inside on a rainy day.","The Cat in the Hat comes in.","The fish says the Cat must go.","The Cat brings in a big box.",
 "Thing One and Thing Two fly kites in the house.","The boy catches the Things with a net.","The Cat cleans up the mess.","The mother comes home."]
CAT={"id":"cathat","title":"The Cat in the Hat","sub":"Story questions","e":"🎩","color":"#ff3b30","lessons":story_lessons("c",CT_FACTS,CT_TF,CT_EV,
  [rhyme_gen(["cat","hat","fish","box","fox","play","ball","cake","fun","sun","bed","ring","king","well","tall","pot"])],
  [("Who Is in the Story?","🐱","Characters, setting and details"),("What Happens?","🧹","Story order"),("Rhyming Fun","🎵","This book is full of rhymes")])}

WT_FACTS=[("What is the boy's name?",["Max","Sam","Tom"]),("What does Max wear?",["a wolf suit","a bear suit","a cat suit"]),
 ("Why is Max sent to his room?",["He makes mischief","He is tired","He is hungry"]),("What does Max miss when he goes to bed?",["his supper","his bath","his story"]),
 ("What grows in Max's room?",["a forest","a flower","a mountain"]),("How does Max travel to the Wild Things?",["in a boat","in a car","on a plane"]),
 ("What do the Wild Things make Max?",["their king","their dinner","their pet"]),("How does Max tame the Wild Things?",["He stares into their eyes","He sings to them","He gives them food"]),
 ("What do Max and the Wild Things have together?",["a wild party","a nap","a bath"]),("Why does Max want to go home?",["He feels lonely","He is scared","He is cold"]),
 ("What does Max smell that makes him think of home?",["good things to eat","flowers","rain"]),("What is waiting in Max's room?",["his supper","a Wild Thing","his dad"]),
 ("Is his supper still hot?",["Yes","No"]),("What does the hot supper show?",["Someone still loves Max","Max is a king","The forest is real"]),
 ("Who calls Max a wild thing?",["his mother","his teacher","the boat"]),("What do the Wild Things do when Max leaves?",["They ask him to stay","They go to sleep","They laugh"]),
 ("Where do the Wild Things live?",["far across the sea","in Max's house","at school"]),("What does Max wear on his head as king?",["a crown","a helmet","a cap"])]
WT_TF=[("Max wears a wolf suit.",True),("Max wears a bear suit.",False),("A forest grows in Max's room.",True),("Max goes by car.",False),("The Wild Things make Max their king.",True),
 ("Max is scared of the Wild Things.",False),("Max feels lonely.",True),("Max stays with the Wild Things forever.",False),("Max's supper is still hot.",True),
 ("Max sails in a boat.",True),("Max is sent to bed without supper.",True),("The Wild Things have big teeth and claws.",True),("Max is a girl.",False),("Max goes home at the end.",True)]
WT_EV=["Max puts on his wolf suit.","Max makes mischief.","Max is sent to his room.","A forest grows in his room.","Max sails to where the Wild Things are.",
 "The Wild Things make Max their king.","They have a wild party.","Max feels lonely.","Max sails home.","Max finds his supper, still hot."]
FEEL=[("😀","happy"),("😢","sad"),("😠","angry"),("😨","scared"),("😴","sleepy"),("😮","surprised"),("🥰","loved"),("😕","worried")]
SITU=[("How would you feel on your birthday?","happy"),("How would you feel if you lost your toy?","sad"),("How would you feel in a dark room alone?","scared"),
 ("How would you feel if someone broke your toy?","angry"),("How would you feel at bedtime?","sleepy"),("How does Max feel when he is sent to his room?","angry"),
 ("How does Max feel when he wants to go home?","lonely"),("How does Max feel when he finds his supper?","happy")]
def g_feel1(): e,f=random.choice(FEEL); return mcq("How does this face feel?",[f]+others([x for _,x in FEEL],[f],2),pic=e)
def g_feel2(): e,f=random.choice(FEEL); return mcq(f"Which face shows {f}?",[e]+others([x for x,_ in FEEL],[e],2),big=True,v=["Which face shows",f])
def g_feel3(): q,a=random.choice(SITU); return mcq(q,[a]+others(["happy","sad","scared","angry","sleepy","lonely"],[a],2))
def g_feel4():
    q,o=random.choice([("What can you do when you feel angry?",["take deep breaths","break things","shout at friends"]),("What can you do when a friend is sad?",["give them a hug","laugh at them","walk away"]),
      ("Lonely means…",["missing other people","very hungry","very tall"]),("The opposite of wild is…",["calm","loud","big"]),("What can you do when you feel scared?",["tell a grown-up","hide forever","shout"])])
    return mcq(q,o)
WILD={"id":"wild","title":"Where the Wild Things Are","sub":"Story questions","e":"👑","color":"#34c759","lessons":story_lessons("w",WT_FACTS,WT_TF,WT_EV,
  [g_feel1,g_feel2,g_feel3,g_feel4],
  [("Who Is in the Story?","🐺","Max and the Wild Things"),("What Happens?","🛶","Story order"),("Feelings","😊","Talking about how we feel")])}

LB_FACTS=[("What do the ladybugs want to eat?",["aphids","leaves","cake"]),("How does the grouchy ladybug behave?",["She won't share","She is kind","She is sleepy"]),
 ("What does the friendly ladybug want to do?",["share the aphids","fight","fly away"]),("Who does the grouchy ladybug want to fight?",["someone bigger","only the friendly ladybug","nobody"]),
 ("Which is the biggest animal she meets?",["a whale","a snake","a bird"]),("What sends the ladybug back to the leaf?",["the whale's tail","the wind","a bird"]),
 ("What does the grouchy ladybug say at the end?",["Thank you","Go away","I am bigger"]),("What is the lesson of the story?",["Be kind and share","Always fight","Eat fast"]),
 ("Where do the ladybugs find the aphids?",["on a leaf","in the sea","in a house"]),("What kind of animal is a ladybug?",["an insect","a fish","a bird"]),
 ("How many legs does a ladybug have?",["six","four","eight"]),("What does the grouchy ladybug say to each animal?",["Want to fight?","Good morning","I'm hungry"]),
 ("What happens to the grouchy ladybug at the end?",["She is tired, wet and hungry","She becomes a whale","She goes to school"]),
 ("Who shares the aphids at the end?",["both ladybugs","only the whale","nobody"]),("What do we see on the clock on each page?",["the time","the weather","a map"]),
 ("Does the grouchy ladybug really fight the big animals?",["No, she flies away","Yes, every time"]),("What does grouchy mean?",["grumpy","happy","sleepy"])]
LB_TF=[("The grouchy ladybug wants to share.",False),("The friendly ladybug wants to share.",True),("The ladybug meets a whale.",True),("The whale's tail slaps the ladybug.",True),
 ("The ladybug says thank you at the end.",True),("The ladybug fights every animal.",False),("Aphids are on the leaf.",True),("The story shows the time on clocks.",True),
 ("A ladybug is an insect.",True),("The grouchy ladybug is kind at the start.",False),("The animals get bigger and bigger.",True),("The ladybug lives in the sea.",False),
 ("The ladybug meets an elephant.",True),("The ladybug meets a gorilla.",True),("The ladybug meets a sparrow.",True),("The ladybug meets a praying mantis.",True),
 ("The ladybug meets a rhinoceros.",True),("The ladybug meets a dinosaur.",False),("The ladybug meets a penguin.",False),("The ladybug meets a crocodile.",False),
 ("The ladybug meets a kangaroo.",False),("The ladybug meets a lion.",False)]
LB_FACTS+=[("Which animal does the ladybug meet?",[t,"a penguin","a dinosaur"]) for t in ["an elephant","a gorilla","a sparrow","a praying mantis","a rhinoceros","a whale"]]
LB_EV=["Two ladybugs land on a leaf.","The grouchy ladybug will not share.","She flies off to find someone bigger.","She meets bigger and bigger animals.",
 "She meets a whale.","The whale's tail slaps her back to the leaf.","She says thank you.","The ladybugs share the aphids."]
def g_clock():
    h=random.randint(1,12)
    if random.random()<0.75: return mcq("What time does the clock show?",[f"{h} o'clock"]+[f"{x} o'clock" for x in random.sample([x for x in range(1,13) if x!=h],2)],clock=h,big=True)
    return mcq("What time does the clock show?",[f"half past {h}",f"{h} o'clock",f"half past {h%12+1}"],clock=h+0.5,big=True)
SIZE=["🐜","🐞","🐝","🐭","🐦","🐱","🐶","🐍","🐺","🦍","🦁","🐴","🦏","🦒","🐘","🐋"]  # small to big
def g_size():
    a,b=sorted(random.sample(range(len(SIZE)),2))
    if b-a<2: return None
    if random.random()<0.5: return mcq("Which is bigger?",[SIZE[b],SIZE[a]],big=True)
    return mcq("Which is smaller?",[SIZE[a],SIZE[b]],big=True)
def g_size3():
    i=sorted(random.sample(range(len(SIZE)),3))
    if i[1]-i[0]<2 or i[2]-i[1]<2: return None
    if random.random()<0.5: return mcq("Which is the biggest?",[SIZE[i[2]],SIZE[i[0]],SIZE[i[1]]],big=True)
    return mcq("Which is the smallest?",[SIZE[i[0]],SIZE[i[1]],SIZE[i[2]]],big=True)
LADY={"id":"ladybug","title":"The Grouchy Ladybug","sub":"Story questions","e":"🐞","color":"#ff9500","lessons":story_lessons("l",LB_FACTS,LB_TF,LB_EV,
  [g_clock,g_clock,g_size,g_size3],
  [("Who Is in the Story?","🍃","Sharing and manners"),("What Happens?","🐋","Story order"),("Time and Size","🕐","Telling the time, big and small")])}

import maths
MATHS=maths.build_maths(mcq,seq,fill,lesson)
SCHOOL=[ENG,MATHS,WB,SPELL,GRUF,CAT,WILD,LADY]

def speech(q):
    """The parts the voice says for a question."""
    return q.get("v") or [spk(q["q"])]
def no_opt_voice(q):
    """Spelling questions: reading the choices aloud would give the answer away."""
    return bool(q.get("s")) or bool(re.search(r"spell|^Add |fill the gap|Tap the word|letter|s or es|magic e",q["q"],re.I))
def texts():
    out=["Lesson complete! Great work!","Round complete! Great work!","That's right!","Not quite. Try again!"]
    for b in SCHOOL:
        out.append(b["title"])
        for l in b["lessons"]:
            out.append(l["title"])
            for q in l["q"]:
                out+=speech(q)
                if q.get("s"): out.append(q["s"])
                if q["t"]=="mcq" and not no_opt_voice(q):
                    for o in q["o"]:
                        if re.search(r"[A-Za-z]",o) and len(o)>1: out.append(o)
                elif q["t"]=="build": out.append(q["w"])
                elif q["t"]=="seq": out+=q["i"]
    return out

if __name__=="__main__":
    nq=sum(len(l["q"]) for b in SCHOOL for l in b["lessons"]); nl=sum(len(b["lessons"]) for b in SCHOOL)
    print(nl,"lessons",nq,"questions",len(set(texts())),"phrases")
    json.dump(SCHOOL,open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"school.json"),"w"),ensure_ascii=False,separators=(",",":"))
