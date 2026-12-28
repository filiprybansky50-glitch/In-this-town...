"""python make.py stories/x.json  -> out/x.mp4"""
import sys,json,zlib,music,subprocess,pathlib,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
R=pathlib.Path(__file__).parent;src=pathlib.Path(sys.argv[1]);st=json.loads(src.read_text());w=R/'out'/src.stem;w.mkdir(parents=True,exist_ok=True)
k=Kokoro(str(R/'kokoro.onnx'),str(R/'voices.bin'));SR=24000;FPS=24;aud=[];caps=[];hud=[];t=0;durs=[]
for s in st['shots']:
    a,_=k.create(s['say'],voice=st.get('voice','am_puck'),speed=st.get('speed',1.1),lang='en-us')
    a=np.trim_zeros(np.where(np.abs(a)<.004,0,a));n=round((len(a)/SR+.22+s.get('hold',0))*FPS);d=n/FPS
    ws=s['say'].split();wt=np.array([len(x)+2+(4 if x[-1] in '.,' else 0) for x in ws],float);e=np.concatenate([[0],np.cumsum(wt)/wt.sum()])*len(a)/SR
    i=0
    while i<len(ws):
        j=i+1
        while j<len(ws) and j-i<1 and ws[j-1][-1] not in '.,': j+=1
        caps.append((t+e[i],t+e[j],' '.join(ws[i:j]).rstrip('.,?!').lower().replace('a.m','a.m.')));i=j
    if s.get('tag'): hud.append((t,t+d,'T',s['tag'].upper()))
    if s.get('stat'): hud.append((t+.25,t+d,'S',s['stat']))
    b=np.zeros(round(d*SR));b[:len(a)]=a;aud.append(b);durs.append(n);t+=d
v=np.concatenate(aud);v/=np.abs(v).max();N=len(v);T=np.arange(N)/SR
bright=st.get('mood')=='bright';m=np.zeros(N)       # m: hits and clock ticks
x=0
for s,n in zip(st['shots'],durs):      # low hit at each red cut
    if s.get('red'):
        q=int(x*SR);L=min(N-q,int(1.2*SR));y=np.arange(L)/SR;m[q:q+L]+=5*np.sin(2*np.pi*(48*y+6*(1-np.exp(-9*y))))*np.exp(-4*y)
    if bright and s.get('tag'):       # clock tick on each countdown shot
        q=int(x*SR);L=min(N-q,int(.15*SR));y=np.arange(L)/SR;m[q:q+L]+=6*np.sin(2*np.pi*1400*y)*np.exp(-45*y)
    x+=n/FPS
bg=music.make(N,SR,'bright' if bright else 'dark',seed=zlib.crc32(src.stem.encode()))*music.duck(v,SR)
rms=lambda x:np.sqrt((x**2).mean());bg*=rms(v[np.abs(v)>.02])*10**(st.get('music_db',-19)/20)/rms(bg)   # quiet: 19 dB under the voice
mix=.86*v+.05*m+.86*bg;sf.write(w/'a.wav',(mix/np.abs(mix).max()*.95).astype(np.float32),SR)
sf.write(w/'music.wav',(bg/np.abs(mix).max()*.95).astype(np.float32),SR)
f=lambda s:f'{int(s//3600)}:{int(s%3600//60):02}:{s%60:05.2f}'
colour='&H00FFFFFF' if st.get('style')=='classic' else '&H0014FFD2'
(w/'c.ass').write_text('[Script Info]\nPlayResX: 720\nPlayResY: 1280\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: D,Inter ExtraBold,76,'+colour+',&H00000000,&H80000000,1,1,6,2,2,50,50,330\nStyle: T,Inter ExtraBold,50,&H0000D7FF,&H00301808,&H00301808,1,3,16,0,8,40,40,130\nStyle: S,Inter ExtraBold,40,&H00FFFFFF,&H00301808,&H00301808,1,3,12,0,8,40,40,225\n[Events]\nFormat: Layer,Start,End,Style,Text\n'+''.join(f'Dialogue: 0,{f(a)},{f(b)},D,{{\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}}{c}\n' for a,b,c in caps)+''.join(f'Dialogue: 1,{f(a)},{f(b)},{z},{{\\fad(120,0)}}{c}\n' for a,b,z,c in hud))
(w/'plan.json').write_text(json.dumps({**st,'durs':durs,'fps':FPS}));print('seconds',t,'frames',sum(durs))
if '--audio' in sys.argv: sys.exit()
P=[subprocess.Popen(['node',str(R/'render.cjs'),str(w),str(i),'4']) for i in range(4)]
if any([p.wait() for p in P]): sys.exit('render failed')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',str(w/'%05d.jpg'),'-i',str(w/'a.wav'),'-vf',f"ass={w/'c.ass'},scale=1080:1920:flags=lanczos",'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(R/'out'/(src.stem+'.mp4'))],check=True)
