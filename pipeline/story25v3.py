import numpy as np, build2
_tts=build2.tts
def fast(k,voice,text):
    s,sr=k.create(text,voice=voice,speed=(1.3 if voice=="am_puck" else 1.12),lang="en-us")
    idx=np.where(np.abs(s)>0.01)[0]; return s[max(idx[0]-400,0):idx[-1]+900],sr
build2.tts=fast
from story25v2 import *
S["id"]="25"
S["scenes"]=[
  dict(v=K("My whole school got cancelled... by two words."), c="My school got CANCELLED by TWO WORDS", punch=True, nocut=True,
       f=lambda d:(bg_burst(d,*YEL),kai(d,540,900,1.2,"shock"),big_text(d,"CANCELLED",170,150,fill=(255,255,255)),big_text(d,"BY 2 WORDS",330,110,fill=(20,20,20),stroke=0))),
  dict(v=K("Every school got a snow day except mine. So my class started going:"), c="Every school got a SNOW DAY except MINE",
       f=lambda d:(bg_classroom(d,False),heads_row(d)), focus=(540,950)),
  S["scenes"][2], S["scenes"][3], S["scenes"][4],
  dict(v=K("Those two words? Huss. Huss."), c="Those TWO WORDS? HUSS. HUSS.", punch=True, nocut=True,
       f=lambda d:(bg_snow(d),kai(d,320,900,0.9,"happy"),jojo(d,780,980,0.8,"happy"),big_text(d,"PART 3?",150,140,fill=(255,230,60)),big_text(d,"Comment HUSS",340,70,fill=(255,255,255),stroke=8))),
]
mixsfx.SFX["25"]={0:["MUSCStngr_SnareCrash_OS_01"],1:["FEETHmn_ShoeSnowWalk_OS_01"],2:["MUSCStngr_SnareCrash_OS_01"],3:["VOXLaff_Male01Laugh_OS_02"],4:["UIAlert_Notification_OS_03","MUSCStngr_VictoryOrchestral_OS_01"],5:["VOXLaff_Female01Laugh_OS_02","VOXLaff_Male02Laugh_OS_01"]}
if __name__=="__main__":
    from kokoro_onnx import Kokoro
    k=Kokoro("/root/voices/kokoro-v1.0.onnx","/root/voices/voices-v1.0.bin")
    build2.stills(S); a,sr=voice(S,k); print(build3.video(S,a,sr))
