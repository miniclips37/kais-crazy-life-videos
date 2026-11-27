from stories import *

# ---------- new backgrounds ----------
def bg_dentist(d):
    bg_simple(d,(200,235,230),(225,225,230),1300)
    ol(d,"ellipse",box(620,120,960,260),(255,250,200),w=8)
    ol(d,"rounded_rectangle",box(150,1100,800,1300),(70,170,190),w=8,radius=s(40))
    ol(d,"rounded_rectangle",box(620,800,800,1150),(70,170,190),w=8,radius=s(40))

def bg_car(d):
    d.rectangle(box(0,0,W,H),fill=(150,205,250))
    d.rectangle(box(0,700,W,1000),fill=(110,180,90))
    d.rectangle(box(0,820,W,900),fill=(90,90,100))
    for x in range(0,W,200): d.rectangle(box(x+40,855,x+140,865),fill=(250,230,90))
    d.rounded_rectangle(box(-40,-40,W+40,1250),radius=s(120),outline=(70,70,80),width=s(80)); d.rounded_rectangle(box(0,0,W,1250),radius=s(100),outline=INK,width=s(8))
    d.rectangle(box(0,1250,W,H),fill=(70,70,80)); d.line(box(0,1250,W,1250),fill=INK,width=s(6))

def bg_mall(d):
    bg_simple(d,(245,235,225),(230,215,200),1300)
    for i,(x,c,t) in enumerate([(30,(230,120,120),"PRETZELS"),(380,(120,170,230),"SHOES"),(730,(140,200,140),"TOYS")]):
        ol(d,"rectangle",box(x,250,x+320,1150),(255,255,255),w=8)
        ol(d,"rectangle",box(x,250,x+320,370),c,w=8)
        f=ImageFont.truetype(FONT,s(52)); w=d.textlength(t,font=f); d.text((s(x+160)-w/2,s(270)),t,font=f,fill=(255,255,255))

def bg_snow(d):
    d.rectangle(box(0,0,W,H),fill=(190,215,240))
    ol(d,"rectangle",box(600,300,1100,1100),(210,180,150),w=8)
    ol(d,"polygon",[(s(560),s(320)),(s(850),s(120)),(s(1140),s(320))],(255,255,255),w=8)
    d.rectangle(box(0,1100,W,H),fill=(250,250,255)); d.line(box(0,1100,W,1100),fill=INK,width=s(6))
    import random; r=random.Random(3)
    for _ in range(70):
        x,y=r.randint(0,W),r.randint(0,1080); d.ellipse(box(x-8,y-8,x+8,y+8),fill=(255,255,255))

def bg_waterpark(d):
    d.rectangle(box(0,0,W,H),fill=(140,210,250))
    ol(d,"rectangle",box(700,150,860,1300),(240,170,60),w=8)
    for y in range(250,1300,170): d.line(box(700,y,860,y),fill=INK,width=s(6))
    d.line(box(700,200,150,1300),fill=(60,90,230),width=s(90)); d.line(box(700,200,150,1300),fill=INK,width=s(6))
    d.rectangle(box(0,1300,W,H),fill=(60,170,240)); d.line(box(0,1300,W,1300),fill=INK,width=s(6))
    for x in range(0,W,160): d.arc(box(x,1360,x+120,1420),200,340,fill=(255,255,255),width=s(6))

def bg_bus(d):
    d.rectangle(box(0,0,W,H),fill=(250,200,60))
    for x in (40,560):
        ol(d,"rounded_rectangle",box(x,200,x+480,600),(170,215,245),w=10,radius=s(30))
    d.rectangle(box(0,1250,W,H),fill=(80,80,90)); d.line(box(0,1250,W,1250),fill=INK,width=s(6))
    for x in (60,600): ol(d,"rounded_rectangle",box(x,900,x+420,1250),(70,110,180),w=8,radius=s(30))

def bg_roadside(d):
    d.rectangle(box(0,0,W,H),fill=(250,190,140))
    d.rectangle(box(0,900,W,H),fill=(200,170,110))
    d.rectangle(box(0,1150,W,1450),fill=(90,90,100))
    ol(d,"rounded_rectangle",box(120,650,1000,1200),(250,200,60),w=10,radius=s(50))
    for x in range(180,940,190): ol(d,"rectangle",box(x,720,x+150,860),(170,215,245),w=6)
    for x in (260,820): ol(d,"ellipse",box(x-90,1130,x+90,1310),(40,40,40),w=8)

def bg_night_bedroom(d):
    bg_simple(d,(50,50,95),(90,70,80),1300)
    ol(d,"rectangle",box(620,200,980,500),(30,30,70),w=8)
    d.ellipse(box(820,250,900,330),fill=(250,240,180))

def bg_kitchen_morning(d):
    bg_kitchen(d)
    ol(d,"ellipse",box(380,1150,700,1260),(255,255,255),w=6)
    for k in range(3): ol(d,"ellipse",box(440,1140-k*35,640,1190-k*35),(230,170,90),w=5)

# ---------- new characters ----------
def dentist(d,cx,cy,sc=1.0,mood="smile"): person(d,cx,cy,sc,skin=(200,140,100),hair=(40,25,20),style="long",shirt=(250,250,250),mood=mood,glasses=True)
def tasha(d,cx,cy,sc=1.0,mood="sly"): person(d,cx,cy,sc,hair=(70,40,25),style="long",shirt=(150,90,200),mood=mood)
def dad(d,cx,cy,sc=1.0,mood="smile"): person(d,cx,cy,sc,hair=(90,60,40),style="short",shirt=(60,110,180),mood=mood)
def guard(d,cx,cy,sc=1.0,mood="smile"): person(d,cx,cy,sc,skin=SKIN_D,hair=(30,30,60),style="cap",shirt=(40,50,100),mood=mood)
def jojo(d,cx,cy,sc=0.8,mood="sly"): person(d,cx,cy,sc,skin=(222,170,120),hair=(25,20,20),style="spiky",shirt=(220,50,50),mood=mood)
def bryce(d,cx,cy,sc=1.0,mood="sly"): person(d,cx,cy,sc,hair=(240,200,90),style="spiky",shirt=(240,90,40),mood=mood)
def gus(d,cx,cy,sc=1.0,mood="sly"): person(d,cx,cy,sc,hair=(160,160,160),style="bald",shirt=(120,130,150),mood=mood)
def twin(d,cx,cy,sc=0.9,mood="sly"): person(d,cx,cy,sc,skin=SKIN_D,hair=(25,20,20),style="short",shirt=(80,180,170),mood=mood)
def twinmom(d,cx,cy,sc=1.0): person(d,cx,cy,sc,skin=SKIN_D,hair=(30,25,25),style="long",shirt=(240,180,60),mood="happy")

def speech(d, text, x, y, w=560, size=78):
    f=ImageFont.truetype(FONT,s(size)); lines=text.split("|"); h=40+len(lines)*size*1.3
    ol(d,"rounded_rectangle",box(x,y,x+w,y+h),(255,255,255),w=7,radius=s(40))
    for i,l in enumerate(lines): d.text((s(x+30),s(y+20+i*size*1.3)),l,font=f,fill=INK)

def donut(d,cx,cy,sc=1.0):
    ol(d,"ellipse",box(cx-150*sc,cy-150*sc,cx+150*sc,cy+150*sc),(230,170,90),w=8)
    ol(d,"ellipse",box(cx-130*sc,cy-130*sc,cx+130*sc,cy+120*sc),(250,140,190),w=5)
    ol(d,"ellipse",box(cx-45*sc,cy-45*sc,cx+45*sc,cy+45*sc),(255,255,255,0) if False else (150,205,250),w=6)
    import random; r=random.Random(1)
    for _ in range(14):
        a=r.uniform(0,6.28); rr=r.uniform(70,115)
        x=cx+rr*math.cos(a)*sc; y=cy+rr*math.sin(a)*sc
        d.line(box(x-12,y,x+12,y+8),fill=[(255,255,255),(90,180,250),(250,230,60)][_%3],width=s(10))

def snowball(d,cx,cy,r):
    ol(d,"ellipse",box(cx-r,cy-r,cx+r,cy+r),(250,250,255),w=8)

V_KAI="am_puck"
def K(t): return [(V_KAI,t)]

def end(q, mood="dead"):
    def fn(d):
        bg_burst(d,*GREEN); kai(d,540,900,1.2,mood)
        big_text(d,"PART 2?",120,150,fill=(255,230,60))
        big_text(d,q,330,64,fill=(255,255,255),stroke=8)
    return fn

STORIES2 = [
 dict(id="10", title="My new dentist is my CRUSH'S MOM \U0001F62D #storytime #shorts",
  desc="Mouth full of cotton. Worst timing ever \U0001F62D", cq="Should I ask her out?", scenes=[
  dict(v=K("My new dentist... is my crush's mom."), c="My new dentist is my CRUSH'S MOM",
       f=lambda d:(bg_dentist(d),dentist(d,560,760,1.15),big_text(d,"MY CRUSH'S MOM",170,110,fill=(255,230,60)))),
  dict(v=K("She told me to open wide. I still had spinach in my teeth from lunch."), c="I had SPINACH in my teeth",
       f=lambda d:(bg_dentist(d),kai(d,540,820,1.1,"shock"),big_text(d,"SPINACH.",250,130,fill=(80,170,80)))),
  dict(v=[("af_bella","Kai, right? My daughter talks about you.")], c="\"My daughter talks about you.\"",
       f=lambda d:(bg_dentist(d),dentist(d,540,800,1.15),speech(d,"My daughter talks|about you.",160,180,720))),
  dict(v=K("I tried to ask what she says. But my mouth was full of cotton."), c="My mouth was FULL of cotton",
       f=lambda d:(bg_burst(d,*BLUE),kai(d,540,880,1.2,"shock"),ol(d,"ellipse",box(470,930,610,1030),(255,255,255),w=6))),
  dict(v=[("am_puck","It came out like:"),("am_puck","wuh duh shuh shay?")], c="\"Wuh duh shuh SHAY?\"", punch=True,
       f=lambda d:(bg_burst(d,*ORANGE),big_text(d,"WUH DUH",500,170,fill=(255,255,255)),big_text(d,"SHUH SHAY?",740,150,fill=(255,230,60)))),
  dict(v=[("af_bella","She says you're funny.")], c="\"She says you're FUNNY.\"",
       f=lambda d:(bg_dentist(d),dentist(d,540,800,1.15),speech(d,"She says you're|funny.",160,180,720))),
  dict(v=K("Best. Dentist. Ever. Follow for part two!"), c="Best. Dentist. Ever.",
       f=end("Should I ask her out?","normal")),
 ]),
 dict(id="11", title="Who ate the last donut on our road trip? \U0001F369 #storytime #shorts",
  desc="Nobody would confess \U0001F440", cq="Who do YOU think did it?", scenes=[
  dict(v=K("Somebody ate the last donut on our road trip. And nobody would confess."), c="Someone ate the LAST donut",
       f=lambda d:(bg_burst(d,*PURPLE),donut(d,540,800,1.6),big_text(d,"WHO ATE IT?",170,130,fill=(255,230,60)))),
  dict(v=K("Four suspects. Me, my sister Tasha, my dad, and the dog."), c="4 suspects. 1 donut.",
       f=lambda d:(bg_car(d),tasha(d,280,850,0.75),dad(d,800,850,0.75),dog(d,560,1380,0.7))),
  dict(v=[("af_nicole","It was obviously the dog.")], c="Tasha: \"It was the DOG.\"",
       f=lambda d:(bg_car(d),tasha(d,540,820,1.1),speech(d,"It was obviously|the dog.",170,160,740))),
  dict(v=[("am_michael","It was obviously Tasha.")], c="Dad: \"It was TASHA.\"",
       f=lambda d:(bg_car(d),dad(d,540,820,1.1),speech(d,"It was obviously|Tasha.",170,160,740))),
  dict(v=K("So I checked everybody's breath. Tasha smelled like mint. Way too much mint."), c="Tasha smelled like WAY too much mint",
       f=lambda d:(bg_burst(d,*BLUE),tasha(d,540,820,1.15,"happy"),big_text(d,"SUSPICIOUS",180,120,fill=(255,230,60)))),
  dict(v=K("Then I found the evidence. Sprinkles. On Dad's shirt."), c="SPRINKLES. On DAD'S shirt.", punch=True,
       f=lambda d:(bg_burst(d,*RED),dad(d,540,820,1.15,"sly"),big_text(d,"EVIDENCE",180,130,fill=(255,255,255)),
                   [d.line(box(440+i*35,1150+(i%3)*40,470+i*35,1160+(i%3)*40),fill=[(255,255,255),(90,180,250),(250,230,60)][i%3],width=s(12)) for i in range(6)])),
  dict(v=[("am_michael","What donut?")], c="Dad: \"What donut?\"",
       f=lambda d:(bg_car(d),dad(d,540,820,1.1,"sly"),speech(d,"What donut?",220,200,640))),
  dict(v=K("Case closed. Follow for part two!"), c="Comment who you think did it",
       f=end("Who do YOU think did it?","normal")),
 ]),
 dict(id="12", title="Mall security chased me for a pretzel \U0001F978 #storytime #shorts",
  desc="I thought I was going to jail \U0001F62D", cq="Should I join track?", scenes=[
  dict(v=K("A mall security guard chased me across the whole mall."), c="Mall security CHASED me",
       f=lambda d:(bg_mall(d),guard(d,700,850,1.0),kai(d,280,900,0.85,"shock"),big_text(d,"RUN!!",120,140,fill=(255,230,60)))),
  dict(v=K("All I did was walk out of the pretzel shop."), c="I just bought a pretzel...",
       f=lambda d:(bg_mall(d),kai(d,540,880,1.05,"normal"),ol(d,"ellipse",box(700,1000,880,1150),(210,150,70),w=8))),
  dict(v=[("am_onyx","Hey! Kid! Stop!")], c="\"HEY! KID! STOP!\"", punch=True,
       f=lambda d:(bg_burst(d,*RED),guard(d,540,820,1.2),speech(d,"HEY! KID!|STOP!",230,160,620,80))),
  dict(v=K("I ran past the fountain, through the food court, and hid behind a bunch of mannequins."), c="I hid with the MANNEQUINS",
       f=lambda d:(bg_mall(d),[person(d,x,850,0.8,skin=(235,235,235),hair=(235,235,235),style="bald",shirt=(200,200,200),mood="happy") for x in (180,900)],kai(d,540,880,0.8,"shock"))),
  dict(v=K("He finally found me, totally out of breath... and handed me my wallet."), c="...he was returning my WALLET",
       f=lambda d:(bg_mall(d),guard(d,540,800,1.1,"happy"),ol(d,"rounded_rectangle",box(400,1150,680,1300),(130,80,50),w=8,radius=s(20)))),
  dict(v=[("am_onyx","You dropped it. You're fast, kid. Ever thought about track?")], c="\"You're fast. Ever thought about TRACK?\"",
       f=lambda d:(bg_burst(d,*YEL),guard(d,540,820,1.15,"happy"),speech(d,"Ever thought|about track?",200,160,680))),
  dict(v=K("Tryouts are Monday. Follow for part two!"), c="Tryouts are Monday...",
       f=end("Should I try out?","normal")),
 ]),
 dict(id="13", title="My snowball revenge went SO wrong ❄️ #storytime #shorts",
  desc="Never start a war with Grandma \U0001F480", cq="What should my comeback be?", scenes=[
  dict(v=K("On snow day, my cousin Jojo hit me in the face with a snowball. So I planned revenge."), c="Jojo hit me with a snowball. REVENGE.",
       f=lambda d:(bg_snow(d),jojo(d,320,1000,0.85),kai(d,780,900,0.9,"shock"),big_text(d,"REVENGE",160,140,fill=(255,90,90)))),
  dict(v=K("I built the biggest snowball ever. It was the size of a beanbag."), c="The size of a BEANBAG",
       f=lambda d:(bg_snow(d),snowball(d,540,1150,300),kai(d,900,700,0.6,"normal"))),
  dict(v=K("I hid behind the car and waited for the door to open."), c="I waited by the door...",
       f=lambda d:(bg_snow(d),ol(d,"rounded_rectangle",box(60,1050,700,1350),(200,60,60),w=8,radius=s(60)),kai(d,380,850,0.8,"normal"))),
  dict(v=K("The door opened. I threw it with everything I had."), c="I threw it with EVERYTHING",
       f=lambda d:(bg_burst(d,*BLUE),snowball(d,540,800,260),big_text(d,"FWOOMP",180,130,fill=(255,255,255)))),
  dict(v=K("It wasn't Jojo. It was Grandma."), c="It wasn't Jojo. It was GRANDMA.", punch=True,
       f=lambda d:(bg_snow(d),grandma(d,540,820,1.15,"normal"),[snowball(d,x,y,40) for x,y in ((420,700),(680,760),(520,900))])),
  dict(v=[("bf_emma","Oh... it's ON.")], c="Grandma: \"Oh... it's ON.\"",
       f=lambda d:(bg_burst(d,*RED),grandma(d,540,820,1.2,"smug"),speech(d,"Oh... it's ON.",200,170,680))),
  dict(v=K("Turns out Grandma owns a snowball launcher. Follow for part two!"), c="Grandma has a snowball LAUNCHER",
       f=end("Who wins: Me or Grandma?","shock")),
 ]),
 dict(id="14", title="My rival bet I wouldn't ride the scariest slide \U0001F30A #storytime #shorts",
  desc="It's basically straight down \U0001F631", cq="Would YOU ride it?", scenes=[
  dict(v=K("My rival Bryce bet me I wouldn't go down the tallest slide at the water park."), c="Bryce bet I wouldn't do it",
       f=lambda d:(bg_waterpark(d),bryce(d,300,1000,0.85),big_text(d,"THE DROP",160,140,fill=(255,230,60)))),
  dict(v=[("am_echo","You're way too scared, Kai.")], c="Bryce: \"You're too scared.\"",
       f=lambda d:(bg_waterpark(d),bryce(d,420,900,1.0),speech(d,"You're way too|scared, Kai.",180,170,720))),
  dict(v=K("Then Bryce went first... and chickened out at the very top."), c="Bryce CHICKENED OUT", punch=True,
       f=lambda d:(bg_burst(d,*YEL),bryce(d,540,820,1.15,"happy"),big_text(d,"BAWK BAWK",170,130,fill=(255,255,255)))),
  dict(v=K("Everybody was watching. So I went."), c="Everybody was watching...",
       f=lambda d:(bg_waterpark(d),kai(d,780,500,0.55,"shock"))),
  dict(v=K("I screamed the whole way down. Like, the whole way."), c="I screamed the WHOLE way",
       f=lambda d:(bg_burst(d,*BLUE),kai(d,540,880,1.25,"shock"),big_text(d,"AAAAAAAA",170,140,fill=(255,255,255)))),
  dict(v=K("But I made it. And Bryce had to buy me nachos."), c="I made it. Bryce bought me NACHOS.",
       f=lambda d:(bg_waterpark(d),kai(d,320,880,0.9,"normal"),bryce(d,780,880,0.9,"happy"),
                   ol(d,"polygon",[(s(470),s(1430)),(s(610),s(1430)),(s(540),s(1300))],(250,210,80),w=6))),
  dict(v=K("Best nachos of my life. Follow for part two!"), c="Best nachos of my life.",
       f=end("Would YOU ride it?","normal")),
 ]),
 dict(id="15", title="Our silent bus driver finally spoke... \U0001F3A4 #storytime #shorts",
  desc="Nobody was ready \U0001F62D", cq="What song should Gus sing next?", scenes=[
  dict(v=K("Our bus driver Gus has never said a single word. Not one. All year."), c="Gus has NEVER said a word",
       f=lambda d:(bg_bus(d),gus(d,540,780,1.1),big_text(d,"NOT ONE WORD",170,110,fill=(255,255,255)))),
  dict(v=K("Today the bus got a flat tire, in the middle of nowhere."), c="Flat tire. Middle of NOWHERE.",
       f=lambda d:(bg_roadside(d),big_text(d,"PSSSSHHH",250,130,fill=(255,255,255)))),
  dict(v=K("Everybody panicked. Gus just stood up... and grabbed the microphone."), c="Gus grabbed the microphone...",
       f=lambda d:(bg_bus(d),gus(d,540,780,1.1,"smile"),ol(d,"rounded_rectangle",box(700,980,760,1180),(40,40,40),w=6,radius=s(20)),ol(d,"ellipse",box(680,920,780,1010),(90,90,90),w=6))),
  dict(v=[("am_santa","Ohhh, the wheels on the buuuus...")], c="And he started SINGING. Opera.", punch=True,
       f=lambda d:(bg_burst(d,*PURPLE),gus(d,540,800,1.2,"happy"),big_text(d,"LA LA LAAA",170,130,fill=(255,230,60)))),
  dict(v=K("For twenty minutes. Until the tow truck showed up."), c="For 20 MINUTES.",
       f=lambda d:(bg_roadside(d),big_text(d,"20 MINUTES",250,130,fill=(255,255,255)))),
  dict(v=K("Now everybody begs Gus to sing. He still won't talk though. Follow for part two!"), c="He still won't TALK though.",
       f=end("What should Gus sing next?","normal")),
 ]),
 dict(id="16", title="Never sleep over at the twins' house \U0001F440 #storytime #shorts",
  desc="I didn't sleep AT ALL \U0001F62D", cq="Have you ever been pranked like this?", scenes=[
  dict(v=K("I slept over at the neighbor twins' house. Big mistake."), c="Sleepover at the TWINS' house",
       f=lambda d:(bg_night_bedroom(d),twin(d,300,900),twin(d,780,900),big_text(d,"BIG MISTAKE",160,120,fill=(255,230,60)))),
  dict(v=K("At midnight, one of them woke me up and whispered:"), c="At MIDNIGHT, one woke me up...",
       f=lambda d:(bg_night_bedroom(d),twin(d,540,820,1.1))),
  dict(v=[("am_liam","Don't trust my brother.")], c="\"Don't trust my brother.\"",
       f=lambda d:(bg_burst(d,*PURPLE),twin(d,540,820,1.15),speech(d,"Don't trust|my brother.",200,170,680))),
  dict(v=K("Five minutes later, the other one woke me up and said:"), c="5 minutes later... the OTHER one",
       f=lambda d:(bg_night_bedroom(d),twin(d,540,820,1.1,"smile"))),
  dict(v=[("am_liam","Don't trust my brother.")], c="\"Don't trust my brother.\"", punch=True,
       f=lambda d:(bg_burst(d,*RED),twin(d,540,820,1.15),speech(d,"Don't trust|my brother.",200,170,680))),
  dict(v=K("I didn't sleep at all. In the morning, they both looked at me and said:"), c="I didn't sleep AT ALL.",
       f=lambda d:(bg_kitchen_morning(d),kai(d,540,800,1.0,"dead"))),
  dict(v=[("am_liam","Gotcha. We do it to everyone.")], c="\"Gotcha. We do it to EVERYONE.\"",
       f=lambda d:(bg_kitchen_morning(d),twin(d,300,850,0.9,"happy"),twin(d,780,850,0.9,"happy"))),
  dict(v=K("Even their mom said they did it to her. Follow for part two!"), c="Even their MOM got pranked.",
       f=end("Ever been pranked like this?","dead")),
 ]),
]
