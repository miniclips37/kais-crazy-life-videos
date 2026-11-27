from draw import *

def person(d, cx, cy, sc=1.0, skin=SKIN, hair=(90,60,40), style="short", shirt=(80,120,220),
           mood="smile", glasses=False, extra=None):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    if style=="long":
        ol(d,"rounded_rectangle",B(-200,-200,200,300),hair,w=6,radius=s(150*sc))
    ol(d,"rounded_rectangle",B(-220,170,220,700),shirt,w=7,radius=s(120*sc))
    if extra=="whistle":
        d.line(B(-80,180,0,330),fill=INK,width=s(5*sc)); d.line(B(80,180,0,330),fill=INK,width=s(5*sc))
        ol(d,"ellipse",B(-25,320,25,360),(200,200,210),w=4)
    if extra=="overalls":
        ol(d,"rectangle",B(-150,330,150,700),(60,110,190),w=6)
        d.line(B(-110,180,-110,330),fill=(60,110,190),width=s(30*sc)); d.line(B(110,180,110,330),fill=(60,110,190),width=s(30*sc))
    if extra=="plaid":
        for x in range(-200,220,60): d.line(B(x,180,x,690),fill=(150,30,30),width=s(8*sc))
        for y in range(220,690,60): d.line(B(-210,y,210,y),fill=(150,30,30),width=s(8*sc))
    ol(d,"ellipse",B(-160,-200,160,175),skin,w=7)
    if style in ("short","long"):
        d.chord(B(-170,-215,170,40),180,360,fill=hair,outline=INK,width=s(6))
    elif style=="spiky":
        pts=[(-165,-40),(-160,-160),(-100,-240),(-50,-200),(0,-260),(50,-200),(110,-240),(160,-150),(165,-40),(100,-110),(0,-130),(-100,-110)]
        d.polygon([(s(cx+x*sc),s(cy+y*sc)) for x,y in pts],fill=hair,outline=INK,width=s(6))
    elif style=="cap":
        d.chord(B(-170,-225,170,20),180,360,fill=shirt,outline=INK,width=s(6))
        ol(d,"rounded_rectangle",B(-260,-110,0,-70),shirt,w=5,radius=s(15))
    elif style=="bald":
        for sx in (-1,1): ol(d,"ellipse",box(cx+sx*150*sc-40*sc,cy-100*sc,cx+sx*150*sc+40*sc,cy+10*sc),hair,w=5)
    for sx in (-1,1):
        ex=cx+sx*65*sc
        if mood in ("smile","sly"):
            ol(d,"ellipse",box(ex-30*sc,cy-45*sc,ex+30*sc,cy+25*sc),(255,255,255),w=5)
            d.ellipse(box(ex-14*sc+(8*sc if mood=="sly" else 0),cy-20*sc,ex+14*sc+(8*sc if mood=="sly" else 0),cy+8*sc),fill=INK)
        else:
            d.arc(box(ex-30*sc,cy-40*sc,ex+30*sc,cy+10*sc),200,340,fill=INK,width=s(9*sc))
        if glasses: d.ellipse(box(ex-50*sc,cy-55*sc,ex+50*sc,cy+40*sc),outline=INK,width=s(7*sc))
    if mood=="sly":
        d.arc(B(-60,50,60,120),20,140,fill=INK,width=s(9*sc))
        d.line(B(-110,-90,-30,-75),fill=INK,width=s(9*sc)); d.line(B(30,-80,110,-95),fill=INK,width=s(9*sc))
    else:
        d.chord(B(-65,50,65,140),0,180,fill=(255,255,255),outline=INK,width=s(6))
    if style=="bald" and extra=="plaid":
        d.chord(B(-120,60,120,200),0,180,fill=hair,outline=INK,width=s(5))

def mom(d,cx,cy,sc=1.0,mood="smile"): person(d,cx,cy,sc,hair=(120,70,40),style="long",shirt=(235,110,150),mood=mood)
def milo(d,cx,cy,sc=0.75,mood="sly"): person(d,cx,cy,sc,hair=(235,190,80),style="spiky",shirt=(250,140,40),mood=mood)
def coach(d,cx,cy,sc=1.0): person(d,cx,cy,sc,hair=(40,30,30),style="cap",shirt=(210,40,50),mood="smile",extra="whistle")
def janitor(d,cx,cy,sc=1.0): person(d,cx,cy,sc,skin=SKIN_D,hair=(150,150,150),style="bald",shirt=(235,235,235),mood="sly",extra="overalls")
def neighbor(d,cx,cy,sc=1.0): person(d,cx,cy,sc,hair=(110,80,60),style="bald",shirt=(240,230,220),mood="sly",extra="plaid")
def newkid(d,cx,cy,sc=1.0): person(d,cx,cy,sc,skin=(222,170,120),hair=(30,25,25),style="short",shirt=(80,160,230),mood="smile")
def judge(d,cx,cy,sc=1.0): person(d,cx,cy,sc,hair=(70,50,40),style="short",shirt=(110,110,130),mood="happy",glasses=True)

def dog(d, cx, cy, sc=1.0, ribbon=False, run=False):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    TAN=(214,160,90)
    if run:
        for k in range(3): d.line(B(-420,-40+k*60,-300,-40+k*60),fill=INK,width=s(8*sc))
    ol(d,"rounded_rectangle",B(-260,-60,200,140),TAN,w=7,radius=s(90*sc))
    for x in (-220,-120,60,150): ol(d,"rounded_rectangle",B(x,100,x+60,260),TAN,w=6,radius=s(25*sc))
    d.line(B(-250,0,-340,-100),fill=INK,width=s(22*sc)); d.line(B(-250,0,-340,-100),fill=TAN,width=s(12*sc))
    ol(d,"ellipse",B(80,-240,330,0),TAN,w=7)
    ol(d,"ellipse",B(60,-250,140,-90),(150,100,50),w=6); ol(d,"ellipse",B(270,-250,350,-90),(150,100,50),w=6)
    for ex in (160,250): d.ellipse(B(ex-14,-160,ex+14,-130),fill=INK)
    ol(d,"ellipse",B(185,-110,235,-75),INK,w=2)
    d.chord(B(180,-80,240,-20),0,180,fill=(240,110,130),outline=INK,width=s(4))
    if ribbon:
        ol(d,"polygon",[(s(cx+0*sc),s(cy+20*sc)),(s(cx-40*sc),s(cy+180*sc)),(s(cx+5*sc),s(cy+140*sc)),(s(cx+50*sc),s(cy+180*sc))],(60,110,220),w=5)
        ol(d,"ellipse",B(-60,-60,60,60),(60,110,220),w=6)
        f=ImageFont.truetype(FONT,s(44*sc)); d.text((s(cx-38*sc),s(cy-30*sc)),"2ND",font=f,fill=(255,255,255))

def phone(d, bubbles):
    ol(d,"rounded_rectangle",box(180,140,900,1300),(30,30,40),w=8,radius=s(70))
    d.rounded_rectangle(box(215,230,865,1210),radius=s(20),fill=(245,245,250))
    f=ImageFont.truetype(FONT,s(40)); fb=ImageFont.truetype(FONT,s(62))
    d.text((s(240),s(245)),"Family Group Chat",font=f,fill=(90,90,110))
    y=320
    for who,txt,mine in bubbles:
        lines=txt.split("|")
        h=60+len(lines)*80
        x0,x1=(420,845) if mine else (235,820)
        d.text((s(x0+10),s(y)),who,font=f,fill=(110,110,130)); y+=56
        d.rounded_rectangle(box(x0,y,x1,y+h-10),radius=s(30),fill=(60,140,250) if mine else (225,225,235))
        for i,l in enumerate(lines):
            d.text((s(x0+28),s(y+18+i*80)),l,font=fb,fill=(255,255,255) if mine else INK)
        y+=h+20

def volcano(d, cx, cy, sc=1.0, tipped=False):
    if tipped:
        ol(d,"polygon",[(s(cx-220*sc),s(cy+120*sc)),(s(cx+200*sc),s(cy+40*sc)),(s(cx+220*sc),s(cy+170*sc))],(140,90,60),w=7)
        for k,(x,y,r) in enumerate([(-300,140,90),(-150,190,110),(0,200,80),(-420,100,60),(150,210,70)]):
            ol(d,"ellipse",box(cx+(x-r)*sc,cy+(y-r*0.5)*sc,cx+(x+r)*sc,cy+(y+r*0.5)*sc),(230,60,40),w=5)
    else:
        ol(d,"polygon",[(s(cx-200*sc),s(cy+200*sc)),(s(cx+200*sc),s(cy+200*sc)),(s(cx+60*sc),s(cy-100*sc)),(s(cx-60*sc),s(cy-100*sc))],(140,90,60),w=7)
        ol(d,"ellipse",box(cx-70*sc,cy-140*sc,cx+70*sc,cy-80*sc),(230,60,40),w=5)

def bg_simple(d, wall, floor, y=1250):
    d.rectangle(box(0,0,W,y), fill=wall); d.rectangle(box(0,y,W,H), fill=floor); d.line(box(0,y,W,y),fill=INK,width=s(6))

def bg_gym(d, banner="SCIENCE FAIR"):
    bg_simple(d,(235,215,170),(205,150,90),1280)
    for x in range(0,W,140): d.line(box(x,1280,x+60,H),fill=(185,130,75),width=s(5))
    ol(d,"rectangle",box(80,200,1000,330),(40,80,160),w=8)
    big_text(d,banner,205,90,fill=(255,230,60),stroke=8)

def bg_library(d, dark=False):
    wall=(60,50,80) if dark else (210,190,160)
    bg_simple(d,wall,(120,80,60) if not dark else (50,40,45),1300)
    for x in (40,560):
        ol(d,"rectangle",box(x,150,x+480,1100),(130,85,50) if not dark else (60,45,40),w=7)
        for sh in range(5):
            yy=180+sh*180
            for bx in range(x+20,x+460,40):
                c=[(200,70,60),(60,120,200),(80,170,90),(230,190,60)][(bx//40+sh)%4]
                if dark: c=tuple(v//3 for v in c)
                d.rectangle(box(bx,yy,bx+32,yy+140),fill=c)
            d.line(box(x,yy+150,x+480,yy+150),fill=INK,width=s(6))

def bg_yard(d):
    d.rectangle(box(0,0,W,H),fill=(150,210,250))
    ol(d,"rectangle",box(560,350,1060,1150),(240,220,180),w=8)
    ol(d,"polygon",[(s(520),s(370)),(s(810),s(160)),(s(1100),s(370))],(180,70,60),w=8)
    ol(d,"rectangle",box(760,800,880,1150),(120,70,40),w=7)
    d.rectangle(box(0,1150,W,H),fill=(110,190,90)); d.line(box(0,1150,W,1150),fill=INK,width=s(6))

def bg_door(d):
    bg_simple(d,(220,200,170),(150,120,90),1400)
    ol(d,"rectangle",box(300,250,780,1400),(130,80,45),w=10)
    ol(d,"ellipse",box(700,820,740,860),(240,200,80),w=5)

def bg_bedroom(d):
    bg_simple(d,(150,180,230),(170,130,100),1300)
    ol(d,"rectangle",box(620,200,980,500),(255,255,255),w=8)
    d.line(box(800,200,800,500),fill=INK,width=s(6))

def card(d, lines, color=(255,252,235), size=86):
    ol(d,"rounded_rectangle",box(110,380,970,1180),color,w=10,radius=s(30))
    f=ImageFont.truetype(FONT,s(size)); y=480
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W*S-w)/2,s(y)),ln,font=f,fill=(40,40,140)); y+=size*1.6

def exit_button(d):
    ol(d,"rounded_rectangle",box(280,450,800,950),(60,190,80),w=12,radius=s(80))
    f=ImageFont.truetype(FONT,s(170)); w=d.textlength("EXIT",font=f)
    d.text(((W*S-w)/2,s(580)),"EXIT",font=f,fill=(255,255,255),stroke_width=s(6),stroke_fill=INK)

def console(d,cx,cy,sc=1.0):
    ol(d,"rounded_rectangle",box(cx-150*sc,cy-200*sc,cx+150*sc,cy+200*sc),(30,30,35),w=7,radius=s(30))
    d.ellipse(box(cx-30*sc,cy-160*sc,cx+30*sc,cy-100*sc),fill=(90,220,90))

def money(d,cx,cy,txt="$3",sc=1.0):
    ol(d,"rounded_rectangle",box(cx-170*sc,cy-90*sc,cx+170*sc,cy+90*sc),(120,200,120),w=7,radius=s(20))
    f=ImageFont.truetype(FONT,s(110*sc)); w=d.textlength(txt,font=f)
    d.text((s(cx)-w/2,s(cy-75*sc)),txt,font=f,fill=(20,90,30))

def zzz(d,x,y):
    f=ImageFont.truetype(FONT,s(90))
    for i,t in enumerate(["Z","z","z"]): d.text((s(x+i*60),s(y-i*70)),t,font=f,fill=(255,255,255),stroke_width=s(6),stroke_fill=INK)

def pompoms(d,cx,cy,sc=1.0):
    for sx in (-1,1):
        ol(d,"ellipse",box(cx+sx*300*sc-90*sc,cy+180*sc,cx+sx*300*sc+90*sc,cy+360*sc),(255,215,40),w=6)

def heads_row(d):
    cols=[SKIN,SKIN_D,(222,170,120),SKIN,(200,140,100)]
    hair=[(90,60,40),(30,25,25),(200,160,60),(120,40,30),(30,25,25)]
    for r,(y,sc) in enumerate([(1050,0.55),(700,0.45)]):
        for i in range(5):
            x=120+i*210+(r*100)
            if x>1000: continue
            person(d,x,y,sc,skin=cols[(i+r)%5],hair=hair[(i+2*r)%5],style="short",shirt=[(220,80,80),(80,160,90),(90,120,220),(230,180,60),(160,90,200)][(i+r)%5],mood="smile")
