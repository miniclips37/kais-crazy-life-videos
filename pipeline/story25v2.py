import numpy as np
from stories4 import *
import build2, build3, mixsfx
CH=["am_puck","am_echo","af_nicole","af_sky","am_liam","af_bella"]
S=dict(id="25", title="", scenes=[
  dict(v=K("In this town, every school got a snow day... except mine."), c="Every school got a SNOW DAY... except MINE", punch=True,
       f=lambda d:(bg_snow(d),kai(d,540,900,1.15,"dead"),big_text(d,"EXCEPT MINE",160,130,fill=(255,230,60)))),
  dict(v=K("So the whole class just sat there going:"), c="So the whole class just went...",
       f=lambda d:(bg_classroom(d,False),heads_row(d)), focus=(540,950)),
  dict(v=[("chorus","huss. huss. huss.")], c="HUSS. HUSS. HUSS.", punch=True,
       f=lambda d:(bg_burst(d,*PURPLE),heads_row(d),big_text(d,"HUSS HUSS HUSS",170,110,fill=(255,230,60))), focus=(540,950)),
  dict(v=[("am_puck","Then Mister Harris joined in."),("am_onyx","huss. huss. huss.")], c="Then MR. HARRIS joined in", punch=True,
       f=lambda d:(bg_burst(d,*BLUE),harris(d,540,760,1.2,"laugh"),big_text(d,"HUSS HUSS",170,130,fill=(255,255,255)))),
  dict(v=[("am_puck","Then the principal got on the speaker:"),("am_michael","Huss... huss... school... is cancelled.")], c="\"Huss... huss... school is CANCELLED.\"", punch=True,
       f=lambda d:(bg_burst(d,*YEL),kai(d,540,900,1.2,"shock"),big_text(d,"CANCELLED!",170,140,fill=(255,255,255)))),
  dict(v=K("And that's how... in this town, every school got a snow day."), c="...and that's how EVERY school got a snow day",
       f=lambda d:(bg_snow(d),kai(d,320,900,0.9,"normal"),jojo(d,780,980,0.8,"happy"),big_text(d,"PART 3?",150,140,fill=(255,230,60)),big_text(d,"What's YOUR town's rule?",340,60,fill=(255,255,255),stroke=8))),
])
def voice(st,k):
    out=[]
    for sc in st["scenes"]:
        parts=[]
        for v,t in sc["v"]:
            if v=="chorus":
                tr=[build2.tts(k,c,t)[0] for c in CH]; L=max(len(x) for x in tr)+1200; mix=np.zeros(L)
                for j,x in enumerate(tr): o=j*180; mix[o:o+len(x)]+=x[:L-o]*0.55
                parts+=[mix/np.abs(mix).max()*0.9,np.zeros(2400)]
            else:
                a,sr=build2.tts(k,v,t); parts+=[a,np.zeros(int(0.08*24000))]
        out.append(np.concatenate(parts[:-1]))
    return out,24000
mixsfx.AMB["25"]=["AMBHome_RoomTone_LOOP_01"]
mixsfx.SFX["25"]={0:["FEETHmn_ShoeSnowWalk_OS_01"],2:["MUSCStngr_SnareCrash_OS_01"],3:["VOXLaff_Male01Laugh_OS_02"],4:["UIAlert_Notification_OS_03","MUSCStngr_VictoryOrchestral_OS_01"],5:["VOXLaff_Female01Laugh_OS_02","VOXLaff_Male02Laugh_OS_01"]}
for i in (0,2,3,4,5): S["scenes"][i]["nocut"]=True
if __name__=="__main__":
    from kokoro_onnx import Kokoro
    import build2 as b2
    k=Kokoro("/root/voices/kokoro-v1.0.onnx","/root/voices/voices-v1.0.bin")
    b2.stills(S); a,sr=voice(S,k); print(build3.video(S,a,sr))
