import sys, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from draw import canvas, finish, W, H, FONT
from capt import caption
from stories2 import STORIES2
FPS=30
def tag(im, n):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,40); t=f"KAI STORY #{int(n)}"
    w=d.textlength(t,font=f); d.rounded_rectangle([W-w-70,30,W-30,95],radius=20,fill=(20,15,25)); d.text((W-w-50,38),t,font=f,fill=(255,230,60))
def stills(st):
    os.makedirs(f"v{st['id']}",exist_ok=True)
    for i,sc in enumerate(st["scenes"]):
        im,d=canvas((0,0,0)); sc["f"](d); im=finish(im)
        if i==0: tag(im,st["id"])
        im.save(f"v{st['id']}/s{i:02d}.png")
    n=len(st["scenes"]); ims=[Image.open(f"v{st['id']}/s{i:02d}.png").resize((216,384)) for i in range(n)]
    c=Image.new("RGB",(216*n,384),"white"); [c.paste(im,(i*216,0)) for i,im in enumerate(ims)]; c.save(f"contact_{st['id']}.png")
def tts(k,voice,text):
    s,sr=k.create(text,voice=voice,speed=(1.18 if voice=="am_puck" else 1.05),lang="en-gb" if voice.startswith("b") else "en-us")
    idx=np.where(np.abs(s)>0.01)[0]; return s[max(idx[0]-800,0):idx[-1]+1600],sr
def voice(st,k):
    out=[]
    for sc in st["scenes"]:
        parts=[]
        for v,t in sc["v"]:
            a,sr=tts(k,v,t); parts+= [a, np.zeros(int(0.12*sr))]
        out.append(np.concatenate(parts[:-1]))
    return out,24000
def sfx(sr,kind):
    t=np.arange(int(0.4*sr))/sr
    if kind=="boing": return 0.45*np.sin(2*np.pi*(220+380*np.exp(-t*8))*t)*np.exp(-t*6)
    t=np.arange(int(0.25*sr))/sr; return 0.25*np.random.RandomState(0).randn(len(t))*np.exp(-t*14)  # whoosh
def video(st,auds,sr):
    vid=st["id"]; plan=[]
    for i,a in enumerate(auds):
        gap=1.4 if i==len(auds)-1 else 0.25
        plan.append(round((len(a)/sr+gap)*FPS))
    for i,sc in enumerate(st["scenes"]):
        n=plan[i]; base=Image.open(f"v{vid}/s{i:02d}.png").convert("RGB"); cap=caption(sc["c"])
        tmp=f"v{vid}/p{i:02d}_tmp.mp4"
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
        for t in range(n):
            z=1.0+0.08*t/max(n-1,1)
            if sc.get("punch") and t<6: z=1.18-0.03*t
            cw,ch=W/z,H/z; x0,y0=(W-cw)/2,(H-ch)*0.4
            fr=base.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch))
            pop=min(1,0.6+0.4*t/4); cc=cap if pop>=1 else cap.resize((int(W*pop),int(420*pop)))
            fr.paste(cc,((W-cc.width)//2,1430+(420-cc.height)//2),cc); p.stdin.write(fr.tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,f"v{vid}/p{i:02d}.mp4")
    open(f"v{vid}/list.txt","w").write("".join(f"file 'p{i:02d}.mp4'\n" for i in range(len(plan))))
    chunks=[]; starts=[]; pos=0
    for a,n in zip(auds,plan):
        tot=int(n/FPS*sr); b=np.zeros(tot); b[:min(len(a),tot)]=a[:tot]; chunks.append(b); starts.append(pos); pos+=tot
    aud=np.concatenate(chunks)
    sf.write(f"v{vid}/voice_raw.wav",aud*0.95/np.abs(aud).max(),sr)
    import mixsfx; mixsfx.mix(vid,starts,len(aud))
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"v{vid}/list.txt","-c","copy",f"v{vid}/nv.mp4"],check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"v{vid}/nv.mp4","-i",f"v{vid}/final_audio.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest",f"/home/claude/out/Kai_{vid}.mp4"],check=True)
    return sum(plan)/FPS
if __name__=="__main__":
    if sys.argv[1]=="stills":
        for st in STORIES2: stills(st)
    else:
        from kokoro_onnx import Kokoro
        k=Kokoro("/root/voices/kokoro-v1.0.onnx","/root/voices/voices-v1.0.bin")
        for st in STORIES2:
            a,sr=voice(st,k); print(st["id"],video(st,a,sr),flush=True)
