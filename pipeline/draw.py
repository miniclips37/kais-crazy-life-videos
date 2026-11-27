from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W, H = 1080, 1920
S = 2  # supersample
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
INK = (34, 28, 40)
SKIN = (244, 196, 158)
SKIN_D = (141, 85, 36)

def canvas(bg):
    im = Image.new("RGB", (W*S, H*S), bg)
    return im, ImageDraw.Draw(im)

def s(v): return int(v*S)
def box(x0,y0,x1,y1): return [s(x0),s(y0),s(x1),s(y1)]

def ol(d, shape, xy, fill, w=6, **kw):
    getattr(d, shape)(xy, fill=fill, outline=INK, width=s(w), **kw)

# ---------- backgrounds ----------
def bg_cafeteria(d):
    d.rectangle(box(0,0,W,1250), fill=(255,228,160))
    for x in range(-100, W, 220):
        d.rectangle(box(x,180,x+150,420), fill=(190,226,250), outline=INK, width=s(6))
    d.rectangle(box(0,1250,W,H), fill=(235,235,235))
    for i in range(0, 12):
        for j in range(0, 6):
            if (i+j)%2==0: d.rectangle(box(i*100,1250+j*120,i*100+100,1370+j*120), fill=(200,70,70))
    d.line(box(0,1250,W,1250), fill=INK, width=s(6))

def bg_classroom(d, board=True):
    d.rectangle(box(0,0,W,1300), fill=(200,220,240))
    ol(d,"rectangle",box(90,170,990,640),(40,92,70),w=14)
    if board: d.text((s(150),s(230)),"Pop quiz Friday!",font=ImageFont.truetype(FONT,s(70)),fill=(235,235,235))
    d.rectangle(box(0,1300,W,H), fill=(176,128,84))
    d.line(box(0,1300,W,1300), fill=INK, width=s(6))

def bg_kitchen(d):
    d.rectangle(box(0,0,W,H), fill=(170,215,230))
    for x in range(0, W, 90):
        for y in range(0, 900, 90):
            d.rectangle(box(x+4,y+4,x+86,y+86), fill=(190,228,240))
    ol(d,"rectangle",box(-20,1250,W+20,H+20),(222,184,135),w=8)
    ol(d,"rectangle",box(700,120,980,520),(255,255,255),w=8)
    d.line(box(840,120,840,520), fill=INK, width=s(6))

def bg_burst(d, c1, c2):
    d.rectangle(box(0,0,W,H), fill=c1)
    cx, cy = W/2, H*0.42
    for k in range(24):
        if k%2: continue
        a0, a1 = 2*math.pi*k/24, 2*math.pi*(k+1)/24
        d.polygon([(s(cx),s(cy)),(s(cx+3000*math.cos(a0)),s(cy+3000*math.sin(a0))),(s(cx+3000*math.cos(a1)),s(cy+3000*math.sin(a1)))], fill=c2)

# ---------- characters ----------
def eyes(d, cx, cy, r, mood, gap):
    for sx in (-1, 1):
        ex = cx + sx*gap
        if mood == "dead":
            ol(d,"ellipse",box(ex-r,cy-r*0.9,ex+r,cy+r*0.9),(255,255,255),w=5)
            d.rectangle(box(ex-r-4,cy-r,ex+r+4,cy), fill=SKIN)
            d.line(box(ex-r,cy,ex+r,cy), fill=INK, width=s(6))
            d.ellipse(box(ex-r*0.35,cy+r*0.05,ex+r*0.35,cy+r*0.7), fill=INK)
        elif mood == "happy":
            d.arc(box(ex-r,cy-r*0.6,ex+r,cy+r*1.0), 200, 340, fill=INK, width=s(9))
        else:
            big = 1.15 if mood == "shock" else 1.0
            ol(d,"ellipse",box(ex-r*big,cy-r*1.2*big,ex+r*big,cy+r*1.2*big),(255,255,255),w=5)
            pr = r*(0.32 if mood=="shock" else 0.5)
            d.ellipse(box(ex-pr,cy-pr,ex+pr,cy+pr), fill=INK)
            d.ellipse(box(ex-pr*0.2+pr*0.3,cy-pr*0.7,ex+pr*0.4+pr*0.3,cy-pr*0.1), fill=(255,255,255))

def kai(d, cx, cy, sc=1.0, mood="normal"):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    # hoodie body
    ol(d,"rounded_rectangle",B(-230,170,230,700),(60,170,90),w=7,radius=s(140*sc))
    ol(d,"rounded_rectangle",B(-120,420,120,560),(48,140,74),w=5,radius=s(40*sc))
    d.line(B(-50,190,-60,330), fill=(240,240,240), width=s(10*sc)); d.line(B(50,190,60,330), fill=(240,240,240), width=s(10*sc))
    # neck/hood
    ol(d,"ellipse",B(-190,110,190,260),(48,140,74),w=7)
    # head
    ol(d,"ellipse",B(-170,-210,170,180),SKIN,w=7)
    ol(d,"ellipse",B(-200,-30,-150,60),SKIN,w=6); ol(d,"ellipse",B(150,-30,200,60),SKIN,w=6)
    # hair
    hair=[(-185,-40),(-190,-150),(-150,-230),(-90,-270),(-60,-230),(-10,-290),(30,-240),(90,-280),(110,-225),(170,-240),(160,-170),(195,-110),(180,-40),(130,-120),(60,-150),(-20,-120),(-100,-140),(-150,-90)]
    d.polygon([(s(cx+x*sc),s(cy+y*sc)) for x,y in hair], fill=(110,66,38), outline=INK, width=s(6))
    eyes(d, cx, cy-10*sc, 42*sc, mood, 72*sc)
    # brows
    if mood=="shock":
        d.line(B(-120,-110,-40,-125),fill=INK,width=s(10*sc)); d.line(B(40,-125,120,-110),fill=INK,width=s(10*sc))
    elif mood=="dead":
        d.line(B(-115,-70,-35,-70),fill=INK,width=s(10*sc)); d.line(B(35,-70,115,-70),fill=INK,width=s(10*sc))
    else:
        d.line(B(-115,-90,-40,-100),fill=INK,width=s(10*sc)); d.line(B(40,-100,115,-90),fill=INK,width=s(10*sc))
    # mouth
    if mood=="shock": ol(d,"ellipse",B(-35,80,35,150),(120,30,40),w=5)
    elif mood=="dead": d.line(B(-45,110,45,110),fill=INK,width=s(9*sc))
    else: d.arc(B(-60,40,60,130),20,160,fill=INK,width=s(9*sc))

def grandma(d, cx, cy, sc=1.0, mood="smug"):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    ol(d,"rounded_rectangle",B(-220,160,220,700),(150,90,180),w=7,radius=s(120*sc))
    for y in (260,360,460,560): ol(d,"ellipse",B(-14,y,14,y+28),(255,240,200),w=3)
    ol(d,"ellipse",B(-160,-190,160,170),SKIN,w=7)
    # hair
    ol(d,"ellipse",B(-80,-330,80,-180),(205,205,215),w=6)
    d.chord(B(-175,-210,175,60),180,360,fill=(205,205,215),outline=INK,width=s(6))
    # glasses + eyes
    for sx in (-1,1):
        ex=cx+sx*70*sc
        if mood=="smug": d.arc(box(ex-34*sc,cy-30*sc,ex+34*sc,cy+20*sc),200,340,fill=INK,width=s(9*sc))
        else: d.ellipse(box(ex-14*sc,cy-24*sc,ex+14*sc,cy+4*sc),fill=INK)
        d.ellipse(box(ex-58*sc,cy-60*sc,ex+58*sc,cy+50*sc),outline=INK,width=s(8*sc))
    d.line(B(-12,-10,12,-10),fill=INK,width=s(8*sc))
    for sx in (-1,1): d.ellipse(box(cx+sx*105*sc-28*sc,cy+55*sc,cx+sx*105*sc+28*sc,cy+90*sc),fill=(240,140,150))
    d.arc(B(-60,50,60,120),15,165,fill=INK,width=s(9*sc))
    if mood=="smug": d.line(B(30,85,75,70),fill=INK,width=s(8*sc))

def dre(d, cx, cy, sc=1.0, mood="normal", note=True):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    ol(d,"rounded_rectangle",B(-220,170,220,700),(250,200,60),w=7,radius=s(120*sc))
    ol(d,"ellipse",B(-165,-200,165,175),SKIN_D,w=7)
    # backwards cap
    d.chord(B(-175,-240,175,30),180,360,fill=(220,50,50),outline=INK,width=s(6))
    ol(d,"rounded_rectangle",B(110,-120,250,-80),(190,35,35),w=5,radius=s(15))
    for sx in (-1,1):
        ex=cx+sx*65*sc
        ol(d,"ellipse",box(ex-36*sc,cy-50*sc,ex+36*sc,cy+30*sc),(255,255,255),w=5)
        d.ellipse(box(ex-16*sc,cy-24*sc,ex+16*sc,cy+8*sc),fill=INK)
    d.chord(B(-70,50,70,140),0,180,fill=(255,255,255),outline=INK,width=s(6))
    if note:
        ol(d,"polygon",[(s(cx+150*sc),s(cy+200*sc)),(s(cx+330*sc),s(cy+170*sc)),(s(cx+350*sc),s(cy+380*sc)),(s(cx+170*sc),s(cy+410*sc))],(255,255,250),w=6)
        for k in range(4): d.line(box(cx+185*sc,cy+(230+k*40)*sc,cx+320*sc,cy+(210+k*40)*sc),fill=(120,150,220),width=s(5))
        ol(d,"ellipse",B(160,330,240,410),SKIN_D,w=6)

def harris(d, cx, cy, sc=1.0, mood="normal"):
    def B(a,b,c,e): return box(cx+a*sc, cy+b*sc, cx+c*sc, cy+e*sc)
    face = (235,110,100) if mood=="angry" else SKIN
    ol(d,"rounded_rectangle",B(-240,170,240,760),(245,245,245),w=7,radius=s(110*sc))
    # ugly tie
    tie=[(-40,180),(40,180),(70,560),(0,650),(-70,560)]
    d.polygon([(s(cx+x*sc),s(cy+y*sc)) for x,y in tie], fill=(250,140,30), outline=INK, width=s(6))
    for (x,y,c) in [(-15,250,(60,200,80)),(20,330,(220,40,200)),(-25,420,(60,200,80)),(25,500,(40,120,250)),(-10,580,(220,40,200))]:
        d.ellipse(box(cx+(x-18)*sc,cy+(y-18)*sc,cx+(x+18)*sc,cy+(y+18)*sc),fill=c)
    ol(d,"ellipse",B(-160,-210,160,180),face,w=7)
    # side hair, bald top
    for sx in (-1,1): ol(d,"ellipse",box(cx+sx*150*sc-45*sc,cy-110*sc,cx+sx*150*sc+45*sc,cy+20*sc),(120,120,120),w=5)
    if mood=="laugh":
        for sx in (-1,1): d.arc(box(cx+sx*65*sc-34*sc,cy-50*sc,cx+sx*65*sc+34*sc,cy),200,340,fill=INK,width=s(9*sc))
        ol(d,"chord",B(-75,40,75,170),(120,30,40),w=6,start=0,end=180)
    else:
        for sx in (-1,1):
            ex=cx+sx*65*sc
            d.ellipse(box(ex-15*sc,cy-40*sc,ex+15*sc,cy-8*sc),fill=INK)
        if mood=="angry":
            d.line(B(-110,-95,-30,-65),fill=INK,width=s(12*sc)); d.line(B(30,-65,110,-95),fill=INK,width=s(12*sc))
            d.arc(B(-55,110,55,170),200,340,fill=INK,width=s(9*sc))
        else:
            d.line(B(-110,-80,-30,-80),fill=INK,width=s(10*sc)); d.line(B(30,-80,110,-80),fill=INK,width=s(10*sc))
            d.line(B(-40,130,40,130),fill=INK,width=s(9*sc))
    # mustache
    ol(d,"chord",B(-80,40,80,110),(90,90,90),w=5,start=180,end=360)

def note_card(d, lines, rot_text=None, color=(255,252,235)):
    ol(d,"rounded_rectangle",box(110,380,970,1180),color,w=10,radius=s(30))
    for k in range(9): d.line(box(140,520+k*70,940,520+k*70),fill=(160,190,235),width=s(4))
    d.line(box(220,380,220,1180),fill=(240,120,120),width=s(4))
    f = ImageFont.truetype(FONT, s(86))
    y = 500
    for ln in lines:
        d.text((s(250),s(y)), ln, font=f, fill=(40,40,140)); y += 150

def big_text(d, text, y, size, fill=(255,255,255), stroke=12):
    f = ImageFont.truetype(FONT, s(size))
    w = d.textlength(text, font=f)
    d.text(((W*S-w)/2, s(y)), text, font=f, fill=fill, stroke_width=s(stroke), stroke_fill=INK)

def finish(im):
    return im.resize((W, H), Image.LANCZOS)

# ---------- scenes ----------
def scene(key):
    if key=="hook":
        im,d=canvas(0); bg_burst(d,(255,90,90),(255,140,110)); kai(d,540,880,1.25,"shock")
        big_text(d,"GRANDMA GOT ME",120,92); big_text(d,"DETENTION",235,130,fill=(255,230,60))
    elif key=="lunch":
        im,d=canvas(0); bg_kitchen(d); grandma(d,420,780,1.1,"smug")
        ol(d,"polygon",[(s(700),s(1050)),(s(960),s(1050)),(s(990),s(1400)),(s(670),s(1400))],(200,160,110),w=8)
        ol(d,"rectangle",box(760,980,900,1080),(255,255,245),w=6)
    elif key=="dre":
        im,d=canvas(0); bg_cafeteria(d); kai(d,290,820,0.85,"normal"); dre(d,700,800,0.95)
    elif key=="note1":
        im,d=canvas(0); bg_burst(d,(120,170,255),(150,195,255))
        note_card(d,["Tell Mr. Harris","his tie is UGLY.","","Love, Grandma"])
    elif key=="behind":
        im,d=canvas(0); bg_classroom(d); harris(d,700,640,0.95,"normal"); dre(d,420,930,0.9)
    elif key=="laugh":
        im,d=canvas(0); bg_classroom(d,False); harris(d,540,700,1.2,"laugh")
        big_text(d,"HA HA",300,150,fill=(255,230,60))
    elif key=="flip":
        im,d=canvas(0); bg_cafeteria(d); dre(d,540,780,1.15)
        big_text(d,"...wait",200,110)
    elif key=="note2":
        im,d=canvas(0); bg_burst(d,(255,170,60),(255,195,100))
        note_card(d,["P.S.","And his class","is BORING."])
    elif key=="detent":
        im,d=canvas(0); bg_burst(d,(200,30,40),(230,60,60)); harris(d,540,700,1.2,"angry")
        f=ImageFont.truetype(FONT,s(150)); lay=Image.new("RGBA",(s(1000),s(260)),(0,0,0,0)); ld=ImageDraw.Draw(lay)
        ld.rounded_rectangle([0,0,s(1000)-1,s(260)-1],radius=s(30),outline=(255,255,255),width=s(16))
        tw=ld.textlength("DETENTION",font=f); ld.text(((s(1000)-tw)/2,s(30)),"DETENTION",font=f,fill=(255,255,255))
        lay=lay.rotate(-8,expand=True,resample=Image.BICUBIC); im.paste(lay,(s(20),s(180)),lay)
    elif key=="proud":
        im,d=canvas(0); bg_kitchen(d); grandma(d,540,760,1.25,"smug")
        big_text(d,"SO PROUD!",180,120,fill=(255,230,60))
    elif key=="outro":
        im,d=canvas(0); bg_burst(d,(60,170,90),(80,190,110)); kai(d,540,820,1.25,"dead")
        big_text(d,"KAI'S CRAZY LIFE",150,96,fill=(255,230,60))
    return finish(im)

if __name__=="__main__":
    import sys
    from script import LINES
    for k,_ in LINES:
        scene(k).save(f"s_{k}.png")
