"""Original background music, made from scratch so there is nothing to license."""
import numpy as np
hz=lambda m:440*2**((m-69)/12)

def _add(buf,at,note,sr):
    i=int(at*sr);n=min(len(note),len(buf)-i)
    if n>0: buf[i:i+n]+=note[:n]

def _bell(m,d,sr):      # music box
    t=np.arange(int(d*sr))/sr;f=hz(m)
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-5*t)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-9*t))*np.exp(-2.6*t)*np.minimum(1,t*300)

def _pluck(m,d,sr):     # soft marimba
    t=np.arange(int(d*sr))/sr;f=hz(m)
    return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4*t)*np.exp(-22*t))*np.exp(-7*t)*np.minimum(1,t*400)

def _pad(ms,d,sr):
    t=np.arange(int(d*sr))/sr;env=np.minimum(1,t/.8)*np.minimum(1,np.maximum(0,(d-t))/.8)
    return sum(np.sin(2*np.pi*hz(m)*k*t+np.sin(2*np.pi*.2*t+m)) for m in ms for k in(.998,1.003))*env/len(ms)/2

def _room(x,sr,sec,wet):
    n=int(sec*sr);ir=np.random.default_rng(3).normal(size=n)*np.exp(-5*np.arange(n)/n);ir/=np.sqrt((ir**2).sum())
    L=len(x)+n;return x+wet*np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)[:len(x)]

def make(n,sr,mood,seed=0):
    """n samples of music, peak 1. seed changes the melody from video to video."""
    r=np.random.default_rng(seed);b=np.zeros(n);T=n/sr;key=int(r.integers(-3,4));t=0;bar=0
    if mood=='bright':
        beat=60/112;prog=[[60,64,67],[67,71,74],[57,60,64],[65,69,72]]
        while t<T:
            c=[m+key for m in prog[bar%4]];_add(b,t,.22*_pad([m-12 for m in c],beat*4.3,sr),sr)
            for k in range(8):
                if k in(0,3,4,6) or r.random()<.45: _add(b,t+k*beat/2,.42*_pluck(c[int(r.integers(3))]+12*int(r.integers(1,3)),.9,sr),sr)
            for k in(0,1.5,2,3): _add(b,t+k*beat,.6*_pluck(c[0]-24,.7,sr),sr)
            for k in range(4):
                q=np.arange(int(.12*sr))/sr;_add(b,t+k*beat,.5*np.sin(2*np.pi*(55*q+3*(1-np.exp(-30*q))))*np.exp(-22*q),sr)
                h=np.diff(r.normal(size=int(.04*sr)+1));_add(b,t+(k+.5)*beat,.05*h*np.exp(-np.arange(len(h))/sr*90),sr)
            t+=beat*4;bar+=1
        b=_room(b,sr,.7,.2)
    else:
        beat=60/76;prog=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]
        while t<T:
            c=[m+key for m in prog[bar%4]];_add(b,t,.55*_pad([m-12 for m in c]+[c[0]-24],beat*4.6,sr),sr)
            for k,i in enumerate([0,1,2,1,0,2,1,2]):
                if k%2==0 or r.random()<.6: _add(b,t+k*beat/2,.34*_bell(c[i]+24,2.2,sr),sr)
            if bar%2: _add(b,t+beat*3.5,.2*_bell(c[2]+25,2.5,sr),sr)      # one sour note
            t+=beat*4;bar+=1
        b=_room(b,sr,2.2,.45)
    f=np.minimum(1,np.arange(n)/sr/.6)*np.minimum(1,(n-np.arange(n))/sr/1.2);b*=f
    return b/np.abs(b).max()

def duck(voice,sr,depth=.5):
    """1 in the pauses, down to `depth` while someone is speaking."""
    w=int(.25*sr);e=np.convolve(np.abs(voice),np.ones(w)/w,'same');e=np.clip(e/(.25*np.percentile(e,90)),0,1)
    return 1-(1-depth)*np.convolve(e,np.ones(w)/w,'same')
