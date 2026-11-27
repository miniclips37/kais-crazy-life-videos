import os, glob, subprocess, numpy as np, soundfile as sf, json
SR=24000
SRC=glob.glob('/home/claude/sfxsrc/Meta-open-sound/corpora/oculus-audio-pack/ogg/**/*.ogg',recursive=True)
BY={os.path.basename(p)[:-4]:p for p in SRC}
os.makedirs('sfxwav',exist_ok=True)
def load(name):
    out=f'sfxwav/{name}.wav'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',BY[name],'-ac','1','-ar',str(SR),out],check=True)
    a,_=sf.read(out); return a/ (np.abs(a).max()+1e-9)
AMB={"10":["AMBHome_RoomTone_LOOP_01","MACHHvac_HVAC_LOOP_01"],"11":["VEHCar_CarEngineSlow_LOOP_01"],
     "12":["AMBUrbn_CityEuroDaytime_LOOP_01"],"13":["AMBForst_Forest_LOOP_01"],"14":["WATRFall_Waterfall_LOOP_01","WATRLap_WaterLapping_LOOP_01"],
     "15":["VEHCar_CarEngineHigh_LOOP_01"],"16":["AMBHome_RoomTone_LOOP_02"],"17":["AMBUrbn_CityEuroDaytime_LOOP_01"],"18":["AMBHome_RoomTone_LOOP_01"],"19":["AMBInd_RoomToneMachineRoom_LOOP_01"],"20":["AMBHome_RoomTone_LOOP_01"],"21":["VEHCar_CarEngineSlow_LOOP_01"],"22":["AMBForst_ForestBirds_OS_03"],"23":["AMBForst_Forest_LOOP_01"],"24":["AMBHome_RoomTone_LOOP_02"]}
END="MUSCStngr_BanjoHumorous_OS_02"
SFX={
 "10":{0:["DOORHdwr_OfficeDoorKnob_OS_01"],4:["TOONBoing_BounceCartoony_OS_02"],5:["VOXLaff_Female01Laugh_OS_02"]},
 "11":{0:["VEHDoor_CarDoorClose_OS_01"],1:["ANMLDog_DogBark_OS_01"],4:["HMNBrth_FemaleBreathing_OS_01"],5:["MUSCStngr_SnareCrash_OS_01"],6:["VOXLaff_Male02Laugh_OS_01"]},
 "12":{0:["FEETHmn_ShoeConcreteRun_OS_01"],2:["WHSH_WhooshMedium_OS_01"],3:["FEETHmn_ShoeConcreteRun_OS_05"],4:["OBJBag_KnapsackLeatherClose_OS_01"],5:["VOXLaff_Male01Laugh_OS_02"]},
 "13":{0:["FEETHmn_ShoeSnowRun_OS_03"],1:["FEETHmn_ShoeSnowWalk_OS_01"],2:["MECHLock_DoorUnlockKey_OS_01"],3:["WHSH_WhooshMedium_OS_03","FGHTImpt_PunchRegular_OS_06"],4:["MUSCStngr_LossOrchestral_OS_02"],5:["VOXLaff_EvilLaugh_OS_01"]},
 "14":{0:["WATRLap_WaterLapping_LOOP_01"],2:["TOONBoing_BounceCartoony_OS_03"],3:["FEETHmn_ShoeMetalWalk_OS_03"],4:["WHSH_WhooshMedium_OS_01","WATRBubl_WaterBubbles_LOOP_01"],5:["MUSCStngr_VictoryOrchestral_OS_01"]},
 "15":{1:["MACHHvac_HVACOff_OS_01"],2:["FEETHmn_ShoeMetalWalk_OS_04"],3:["MUSCStngr_LevelUpOrchestral_OS_01"],4:["CLOCKTick_ClockCreepy_OS_01"],5:["VEHCar_CarStartRunStop_OS_02"]},
 "16":{0:["CLOCKTick_ClockCreepy_OS_01"],1:["WOODFric_CreaksCreepy_OS_01"],2:["VOXWhsp_WhispersCreepy_OS_01"],3:["WOODFric_CreaksCreepy_OS_02"],4:["DSGNImpt_ImpactCreepyReverb_OS_02"],5:["FOODTware_SpoonDrop_OS_01"],6:["VOXLaff_Male02Laugh_OS_02"]},
 "17":{1:["WHSH_WhooshSmall_OS_01"],2:["MAGSpel_MagicSpell_OS_01"],3:["UIMisc_BelltreeUp_OS_01","VOXLaff_Female02Laugh_OS_02"],4:["MAGSpel_MagicSpell_OS_02"],5:["BIRDFowl_Duck_OS_01"],6:["BIRDFowl_Duck_OS_01"]},
 "19":{1:["UIClick_KeyboardTyping_OS_01"],2:["TOONBoing_BounceCartoony_OS_02"],3:["VOXLaff_Female01Laugh_OS_03"],6:["TOONBoing_BounceCartoony_OS_03"]},
 "20":{0:["MAGSpel_MagicSpell_OS_01"],1:["ANMLDog_DogAttention_OS_01"],2:["MUSCStngr_LossPiano_OS_01"],3:["VOXLaff_Male02Laugh_OS_02","VOXLaff_Female02Laugh_OS_02"],4:["ANMLDog_DogBark_OS_01"]},
 "21":{0:["UIAlert_MusicTone_OS_01"],1:["VEHCar_CarEngineSlow_LOOP_01"],2:["UIAlert_MetalError_OS_01"],3:["VOXLaff_Female01Laugh_OS_02"],5:["MUSCStngr_LevelUpOrchestral_OS_02","OBJCoin_CoinDrop_OS_01"]},
 "22":{0:["MAGSpel_MagicSpell_OS_02"],1:["MUSCStngr_LossMallet_OS_01"],2:["MAGSpel_MagicSpell_OS_01"],3:["MUSCStngr_SnareCrash_OS_01"],4:["TOONBoing_BounceCartoony_OS_02"]},
 "23":{0:["VOXWhsp_WhispersCreepy_OS_01"],1:["WOODFric_CreaksCreepyReverb_OS_01"],2:["FEETHmn_ShoeGrassRun_OS_01"],3:["VOXLaff_Male01Laugh_OS_02"],4:["WOODFric_CreaksCreepy_OS_02","DSGNImpt_ImpactCreepyReverb_OS_02"]},
 "24":{0:["FEETHmn_ShoeSnowWalk_OS_03"],1:["PAPRHndl_PaperCrumple_OS_01"],2:["CLOCKTick_ClockCreepy_OS_01"],3:["MUSCStngr_VictoryOrchestral_OS_03"],4:["MAGSpel_MagicSpell_OS_02"]},
 "18":{1:["MECHLock_DoorLockKey_OS_03"],3:["ANMLDog_DogBark_OS_02"],4:["FEETHmn_ShoeWoodWalk_OS_02"],5:["VOXLaff_Male02Laugh_OS_01"]},
}
LOUD={"VOX":0.35,"AMB":0.08,"WATR":0.12,"VEH":0.12,"MUSC":0.35,"FEET":0.45,"TOON":0.5,"CLOCK":0.25}
def gain(n):
    for k,v in LOUD.items():
        if n.startswith(k): return v
    return 0.45
def process_voice(vid):
    src=f'v{vid}/voice_raw.wav'; out=f'v{vid}/voice_fx.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',
      'highpass=f=90,lowpass=f=9500,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,aecho=0.85:0.6:18:0.12',
      '-ar',str(SR),out],check=True)
    a,_=sf.read(out); return a
def mix(vid, starts, total):
    v=process_voice(vid); base=np.zeros(total); base[:len(v)]=v[:total]*0.9
    for n in AMB.get(vid,[]):
        a=load(n); loop=np.tile(a,int(total/len(a))+1)[:total]
        fade=np.minimum(1,np.arange(total)/(SR*0.5)); base+=loop*gain("AMB")*fade
    for i,names in SFX.get(vid,{}).items():
        for j,n in enumerate(names):
            a=load(n)[:int(SR*2.5)]; s0=starts[i]+int(j*0.25*SR); e=min(total,s0+len(a))
            env=np.ones(e-s0); fl=min(len(env),int(0.3*SR)); env[-fl:]*=np.linspace(1,0,fl)
            base[s0:e]+=a[:e-s0]*gain(n)*env
    hit=load('FGHTImpt_PunchRegular_OS_06'); base[:len(hit)]+=hit[:total]*0.35
    # transitions + end sting
    w=load("WHSH_WhooshSmall_OS_03")
    for s0 in starts[1:]:
        e=min(total,s0+len(w)); base[s0:e]+=w[:e-s0]*0.18
    st=load(END); s0=starts[-1]+int(0.3*SR); e=min(total,s0+len(st)); base[s0:e]+=st[:e-s0]*0.3
    base=base/np.abs(base).max()*0.95
    sf.write(f'v{vid}/final_audio.wav',base,SR)
