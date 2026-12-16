import numpy as np, wave, sys
sr=44100; dur=float(sys.argv[1]); t=np.arange(int(sr*dur))/sr
np.random.seed(3)
bpm=96; beat=60/bpm
def note(f,start,length,amp,kind='pad'):
    out=np.zeros_like(t); i0=int(start*sr); i1=min(len(t),int((start+length)*sr))
    if i1<=i0: return out
    tt=t[i0:i1]-start
    if kind=='pad':
        w=sum(np.sin(2*np.pi*f*m*tt+np.random.rand())/(k+1) for k,m in enumerate([1,1.003,2,0.5]))
        env=np.minimum(1,tt/0.8)*np.minimum(1,(length-tt)/0.8)
    else:
        w=np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt); env=np.exp(-tt*5)
    out[i0:i1]=w*env*amp; return out
mix=np.zeros_like(t)
chords=[[220,261.63,329.63],[174.61,220,261.63],[261.63,329.63,392],[196,246.94,293.66]]
bar=beat*4
for b in range(int(dur/bar)+1):
    ch=chords[b%4]
    for f in ch: mix+=note(f,b*bar,bar+0.4,0.10)
    mix+=note(ch[0]/2,b*bar,bar+0.2,0.12)
    arp=[ch[0]*2,ch[1]*2,ch[2]*2,ch[1]*2]
    if b>=1:
        for k in range(8): mix+=note(arp[k%4],b*bar+k*beat/2,0.4,0.06,'pluck')
for k in range(int(dur/beat)):
    st=k*beat
    if st<bar: continue
    i0=int(st*sr); n=int(0.25*sr); tt=np.arange(n)/sr
    if i0+n<len(mix): mix[i0:i0+n]+=0.35*np.sin(2*np.pi*(50+80*np.exp(-tt*30))*tt)*np.exp(-tt*12)
    h0=int((st+beat/2)*sr); hn=int(0.05*sr)
    if h0+hn<len(mix): mix[h0:h0+hn]+=0.04*np.random.randn(hn)*np.exp(-np.arange(hn)/sr*80)
mix*=np.minimum(1,np.minimum(t/1.5,(dur-t)/2.5)); mix=mix/np.max(np.abs(mix))*0.8
st=np.stack([mix,np.roll(mix,200)],1)
with wave.open('/tmp/claude-0/ev/music.wav','w') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes())
