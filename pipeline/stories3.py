from stories2 import *
def pigeon(d,cx,cy,sc=1.0):
    ol(d,"ellipse",box(cx-150*sc,cy-60*sc,cx+130*sc,cy+120*sc),(150,155,170),w=7)
    ol(d,"ellipse",box(cx+40*sc,cy-170*sc,cx+170*sc,cy-30*sc),(130,135,155),w=7)
    d.ellipse(box(cx+105*sc,cy-130*sc,cx+130*sc,cy-105*sc),fill=(240,150,40))
    d.ellipse(box(cx+112*sc,cy-123*sc,cx+124*sc,cy-111*sc),fill=INK)
    ol(d,"polygon",[(s(cx+165*sc),s(cy-110*sc)),(s(cx+215*sc),s(cy-95*sc)),(s(cx+165*sc),s(cy-80*sc))],(240,180,60),w=4)
    for x in (-40,30): d.line(box(cx+x*sc,cy+115*sc,cx+x*sc,cy+180*sc),fill=(230,120,90),width=s(10*sc))
def bg_town(d):
    d.rectangle(box(0,0,W,H),fill=(160,200,245))
    for i,(x,h,c) in enumerate([(-40,600,(230,150,120)),(250,800,(240,210,140)),(560,650,(170,200,160)),(820,900,(200,170,220))]):
        ol(d,"rectangle",box(x,1250-h,x+300,1250),c,w=7)
        for wy in range(1250-h+60,1200,140):
            for wx in (x+50,x+170): ol(d,"rectangle",box(wx,wy,wx+80,wy+80),(255,245,190),w=4)
    d.rectangle(box(0,1250,W,H),fill=(110,110,120)); d.line(box(0,1250,W,1250),fill=INK,width=s(6))
def cake(d,cx,cy):
    ol(d,"rounded_rectangle",box(cx-170,cy,cx+170,cy+160),(250,180,200),w=7,radius=s(20))
    for x in (-60,0,60): ol(d,"rectangle",box(cx+x-10,cy-80,cx+x+10,cy),(120,180,240),w=3); d.ellipse(box(cx+x-12,cy-115,cx+x+12,cy-80),fill=(255,200,60))
    big_text(d,"16",cy+30,90,fill=(255,255,255),stroke=6) if False else None
STORIES3=[
 dict(id="17", title="In this town, you get ONE superpower at 16... \U0001F426 #inthistown #storytime #shorts",
  desc="Everybody got something cool. I got... this.", scenes=[
  dict(v=K("In this town, everybody gets one superpower on their sixteenth birthday."), c="In this town, you get a superpower at 16",
       f=lambda d:(bg_town(d),big_text(d,"IN THIS TOWN...",160,120,fill=(255,230,60)))),
  dict(v=K("My sister Tasha got super speed."), c="Tasha got SUPER SPEED",
       f=lambda d:(bg_burst(d,*RED),tasha(d,600,820,1.1,"happy"),[d.line(box(80,700+k*120,300,700+k*120),fill=INK,width=s(10)) for k in range(4)])),
  dict(v=K("My cousin Jojo can turn invisible. Which explains a lot."), c="Jojo can turn INVISIBLE. (explains a lot)",
       f=lambda d:(bg_town(d),big_text(d,"JOJO??",600,140,fill=(255,255,255)))),
  dict(v=K("Today was my sixteenth birthday. The whole town came to watch."), c="Today was MY 16th birthday",
       f=lambda d:(bg_town(d),kai(d,540,800,1.0,"normal"),cake(d,540,1250))),
  dict(v=K("I closed my eyes... and I felt it."), c="I closed my eyes... and felt it.",
       f=lambda d:(bg_burst(d,*PURPLE),kai(d,540,880,1.25,"dead"))),
  dict(v=K("My superpower is... I can talk to pigeons."), c="I can talk to... PIGEONS.", punch=True,
       f=lambda d:(bg_burst(d,*YEL),pigeon(d,500,850,2.0),big_text(d,"PIGEONS.",180,150,fill=(255,255,255)))),
  dict(v=[("am_puck","And the pigeons have a lot to say about Grandma."),("bm_lewis","Coo. She feeds us crackers at two A.M.")], c="The pigeons have DIRT on Grandma",
       f=lambda d:(bg_town(d),grandma(d,330,850,0.9,"smug"),pigeon(d,800,1000,0.9),speech(d,"Coo. Crackers|at 2 A.M.",420,160,600))),
  dict(v=K("Best power ever. Follow for part two!"), c="Comment the power YOU'D want",
       f=end("What power would YOU want?","normal")),
 ]),
 dict(id="18", title="In this town everybody parties except me... HUSS HUSS HUSS \U0001F480 #inthistown #shorts",
  desc="So I made my own party \U0001F5E3️", scenes=[
  dict(v=K("In this town, everybody goes to the party... except me."), c="Everybody goes to the party... EXCEPT ME",
       f=lambda d:(bg_night_bedroom(d),kai(d,540,880,1.1,"dead"),big_text(d,"EXCEPT ME",160,130,fill=(255,230,60)))),
  dict(v=K("Because I'm grounded. For reasons."), c="I'm grounded. (for reasons)",
       f=lambda d:(bg_night_bedroom(d),kai(d,540,880,1.1,"normal"),big_text(d,"GROUNDED",160,130,fill=(255,90,90)))),
  dict(v=K("So I just sat in my room going: huss. huss. huss."), c="So I just went... HUSS HUSS HUSS", punch=True,
       f=lambda d:(bg_burst(d,*PURPLE),kai(d,540,900,1.25,"shock"),big_text(d,"HUSS HUSS HUSS",160,110,fill=(255,230,60)))),
  dict(v=[("am_puck","Then my dog started doing it too."),("am_onyx","huss. huss. huss.")], c="Then the DOG joined in",
       f=lambda d:(bg_burst(d,*ORANGE),dog(d,560,900,1.3),big_text(d,"HUSS",160,140,fill=(255,255,255)))),
  dict(v=[("am_puck","Then Dad."),("am_michael","huss. huss. huss.")], c="Then DAD.", punch=True,
       f=lambda d:(bg_burst(d,*BLUE),dad(d,540,820,1.15,"happy"),big_text(d,"HUSS HUSS",160,130,fill=(255,255,255)))),
  dict(v=[("am_puck","Now my house is the party."),("am_michael","huss huss huss!")], c="Now MY house is the party",
       f=lambda d:(bg_night_bedroom(d),kai(d,300,880,0.85,"normal"),dad(d,780,860,0.85,"happy"),dog(d,560,1450,0.6),big_text(d,"HUSS HUSS HUSS",160,110,fill=(255,230,60)))),
  dict(v=K("Follow for part two!"), c="What's YOUR town's rule?",
       f=end("What's YOUR town's rule?","normal")),
 ]),
]
