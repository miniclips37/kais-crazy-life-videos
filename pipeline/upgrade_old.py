import numpy as np, build2, build3, mixsfx, sys
def fast(k,voice,text):
    s,sr=k.create(text,voice=voice,speed=(1.3 if voice=="am_puck" else 1.12),lang="en-gb" if voice.startswith("b") else "en-us")
    idx=np.where(np.abs(s)>0.01)[0]; return s[max(idx[0]-400,0):idx[-1]+900],sr
build2.tts=fast; build3.build2.tts=fast
from stories import STORIES
from stories2 import end
P="am_puck"
VO={ # per id: scene index -> list of (voice,text) overrides
 "04":{0:[(P,"My dog beat me... at the science fair.")]},
 "05":{4:[(P,"Next day, the coach handed me a uniform."),("af_bella","Practice is at six A M.")],6:[("af_bella","We need a base. You're tall.")]},
 "06":{4:[(P,"Finally, the janitor opened it.")],5:[("am_onyx","You know there's a button, right?")]},
 "07":{3:[("am_michael","Sure. Fifty dollars.")],4:[(P,"You paid THREE!")],5:[("am_michael","That was a yard sale. This is my house.")]},
 "08":{3:[(P,"The teacher looks right at me:"),("af_nicole","Kai, you'll be his buddy!")]},
}
Q={"04":"Did the dog deserve it?","05":"Should I quit?","06":"Have YOU done this?","07":"Should I pay $50?","08":"What did I agree to?"}
SFX={"04":{2:["ANMLDog_DogBark_OS_01"],3:["FGHTImpt_PunchRegular_OS_06"],4:["ANMLDog_DogAttention_OS_01"],5:["MUSCStngr_VictoryOrchestral_OS_01"],6:["MUSCStngr_LossPiano_OS_01"]},
 "05":{0:["MUSCStngr_SnareCrash_OS_01"],1:["PAPRHndl_PaperCrumple_OS_01"],3:["MUSCStngr_LossMallet_OS_01"],6:["TOONBoing_BounceCartoony_OS_02"],7:["MUSCStngr_LevelUpOrchestral_OS_01"]},
 "06":{0:["MECHLock_DoorUnlockKey_OS_01"],2:["CLOCKTick_ClockCreepy_OS_01"],3:["FGHTImpt_PunchRegular_OS_06"],4:["WOODFric_CreaksCreepy_OS_01"],6:["UIAlert_MetalError_OS_01"]},
 "07":{0:["OBJCoin_CoinDrop_OS_01"],2:["FEETHmn_ShoeGrassRun_OS_01"],4:["MUSCStngr_SnareCrash_OS_01"],5:["VOXLaff_Male02Laugh_OS_01"],6:["MUSCStngr_LossMallet_OS_01"]},
 "08":{0:["MUSCStngr_SnareCrash_OS_01"],2:["DOORHdwr_OfficeDoorKnob_OS_01"],3:["UIAlert_Notification_OS_03"],5:["MUSCStngr_LossPiano_OS_01"]},
}
AMB={"04":["AMBInd_RoomToneMachineRoom_LOOP_01"],"05":["AMBHome_RoomTone_LOOP_01"],"06":["AMBHome_RoomTone_LOOP_02"],"07":["AMBForst_ForestBirds_OS_03"],"08":["AMBHome_RoomTone_LOOP_01"]}
def convert(st):
    sid=st["id"]; sc=[]
    for i,(v,c,f) in enumerate([x for x in st["scenes"] if x[0]!="...and that's my life."]):
        sc.append(dict(v=VO.get(sid,{}).get(i,[(P,v)]),c=c,f=f,nocut=True,punch=(i==0)))
    sc.append(dict(v=[(P,"Part two?")],c="PART 2?",f=end(Q[sid]),nocut=True,punch=True))
    return dict(id=sid,title=st["title"],scenes=sc)
if __name__=="__main__":
    from kokoro_onnx import Kokoro
    k=Kokoro("/root/voices/kokoro-v1.0.onnx","/root/voices/voices-v1.0.bin")
    for st in STORIES:
        if st["id"] not in sys.argv[1:]: continue
        S=convert(st); mixsfx.AMB[S["id"]]=AMB[S["id"]]; mixsfx.SFX[S["id"]]=SFX[S["id"]]
        build2.stills(S); a,sr=build3.voice(S,k) if hasattr(build3,"voice") else build2.voice(S,k)
        print(S["id"],build3.video(S,a,sr),flush=True)
