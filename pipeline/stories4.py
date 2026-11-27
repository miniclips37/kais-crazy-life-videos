from stories3 import *

def bg_grocery(d):
    bg_simple(d,(235,245,235),(220,220,215),1300)
    for x in (30,560):
        ol(d,"rectangle",box(x,200,x+490,1150),(250,250,250),w=7)
        for sh in range(4):
            y=260+sh*220
            for bx in range(x+25,x+470,70):
                c=[(230,80,70),(250,190,60),(90,170,90),(80,140,220),(240,140,180)][(bx//70+sh)%5]
                ol(d,"rounded_rectangle",box(bx,y,bx+55,y+150),c,w=4,radius=s(8))
            d.line(box(x,y+165,x+490,y+165),fill=INK,width=s(6))
    ol(d,"rectangle",box(0,1180,W,1320),(120,90,70),w=7)

def bg_living(d):
    bg_simple(d,(240,215,180),(170,120,90),1300)
    ol(d,"rounded_rectangle",box(60,1000,1020,1320),(90,130,200),w=8,radius=s(60))
    ol(d,"rectangle",box(700,250,980,560),(170,215,245),w=8)

def bg_drivethru(d):
    d.rectangle(box(0,0,W,H),fill=(255,200,150))
    ol(d,"rectangle",box(80,150,1000,1250),(220,60,60),w=8)
    ol(d,"rectangle",box(200,350,880,950),(250,240,220),w=10)
    f=ImageFont.truetype(FONT,s(70)); w=d.textlength("BURGER BARN",font=f); d.text(((W*S-w)/2,s(200)),"BURGER BARN",font=f,fill=(255,230,60))
    d.rectangle(box(0,1250,W,H),fill=(90,90,100)); d.line(box(0,1250,W,1250),fill=INK,width=s(6))

def bg_haunted(d):
    d.rectangle(box(0,0,W,H),fill=(35,30,60))
    d.ellipse(box(760,120,940,300),fill=(240,240,210))
    ol(d,"polygon",[(s(150),s(1200)),(s(150),s(600)),(s(540),s(300)),(s(930),s(600)),(s(930),s(1200))],(70,60,80),w=8)
    for x,y in ((260,700),(680,700)): ol(d,"rectangle",box(x,y,x+140,y+170),(250,220,90),w=6)
    d.rectangle(box(0,1200,W,H),fill=(40,60,40)); d.line(box(0,1200,W,1200),fill=INK,width=s(6))

def bg_backyard_party(d):
    bg_yard(d)
    for i,x in enumerate(range(0,W,90)):
        c=[(240,80,80),(250,200,60),(80,170,240),(120,200,100)][i%4]
        d.polygon([(s(x),s(120)),(s(x+90),s(120)),(s(x+45),s(220))],fill=c,outline=INK)
    d.line(box(0,120,W,120),fill=INK,width=s(5))

def tears(d,cx,cy,sc=1.0):
    for sx in (-1,1):
        x=cx+sx*72*sc
        ol(d,"ellipse",box(x-16*sc,cy+30*sc,x+16*sc,cy+80*sc),(110,180,250),w=4)
        ol(d,"ellipse",box(x-12*sc,cy+100*sc,x+12*sc,cy+140*sc),(110,180,250),w=4)

def shadow(d,cx,cy,sc=1.0,dance=False):
    ang=[(-260,250,-150,120),(150,120,260,250)] if not dance else [(-300,0,-150,150),(150,150,300,0)]
    d.ellipse(box(cx-160*sc,cy-200*sc,cx+160*sc,cy+170*sc),fill=(15,15,25))
    d.rounded_rectangle(box(cx-210*sc,cy+160*sc,cx+210*sc,cy+700*sc),radius=s(110*sc),fill=(15,15,25))
    for a,b,c,e in ang: d.line(box(cx+a*sc,cy+b*sc+60,cx+c*sc,cy+e*sc+60),fill=(15,15,25),width=s(60*sc))

def cashier(d,cx,cy,sc=1.0,mood="smile"): person(d,cx,cy,sc,skin=(200,140,100),hair=(60,35,25),style="long",shirt=(60,160,110),mood=mood,glasses=True)
def zoe(d,cx,cy,sc=1.0,mood="sly"): person(d,cx,cy,sc,skin=SKIN,hair=(230,120,60),style="cap",shirt=(220,60,60),mood=mood)

def grade(d, txt, color=(230,60,60)):
    ol(d,"rounded_rectangle",box(400,300,680,520),(255,255,255),w=8,radius=s(30))
    f=ImageFont.truetype(FONT,s(150)); w=d.textlength(txt,font=f); d.text((s(540)-w/2,s(305)),txt,font=f,fill=color)

STORIES4 = [
 dict(id="19", title="In this town, your shoes SQUEAK when you lie \U0001F45F #inthistown #storytime #shorts",
  desc="I just wanted the kid discount \U0001F62D", cq="Would YOUR shoes squeak?", scenes=[
  dict(v=K("In this town, every time you lie, your shoes squeak."), c="Lie = your shoes SQUEAK",
       f=lambda d:(bg_burst(d,*BLUE),big_text(d,"IN THIS TOWN...",160,110,fill=(255,230,60)),ol(d,"rounded_rectangle",box(290,800,790,1060),(240,90,60),w=10,radius=s(80)),ol(d,"rectangle",box(290,1000,790,1060),(255,255,255),w=6))),
  dict(v=K("At the grocery store, I told the cashier I was twelve to get the kid discount."), c="I said I was 12 for the KID DISCOUNT",
       f=lambda d:(bg_grocery(d),kai(d,330,820,0.9,"normal"),cashier(d,780,820,0.9)), focus=(330,700)),
  dict(v=K("Squeak."), c="SQUEAK.", punch=True,
       f=lambda d:(bg_burst(d,*RED),big_text(d,"SQUEEEAK",600,170,fill=(255,255,255)))),
  dict(v=K("The whole store turned around. A baby started laughing."), c="The WHOLE store turned around",
       f=lambda d:(bg_grocery(d),heads_row(d))),
  dict(v=[("af_sarah","Sweetie, are you really twelve?")], c="\"Are you REALLY twelve?\"",
       f=lambda d:(bg_grocery(d),cashier(d,540,800,1.15),speech(d,"Are you REALLY|twelve?",180,170,720))),
  dict(v=[("am_puck","Then she said:"),("af_sarah","I love my job.")], c="Then SHE said \"I love my job.\"",
       f=lambda d:(bg_grocery(d),cashier(d,540,800,1.15,"happy"),speech(d,"I love my job.",200,170,680))),
  dict(v=K("Squeak. We both got the discount. Follow for part two!"), c="Her shoes SQUEAKED too.", punch=True,
       f=end("Would YOUR shoes squeak?","normal")),
 ]),
 dict(id="20", title="In this town, pets can talk ONE day a year \U0001F436 #inthistown #storytime #shorts",
  desc="My dog had A LOT to say \U0001F480", cq="What would YOUR pet say?", scenes=[
  dict(v=K("In this town, pets can talk for one day a year. Today was that day."), c="Pets can TALK one day a year",
       f=lambda d:(bg_living(d),dog(d,560,1050,1.2),big_text(d,"TODAY.",160,150,fill=(255,230,60)))),
  dict(v=[("am_puck","My dog Biscuit looked me right in the eyes and said:"),("bm_george","You never share your bacon.")], c="\"You never share your BACON.\"",
       f=lambda d:(bg_burst(d,*ORANGE),dog(d,560,950,1.3),speech(d,"You never share|your bacon.",170,170,740))),
  dict(v=[("bm_george","And Kai cries at dog movies.")], c="\"And Kai CRIES at dog movies.\"", punch=True,
       f=lambda d:(bg_living(d),kai(d,540,820,1.1,"shock"),tears(d,540,810,1.1))),
  dict(v=K("He told my whole family. Even the neighbors heard."), c="He told my WHOLE family",
       f=lambda d:(bg_living(d),dad(d,280,820,0.8,"happy"),mom(d,800,820,0.8),dog(d,540,1300,0.7))),
  dict(v=[("am_puck","Then he made a demand:"),("bm_george","Three treats a day, or I keep talking.")], c="\"3 treats a day, or I KEEP TALKING.\"",
       f=lambda d:(bg_burst(d,*PURPLE),dog(d,560,950,1.3),speech(d,"3 treats a day|or I keep talking.",140,170,800))),
  dict(v=K("I paid. Midnight can't come fast enough. Follow for part two!"), c="Midnight can't come FAST ENOUGH",
       f=end("What would YOUR pet say?","dead")),
 ]),
 dict(id="21", title="In this town, everything you do gets GRADED \U0001F4DD #inthistown #storytime #shorts",
  desc="My drive-thru order got a C-minus \U0001F62D", cq="What grade would YOU get?", scenes=[
  dict(v=K("In this town, a grade shows up over your head for everything you do."), c="Everything you do gets GRADED",
       f=lambda d:(bg_burst(d,*GREEN),kai(d,540,950,1.1,"normal"),grade(d,"A+",(40,150,60)))),
  dict(v=K("At the Burger Barn drive-thru, I said: can I get a burger, but like, with no burger?"), c="\"A burger... with NO burger?\"",
       f=lambda d:(bg_drivethru(d),zoe(d,540,700,0.85))),
  dict(v=K("C minus."), c="C-MINUS.", punch=True,
       f=lambda d:(bg_burst(d,*RED),kai(d,540,950,1.1,"dead"),grade(d,"C-"))),
  dict(v=[("af_nicole","Sir, that's just a bun.")], c="\"Sir, that's just a BUN.\"",
       f=lambda d:(bg_drivethru(d),zoe(d,540,700,0.9,"sly"),speech(d,"Sir, that's|just a bun.",200,1000,680))),
  dict(v=K("Then I saw the worker was having a bad day. So I told her she was doing great."), c="I told her she was doing GREAT",
       f=lambda d:(bg_drivethru(d),zoe(d,540,700,0.9,"happy"))),
  dict(v=K("A plus. And she gave me free fries. Follow for part two!"), c="A-PLUS. And FREE FRIES.", punch=True,
       f=lambda d:(bg_burst(d,*YEL),kai(d,540,950,1.1,"normal"),grade(d,"A+",(40,150,60)))),
 ]),
 dict(id="22", title="In this town, birthday wishes come true... BACKWARDS \U0001F382 #inthistown #shorts",
  desc="Never wish to be taller \U0001F480", cq="What would YOU wish for?", scenes=[
  dict(v=K("In this town, your birthday wish comes true. But backwards."), c="Wishes come true... BACKWARDS",
       f=lambda d:(bg_backyard_party(d),cake(d,540,1100),big_text(d,"BACKWARDS?",260,120,fill=(255,230,60)))),
  dict(v=K("My cousin Jojo wished for a million dollars. Now he owes a million dollars."), c="Jojo now OWES a million dollars",
       f=lambda d:(bg_backyard_party(d),jojo(d,540,950,1.0,"happy"),tears(d,540,950,1.0),money(d,540,1550,"-$1M",1.0))),
  dict(v=K("So I thought I was smart. I wished to be shorter."), c="So I wished to be SHORTER",
       f=lambda d:(bg_backyard_party(d),kai(d,540,880,1.0,"sly" if False else "normal"),cake(d,540,1250))),
  dict(v=K("Backwards means taller, right? Wrong."), c="Backwards means taller, right? WRONG.", punch=True,
       f=lambda d:(bg_burst(d,*RED),kai(d,540,950,1.2,"shock"))),
  dict(v=K("Everybody else in town got shorter."), c="EVERYBODY ELSE got shorter",
       f=lambda d:(bg_backyard_party(d),kai(d,540,780,1.0,"shock"),[person(d,x,1250,0.35,style="short",shirt=c,mood="smile") for x,c in ((150,(220,80,80)),(330,(80,160,90)),(750,(90,120,220)),(930,(230,180,60)))])),
  dict(v=K("Now I have to reach everything for everyone. Follow for part two!"), c="Now I reach EVERYTHING for everyone",
       f=end("What would YOU wish for?","dead")),
 ]),
 dict(id="23", title="In this town, your shadow tells the TRUTH \U0001F47B #inthistown #storytime #shorts",
  desc="Haunted house + honest shadows = disaster \U0001F631", cq="Would your shadow snitch on you?", scenes=[
  dict(v=K("In this town, your shadow always tells the truth."), c="Your shadow tells the TRUTH",
       f=lambda d:(bg_burst(d,*PURPLE),shadow(d,540,850,1.1),big_text(d,"IN THIS TOWN...",160,110,fill=(255,230,60)))),
  dict(v=K("My rival Bryce dared me to go in the haunted house. I said: I'm not scared."), c="\"I'm NOT scared.\"",
       f=lambda d:(bg_haunted(d),kai(d,330,950,0.8,"normal"),bryce(d,780,950,0.8,"sly"))),
  dict(v=K("My shadow was already running home."), c="My shadow was RUNNING HOME", punch=True,
       f=lambda d:(bg_haunted(d),shadow(d,800,1000,0.55,dance=True),kai(d,330,950,0.8,"shock"))),
  dict(v=[("am_echo","Ha! You're a chicken!")], c="\"Ha! You're a CHICKEN!\"",
       f=lambda d:(bg_haunted(d),bryce(d,540,880,1.05,"happy"),speech(d,"Ha! You're|a chicken!",200,170,680))),
  dict(v=K("Then a door creaked. Bryce's shadow fainted."), c="Then BRYCE'S shadow fainted", punch=True,
       f=lambda d:(bg_haunted(d),bryce(d,330,950,0.8,"smile"),shadow(d,800,1250,0.35))),
  dict(v=K("We both went home. Our shadows got there first. Follow for part two!"), c="Our shadows got home FIRST",
       f=end("Would YOUR shadow snitch?","normal")),
 ]),
 dict(id="24", title="In this town, ONE kid decides snow days... it was me ❄️ #inthistown #shorts",
  desc="With great power... \U0001F62D", cq="Would YOU call a snow day?", scenes=[
  dict(v=K("In this town, one kid gets picked to decide every snow day. This year, it was me."), c="ONE kid decides snow days. It was ME.",
       f=lambda d:(bg_snow(d),kai(d,540,880,1.0,"shock"),big_text(d,"IT WAS ME",160,130,fill=(255,90,90)))),
  dict(v=K("Everybody started being really nice to me. Mister Harris gave me a candy bar."), c="Mr. Harris gave me a CANDY BAR",
       f=lambda d:(bg_classroom(d,False),harris(d,540,760,1.1,"laugh"),ol(d,"rounded_rectangle",box(620,1100,860,1200),(130,70,40),w=6,radius=s(10)))),
  dict(v=K("On Monday, the whole school waited for my answer."), c="The WHOLE school waited",
       f=lambda d:(bg_classroom(d,False),heads_row(d))),
  dict(v=K("I said: snow day."), c="\"SNOW DAY.\"", punch=True,
       f=lambda d:(bg_burst(d,*BLUE),kai(d,540,900,1.2,"normal"),big_text(d,"SNOW DAY!",160,140,fill=(255,255,255)))),
  dict(v=K("It started snowing. Inside the school."), c="It snowed... INSIDE the school",
       f=lambda d:(bg_classroom(d,False),[d.ellipse(box(x-10,y-10,x+10,y+10),fill=(255,255,255)) for x,y in [((i*137)%1080,(i*251)%1200) for i in range(80)]],kai(d,540,900,1.0,"shock"))),
  dict(v=K("We still had class. In coats. Follow for part two!"), c="We still had class. In COATS.",
       f=end("Would YOU call a snow day?","dead")),
 ]),
]
