# Punchline-first re-cuts (Nov 28 analytics: open ON the punchline, 10-13 s, loop ending).
# Usage:  python3 recut.py stills 19 17   -> stills + contact sheet + voice-only timing check
#         python3 recut.py render 19 17   -> full render (+ music bed) to OUT/Kai_<id>.mp4
import sys, os, numpy as np, soundfile as sf, subprocess
import build2, build3, mixsfx
from stories4 import *          # all drawing helpers + characters
from stories3 import pigeon, bg_town, cake

VOICES = os.environ.get("KOKORO_DIR", "/root/voices")
OUT = os.path.dirname(build3.__file__)  # unused; build3 writes to its own out path

def fast(k, voice, text):
    s, sr = k.create(text, voice=voice, speed=(1.3 if voice == "am_puck" else 1.12),
                     lang="en-gb" if voice.startswith("b") else "en-us")
    idx = np.where(np.abs(s) > 0.01)[0]; return s[max(idx[0]-400, 0):idx[-1]+900], sr
build2.tts = fast; build3.build2.tts = fast

YELLOW = (255, 230, 60); WHITE = (255, 255, 255)
def head(d, txt, y=150, size=120, fill=YELLOW):
    """Big headline that still fits inside the 1.2x punch-zoom crop on frame 0."""
    for i, line in enumerate(txt.split("|")):
        sz = size; f = ImageFont.truetype(FONT, s(sz))
        while d.textlength(line, font=f) > s(840) and sz > 50:
            sz -= 4; f = ImageFont.truetype(FONT, s(sz))
        big_text(d, line, y, sz, fill=fill if i == 0 else WHITE); y += int(sz*1.12)

def sneaker(d, cx, cy, sc=1.0):
    ol(d, "rounded_rectangle", box(cx-250*sc, cy-130*sc, cx+250*sc, cy+130*sc), (240, 90, 60), w=10, radius=s(80))
    ol(d, "rectangle", box(cx-250*sc, cy+70*sc, cx+250*sc, cy+130*sc), WHITE, w=6)

def grandma_text(d):
    phone(d, [("Kai", "Maya :)", True), ("Mom", "<3 <3 <3 <3 <3", False), ("Grandma", "Invite her to|Sunday dinner!!", False)])

P = "am_puck"
R = {}

R["19"] = dict(title="Her shoes SQUEAKED 💀 In this town, your shoes squeak when you lie #inthistown #shorts", scenes=[
  dict(v=[("af_sarah", "I love my job.")], c="\"I love my job.\" SQUEAK", cap=["\"I love my job.\""],
       f=lambda d:(bg_burst(d,*RED), cashier(d,540,830,1.1,"happy"), head(d,"HER SHOES|SQUEAKED",110,150), big_text(d,"SQUEEEAK",1480,120,fill=WHITE))),
  dict(v=K("In this town, when you lie, your shoes squeak."), c="When you LIE, your shoes SQUEAK",
       f=lambda d:(bg_burst(d,*BLUE), head(d,"IN THIS TOWN...",160,110), sneaker(d,540,900))),
  dict(v=K("I told the cashier I was twelve, for the kid discount."), c="I said I was 12 for the KID DISCOUNT",
       f=lambda d:(bg_grocery(d), kai(d,330,820,0.9,"normal"), cashier(d,780,820,0.9)), focus=(330,700)),
  dict(v=K("Squeak."), c="SQUEAK.", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*RED), kai(d,540,950,1.0,"shock"), big_text(d,"SQUEEEAK",200,170,fill=WHITE))),
  dict(v=K("The whole store turned around."), c="The WHOLE store turned around",
       f=lambda d:(bg_grocery(d), heads_row(d))),
  dict(v=[("af_sarah", "Sweetie, are you really twelve?")], c="\"Are you REALLY twelve?\"",
       f=lambda d:(bg_grocery(d), cashier(d,540,800,1.15), speech(d,"Are you REALLY|twelve?",180,170,720))),
  dict(v=K("Then she smiled and said:"), c="Then she SMILED and said...", nocut=True,
       f=lambda d:(bg_grocery(d), cashier(d,540,800,1.15,"happy"))),
], sfx={0:["TOONBoing_BounceCartoony_OS_02","VOXLaff_Female01Laugh_OS_03"],1:["UIAlert_MusicTone_OS_01"],2:["UIClick_KeyboardTyping_OS_01"],3:["TOONBoing_BounceCartoony_OS_03"],4:["VOXLaff_Female01Laugh_OS_02"]})

R["17"] = dict(title="My superpower? I talk to PIGEONS 🐦 In this town you get ONE power at 16 #inthistown #shorts", scenes=[
  dict(v=K("My superpower? I talk to pigeons."), c="I talk to PIGEONS.", cap=["My superpower?", "I talk to PIGEONS."],
       f=lambda d:(bg_burst(d,*YEL), kai(d,300,960,0.8,"dead"), pigeon(d,760,1000,1.3), head(d,"MY POWER:|PIGEONS",110,150))),
  dict(v=K("In this town, everyone gets one superpower at sixteen."), c="ONE superpower at SIXTEEN",
       f=lambda d:(bg_town(d), head(d,"IN THIS TOWN...",160,120), cake(d,540,1050))),
  dict(v=K("My sister got super speed. My cousin turns invisible."), c="SUPER SPEED. INVISIBLE.",
       f=lambda d:(bg_burst(d,*RED), tasha(d,600,820,1.1,"happy"), [d.line(box(80,700+k*120,300,700+k*120),fill=INK,width=s(10)) for k in range(4)])),
  dict(v=[("bm_lewis", "Coo. Your grandma eats crackers at two A.M.")], c="Grandma eats CRACKERS at 2 A.M.",
       f=lambda d:(bg_town(d), grandma(d,330,850,0.9,"smug"), pigeon(d,800,1000,0.9), speech(d,"Coo. Crackers|at 2 A.M.",420,160,600))),
  dict(v=K("So when people ask..."), c="So when people ASK...", nocut=True,
       f=lambda d:(bg_town(d), kai(d,540,820,1.0,"normal"), big_text(d,"???",200,170,fill=WHITE))),
], sfx={0:["BIRDFowl_Duck_OS_01"],1:["MAGSpel_MagicSpell_OS_01"],2:["WHSH_WhooshSmall_OS_01"],3:["BIRDFowl_Duck_OS_01","VOXLaff_Female02Laugh_OS_02"]})

R["10"] = dict(title="My dentist is my CRUSH'S MOM 😭 and my mouth was full of cotton #storytime #shorts", scenes=[
  dict(v=K("My dentist... is my crush's mom."), c="is my CRUSH'S MOM", cap=["My dentist...", "is my CRUSH'S MOM."],
       f=lambda d:(bg_dentist(d), dentist(d,330,800,0.95,"smile"), kai(d,790,900,0.8,"shock"), head(d,"MY DENTIST =|CRUSH'S MOM",110,140))),
  dict(v=[("af_bella", "Kai, right? My daughter talks about you.")], c="\"My daughter TALKS about you.\"",
       f=lambda d:(bg_dentist(d), dentist(d,540,800,1.15), speech(d,"My daughter talks|about you.",120,180,840))),
  dict(v=K("My mouth was full of cotton. So I asked:"), c="My mouth was FULL of cotton",
       f=lambda d:(bg_burst(d,*BLUE), kai(d,540,880,1.2,"shock"), ol(d,"ellipse",box(470,930,610,1030),WHITE,w=6))),
  dict(v=[(P, "wuh duh shuh shay?")], c="\"Wuh duh shuh SHAY?\"", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*ORANGE), big_text(d,"WUH DUH",500,170,fill=WHITE), big_text(d,"SHUH SHAY?",740,150,fill=YELLOW))),
  dict(v=[("af_bella", "She says you're funny.")], c="\"She says you're FUNNY.\"",
       f=lambda d:(bg_dentist(d), dentist(d,540,800,1.15,"happy"), speech(d,"She says you're|funny.",160,180,720))),
  dict(v=K("Now I floss every day. Because..."), c="Now I FLOSS every day...", nocut=True,
       f=lambda d:(bg_burst(d,*GREEN), kai(d,540,880,1.15,"happy"))),
], sfx={0:["MUSCStngr_SnareCrash_OS_01"],3:["TOONBoing_BounceCartoony_OS_02"],4:["VOXLaff_Female01Laugh_OS_02"]})

R["20"] = dict(title="My dog told everyone I CRY at dog movies 🐶 In this town pets talk once a year #inthistown #shorts", scenes=[
  dict(v=[("bm_george", "Kai cries at dog movies.")], c="Kai CRIES at DOG MOVIES", cap=["\"Kai CRIES at", "dog movies.\""],
       f=lambda d:(bg_living(d), kai(d,330,820,0.85,"shock"), tears(d,330,810,0.85), dog(d,760,1150,0.85), head(d,"MY DOG|SNITCHED",110,150))),
  dict(v=K("In this town, pets can talk one day a year."), c="Pets can TALK one day a year",
       f=lambda d:(bg_living(d), dog(d,560,1050,1.2), head(d,"IN THIS TOWN...",160,120))),
  dict(v=K("He told my whole family. Even the neighbors."), c="He told my WHOLE family",
       f=lambda d:(bg_living(d), dad(d,280,820,0.8,"happy"), mom(d,800,820,0.8), dog(d,540,1300,0.7))),
  dict(v=[("bm_george", "Three treats a day, or I keep talking.")], c="\"3 treats a day, or I KEEP TALKING.\"",
       f=lambda d:(bg_burst(d,*PURPLE), dog(d,560,950,1.3), speech(d,"3 treats a day|or I keep talking.",140,170,800))),
  dict(v=K("I paid. He still said:"), c="I PAID. He still said...", nocut=True,
       f=lambda d:(bg_living(d), kai(d,540,820,1.1,"dead"))),
], sfx={0:["ANMLDog_DogAttention_OS_01","MUSCStngr_LossPiano_OS_01"],1:["MAGSpel_MagicSpell_OS_01"],2:["VOXLaff_Male02Laugh_OS_02","VOXLaff_Female02Laugh_OS_02"],3:["ANMLDog_DogBark_OS_01"],4:["OBJCoin_CoinDrop_OS_01"]})

R["11"] = dict(title="Dad had SPRINKLES on his shirt 🍩 Who ate the last donut? #storytime #shorts", scenes=[
  dict(v=[("am_michael", "What donut?")], c="\"What DONUT?\"", cap=["\"What donut?\""],
       f=lambda d:(bg_burst(d,*RED), dad(d,540,830,1.1,"sly"), head(d,"SPRINKLES|ON DAD",110,150),
                   [d.line(box(440+i*35,1150+(i%3)*40,470+i*35,1160+(i%3)*40),fill=[WHITE,(90,180,250),(250,230,60)][i%3],width=s(12)) for i in range(6)])),
  dict(v=K("Somebody ate the last donut on our road trip."), c="Someone ate the LAST donut",
       f=lambda d:(bg_burst(d,*PURPLE), donut(d,540,800,1.6), head(d,"WHO ATE IT?",170,130))),
  dict(v=[("af_nicole", "It was the dog.")], c="Tasha: \"It was the DOG.\"", hold=0.2,
       f=lambda d:(bg_car(d), tasha(d,540,820,1.1), speech(d,"It was|the dog.",250,160,580))),
  dict(v=[("am_michael", "It was Tasha.")], c="Dad: \"It was TASHA.\"", hold=0.2,
       f=lambda d:(bg_car(d), dad(d,540,820,1.1), speech(d,"It was|Tasha.",270,160,540))),
  dict(v=K("Tasha smelled like way too much mint."), c="WAY too much mint",
       f=lambda d:(bg_burst(d,*BLUE), tasha(d,540,820,1.15,"happy"), big_text(d,"SUSPICIOUS",180,120,fill=YELLOW))),
  dict(v=K("Then I saw sprinkles. On Dad's shirt. And he said:"), c="SPRINKLES. On DAD'S shirt.",
       f=lambda d:(bg_car(d), dad(d,540,820,1.1,"sly"), big_text(d,"EVIDENCE",180,130,fill=WHITE),
                   [d.line(box(440+i*35,1150+(i%3)*40,470+i*35,1160+(i%3)*40),fill=[WHITE,(90,180,250),(250,230,60)][i%3],width=s(12)) for i in range(6)]), focus=(540,1050)),
], sfx={0:["MUSCStngr_SnareCrash_OS_01","VOXLaff_Male02Laugh_OS_01"],1:["VEHDoor_CarDoorClose_OS_01"],2:["ANMLDog_DogBark_OS_01"],4:["MUSCStngr_LossMallet_OS_01"]})

R["21"] = dict(title="My burger order got a C-MINUS 📝 In this town everything gets GRADED #inthistown #shorts", scenes=[
  dict(v=K("C minus. For a burger order."), c="C-MINUS. For a BURGER order.", cap=["C-MINUS.", "For a burger order."],
       f=lambda d:(bg_burst(d,*RED), kai(d,540,960,1.0,"dead"), grade(d,"C-"), head(d,"MY ORDER GOT A C-",150,110))),
  dict(v=K("In this town, everything you do gets graded."), c="Everything you do gets GRADED",
       f=lambda d:(bg_burst(d,*GREEN), kai(d,540,950,1.1,"normal"), grade(d,"A+",(40,150,60)))),
  dict(v=K("I asked for a burger. With no burger."), c="A burger... with NO burger",
       f=lambda d:(bg_drivethru(d), zoe(d,540,700,0.85))),
  dict(v=[("af_nicole", "Sir, that's just a bun.")], c="\"Sir, that's just a BUN.\"",
       f=lambda d:(bg_drivethru(d), zoe(d,540,700,0.9,"sly"), speech(d,"Sir, that's|just a bun.",200,1000,680))),
  dict(v=K("So I told her she's doing great. A plus. Free fries."), c="A-PLUS. And FREE FRIES.",
       f=lambda d:(bg_burst(d,*YEL), kai(d,540,950,1.1,"normal"), grade(d,"A+",(40,150,60)))),
  dict(v=K("But the first one?"), c="But the FIRST one?", nocut=True,
       f=lambda d:(bg_drivethru(d), kai(d,540,950,1.0,"shock"))),
], sfx={0:["UIAlert_MetalError_OS_01"],1:["UIAlert_MusicTone_OS_01"],2:["VEHCar_CarEngineSlow_LOOP_01"],3:["VOXLaff_Female01Laugh_OS_02"],4:["MUSCStngr_LevelUpOrchestral_OS_02","OBJCoin_CoinDrop_OS_01"]})

R["12"] = dict(title="Mall security chased me... to give me my WALLET 🥸 #storytime #shorts", scenes=[
  dict(v=[("am_onyx", "You're fast, kid. Ever thought about track?")], c="Ever thought about TRACK?", cap=["\"You're fast, kid.\"", "\"Ever thought about TRACK?\""],
       f=lambda d:(bg_mall(d), guard(d,330,850,0.95,"happy"), kai(d,800,900,0.8,"shock"),
                   ol(d,"rounded_rectangle",box(470,1080,640,1180),(130,80,50),w=8,radius=s(20)),
                   ol(d,"rounded_rectangle",box(70,95,1010,470),(40,45,90),w=8,radius=s(40)), head(d,"HE HAD|MY WALLET",110,150))),
  dict(v=K("Mall security chased me across the whole mall."), c="Mall security CHASED me",
       f=lambda d:(bg_mall(d), guard(d,700,850,1.0), kai(d,280,900,0.85,"shock"), big_text(d,"RUN!!",120,140,fill=YELLOW))),
  dict(v=[("am_onyx", "Hey! Kid! Stop!")], c="\"HEY! KID! STOP!\"", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*RED), guard(d,540,820,1.2), speech(d,"HEY! KID!|STOP!",230,160,620,80))),
  dict(v=K("I hid with the mannequins. He found me, and held out... my wallet."), c="He held out... my WALLET",
       f=lambda d:(bg_mall(d), [person(d,x,850,0.8,skin=(235,235,235),hair=(235,235,235),style="bald",shirt=(200,200,200),mood="happy") for x in (180,900)], kai(d,540,880,0.8,"shock"))),
  dict(v=[("am_onyx", "You dropped this. Also...")], c="\"You dropped this. ALSO...\"", nocut=True,
       f=lambda d:(bg_mall(d), guard(d,540,800,1.1,"happy"), ol(d,"rounded_rectangle",box(400,1150,680,1300),(130,80,50),w=8,radius=s(20)))),
], sfx={0:["MUSCStngr_SnareCrash_OS_01"],1:["FEETHmn_ShoeConcreteRun_OS_01"],2:["WHSH_WhooshMedium_OS_01"],3:["FEETHmn_ShoeConcreteRun_OS_05"],4:["OBJBag_KnapsackLeatherClose_OS_01"]})

R["22"] = dict(title="I wished to be shorter... EVERYONE ELSE shrank 🎂 Wishes come true BACKWARDS #inthistown #shorts", scenes=[
  dict(v=K("Everyone in town shrank. Because of my wish."), c="EVERYONE in town SHRANK", cap=["Everyone in town SHRANK.", "Because of my wish."],
       f=lambda d:(bg_backyard_party(d), kai(d,540,780,1.0,"shock"), [person(d,x,1250,0.35,style="short",shirt=c,mood="smile") for x,c in ((150,(220,80,80)),(330,(80,160,90)),(750,(90,120,220)),(930,(230,180,60)))], head(d,"EVERYONE|SHRANK",110,150))),
  dict(v=K("In this town, birthday wishes come true. Backwards."), c="Wishes come true... BACKWARDS",
       f=lambda d:(bg_backyard_party(d), cake(d,540,1100), head(d,"BACKWARDS?",260,120))),
  dict(v=K("My cousin wished for a million dollars. Now he owes it."), c="Now he OWES a million dollars",
       f=lambda d:(bg_backyard_party(d), jojo(d,540,950,1.0,"happy"), tears(d,540,950,1.0), money(d,540,1550,"-$1M",1.0))),
  dict(v=K("So I wished to be shorter. Backwards means taller, right?"), c="Backwards means TALLER, right?",
       f=lambda d:(bg_backyard_party(d), kai(d,540,880,1.0,"normal"), cake(d,540,1250))),
  dict(v=K("Wrong."), c="WRONG.", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*RED), kai(d,540,950,1.2,"shock"), big_text(d,"WRONG.",200,170,fill=WHITE))),
], sfx={0:["TOONBoing_BounceCartoony_OS_02"],1:["MAGSpel_MagicSpell_OS_02"],2:["MUSCStngr_LossMallet_OS_01"],3:["MAGSpel_MagicSpell_OS_01"],4:["MUSCStngr_SnareCrash_OS_01"]})

R["13"] = dict(title="I hit GRANDMA with a giant snowball ❄️ Now it's war #storytime #shorts", scenes=[
  dict(v=K("I hit Grandma. With a giant snowball."), c="I hit GRANDMA.", cap=["I hit GRANDMA.", "With a giant snowball."],
       f=lambda d:(bg_snow(d), grandma(d,540,840,1.1,"normal"), [snowball(d,x,y,45) for x,y in ((420,720),(690,780),(520,930),(360,1050))], head(d,"I HIT|GRANDMA",110,160))),
  dict(v=K("It was supposed to be revenge on my cousin."), c="It was REVENGE on my cousin",
       f=lambda d:(bg_snow(d), jojo(d,320,1000,0.85), kai(d,780,900,0.9,"shock"), big_text(d,"REVENGE",160,140,fill=(255,90,90)))),
  dict(v=K("I hid behind the car and waited."), c="I waited by the door...",
       f=lambda d:(bg_snow(d), ol(d,"rounded_rectangle",box(60,1050,700,1350),(200,60,60),w=8,radius=s(60)), kai(d,380,850,0.8,"normal"))),
  dict(v=K("The door opened. I threw it with everything."), c="I threw it with EVERYTHING",
       f=lambda d:(bg_burst(d,*BLUE), snowball(d,540,800,260), big_text(d,"FWOOMP",180,130,fill=WHITE))),
  dict(v=[("bf_emma", "Oh... it's ON.")], c="Grandma: \"Oh... it's ON.\"", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*RED), grandma(d,540,820,1.2,"smug"), speech(d,"Oh... it's ON.",200,170,680))),
  dict(v=K("Grandma owns a snowball launcher. All because..."), c="Grandma has a snowball LAUNCHER", nocut=True,
       f=lambda d:(bg_snow(d), grandma(d,330,850,0.85,"smug"), kai(d,800,950,0.75,"shock"), big_text(d,"LAUNCHER",160,130,fill=(255,90,90)))),
], sfx={0:["FGHTImpt_PunchRegular_OS_06","MUSCStngr_LossOrchestral_OS_02"],1:["FEETHmn_ShoeSnowRun_OS_03"],2:["WHSH_WhooshMedium_OS_03"],3:["VOXLaff_EvilLaugh_OS_01"],4:["WHSH_WhooshMedium_OS_01"]})

R["23"] = dict(title="My shadow RAN HOME without me 👻 In this town your shadow tells the truth #inthistown #shorts", scenes=[
  dict(v=K("My shadow ran home without me."), c="My shadow RAN HOME", cap=["My shadow RAN HOME", "without me."],
       f=lambda d:(bg_haunted(d), kai(d,330,950,0.8,"shock"), shadow(d,800,1000,0.55,dance=True), head(d,"MY SHADOW|BAILED",110,150))),
  dict(v=K("In this town, your shadow tells the truth."), c="Your shadow tells the TRUTH",
       f=lambda d:(bg_burst(d,*PURPLE), shadow(d,540,850,1.1), head(d,"IN THIS TOWN...",160,110))),
  dict(v=K("Bryce dared me into the haunted house. I said: not scared."), c="\"I'm NOT scared.\"",
       f=lambda d:(bg_haunted(d), kai(d,330,950,0.8,"normal"), bryce(d,780,950,0.8,"sly"))),
  dict(v=[("am_echo", "Ha! You're a chicken!")], c="\"Ha! You're a CHICKEN!\"",
       f=lambda d:(bg_haunted(d), bryce(d,540,880,1.05,"happy"), speech(d,"Ha! You're|a chicken!",200,170,680))),
  dict(v=K("Then a door creaked. Bryce's shadow fainted."), c="Then BRYCE'S shadow fainted", punch=True,
       f=lambda d:(bg_haunted(d), bryce(d,330,950,0.8,"smile"), shadow(d,800,1250,0.35))),
  dict(v=K("And mine?"), c="And MINE?", nocut=True,
       f=lambda d:(bg_haunted(d), kai(d,540,950,0.95,"dead"))),
], sfx={0:["FEETHmn_ShoeGrassRun_OS_01","VOXWhsp_WhispersCreepy_OS_01"],1:["VOXWhsp_WhispersCreepy_OS_01"],2:["WOODFric_CreaksCreepyReverb_OS_01"],3:["VOXLaff_Male01Laugh_OS_02"],4:["WOODFric_CreaksCreepy_OS_02","DSGNImpt_ImpactCreepyReverb_OS_02"]})

R["14"] = dict(title="The kid who called me scared CHICKENED OUT 🌊 #storytime #shorts", scenes=[
  dict(v=K("The kid who called me scared... chickened out."), c="CHICKENED OUT.", cap=["The kid who", "called me scared...", "CHICKENED OUT."],
       f=lambda d:(bg_burst(d,*YEL), bryce(d,540,830,1.1,"happy"), head(d,"BAWK BAWK",150,150,fill=WHITE), big_text(d,"HE CHICKENED OUT",310,80,fill=YELLOW))),
  dict(v=K("Bryce bet I wouldn't ride the tallest slide."), c="Bryce bet I WOULDN'T",
       f=lambda d:(bg_waterpark(d), bryce(d,300,1000,0.85), big_text(d,"THE DROP",160,140,fill=YELLOW))),
  dict(v=[("am_echo", "You're way too scared, Kai.")], c="\"You're way too SCARED.\"",
       f=lambda d:(bg_waterpark(d), bryce(d,420,900,1.0), speech(d,"You're way too|scared, Kai.",180,170,720))),
  dict(v=K("He froze at the top. So I went."), c="He FROZE. So I went.",
       f=lambda d:(bg_waterpark(d), kai(d,780,500,0.55,"shock"))),
  dict(v=K("Screamed the whole way. Free nachos."), c="Screamed the WHOLE way. FREE NACHOS.",
       f=lambda d:(bg_burst(d,*BLUE), kai(d,540,880,1.25,"shock"), big_text(d,"AAAAAAAA",170,140,fill=WHITE))),
  dict(v=K("And the whole park saw..."), c="And the WHOLE PARK saw...", nocut=True,
       f=lambda d:(bg_waterpark(d), kai(d,320,880,0.9,"happy"), bryce(d,780,880,0.9,"dead"))),
], sfx={0:["TOONBoing_BounceCartoony_OS_03","VOXLaff_Male01Laugh_OS_02"],1:["WATRLap_WaterLapping_LOOP_01"],3:["FEETHmn_ShoeMetalWalk_OS_03"],4:["WHSH_WhooshMedium_OS_01","WATRBubl_WaterBubbles_LOOP_01"],5:["MUSCStngr_VictoryOrchestral_OS_01"]})

R["24"] = dict(title="It snowed INSIDE the school ❄️ In this town ONE kid decides snow days #inthistown #shorts", scenes=[
  dict(v=K("It snowed... inside the school."), c="INSIDE the school", cap=["It snowed...", "INSIDE the school."],
       f=lambda d:(bg_classroom(d,False), [d.ellipse(box(x-10,y-10,x+10,y+10),fill=WHITE) for x,y in [((i*137)%1080,(i*251)%1200) for i in range(80)]], kai(d,540,900,1.0,"shock"), head(d,"IT SNOWED|INSIDE",110,150))),
  dict(v=K("In this town, one kid decides snow days. This year, me."), c="ONE kid decides. This year, ME.",
       f=lambda d:(bg_snow(d), kai(d,540,880,1.0,"shock"), big_text(d,"IT WAS ME",160,130,fill=(255,90,90)))),
  dict(v=K("My teacher even bribed me with a candy bar."), c="He BRIBED me with a CANDY BAR",
       f=lambda d:(bg_classroom(d,False), harris(d,540,760,1.1,"laugh"), ol(d,"rounded_rectangle",box(620,1100,860,1200),(130,70,40),w=6,radius=s(10)))),
  dict(v=K("I said: snow day."), c="\"SNOW DAY.\"", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*BLUE), kai(d,540,900,1.2,"normal"), big_text(d,"SNOW DAY!",160,140,fill=WHITE))),
  dict(v=K("We still had class. In coats. Because..."), c="We still had class. In COATS.", nocut=True,
       f=lambda d:(bg_classroom(d,False), heads_row(d))),
], sfx={0:["MAGSpel_MagicSpell_OS_02"],1:["FEETHmn_ShoeSnowWalk_OS_03"],2:["PAPRHndl_PaperCrumple_OS_01"],3:["MUSCStngr_VictoryOrchestral_OS_03"],4:["CLOCKTick_ClockCreepy_OS_01"]})

R["15"] = dict(title="Our silent bus driver sang OPERA 🎤 He has never said one word #storytime #shorts", scenes=[
  dict(v=[("am_santa", "Ohhh, the wheels on the buuus...")], c="the WHEELS on the BUS", cap=["\"Ohhh, the wheels", "on the buuus...\""],
       f=lambda d:(bg_burst(d,*PURPLE), gus(d,540,820,1.15,"happy"), ol(d,"rounded_rectangle",box(790,1040,850,1260),(40,40,40),w=6,radius=s(20)), ol(d,"ellipse",box(765,960,875,1060),(90,90,90),w=6), big_text(d,"LA LA LAAA",470,80,fill=YELLOW), head(d,"HE NEVER|TALKS",110,150))),
  dict(v=K("Our bus driver Gus never talks. Ever."), c="Gus NEVER talks. Ever.",
       f=lambda d:(bg_bus(d), gus(d,540,780,1.1), big_text(d,"NOT ONE WORD",170,110,fill=WHITE))),
  dict(v=K("Then we got a flat tire."), c="Then we got a FLAT TIRE.",
       f=lambda d:(bg_roadside(d), big_text(d,"PSSSSHHH",250,130,fill=WHITE))),
  dict(v=K("Everybody panicked. Except Gus."), c="Everybody PANICKED. Except Gus.",
       f=lambda d:(bg_bus(d), heads_row(d))),
  dict(v=K("Gus grabbed the mic... and sang opera. Twenty minutes."), c="He sang OPERA. 20 MINUTES.",
       f=lambda d:(bg_bus(d), gus(d,540,780,1.1,"smile"), ol(d,"rounded_rectangle",box(700,980,760,1180),(40,40,40),w=6,radius=s(20)), ol(d,"ellipse",box(680,920,780,1010),(90,90,90),w=6))),
  dict(v=K("He still won't talk. But every morning:"), c="But EVERY MORNING...", nocut=True,
       f=lambda d:(bg_bus(d), kai(d,540,880,1.0,"dead"))),
], sfx={0:["MUSCStngr_LevelUpOrchestral_OS_01"],2:["MACHHvac_HVACOff_OS_01"],3:["FEETHmn_ShoeMetalWalk_OS_04"],4:["VEHCar_CarStartRunStop_OS_02"]})

R["16"] = dict(title="BOTH twins whispered \"Don't trust my brother\" 👀 Never sleep over here #storytime #shorts", scenes=[
  dict(v=[("am_liam", "Don't trust my brother.")], c="\"Don't trust my BROTHER.\"", cap=["\"Don't trust", "my brother.\""],
       f=lambda d:(bg_night_bedroom(d), twin(d,300,900), twin(d,780,900), head(d,"BOTH TWINS|SAID THIS",110,150))),
  dict(v=K("Sleepover at the twins'. At midnight, one whispered that."), c="At MIDNIGHT, one whispered that",
       f=lambda d:(bg_night_bedroom(d), twin(d,540,820,1.1))),
  dict(v=[(P, "Five minutes later, the other one:"), ("am_liam", "Don't trust my brother.")], c="Then the OTHER one...", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*RED), twin(d,540,820,1.15), speech(d,"Don't trust|my brother.",200,170,680))),
  dict(v=[("am_liam", "Gotcha. We do it to everyone.")], c="\"Gotcha. We do it to EVERYONE.\"",
       f=lambda d:(bg_kitchen_morning(d), twin(d,300,850,0.9,"happy"), twin(d,780,850,0.9,"happy"))),
  dict(v=K("Even their mom. Every night:"), c="Even their MOM. Every night...", nocut=True,
       f=lambda d:(bg_night_bedroom(d), twinmom(d,540,820,1.0))),
], sfx={0:["VOXWhsp_WhispersCreepy_OS_01"],1:["CLOCKTick_ClockCreepy_OS_01"],2:["DSGNImpt_ImpactCreepyReverb_OS_02"],3:["VOXLaff_Male02Laugh_OS_02"],4:["WOODFric_CreaksCreepy_OS_01"]})

R["02r"] = dict(title="Grandma: \"Invite her to Sunday dinner!\" 💀 I texted my crush to the FAMILY chat #storytime #shorts",
  desc="Not the family chat \U0001F62D Should I go to Sunday dinner? Comment below!", scenes=[
  dict(v=[("bf_emma", "Invite her to Sunday dinner!")], c="INVITE her to SUNDAY DINNER", cap=["Grandma: \"Invite her", "to Sunday dinner!\""],
       f=lambda d:(bg_burst(d,*RED), grandma_text(d), head(d,"WRONG GROUP CHAT",1470,90,fill=YELLOW))),
  dict(v=K("I texted my crush's name to the family group chat."), c="the FAMILY group chat",
       f=lambda d:(bg_burst(d,*BLUE), phone(d,[("Kai","Maya :)",True)]))),
  dict(v=K("Mom sent eleven hearts. Dad asked who she is."), c="Mom: ELEVEN hearts. Dad: WHO is she?", focus=(540,900),
       f=lambda d:(bg_burst(d,*BLUE), phone(d,[("Kai","Maya :)",True),("Mom","<3 <3 <3 <3 <3|<3 <3 <3 <3 <3 <3",False),("Dad","who is she??",False)]))),
  dict(v=K("My little brother taped her picture to the fridge."), c="Taped her picture to the FRIDGE",
       f=lambda d:(bg_kitchen(d), ol(d,"rounded_rectangle",box(560,420,960,1250),(235,235,240),w=8,radius=s(30)),
                   ol(d,"rectangle",box(640,560,880,820),(255,190,200),w=6), [d.ellipse(box(x-48,612,x+48,708),fill=(230,60,90)) for x in (714,806)], d.polygon([(s(670),s(680)),(s(760),s(640)),(s(850),s(680)),(s(760),s(780))],fill=(230,60,90)), milo(d,330,900,0.85))),
  dict(v=K("My aunt found her page in four minutes."), c="Found her page in 4 MINUTES",
       f=lambda d:(bg_burst(d,*ORANGE), kai(d,540,900,1.2,"shock"), big_text(d,"4 MINUTES",170,130,fill=WHITE))),
  dict(v=K("And then Grandma texted:"), c="And then GRANDMA texted...", nocut=True,
       f=lambda d:(bg_burst(d,*PURPLE), grandma(d,540,820,1.2,"smug"))),
], sfx={0:["UIAlert_Notification_OS_03","MUSCStngr_SnareCrash_OS_01"],1:["UIClick_KeyboardTyping_OS_01"],2:["UIAlert_Notification_OS_03"],3:["CLOCKTick_ClockCreepy_OS_01"],4:["UIAlert_Notification_OS_03"]})

AMB = {"02r": ["AMBHome_RoomTone_LOOP_01"]}

def story(vid):
    r = R[vid]; sc = [dict(x) for x in r["scenes"]]
    sc[0]["punch"] = True; sc[0]["nocut"] = True; sc[0]["still0"] = True; sc[0].setdefault("hold", 0.45)
    for x in sc[1:]:
        if x.get("punch"): x.setdefault("hold", 0.45)
    tag_id = vid.rstrip("r")
    return dict(id=vid, title=r["title"], scenes=sc, endgap=0.45, tag=tag_id)

def stills(st):
    os.makedirs(f"v{st['id']}", exist_ok=True)
    for i, sc in enumerate(st["scenes"]):
        im, d = canvas((0,0,0)); sc["f"](d); im = finish(im)
        if i == 0: build2.tag(im, st["tag"])
        im.save(f"v{st['id']}/s{i:02d}.png")

def music(vid, out):
    SR = 24000; m, _ = sf.read("music_loop.wav")
    a, _ = sf.read(f"v{vid}/final_audio.wav"); v, _ = sf.read(f"v{vid}/voice_raw.wav")
    n = len(a); mus = np.tile(m, n//len(m)+1)[:n]
    env = np.convolve(np.abs(v[:n]), np.ones(2400)/2400, mode="same"); env /= env.max()+1e-9
    duck = 1-0.55*np.clip(env*3, 0, 1); fade = np.minimum(1, np.arange(n)/(SR*0.05))*np.minimum(1, (n-np.arange(n))/(SR*0.3))
    o = a+mus*0.16*duck*fade; o = o/np.abs(o).max()*0.95; sf.write(f"v{vid}/final_music.wav", o, SR)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"v{vid}/nv.mp4","-i",f"v{vid}/final_music.wav","-map","0:v","-map","1:a","-c:v","copy",
                    "-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-shortest",out], check=True)

if __name__ == "__main__":
    mode, ids = sys.argv[1], sys.argv[2:]
    if mode == "draw":
        for vid in ids: stills(story(vid))
        sys.exit()
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{VOICES}/kokoro-v1.0.onnx", f"{VOICES}/voices-v1.0.bin")
    for vid in ids:
        st = story(vid); stills(st)
        mixsfx.SFX[vid] = R[vid]["sfx"]
        if vid in AMB: mixsfx.AMB[vid] = AMB[vid]
        elif vid.rstrip("r") in mixsfx.AMB: mixsfx.AMB[vid] = mixsfx.AMB[vid.rstrip("r")]
        a, sr = build2.voice(st, k)
        lens = [len(x)/sr for x in a]
        est = sum(l+0.12+sc.get("hold",0) for l,sc in zip(lens[:-1],st["scenes"])) + lens[-1] + st["endgap"]
        print(vid, "scene secs", [round(l,2) for l in lens], "total ~", round(est,2), flush=True)
        if mode == "render":
            out = os.environ.get("OUT_DIR", "/home/claude/out")
            build3.video(st, a, sr); music(vid, f"{out}/Kai_{vid}.mp4"); print(vid, "done", flush=True)
