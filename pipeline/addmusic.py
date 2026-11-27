import numpy as np, soundfile as sf, subprocess
SR=24000
m,_=sf.read("music_loop.wav")
for vid in ["12","14","19","21","22","24"]:
    a,_=sf.read(f"v{vid}/final_audio.wav"); v,_=sf.read(f"v{vid}/voice_raw.wav")
    n=len(a); mus=np.tile(m,n//len(m)+1)[:n]
    env=np.convolve(np.abs(v[:n]),np.ones(2400)/2400,mode="same"); env=env/ (env.max()+1e-9)
    duck=1-0.55*np.clip(env*3,0,1)
    fade=np.minimum(1,np.arange(n)/(SR*0.3))*np.minimum(1,(n-np.arange(n))/(SR*1.0))
    out=a+mus*0.16*duck*fade; out=out/np.abs(out).max()*0.95
    sf.write(f"v{vid}/final_music.wav",out,SR)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"v{vid}/nv.mp4","-i",f"v{vid}/final_music.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-shortest",f"/home/claude/out/Kai_{vid}.mp4"],check=True)
    print(vid,"ok")
