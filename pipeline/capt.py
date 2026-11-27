import json, subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from script import LINES, CAPTIONS
W,H,FPS=1080,1920,30
F="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
durs=json.load(open("durs.json"))
GAP={"laugh":0.45,"note2":0.3,"detent":0.6,"outro":1.3}
def wrap(t,f,d,maxw):
    words=t.split(); lines=[""]
    for w in words:
        tt=(lines[-1]+" "+w).strip()
        if d.textlength(tt,font=f)>maxw: lines.append(w)
        else: lines[-1]=tt
    return lines
def caption(text):
    lay=Image.new("RGBA",(W,420),(0,0,0,0)); d=ImageDraw.Draw(lay)
    f=ImageFont.truetype(F,78); ls=wrap(text,f,d,920)
    y=(420-len(ls)*100)//2
    for l in ls:
        w=d.textlength(l,font=f)
        d.text(((W-w)/2,y),l,font=f,fill=(255,255,255),stroke_width=10,stroke_fill=(20,15,25)); y+=100
    return lay
