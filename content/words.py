# Word content for Spell & Read. Lists are ordered roughly easy -> harder within each level.
L1 = """
cat hat bat mat rat sat pat fat bad dad had mad pad sad bag rag tag wag cab lab tab
can fan man pan ran tan van cap lap map nap tap gap dam ham jam ram yam has wax ax
and ant ask add
bed fed led red wed beg leg peg bet get jet let met net pet set vet wet yet den hen men pen ten
gem web yes egg end elf elk
bib rib bid did hid kid lid big dig fig jig pig wig bin fin pin tin win dip hip lip rip sip tip zip
bit fit hit kit lit pit sit fix mix six him dim rim his ink its ill
job rob sob nod rod pod dog fog hog jog log hop mop pop top cop cot dot got hot lot not pot box fox
mom odd off on ox
cub rub tub hub bud mud bug hug jug mug rug tug dug bun fun run sun cup pup up but cut hut nut
bus gum hum yum us
arm art car far jar bar tar saw paw jaw raw law cow how now wow boy joy toy day hay lay may pay
ray say way see bee tee fee too zoo moo boo new few dew owl ice ape ear eat oak oar oil old
one two out own our pie tie toe sky fly fry dry cry try shy why spy key tea sea pea low row mow tow
she he we me be the who all ate
"""

L2 = """
ship shop shed shut fish dish wish cash dash mash rush hush push bush shin shot
chin chip chop chat much such rich each chew that this than them then thin with bath math path moth
when what whip duck luck tuck back pack rack sack deck neck kick lick pick sick tick lock rock sock dock
ring sing king wing sang bang hang rang fang song long lung hung bank tank pink sink wink link junk honk
flag flat flap flip flop clap clip clam crab crib drum drip drop frog from grab grin grip glad
plan plum plus plot slam slap slid slim slip slot sled snap snip snug spin spot stop step stem swim
twin trap trip trim trot brag
best rest nest test vest west belt melt felt band hand land sand bend lend mend send tent bent dent
rent sent went fast last past cast mist list fist dust must rust gust just lamp camp damp ramp
jump bump dump lump pump desk mask task gift lift soft help milk silk golf gulp hunt pond bond
wind kind mind find cold bold fold gold hold sold told wild mild
bake cake lake make rake take wake cane lane mane cape tape date gate late rate cave gave save wave
game same name face race lace made fade sale tale pale bike hike like kite bite dime lime time
fine line mine nine pine vine hide ride side wide tide five dive hive pile tile mile bone cone zone
hole mole pole hope rope home nose rose hose note vote cube tube cute rule mule huge here
rain pain main tail mail nail sail pail wait play stay gray tray clay feet meet seed feed need weed
deep keep jeep peep seen teen tree free week seek peek read bead meal real seal team beam heat meat
seat beat neat leaf boat coat goat road load toad soap foam loaf snow show glow grow blow slow flow
crow moon soon noon room zoom food mood cool pool tool roof hoof boot root book cook look hook took
good wood hood foot coin join soil boil foil down town gown howl loud ouch
park dark bark card hard yard farm harm cart part dart star corn horn born torn fork sort fort
fern bird girl dirt firm stir burn turn hurt surf curl
ball tall wall fall hall call mall bell fell sell tell well yell doll hill fill mill pill will bill
kiss miss less mess boss toss fuss buzz fizz
baby lion bear door four blue glue true pear hair bull calf deer hare lamb seal swan wolf worm slug
zero bean rice soup lime plum
walk talk draw give live have come hear know love move wash work care roll open pull
slow tall warm good nice safe tiny cozy
"""

L3 = """
horse mouse snake tiger zebra camel eagle koala llama moose otter panda puppy kitten rabbit turtle
monkey donkey turkey parrot beaver spider insect lizard pigeon dragon whale shark sheep goose chick
skunk squid sloth bunny hippo rhino giraffe penguin dolphin octopus hamster chicken gorilla leopard
ostrich peacock buffalo kangaroo elephant squirrel butterfly
apple bread candy cheese cookie grape honey juice lemon mango melon onion pasta peach pizza salad
toast water banana butter carrot cereal cherry orange pepper potato tomato muffin noodle pickle
waffle yogurt pancake popcorn sandwich cupcake pumpkin peanut garlic celery raisin
chair table clock couch plate spoon knife glass towel pillow blanket window mirror bottle bucket
button candle basket camera crayon pencil paper eraser ruler marker sticker puzzle rocket robot
train truck plane wagon bicycle scooter helmet jacket sweater shirt skirt dress glove boots shorts
pocket zipper wallet umbrella ladder hammer shovel
garden flower plant grass stone river ocean beach island forest mountain desert valley cloud
storm thunder rainbow winter summer spring autumn sunny windy snowy rainy cloudy
mouth teeth tooth thumb elbow ankle finger shoulder heart brain
mother father sister brother family friend teacher doctor farmer baker pilot nurse
school house store market castle palace library hospital airport station kitchen bedroom bathroom
playground
carry catch clean climb dance drink drive laugh learn write sleep smile speak stand think throw
watch paint build bring count jumped played running jumping sitting swimming playing reading
singing eating helping looking walked talked listen answer follow finish travel wonder whisper
shout splash giggle tickle wiggle
happy funny sleepy hungry little pretty yellow purple silver golden bright quiet brave quick sweet
smart small large round square great heavy empty dirty gentle strong careful beautiful wonderful
fluffy sticky giant angry scared excited
three seven eight eleven twelve twenty fifty hundred first second third
about after again below could would should every never other there their these those where which
while white today tonight tomorrow morning evening always before because people around better
myself inside outside enough almost between nothing something someone everyone birthday holiday
picture present letter number minute
"""

SIGHT = {
1: """a and away big blue can come down find for funny go help here I in is it jump little look make me
my not one play red run said see the three to two up we where yellow you all am are at ate be black
brown but came did do eat four get good have he into like must new no now on our out please pretty
ran ride saw say she so soon that there they this too under want was well went what white who will
with yes""",
2: """after again an any as ask by could every fly from give going had has her him his how just know let
live may of old once open over put round some stop take thank them then think walk were when always
around because been before best both buy call cold does fast first five found gave goes green its
made many off or pull read right sing sit sleep tell their these those upon us use very wash which
why wish work would write your""",
3: """about better bring carry clean cut done draw drink eight fall far full got grow hold hot hurt if keep
kind laugh light long much myself never only own pick seven shall show six small start ten today
together try warm people water word number sound most through great line mean same follow also
form set end another large even such turn men need land different home move hand picture change
spell air animal house point page letter mother answer study still learn should world"""
}

SENT = {
1: """I see a cat.|The dog is big.|I can run.|A pig is in the mud.|The sun is up.|I like my hat.|We can hop.|
The cat sat on a mat.|I see a red bus.|Mom and I go.|Look at the big bug.|The hen is in the pen.|
I can see the cow.|My dog can dig.|The cup is red.|A fox ran to the box.|Dad has a big hat.|
The cat can nap.|I like to hop.|Can you see me?|The pig is pink.|A bug is on the rug.|
The bus is big and red.|I can jump up.|We like to play.|The sun is hot.|Mom has a pen.|
The man ran to the van.|I see six ants.|My cat is fat.|A bat can fly.|Get the big ball.|
The owl is up at night.|I have a pet dog.|Here is my toy.|The kid can sit.|Go to bed.|I see the moon.|
We go to the zoo.|The bag is in the car.""",
2: """The frog can jump in the pond.|I like to read my book.|The bird is in the tree.|We play ball at the park.|
Look at the big moon.|The fish can swim fast.|I have a red kite.|She has a pet duck.|Can you see the star?|
He likes milk and cake.|The duck can swim in the pond.|I can ride my bike.|The king has a gold ring.|
We sing a fun song.|The cake is on the plate.|My mom can bake a cake.|The goat is on the hill.|
I wish I had a pet frog.|The ship is in the sea.|Rain falls on the green tree.|I like to read a good book.|
The bird sang a song.|We went to the park to play.|The fish swim in the lake.|Dad will cook some soup.|
The kite is up in the sky.|I have a blue coat.|The cat sleeps on the soft bed.|Can you hop like a frog?|
She has a new red dress.|The dog dug a hole in the sand.|Let us look at the stars.|The baby is fast asleep.|
I can kick the ball far.|The cow eats green grass.|My hand is cold in the snow.|We clap and jump.|
The boat sails on the lake.|Please shut the door.|The bee went to the rose.""",
3: """The little rabbit hops into the green garden.|My friend and I ride the yellow school bus.|
The monkey is eating a banana in the tree.|We built a rocket out of a big box.|The turtle walks slowly to the water.|
After school, I like to draw with my pencil.|The train goes fast down the long track.|
Please put your shoes by the front door.|The tiger has orange fur and black stripes.|I am learning to read all by myself!|
The elephant has a very long trunk.|My sister likes to paint pictures.|We had pancakes for breakfast today.|
The penguin slides on the ice.|Grandma made a cherry pie for us.|The children played in the playground.|
A butterfly landed on the flower.|I brush my teeth every morning.|The farmer has a big red barn.|
We saw a rainbow after the storm.|The kangaroo can jump very high.|My brother is building a sandcastle.|
The teacher read us a funny story.|I put on my jacket because it was cold.|The squirrel hid nuts in the tree.|
We are going to the beach this summer.|The doctor helped me feel better.|Please wash your hands before dinner.|
The dolphin jumped out of the water.|I can count to one hundred.|My friend and I built a tall tower.|
The baby giggled at the puppy.|We planted seeds in the garden.|The moon is bright in the night sky.|
I always say thank you.|The train whistle is very loud.|Dad is cooking noodles in the kitchen.|
The giraffe eats leaves from tall trees.|I like to read books at the library.|Tomorrow is my birthday party!"""
}

EMOJI = dict(x.split(":") for x in """
cat:🐱 hat:🎩 bat:🦇 rat:🐀 dad:👨 bag:👜 cab:🚕 can:🥫 fan:🪭 man:👨 pan:🍳 van:🚐 cap:🧢 map:🗺️ nap:😴
jam:🍓 ram:🐏 yam:🍠 ax:🪓 ant:🐜 bed:🛏️ red:🟥 leg:🦵 jet:✈️ net:🥅 pet:🐕 vet:🩺 wet:💦 hen:🐔 pen:🖊️
ten:🔟 gem:💎 web:🕸️ yes:✅ egg:🥚 elf:🧝 elk:🦌 kid:🧒 lid:🫙 big:🐘 dig:⛏️ fig:🍐 pig:🐷 wig:💇 fin:🦈
pin:📌 tin:🥫 win:🏆 lip:👄 sip:🥤 zip:🤐 kit:🧰 six:6️⃣ ink:🖋️ dog:🐶 fog:🌫️ hog:🐗 jog:🏃 log:🪵 hop:🐇
mop:🧹 pop:🎈 top:🔝 cop:👮 pot:🍲 hot:🔥 box:📦 fox:🦊 mom:👩 ox:🐂 cub:🐻 tub:🛁 mud:🟫 bug:🐛 hug:🤗
jug:🏺 mug:☕ rug:🧶 bun:🍞 fun:🎉 run:🏃 sun:☀️ cup:🥤 pup:🐶 up:⬆️ cut:✂️ hut:🛖 nut:🥜 bus:🚌 gum:🍬
arm:💪 art:🎨 car:🚗 jar:🫙 saw:🪚 paw:🐾 cow:🐮 wow:😮 boy:👦 toy:🧸 day:🌞 hay:🌾 pay:💵 bee:🐝 zoo:🦁
moo:🐄 new:🆕 owl:🦉 ice:🧊 ape:🦍 ear:👂 eat:🍽️ oak:🌳 oil:🛢️ old:👴 one:1️⃣ two:2️⃣ out:🚪 pie:🥧 tie:👔
toe:🦶 sky:🌌 fly:🪰 fry:🍟 cry:😢 shy:😊 spy:🕵️ key:🔑 tea:🍵 sea:🌊 pea:🫛 row:🚣 she:👧 he:👦
ship:🚢 shop:🏪 shed:🏚️ fish:🐟 dish:🍽️ wish:🌠 cash:💵 rush:🏃 hush:🤫 push:👐 bush:🌳 chin:🧔 chip:🍟 chop:🪓
chat:💬 rich:💰 chew:😋 bath:🛁 math:🔢 path:🛤️ moth:🦋 whip:🍦 duck:🦆 luck:🍀 back:🔙 pack:🎒 sack:👝 neck:🧣
kick:⚽ lick:👅 sick:🤒 tick:✔️ lock:🔒 rock:🪨 sock:🧦 dock:⚓ ring:💍 sing:🎤 king:🤴 wing:🪽 fang:🧛 song:🎵
long:📏 lung:🫁 bank:🏦 tank:🛢️ pink:🩷 sink:🚰 wink:😉 link:🔗 honk:📯 flag:🚩 flip:🤸 clap:👏 clip:📎 clam:🐚
crab:🦀 crib:🛏️ drum:🥁 drip:💧 drop:💧 frog:🐸 grin:😁 glad:😊 plan:📝 plum:🟣 plus:➕ sled:🛷 snap:🫰 spin:🌀
spot:🔴 stop:🛑 step:👣 stem:🌱 swim:🏊 twin:👯 trap:🪤 trip:🧳 best:🥇 rest:😌 nest:🪺 test:📝 vest:🦺 belt:🥋
melt:🫠 hand:✋ land:🏞️ sand:🏖️ send:📤 tent:⛺ fast:⚡ list:📋 fist:✊ dust:🧹 lamp:🪔 camp:🏕️ ramp:🛹 jump:🦘
pump:⛽ desk:🖥️ mask:🎭 gift:🎁 lift:🏋️ soft:🧸 help:🆘 milk:🥛 golf:⛳ pond:🦆 wind:🌬️ kind:💗 cold:🥶 gold:🥇
wild:🦁 bake:🧁 cake:🎂 lake:🏞️ rake:🧹 wave:👋 game:🎮 name:🏷️ face:😀 race:🏁 bike:🚲 hike:🥾 like:👍 kite:🪁
bite:🍪 time:⏰ lime:🍋‍🟩 nine:9️⃣ pine:🌲 vine:🍇 hide:🙈 ride:🎢 five:5️⃣ dive:🤿 hive:🐝 tile:🔲 bone:🦴 cone:🍦
hole:🕳️ mole:🐀 pole:🎏 rope:🪢 home:🏠 nose:👃 rose:🌹 hose:🚿 note:🎵 vote:🗳️ cube:🧊 tube:🧪 cute:🥰 rule:📏
mule:🫏 huge:🐋 rain:🌧️ tail:🐒 mail:📬 nail:💅 sail:⛵ pail:🪣 wait:⏳ play:🛝 gray:🩶 tray:🍽️ clay:🏺 feet:🦶
seed:🌱 weed:🌿 deep:🌊 jeep:🚙 tree:🌳 free:🕊️ read:📖 meal:🍽️ seal:🦭 team:👥 heat:🔥 meat:🍖 seat:💺 leaf:🍃
boat:⛵ coat:🧥 goat:🐐 road:🛣️ toad:🐸 soap:🧼 loaf:🍞 snow:❄️ show:🎭 grow:🌱 blow:🌬️ crow:🐦‍⬛ moon:🌙 noon:🕛
room:🚪 zoom:🔍 food:🍔 cool:😎 pool:🏊 tool:🔧 roof:🏠 boot:🥾 root:🌱 book:📖 cook:👩‍🍳 look:👀 hook:🪝 good:👍
wood:🪵 foot:🦶 coin:🪙 soil:🪴 boil:♨️ down:⬇️ town:🏘️ howl:🐺 loud:📢 ouch:🤕 park:🏞️ dark:🌑 bark:🐕 card:🃏
farm:🚜 cart:🛒 dart:🎯 star:⭐ corn:🌽 horn:📯 fork:🍴 fort:🏰 fern:🌿 bird:🐦 girl:👧 dirt:🟫 burn:🔥 turn:🔄
hurt:🤕 surf:🏄 curl:➰ ball:⚽ tall:🦒 wall:🧱 bell:🔔 well:🪣 yell:🗣️ doll:🪆 hill:⛰️ pill:💊 bill:🧾 kiss:😘
buzz:🐝 fizz:🫧 baby:👶 lion:🦁 bear:🐻 door:🚪 four:4️⃣ blue:🟦 glue:🧴 pear:🍐 hair:💇 bull:🐂 calf:🐄 deer:🦌
hare:🐇 lamb:🐑 swan:🦢 wolf:🐺 worm:🪱 slug:🐌 zero:0️⃣ bean:🫘 rice:🍚 soup:🍲 walk:🚶 talk:🗣️ draw:✏️ give:🎁
hear:👂 love:❤️ move:🚚 wash:🧼 work:💼 roll:🎲 open:📂 pull:🪢 slow:🐢 warm:☀️ nice:😊 safe:🦺 tiny:🐜 cozy:🛋️
horse:🐴 mouse:🐭 snake:🐍 tiger:🐯 zebra:🦓 camel:🐫 eagle:🦅 koala:🐨 llama:🦙 moose:🫎 otter:🦦 panda:🐼
puppy:🐶 kitten:🐱 rabbit:🐰 turtle:🐢 monkey:🐵 donkey:🫏 turkey:🦃 parrot:🦜 beaver:🦫 spider:🕷️ insect:🐞
lizard:🦎 pigeon:🕊️ dragon:🐉 whale:🐳 shark:🦈 sheep:🐑 goose:🪿 chick:🐥 skunk:🦨 squid:🦑 sloth:🦥 bunny:🐰
hippo:🦛 rhino:🦏 giraffe:🦒 penguin:🐧 dolphin:🐬 octopus:🐙 hamster:🐹 chicken:🐔 gorilla:🦍 leopard:🐆
ostrich:🐦 peacock:🦚 buffalo:🦬 kangaroo:🦘 elephant:🐘 squirrel:🐿️ butterfly:🦋 apple:🍎 bread:🍞 candy:🍬
cheese:🧀 cookie:🍪 grape:🍇 honey:🍯 juice:🧃 lemon:🍋 mango:🥭 melon:🍈 onion:🧅 pasta:🍝 peach:🍑 pizza:🍕
salad:🥗 toast:🍞 water:💧 banana:🍌 butter:🧈 carrot:🥕 cereal:🥣 cherry:🍒 orange:🍊 pepper:🫑 potato:🥔
tomato:🍅 muffin:🧁 noodle:🍜 pickle:🥒 waffle:🧇 yogurt:🥛 pancake:🥞 popcorn:🍿 sandwich:🥪 cupcake:🧁
pumpkin:🎃 peanut:🥜 garlic:🧄 celery:🥬 chair:🪑 table:🍽️ clock:🕐 couch:🛋️ plate:🍽️ spoon:🥄 knife:🔪
glass:🥛 towel:🧺 pillow:🛏️ blanket:🛌 window:🪟 mirror:🪞 bottle:🍼 bucket:🪣 button:🔘 candle:🕯️ basket:🧺
camera:📷 crayon:🖍️ pencil:✏️ paper:📄 eraser:🧽 ruler:📏 marker:🖊️ sticker:⭐ puzzle:🧩 rocket:🚀 robot:🤖
train:🚂 truck:🚚 plane:✈️ wagon:🛻 bicycle:🚲 scooter:🛴 helmet:⛑️ jacket:🧥 sweater:🧶 shirt:👕 skirt:👗
dress:👗 glove:🧤 boots:🥾 shorts:🩳 pocket:👖 wallet:👛 umbrella:☂️ ladder:🪜 hammer:🔨 shovel:⛏️
garden:🌻 flower:🌸 plant:🌱 grass:🌿 stone:🪨 river:🏞️ ocean:🌊 beach:🏖️ island:🏝️ forest:🌲 mountain:⛰️
desert:🏜️ valley:🏞️ cloud:☁️ storm:⛈️ thunder:⚡ rainbow:🌈 winter:⛄ summer:🌞 spring:🌷 autumn:🍂 sunny:☀️
windy:🌬️ snowy:🌨️ rainy:🌧️ cloudy:🌥️ mouth:👄 teeth:🦷 tooth:🦷 thumb:👍 elbow:💪 ankle:🦶 finger:☝️
shoulder:🤷 heart:❤️ brain:🧠 mother:👩 father:👨 sister:👧 brother:👦 family:👪 friend:🤝 teacher:🧑‍🏫
doctor:🧑‍⚕️ farmer:🧑‍🌾 baker:🧑‍🍳 pilot:🧑‍✈️ nurse:🧑‍⚕️ school:🏫 house:🏠 store:🏪 market:🛒 castle:🏰
palace:🏯 library:📚 hospital:🏥 airport:🛫 station:🚉 kitchen:🍳 bedroom:🛏️ bathroom:🛁 playground:🛝
carry:🧺 catch:🧤 clean:🧼 climb:🧗 dance:💃 drink:🥤 drive:🚗 laugh:😂 learn:📚 write:✍️ sleep:😴 smile:😊
speak:🗣️ stand:🧍 think:🤔 throw:🤾 watch:⌚ paint:🎨 build:🧱 count:🔢 jumped:🦘 running:🏃 jumping:🦘
swimming:🏊 reading:📖 singing:🎤 eating:🍽️ walked:🚶 listen:👂 answer:💬 travel:🧳 whisper:🤫 shout:📢
splash:💦 giggle:🤭 happy:😄 funny:😂 sleepy:😪 hungry:😋 pretty:🌸 yellow:🟨 purple:🟪 silver:🥈 golden:🌟
bright:🔆 quiet:🤫 brave:🦸 quick:⚡ sweet:🍭 smart:🧠 small:🐭 large:🐘 round:⚪ square:🟦 heavy:🏋️ empty:🫙
dirty:🟫 gentle:🕊️ strong:💪 giant:🦕 angry:😠 scared:😨 excited:🤩 three:3️⃣ seven:7️⃣ eight:8️⃣ twelve:🕛
hundred:💯 first:🥇 second:🥈 third:🥉 white:⬜ today:📅 tonight:🌙 tomorrow:📆 morning:🌅 evening:🌆
birthday:🎂 holiday:🏖️ picture:🖼️ present:🎁 letter:✉️ number:🔢 minute:⏱️ fluffy:🐑 sticky:🍯
""".split())

def lst(s):
    out=[]; seen=set()
    for w in s.split():
        if w not in seen: seen.add(w); out.append(w)
    return out

def build():
    spell={1:lst(L1),2:lst(L2),3:lst(L3)}
    # each word lives in only its first level
    allprev=set()
    for l in (1,2,3):
        spell[l]=[w for w in spell[l] if w not in allprev]; allprev|=set(spell[l])
    sight={}; prev=set()
    for l in (1,2,3):
        sight[l]=[w for w in lst(SIGHT[l]) if w not in prev]; prev|=set(sight[l])
    sent={l:[s.strip() for s in SENT[l].replace("\n","").split("|") if s.strip()] for l in (1,2,3)}
    return spell,sight,sent

if __name__=="__main__":
    spell,sight,sent=build()
    for l in (1,2,3):
        noemo=[w for w in spell[l] if w not in EMOJI]
        print(l,"spell",len(spell[l]),"pics",len(spell[l])-len(noemo),"sight",len(sight[l]),"sent",len(sent[l]),"read-words",len(set(spell[l])|set(sight[l])))
    bad=[k for k in EMOJI if not any(k in spell[l] for l in (1,2,3))]
    print("emoji keys unused:",bad)

# Sound-alike words get a hint sentence (spoken + shown with a blank) so the child knows which spelling is meant.
CTX = {
 "see":"I can see you.", "be":"I will be good.", "too":"Me too!", "ate":"I ate my lunch.", "our":"This is our house.",
 "way":"This way, please.", "meet":"Nice to meet you.", "week":"A week has seven days.", "would":"I would like a cookie.",
 "here":"Come over here.", "there":"Put it over there.", "their":"That is their dog.", "know":"I know my name.",
 "sent":"I sent a letter.", "beat":"Beat the drum.", "for":"This gift is for you.", "two":"I have two hands.",
 "one":"I have one nose.", "eight":"A spider has eight legs.", "four":"A dog has four legs.", "sea":"Fish swim in the sea.",
 "tea":"Mom drinks hot tea.", "bee":"A bee makes honey.", "pea":"A pea is green.", "hear":"I hear music.",
 "read":"I like to read.", "wood":"The table is made of wood.", "write":"I can write my name.", "flower":"A flower smells nice.",
 "rain":"Rain falls from the sky.", "sun":"The sun is hot.", "son":"He is my son.", "new":"I have new shoes.",
 "hole":"The dog dug a hole.", "rose":"A rose is red.", "bear":"A bear is big.", "hair":"I brush my hair.",
 "hare":"A hare runs fast.", "deer":"A deer lives in the forest.", "made":"I made a cake.", "mail":"The mail came today.",
 "tail":"A dog wags its tail.", "sail":"Boats sail on the sea.", "pail":"Fill the pail with sand.", "plane":"The plane flies high.",
 "road":"The car is on the road.", "meat":"A lion eats meat.", "seen":"Have you seen my cat?", "nose":"I smell with my nose.",
 "toe":"I hurt my toe.", "pear":"A pear is a fruit.", "ring":"She has a gold ring.", "blue":"The sky is blue.",
 "red":"An apple is red.", "by":"Sit by me.", "no":"No, thank you.", "won":"We won the game.", "knight":"The knight has a sword.",
 "night":"We sleep at night.", "right":"Turn right.", "whole":"I ate the whole pizza.", "sell":"They sell toys.",
 "cell":"A tiny cell.", "weak":"I feel weak.", "peek":"Peek at the gift.", "steal":"Do not steal.",
}
REMOVE = set("tee fee dew tow mow sow pale tale sale male".split())

def build_all():
    spell,sight,sent = build()
    for l in spell: spell[l]=[w for w in spell[l] if w not in REMOVE]
    allw=set(w for l in spell for w in spell[l])
    ctx={k:v for k,v in CTX.items() if k in allw}
    from more_sent import NEW
    for l,t in NEW.items(): sent[l]=[x.strip() for x in t.strip().split("\n") if x.strip()]
    return spell,sight,sent,ctx

MORE = {
1: """The cat is on the bed.|I see a big red hat.|The pig can dig in the mud.|My dog likes to play.|Look at the little bug.|
I can see a fox.|The hen has an egg.|We can go up.|The sun is big and hot.|I have a cup of tea.|Dad can fix the van.|
Mom got a new bag.|The bee is on a red pot.|My cat sat in the box.|I like to run and jump.|The ant is so little.|
Can you hop to me?|A bug is in my cup.|The dog ran to the man.|I see a cow and a pig.|Get the hat for Dad.|
The pup is in the tub.|I can see my mom.|We sat on the rug.|The box is not big.|Look at my new toy.|
The cat and the dog play.|I had a nap.|The fox is red.|My pen is in the bag.|A bat is in the sky.|
The kid gets a big hug.|I can see the sea.|The owl is in the tree.|Run to the bus!|The man has a dog.|
My toy is in the box.|Can the pig sit?|We see a red car.|The jam is in the jar.|I like my red cap.|
Six ants are on the log.|The hen is on the hay.|A fish is in the sea.|I can help Mom.|The cow says moo.|
My dad is big.|Go and get the ball.|I see the sun in the sky.|The cat can see a rat.|We can play in the sun.|
The dog is wet.|I ate an egg.|My hat is on my head.|The bus is not here.|I have two pets.|Look at the big pig!|
A cub is in the den.|The toy is for you.|I am big now.""",
2: """The frog sat on a log in the pond.|I like to swim in the pool.|The bird made a nest in the tree.|We had cake at the party.|
My bike is fast and red.|The ship sails on the blue sea.|I can read this book by myself.|The duck swims with her babies.|
Please pass me the milk.|The moon is out at night.|A snail is slow.|We play in the snow.|The king lives in a big home.|
I wish I could fly like a bird.|The goat eats grass on the hill.|My mom made soup for lunch.|The kite flew up high.|
We went to the farm to see the cows.|I like to sing a song.|The dog barks at the cat.|Look at the star in the sky.|
She has a pink dress.|He kicks the ball to me.|The cake has nine candles.|I keep my toys in a box.|
The rain made a big puddle.|We take a bath at night.|The fish has a long tail.|I can ride on a boat.|
Dad will help me tie my shoe.|The bee likes the rose.|My coat keeps me warm.|We clap our hands and sing.|
The sun came up this morning.|A lamb is a baby sheep.|I found a shell on the beach.|The bus stops at the corner.|
Mom and Dad cook food.|The girl has a gold ring.|The pig rolls in the mud.|My cat likes to sleep on my bed.|
I can count to ten.|We will plant a seed.|Let us go to the park.|The baby drinks milk.|I hope it will not rain.|
The cow is in the barn.|A crab walks on the sand.|I see a bird in the nest.|The cook made a big meal.|
I like to look at the stars.|We will meet at the park.|The tree has green leaves.|I can jump rope.|
The lion has a big mane.|The train goes on the track.|I like my new red bike.|The bell rings at school.|
Please feed the fish.|I can tie my own shoes.""",
3: """The dragon in my story can breathe fire.|My grandmother tells the best stories.|We visited the museum on Saturday.|
The puppy chased its tail around and around.|I helped my father wash the car.|The children are building a snowman.|
An octopus has eight long arms.|My favorite fruit is a juicy mango.|The astronaut flew a rocket to the moon.|
We are having spaghetti for dinner tonight.|The clever fox tricked the hungry wolf.|I wear a helmet when I ride my bicycle.|
The hospital has many kind doctors and nurses.|Our class planted sunflowers in the garden.|
The thunder was so loud that I covered my ears.|My little sister is learning to walk.|
The pirate found a treasure chest on the island.|The scientist looked through a microscope.|
We celebrated my birthday with a chocolate cake.|The zookeeper feeds the animals every morning.|
I put my homework in my backpack.|The butterfly has colorful wings.|Penguins live where it is very cold.|
The firefighter climbed the tall ladder.|My friends and I played hide and seek.|The library has thousands of books.|
We heard birds singing in the forest.|The baker makes fresh bread every morning.|I can spell many words now.|
The airplane flew above the clouds.|My brother scored a goal at soccer practice.|The camel walks across the hot desert.|
We watched the fireworks in the sky.|The farmer grows corn and pumpkins.|My teacher says I am a great reader.|
The polar bear swims in the icy water.|We wear sweaters and boots in winter.|The squirrel is gathering acorns for winter.|
I always brush my teeth before bed.|The owl hoots softly in the night.|We made lemonade on a hot summer day.|
The robot can walk and talk.|My family went camping near the river.|I drew a picture of a beautiful rainbow.|
The kangaroo carries her baby in a pouch.|The ocean waves crashed on the beach.|
I learned how to ride my bicycle without help.|The mail carrier brings letters to our house.|
We should always be kind to our friends.|The giraffe is the tallest animal in the world.|
My grandfather has a garden full of tomatoes.|Please put the books back on the shelf.|
The whale is the biggest animal in the ocean.|We sang songs on the long car ride.|The turtle hid inside its shell.|
I wonder what the stars are made of.|The bakery smells like warm cookies.|After lunch, we went outside to play.|
The baby bird learned how to fly.|Reading every day makes me a better reader!"""
}
for _l in (1,2,3): SENT[_l] = SENT[_l].rstrip() + "|" + MORE[_l]
