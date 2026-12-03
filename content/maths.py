# Maths for Year 1 (Cambridge Primary Mathematics Stage 1: Learner's Book 1 and Workbook 1).
# All questions are generated from the Stage 1 topics. Numbers are spoken as separate recordings
# ("What is" + "seven" + "plus" + "five") so thousands of questions need only a few hundred recordings.
import random
random.seed(1001)

ONES=["zero","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen",
      "sixteen","seventeen","eighteen","nineteen"]
TENS=["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]
def nw(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+("" if n%10==0 else " "+ONES[n%10])
    return "one hundred"

def build_maths(mcq, seq, fill, lesson):
    def nums(ans, lo, hi, k=2, near=3):
        """Answer plus k nearby wrong numbers (as strings)."""
        pool=[x for x in range(max(lo,ans-near),min(hi,ans+near)+1) if x!=ans]
        if len(pool)<k: pool=[x for x in range(lo,hi+1) if x!=ans]
        return [str(ans)]+[str(x) for x in random.sample(pool,k)]
    THINGS=["🍎","🍌","🐟","🐱","⭐","🎈","🚗","🐞","🍪","🌸","🦆","⚽","🐶","🍓","🧸","🚀"]
    def group(e,n):
        return " ".join(e*min(5,n-i) for i in range(0,n,5))
    L=[]

    # 1 Counting
    def g_count():
        n=random.randint(1,20); e=random.choice(THINGS)
        return mcq("How many are there?",nums(n,0,20),pic=group(e,n),big=True)
    def g_count2():
        n=random.randint(1,10); e=random.choice(THINGS)
        return mcq("Count them. How many?",nums(n,0,12,near=2),pic=group(e,n),big=True)
    L.append(lesson("m-count","Counting","🔢",fill([],[g_count,g_count,g_count2],n=200),"Count up to 20",n=200))

    # 2 Number names
    def g_nm1():
        n=random.randint(0,20); return mcq(f"Which number is {nw(n)}?",nums(n,0,20),big=True,v=["Which number is",nw(n)])
    def g_nm2():
        n=random.randint(0,20); wrong=[nw(x) for x in random.sample([x for x in range(0,21) if x!=n],2)]
        return mcq(f"Which word says {n}?",[nw(n)]+wrong,show=str(n),v=["Which word says",nw(n)])
    def g_nm3():
        n=random.randint(0,20); return mcq("Listen. Tap the number you hear.",nums(n,0,20,near=6),big=True,say=nw(n))
    L.append(lesson("m-names","Number Names","🔤",fill([],[g_nm1,g_nm2,g_nm3],n=150),"zero to twenty",n=150))

    # 3 One more, one less
    def g_ml():
        n=random.randint(0,30)
        if random.random()<0.5 and n<30: return mcq(f"What is one more than {n}?",nums(n+1,0,31),big=True,v=["What is one more than",nw(n)])
        if n>0: return mcq(f"What is one less than {n}?",nums(n-1,0,30),big=True,v=["What is one less than",nw(n)])
    def g_ml2():
        n=random.randint(0,90)
        if random.random()<0.5: return mcq(f"What is ten more than {n}?",[str(n+10),str(n+1),str(n+11)],big=True,v=["What is ten more than",nw(n)])
        if n>=10: return mcq(f"What is ten less than {n}?",[str(n-10),str(n-1),str(n+10)],big=True,v=["What is ten less than",nw(n)])
    L.append(lesson("m-moreless","One More, One Less","➕",fill([],[g_ml,g_ml,g_ml,g_ml2],n=150),"Count on and back",n=150))

    # 4 Number order
    def g_ord1():
        n=random.randint(1,19); k=random.random()
        if k<0.33: return mcq(f"Which number comes after {n}?",nums(n+1,0,20),big=True,v=["Which number comes after",nw(n)])
        if k<0.66: return mcq(f"Which number comes before {n}?",nums(n-1,0,20),big=True,v=["Which number comes before",nw(n)])
        return mcq(f"Which number is between {n-1} and {n+1}?",nums(n,0,20),big=True,v=["Which number is between",nw(n-1),"and",nw(n+1)])
    def g_ord2():
        s=random.randint(0,15); step=random.choice([1,1,1,-1]); xs=[s+i*step if step>0 else s+4-i for i in range(5)]
        if min(xs)<0: return None
        gap=random.randint(1,3); ans=xs[gap]; shown=", ".join("__" if i==gap else str(x) for i,x in enumerate(xs))
        return mcq("Which number is missing?",nums(ans,0,20),big=True,show=shown)
    def g_ord3():
        xs=random.sample(range(0,21),3); return seq([str(x) for x in sorted(xs)],"Put the numbers in order, smallest first.")
    L.append(lesson("m-order","Number Order","📏",fill([],[g_ord1,g_ord1,g_ord2,g_ord2,g_ord3],n=200),"Before, after, between",n=200))

    # 5 Comparing
    def g_cmp1():
        a,b=random.sample(range(0,21),2)
        if random.random()<0.5: return mcq(f"Which number is bigger?",[str(max(a,b)),str(min(a,b))],big=True)
        return mcq(f"Which number is smaller?",[str(min(a,b)),str(max(a,b))],big=True)
    def g_cmp2():
        a,b=random.randint(1,9),random.randint(1,9)
        if a==b: return None
        e1,e2=random.sample(THINGS,2)
        return mcq("Which group has more?",["the top group" if a>b else "the bottom group","the top group" if a<b else "the bottom group"],pic=group(e1,a)+"\n"+group(e2,b))
    def g_cmp3():
        a,b=random.randint(0,20),random.randint(0,20); s="<" if a<b else ">" if a>b else "="
        return mcq(f"Which sign goes in the box? {a} ☐ {b}",[s]+[x for x in ["<",">","="] if x!=s],big=True,show=f"{a} ☐ {b}",v=["Which sign goes in the box?"])
    def g_cmp4():
        xs=random.sample(range(0,21),3)
        if random.random()<0.5: return mcq("Which is the biggest number?",[str(max(xs))]+[str(x) for x in xs if x!=max(xs)],big=True)
        return mcq("Which is the smallest number?",[str(min(xs))]+[str(x) for x in xs if x!=min(xs)],big=True)
    L.append(lesson("m-compare","More and Less","⚖️",fill([],[g_cmp1,g_cmp2,g_cmp3,g_cmp4],n=200),"Bigger, smaller, equal",n=200))

    # 6 Number bonds to 10
    def g_bond():
        a=random.randint(0,10); b=10-a
        if random.random()<0.5: return mcq(f"{a} + __ = 10",nums(b,0,10),big=True,show=f"{a} + __ = 10",v=[nw(a),"and what makes ten?"])
        return mcq(f"__ + {b} = 10",nums(a,0,10),big=True,show=f"__ + {b} = 10",v=["What and",nw(b),"makes ten?"])
    def g_bond2():
        a=random.randint(1,9); c=random.randint(a+1,10) if a<10 else 10; b=c-a
        return mcq(f"{a} + __ = {c}",nums(b,0,10),big=True,show=f"{a} + __ = {c}",v=[nw(a),"and what makes",nw(c)+"?"])
    def g_bond3():
        a=random.randint(0,10); pairs=[(a,10-a)]
        wrong=[(x,y) for x in range(0,11) for y in range(0,11) if x+y!=10 and abs(x+y-10)<=2]
        w=random.sample(wrong,2)
        return mcq("Which pair makes 10?",[f"{x} + {y}" for x,y in pairs+w],big=True,v=["Which pair makes ten?"])
    L.append(lesson("m-bonds","Number Bonds to 10","🤝",fill([],[g_bond,g_bond,g_bond2,g_bond3],n=150),"Pairs that make 10",n=150))

    # 7-8 Adding
    def add_gen(hi):
        def g():
            a=random.randint(0,hi); b=random.randint(0,hi-a)
            if hi<=10 and random.random()<0.4 and a>0 and b>0:
                e=random.choice(THINGS); return mcq(f"{a} + {b} = ?",nums(a+b,0,hi),big=True,pic=group(e,a)+" ➕ "+group(e,b),show=f"{a} + {b} = ?",v=["What is",nw(a),"plus",nw(b)+"?"])
            return mcq(f"{a} + {b} = ?",nums(a+b,0,hi),big=True,show=f"{a} + {b} = ?",v=["What is",nw(a),"plus",nw(b)+"?"])
        return g
    def add_missing(hi):
        def g():
            a=random.randint(0,hi); c=random.randint(a,hi); b=c-a
            return mcq(f"{a} + __ = {c}",nums(b,0,hi),big=True,show=f"{a} + __ = {c}",v=[nw(a),"plus what makes",nw(c)+"?"])
        return g
    L.append(lesson("m-add10","Adding to 10","➕",fill([],[add_gen(10),add_gen(10),add_missing(10)],n=150),"Add numbers up to 10",n=150))
    L.append(lesson("m-add20","Adding to 20","➕",fill([],[add_gen(20),add_gen(20),add_missing(20)],n=200),"Add numbers up to 20",n=200))

    # 9-10 Taking away
    def sub_gen(hi):
        def g():
            a=random.randint(1,hi); b=random.randint(0,a)
            if hi<=10 and random.random()<0.4 and b>0:
                e=random.choice(THINGS); return mcq(f"{a} − {b} = ?",nums(a-b,0,hi),big=True,pic=group(e,a),show=f"{a} − {b} = ?",v=["What is",nw(a),"take away",nw(b)+"?"])
            return mcq(f"{a} − {b} = ?",nums(a-b,0,hi),big=True,show=f"{a} − {b} = ?",v=["What is",nw(a),"take away",nw(b)+"?"])
        return g
    def sub_story():
        a=random.randint(2,10); b=random.randint(1,a-1); e,name=random.choice([("🎈","balloons"),("🍪","cookies"),("🐟","fish"),("🍎","apples"),("⭐","stars")])
        return mcq(f"There are {a} {name}. {b} go away. How many are left?",nums(a-b,0,10),pic=group(e,a),big=True,
                   v=[f"There are {nw(a)} {name}. {nw(b).capitalize()} go away. How many are left?"])
    L.append(lesson("m-sub10","Taking Away within 10","➖",fill([],[sub_gen(10),sub_gen(10),sub_story],n=150),"Subtract from 10 or less",n=150))
    L.append(lesson("m-sub20","Taking Away within 20","➖",fill([],[sub_gen(20)],n=200),"Subtract from 20 or less",n=200))

    # 11 Doubles and halves
    def g_dbl():
        n=random.randint(0,10)
        if random.random()<0.5: return mcq(f"Double {n} = ?",nums(2*n,0,20),big=True,show=f"{n} + {n} = ?",v=["What is double",nw(n)+"?"])
        return mcq(f"Half of {2*n} = ?",nums(n,0,20),big=True,show=f"half of {2*n}",v=["What is half of",nw(2*n)+"?"])
    def g_dbl2():
        n=random.randint(1,5); e=random.choice(THINGS)
        return mcq("Double this. How many now?",nums(2*n,0,12),pic=group(e,n),big=True)
    L.append(lesson("m-doubles","Doubles and Halves","👯",fill([],[g_dbl,g_dbl,g_dbl2],n=100),"Double and half numbers",n=100))

    # 12 Tens and ones
    def g_to():
        n=random.randint(10,20); t,o=n//10,n%10; k=random.random()
        if k<0.4: return mcq(f"10 + {o} = ?",nums(n,0,20),big=True,show=f"10 + {o} = ?",v=["What is ten plus",nw(o)+"?"])
        if k<0.7: return mcq(f"How many ones are in {n}?",nums(o,0,10),big=True,v=["How many ones are in",nw(n)+"?"])
        return mcq(f"{n} = 10 + __",nums(o,0,10),big=True,show=f"{n} = 10 + __",v=[nw(n),"is ten plus what?"])
    def g_to2():
        n=random.randint(11,99); t,o=n//10,n%10
        if random.random()<0.5: return mcq(f"How many tens are in {n}?",nums(t,0,9),big=True,v=["How many tens are in",nw(n)+"?"])
        return mcq(f"{t} tens and {o} ones make…",nums(n,10,99),big=True,v=[nw(t),"tens and",nw(o),"ones make"])
    L.append(lesson("m-tens","Tens and Ones","🧱",fill([],[g_to,g_to,g_to2],n=150),"Teen numbers and place value",n=150))

    # 13 Counting in steps
    def g_skip():
        step=random.choice([2,5,10]); start=step*random.randint(0,(50 if step==2 else 100)//step-4); xs=[start+i*step for i in range(5)]
        gap=random.randint(1,4); ans=xs[gap]; shown=", ".join("__" if i==gap else str(x) for i,x in enumerate(xs))
        return mcq(f"Count in {step}s. Which number is missing?",[str(ans),str(ans+1),str(ans-1)],big=True,show=shown,v=["Count in",nw(step)+"s. Which number is missing?"])
    def g_skip2():
        step=random.choice([2,5,10]); n=random.randint(1,(40 if step==2 else 90)//step)*step
        return mcq(f"Count in {step}s. What comes after {n}?",[str(n+step),str(n+1),str(n+step+1)],big=True,v=["Count in",nw(step)+"s. What comes after",nw(n)+"?"])
    L.append(lesson("m-steps","Counting in 2s, 5s and 10s","🦘",fill([],[g_skip,g_skip2],n=150),"Number patterns",n=150))

    # 14 Odd and even
    def g_oe():
        n=random.randint(0,20)
        return mcq(f"Is {n} odd or even?",["even","odd"] if n%2==0 else ["odd","even"],show=str(n),v=["Is",nw(n),"odd or even?"])
    def g_oe2():
        e=random.choice([x for x in range(0,21,2)]); o1,o2=random.sample(range(1,21,2),2)
        if random.random()<0.5: return mcq("Which number is even?",[str(e),str(o1),str(o2)],big=True)
        o=random.choice(range(1,21,2)); e1,e2=random.sample(range(0,21,2),2); return mcq("Which number is odd?",[str(o),str(e1),str(e2)],big=True)
    L.append(lesson("m-oddeven","Odd and Even","🧦",fill([],[g_oe,g_oe2],n=100),"Pairs and no pairs",n=100))

    # 15 Ordinal numbers
    ORD=["first","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth"]
    ANIMALS=["🐶","🐱","🐭","🐰","🦊","🐻","🐼","🐸","🐵","🐷","🐮","🦁"]
    def g_ordn():
        row=random.sample(ANIMALS,random.randint(5,8)); i=random.randrange(len(row))
        return mcq(f"The line starts at the flag. Which animal is {ORD[i]}?",[row[i]]+random.sample([x for x in row if x!=row[i]],2),pic="🏁 "+" ".join(row),big=True,v=["The line starts at the flag. Which animal is",ORD[i]+"?"])
    def g_ordn2():
        row=random.sample(ANIMALS,random.randint(5,8)); i=random.randrange(len(row))
        return mcq(f"Where is this animal in the line? {row[i]}",[ORD[i]]+random.sample([x for j,x in enumerate(ORD[:len(row)]) if j!=i],2),pic="🏁 "+" ".join(row),show=row[i],v=["Where is this animal in the line? The line starts at the flag."])
    L.append(lesson("m-ordinal","First, Second, Third","🥇",fill([],[g_ordn,g_ordn2],n=100),"Ordinal numbers",n=100))

    # 16 2D shapes
    SH2=[("circle",0,0),("triangle",3,3),("square",4,4),("rectangle",4,4),("pentagon",5,5),("hexagon",6,6),("oval",0,0),("semicircle",2,2),("star",10,10)]
    def g_2d():
        n,_,_=random.choice(SH2); return mcq("What shape is this?",[n]+random.sample([x for x,_,_ in SH2 if x!=n],2),pic="shape:"+n)
    def g_2d2():
        n,s,c=random.choice([x for x in SH2 if x[0] not in("oval","semicircle","star","circle")])
        if random.random()<0.5: return mcq(f"How many sides does a {n} have?",nums(s,0,8,near=2),pic="shape:"+n,big=True,v=["How many sides does a",n,"have?"])
        return mcq(f"How many corners does a {n} have?",nums(c,0,8,near=2),pic="shape:"+n,big=True,v=["How many corners does a",n,"have?"])
    def g_2d3():
        q,o=random.choice([("Which shape has no corners?",["circle","square","triangle"]),("Which shape has 3 sides?",["triangle","square","circle"]),
          ("Which shape has 4 sides the same length?",["square","rectangle","triangle"]),("Which shape is round?",["circle","square","triangle"]),
          ("Which shape has 6 sides?",["hexagon","pentagon","square"]),("Which shape has 5 sides?",["pentagon","hexagon","triangle"]),
          ("A door is shaped like a…",["rectangle","circle","triangle"]),("A coin is shaped like a…",["circle","square","triangle"]),
          ("A slice of pizza looks like a…",["triangle","square","circle"]),("A window pane is often a…",["square","circle","triangle"])])
        return mcq(q,o)
    L.append(lesson("m-2d","Flat Shapes","🔷",fill([],[g_2d,g_2d,g_2d2,g_2d3],n=100),"Circle, triangle, square and more",n=100))

    # 17 3D shapes
    SH3=[("sphere",["⚽","🌍","🏀","🍊"]),("cube",["🎲","🧊","📦"]),("cylinder",["🥫","🔋","🕯️"]),("cone",["🍦","🎉"]),("cuboid",["📦","🧱","📚"]),("pyramid",["🔺","⛺"])]
    SH3=[("sphere",["⚽","🌍","🏀","🍊"]),("cube",["🎲","🧊"]),("cylinder",["🥫","🔋","🕯️"]),("cone",["🍦"]),("cuboid",["🧱","📚"]),("pyramid",["⛺"])]
    def g_3d():
        n,es=random.choice(SH3); return mcq("What shape is this?",[n]+random.sample([x for x,_ in SH3 if x!=n],2),pic=random.choice(es))
    def g_3d2():
        q,o=random.choice([("Which shape can roll?",["sphere","cube","pyramid"]),("Which shape has 6 square faces?",["cube","sphere","cone"]),
          ("Which shape has a point at the top and a round bottom?",["cone","cube","cuboid"]),("Which shape is like a ball?",["sphere","cube","cylinder"]),
          ("Which shape is like a tin can?",["cylinder","sphere","cone"]),("Which shape is like a dice?",["cube","cone","sphere"]),
          ("Which shape is like a cereal box?",["cuboid","sphere","cone"]),("Which shape can stack and roll?",["cylinder","sphere","pyramid"]),
          ("Which shape is flat, not solid?",["square","cube","sphere"]),("Which shape is solid, not flat?",["cube","square","circle"])])
        return mcq(q,o)
    L.append(lesson("m-3d","Solid Shapes","🎲",fill([],[g_3d,g_3d,g_3d2],n=100),"Sphere, cube, cylinder, cone",n=100))

    # 18 Patterns
    PATS=[["🔴","🔵"],["🔺","🟡"],["🍎","🍌"],["⭐","🌙"],["🐶","🐱"],["🔴","🔴","🔵"],["🟩","🟨","🟦"],["🍎","🍌","🍌"],["⬆️","⬇️"],["🌞","☁️","🌧️"]]
    def g_pat():
        p=random.choice(PATS); start=random.randrange(len(p)); seq_=[p[(start+i)%len(p)] for i in range(random.randint(5,7))]
        nxt=p[(start+len(seq_))%len(p)]; opts=list(dict.fromkeys([nxt]+[x for x in p if x!=nxt]+random.sample(["🟣","🐸","🍓","⚪"],2)))[:3]
        return mcq("What comes next in the pattern?",opts,pic=" ".join(seq_)+" ❓",big=True)
    def g_pat2():
        a=random.randint(0,10); step=random.choice([1,2,3,5,10]); xs=[a+i*step for i in range(4)]
        return mcq("What number comes next?",[str(a+4*step),str(a+4*step+1),str(a+3*step)],big=True,show=", ".join(map(str,xs))+", __")
    L.append(lesson("m-patterns","Patterns","🔁",fill([],[g_pat,g_pat,g_pat2],n=150),"What comes next?",n=150))

    # 19 Position
    POS=["🐶","🐱","🐭","🐰","🦊","🐻","🐸","🐷"]
    def g_pos():
        row=random.sample(POS,3); i=random.choice([0,2]); j=1
        if random.random()<0.5: return mcq(f"Which animal is to the left of {row[1]}?",[row[0],row[2]],pic=" ".join(row),big=True,v=["Which animal is to the left of the middle animal?"])
        return mcq(f"Which animal is to the right of {row[1]}?",[row[2],row[0]],pic=" ".join(row),big=True,v=["Which animal is to the right of the middle animal?"])
    def g_pos2():
        row=random.sample(POS,3)
        if random.random()<0.5: return mcq("Which animal is in the middle?",[row[1],row[0],row[2]],pic=" ".join(row),big=True)
        return mcq("Which animal is at the end, on the right?",[row[2],row[0],row[1]],pic=" ".join(row),big=True)
    def g_pos3():
        q,o=random.choice([("The bird is in the sky. The fish is in the sea. Which is above?",["the bird","the fish"]),
          ("Your shoes are on your…",["feet","head","hands"]),("The roof is on the ___ of the house.",["top","bottom","inside"]),
          ("The opposite of above is…",["below","beside","behind"]),("The opposite of left is…",["right","up","front"]),
          ("The opposite of in front of is…",["behind","under","over"]),("Your hat goes ___ your head.",["on","under","inside"]),
          ("A cat hides ___ the bed. It is below the bed.",["under","on","above"]),("If you turn all the way around, you make a…",["whole turn","half turn","no turn"])])
        return mcq(q,o,v=[q.replace("___","blank")])
    L.append(lesson("m-position","Position and Direction","🧭",fill([],[g_pos,g_pos,g_pos2,g_pos3],n=100),"Left, right, above, below",n=100))

    # 20 Measures
    SIZES=[("🐘","🐭"),("🦒","🐶"),("🌳","🌷"),("🚌","🚲"),("🐋","🐟"),("🏠","🐕"),("🦕","🐈"),("🚀","✏️"),("🗼","🏠"),("🐴","🐇")]
    def g_meas():
        big,small=random.choice(SIZES); k=random.random()
        if k<0.25: return mcq("Which is bigger?",[big,small],big=True)
        if k<0.5: return mcq("Which is smaller?",[small,big],big=True)
        if k<0.75: return mcq("Which is heavier?",[big,small],big=True)
        return mcq("Which is lighter?",[small,big],big=True)
    def g_meas2():
        a,b=random.sample(range(2,12),2); bar=lambda n:"🟩"*n
        if random.random()<0.5: return mcq("Which line is longer?",["the top line" if a>b else "the bottom line","the top line" if a<b else "the bottom line"],pic=bar(a)+"\n"+bar(b))
        return mcq("Which line is shorter?",["the top line" if a<b else "the bottom line","the top line" if a>b else "the bottom line"],pic=bar(a)+"\n"+bar(b))
    def g_meas3():
        q,o=random.choice([("Which holds more water?",["a bucket","a cup","a spoon"]),("Which holds less water?",["a spoon","a bath","a bucket"]),
          ("Which do we use to find how long something is?",["a ruler","a cup","a clock"]),("Which do we use to find how heavy something is?",["scales","a ruler","a clock"]),
          ("Which is longer, a pencil or a bus?",["a bus","a pencil"]),("Which is shorter, a baby or a giraffe?",["a baby","a giraffe"]),
          ("Which is heavier, a feather or a brick?",["a brick","a feather"]),("Which is lighter, a balloon or a car?",["a balloon","a car"]),
          ("Which is taller, a tree or a flower?",["a tree","a flower"]),("A full glass is ___ than an empty glass.",["heavier","lighter"])])
        return mcq(q,o,v=[q.replace("___","blank")])
    L.append(lesson("m-measure","Measuring","📐",fill([],[g_meas,g_meas2,g_meas2,g_meas3],n=100),"Long, short, heavy, light",n=100))

    # 21 Time
    def g_time():
        h=random.randint(1,12)
        if random.random()<0.6: return mcq("What time does the clock show?",[f"{h} o'clock"]+[f"{x} o'clock" for x in random.sample([x for x in range(1,13) if x!=h],2)],clock=h,big=True)
        return mcq("What time does the clock show?",[f"half past {h}",f"{h} o'clock",f"half past {h%12+1}"],clock=h+0.5,big=True)
    DAYS=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    def g_time2():
        i=random.randrange(7); k=random.random()
        if k<0.5: return mcq(f"Which day comes after {DAYS[i]}?",[DAYS[(i+1)%7]]+random.sample([d for d in DAYS if d not in(DAYS[i],DAYS[(i+1)%7])],2),v=["Which day comes after",DAYS[i]+"?"])
        return mcq(f"Which day comes before {DAYS[i]}?",[DAYS[i-1]]+random.sample([d for d in DAYS if d not in(DAYS[i],DAYS[i-1])],2),v=["Which day comes before",DAYS[i]+"?"])
    def g_time3():
        q,o=random.choice([("When do we eat breakfast?",["in the morning","at night"]),("When do we go to sleep?",["at night","in the morning"]),
          ("Which takes longer?",["a whole day","brushing your teeth"]),("Which is quicker?",["clapping your hands","a whole week"]),
          ("How many days are in a week?",["7","5","10"]),("Which comes first?",["morning","afternoon","evening"]),
          ("Which comes last in the day?",["night","morning","afternoon"]),("Yesterday, today and…",["tomorrow","Monday","night"])])
        return mcq(q,o)
    L.append(lesson("m-time","Time","🕐",fill([],[g_time,g_time,g_time2,g_time3],n=100),"Clocks and days",n=100))

    # 22 Money (Malaysian coins)
    def g_money():
        a,b=random.choice([(5,5),(5,10),(10,10),(10,20),(20,20),(20,50),(50,50),(10,50),(5,20),(20,10),(50,20),(5,50)])
        s=a+b; wrong=[s+5,s-5 if s>5 else s+10]
        return mcq(f"{a} sen + {b} sen = ?",[f"{s} sen"]+[f"{x} sen" for x in wrong],big=True,show=f"🪙 {a} sen + 🪙 {b} sen",v=[nw(a),"sen and",nw(b),"sen make how much?"])
    def g_money2():
        a,b=random.sample([5,10,20,50],2)
        return mcq("Which coin is worth more?",[f"{max(a,b)} sen",f"{min(a,b)} sen"],big=True)
    def g_money3():
        n=random.randint(1,10); p=random.randint(1,n)
        return mcq(f"You have RM{n}. You spend RM{p}. How much is left?",[f"RM{n-p}",f"RM{n-p+1}",f"RM{n+p}"],big=True,v=[f"You have {nw(n)} ringgit. You spend {nw(p)} ringgit. How much is left?"])
    def g_money4():
        cs=sorted(random.choices([5,10,20,50],k=random.randint(2,4)),reverse=True); t=sum(cs)
        if t>100: return None
        return mcq("How much money is this?",[f"{t} sen",f"{t+5} sen",f"{t-5} sen" if t>5 else f"{t+10} sen"],big=True,show="  ".join(f"🪙{c}" for c in cs)+" sen",v=["How much money is this?"])
    def g_money5():
        ns=random.choices([1,5,10],k=random.randint(2,3)); t=sum(ns)
        return mcq("How many ringgit is this?",[f"RM{t}",f"RM{t+1}",f"RM{t+5}"],big=True,show="  ".join(f"💵RM{n}" for n in ns),v=["How many ringgit is this?"])
    L.append(lesson("m-money","Money","🪙",fill([],[g_money,g_money2,g_money3,g_money4,g_money5],n=100),"Sen and ringgit",n=100))

    # 23 Word problems
    NAMES=["Sam","Mia","Ben","Lily","Adam","Zara","Omar","Ella"]
    ITEMS=[("🍎","apples"),("🎈","balloons"),("🍪","cookies"),("🚗","toy cars"),("⭐","stickers"),("🐟","fish")]
    def g_wp():
        n=random.choice(NAMES); e,it=random.choice(ITEMS); a=random.randint(1,9); b=random.randint(1,10-a)
        if random.random()<0.5:
            return mcq(f"{n} has {a} {it}. {n} gets {b} more. How many now?",nums(a+b,0,20),pic=group(e,a)+" ➕ "+group(e,b),big=True,
                       v=[f"{n} has {nw(a)} {it}. {n} gets {nw(b)} more. How many now?"])
        c=a+b; return mcq(f"{n} has {c} {it}. {n} gives away {b}. How many are left?",nums(a,0,20),pic=group(e,c),big=True,
                          v=[f"{n} has {nw(c)} {it}. {n} gives away {nw(b)}. How many are left?"])
    L.append(lesson("m-stories","Number Stories","📖",fill([],[g_wp],n=150),"Adding and taking away in stories",n=150))

    # 24 Data
    FRUIT=[("🍎","apples"),("🍌","bananas"),("🍇","grapes"),("🍓","strawberries")]
    def g_data():
        fs=random.sample(FRUIT,3); counts=random.sample(range(1,8),3)
        chart="\n".join(e*c for (e,_),c in zip(fs,counts)); k=random.random()
        if k<0.4: i=counts.index(max(counts)); return mcq("Which fruit do most children like?",[fs[i][1]]+[f[1] for j,f in enumerate(fs) if j!=i],pic=chart)
        if k<0.7: i=counts.index(min(counts)); return mcq("Which fruit do the fewest children like?",[fs[i][1]]+[f[1] for j,f in enumerate(fs) if j!=i],pic=chart)
        i=random.randrange(3); return mcq(f"How many children like {fs[i][1]}?",nums(counts[i],0,9,near=2),pic=chart,big=True,v=["How many children like",fs[i][1]+"?"])
    L.append(lesson("m-data","Charts and Pictograms","📊",fill([],[g_data],n=100),"Read simple charts",n=100))
    return {"id":"maths","title":"Maths","sub":"Learner's Book 1 and Workbook 1","e":"🔢","color":"#007aff","lessons":L}
