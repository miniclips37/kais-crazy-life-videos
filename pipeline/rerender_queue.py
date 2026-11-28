import numpy as np, build2, build3
def fast(k,voice,text):
    s,sr=k.create(text,voice=voice,speed=(1.3 if voice=="am_puck" else 1.12),lang="en-gb" if voice.startswith("b") else "en-us")
    idx=np.where(np.abs(s)>0.01)[0]; return s[max(idx[0]-400,0):idx[-1]+900],sr
build2.tts=fast
import mixsfx
from stories2 import STORIES2
from stories3 import STORIES3
from stories4 import STORIES4
for st in STORIES2+STORIES3+STORIES4:
    if st["id"]=="18": continue
    st["scenes"][0]["punch"]=True; st["scenes"][0]["nocut"]=True
build3.run([s for s in STORIES2+STORIES3+STORIES4 if s["id"]!="18"])
