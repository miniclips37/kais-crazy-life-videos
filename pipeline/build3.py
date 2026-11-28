import sys, os, re, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from draw import canvas, finish, W, H, FONT
import build2
from build2 import tag, tts, voice
FPS=30
F=ImageFont.truetype(FONT,96)
def chunks(text, n=3):
    w=text.replace("...", "… ").split()
    out=[]; i=0
    while i<len(w):
        k=n if len(w)-i!=n+1 else n+1
        out.append(w[i:i+k]); i+=k
    return out
def emph_set(sc):
    return {re.sub(r"[^A-Za-z']","",x).lower() for x in sc["c"].split() if re.sub(r"[^A-Za-z]","",x).isupper() and len(re.sub(r"[^A-Za-z]","",x))>1}
def cap_img(words, emph):
    lay=Image.new("RGBA",(W,300),(0,0,0,0)); d=ImageDraw.Draw(lay)
    parts=[(w, (255,225,40) if re.sub(r"[^A-Za-z']","",w).lower() in emph else (255,255,255)) for w in words]
    txt=" ".join(p[0] for p in parts); tw=d.textlength(txt,font=F)
    f=F if tw<W-80 else ImageFont.truetype(FONT,int(96*(W-80)/tw))
    tw=d.textlength(txt,font=f); x=(W-tw)/2
    for w,c in parts:
        d.text((x,100),w,font=f,fill=c,stroke_width=12,stroke_fill=(15,10,20)); x+=d.textlength(w+" ",font=f)
    return lay
def video(st,auds,sr):
    vid=st["id"]; plan=[]
    for i,a in enumerate(auds):
        gap=st.get("endgap",1.0) if i==len(auds)-1 else 0.12+st["scenes"][i].get("hold",0)
        plan.append(round((len(a)/sr+gap)*FPS))
    for i,sc in enumerate(st["scenes"]):
        n=plan[i]; base=Image.open(f"v{vid}/s{i:02d}.png").convert("RGB")
        spoken=" ".join(t for _,t in sc["v"]); cs=[x.split() for x in sc["cap"]] if sc.get("cap") else chunks(spoken); em=emph_set(sc)
        speak_frames=max(1,int(len(auds[i])/sr*FPS)); weights=[sum(len(w) for w in c)+2 for c in cs]
        bounds=np.cumsum([0]+weights)/sum(weights)*speak_frames
        imgs=[cap_img(c,em) for c in cs]
        cx,cy=sc.get("focus",(540,760)); cut=n//2 if n>FPS*1.8 and not sc.get("nocut") else n+1
        tmp=f"v{vid}/p{i:02d}_tmp.mp4"
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
        for t in range(n):
            if t<cut:
                z=1.0+0.06*t/max(cut-1,1); px,py=W/2,H*0.42
                if sc.get("punch") and not sc.get("still0") and t<6: z=1.2-0.033*t
            else:
                tt=t-cut; z=1.45+0.05*tt/max(n-cut,1); px,py=cx,cy
            cw,ch=W/z,H/z; x0=min(max(px-cw/2,0),W-cw); y0=min(max(py-ch/2,0),H-ch)
            fr=base.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch))
            k=int(np.searchsorted(bounds,t,side="right"))-1; k=min(max(k,0),len(imgs)-1)
            ci=imgs[k]; since=t-int(bounds[k]); pop=1 if sc.get("still0") and k==0 else min(1,0.75+0.25*since/3)
            if pop<1: ci=ci.resize((int(W*pop),int(300*pop)))
            fr.paste(ci,((W-ci.width)//2,1180+(300-ci.height)//2),ci); p.stdin.write(fr.tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,f"v{vid}/p{i:02d}.mp4")
    open(f"v{vid}/list.txt","w").write("".join(f"file 'p{i:02d}.mp4'\n" for i in range(len(plan))))
    chunks_=[]; starts=[]; pos=0
    for a,n in zip(auds,plan):
        tot=int(n/FPS*sr); b=np.zeros(tot); b[:min(len(a),tot)]=a[:tot]; chunks_.append(b); starts.append(pos); pos+=tot
    aud=np.concatenate(chunks_); sf.write(f"v{vid}/voice_raw.wav",aud*0.95/np.abs(aud).max(),sr)
    import mixsfx; mixsfx.mix(vid,starts,len(aud))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"v{vid}/list.txt","-c","copy",f"v{vid}/nv.mp4"],check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"v{vid}/nv.mp4","-i",f"v{vid}/final_audio.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:a","aac","-b:a","192k","-shortest",f"/home/claude/out/Kai_{vid}.mp4"],check=True)
    return sum(plan)/FPS
def run(stories, only=None):
    from kokoro_onnx import Kokoro
    k=Kokoro("/root/voices/kokoro-v1.0.onnx","/root/voices/voices-v1.0.bin")
    for st in stories:
        if only and st["id"] not in only: continue
        build2.stills(st); a,sr=voice(st,k); print(st["id"],video(st,a,sr),flush=True)
