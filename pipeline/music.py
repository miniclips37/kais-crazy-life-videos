import numpy as np, soundfile as sf
SR=24000; BPM=104; beat=60/BPM
def ks(freq, dur, amp=0.5):  # Karplus-Strong pluck
    n=int(SR*dur); N=int(SR/freq); buf=np.random.RandomState(int(freq)).uniform(-1,1,N); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%N]; buf[i%N]=0.497*(buf[i%N]+buf[(i+1)%N])
    return out*amp
def kick():
    t=np.arange(int(0.35*SR))/SR; return np.sin(2*np.pi*(45+90*np.exp(-t*25))*t)*np.exp(-t*9)
def clap():
    t=np.arange(int(0.18*SR))/SR; r=np.random.RandomState(2).randn(len(t)); return r*np.exp(-t*28)*0.5
def hat():
    t=np.arange(int(0.05*SR))/SR; r=np.random.RandomState(3).randn(len(t)); r=np.diff(r,prepend=0); return r*np.exp(-t*90)*0.25
def note(n): return 440*2**((n-69)/12)
def loop(bars=4):
    L=int(bars*4*beat*SR); out=np.zeros(L+SR)
    chords=[(60,64,67),(57,60,64),(53,57,60),(55,59,62)]  # C Am F G
    mel=[72,76,79,76, 72,74,76,72, 69,72,76,74, 71,74,79,76]
    for b in range(bars):
        for q in range(4):
            s=int((b*4+q)*beat*SR)
            k=kick(); out[s:s+len(k)]+=k*(0.9 if q in (0,2) else 0)
            if q in (1,3): c=clap(); out[s:s+len(c)]+=c
            for e in (0,0.5):
                hs=s+int(e*beat*SR); h=hat(); out[hs:hs+len(h)]+=h
            m=ks(note(mel[(b*4+q)%16]),beat*0.9,0.35); out[s:s+len(m)]+=m
        root=chords[b%4]
        for i,n in enumerate(root):
            p=ks(note(n-12),beat*3.5,0.22); s=int(b*4*beat*SR)+i*200; out[s:s+len(p)]+=p
        bs=int(b*4*beat*SR); bass=np.sin(2*np.pi*note(root[0]-24)*np.arange(int(beat*4*SR))/SR)*0.35*np.exp(-np.arange(int(beat*4*SR))/SR*0.8)
        out[bs:bs+len(bass)]+=bass
    out=out[:L]; return out/np.abs(out).max()
if __name__=="__main__":
    m=loop(4); sf.write("music_loop.wav",m,SR); print(len(m)/SR)
