"""Demo audio mix based on engine/am.py: original low drone + procedural rain/water
and licensed CC0 sounds in repo. Usage: python mix_demo.py narration.wav whisper.wav mix.wav."""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;N=30*SR;t=np.arange(N)/SR
rng=np.random.default_rng(444)
SK=Path(__file__).resolve().parents[3]/'.claude/skills/hieuai-truyen-ma'
AS=SK/'assets/am-thanh'
def decode(path):
    b=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar',str(SR),'-f','f32le','-'])
    return np.frombuffer(b,np.float32).astype(float)
def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
def db(a): return 10**(a/20)
def band(x,a,b):return sosfilt(butter(2,[a,b],fs=SR,btype='band',output='sos'),x)
def norm(x,a):return x*(db(a)/max(rms(x),1e-8))
def fade(x,d=.06):
 k=min(int(SR*d),len(x)//2); x=x.copy();shape=(k,)+(1,)*(x.ndim-1);x[:k]*=np.linspace(0,1,k).reshape(shape);x[-k:]*=np.linspace(1,0,k).reshape(shape);return x
def add(buf,x,at,pan=0):
 i=int(at*SR);x=x[:max(0,N-i)];buf[i:i+len(x),0]+=x*np.sqrt(1-pan);buf[i:i+len(x),1]+=x*np.sqrt(1+pan)
# Voice separate, aligned with the demo shot list.
vo=decode(sys.argv[1])[:N]; vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]
wh=decode(sys.argv[2]); voice=np.zeros((N,2))
def speech(x):
 # gentle saturation, no hard digital clipping; active RMS target
 active=x[np.abs(x)>max(.002,np.percentile(np.abs(x),75)*.3)]
 y=x*db(-15)/max(rms(active),1e-9)
 return .73*np.tanh(y/.73)
add(voice,fade(speech(vo),.03),0);add(voice,fade(speech(wh),.03),6.50)
# rain and wind, lowered indoors
env=np.interp(t,[0,3.37,4.0,12.1,12.55,15.3,20.5,29.5,30],[1,.8,.40,.40,.14,.42,.40,.30,0])
amb=np.stack([norm(band(rng.normal(size=N),400,6800),-35),norm(band(rng.normal(size=N),400,6800),-35)],axis=1)*env[:,None]
wind=decode(AS/'gio.ogg'); wind=np.tile(wind,N//len(wind)+1)[:N]; wind=norm(band(wind,110,1600),-40)*env
amb+=np.stack([wind,np.roll(wind,877)],axis=1)
# rain taps / ripple under house, restrained
for a in np.arange(.15,3.5,.32):
 x=band(rng.normal(size=int(.24*SR)),240,1500)*np.sin(np.linspace(0,np.pi,int(.24*SR)))**2
 add(amb,norm(x,-32),float(a),float(rng.uniform(-.8,.8)))
# Eerie original sustained tone using repo's procedural method, no borrowed melody.
dr=np.zeros((N,2))
for c in range(2):
 x=np.zeros(N)
 for f in [49.0,73.4,97.9,103.8]:
  for k in (1,2,3):
   x+=np.sin(2*np.pi*f*k*t*(1+rng.uniform(-.0018,.0018))+rng.uniform(0,6.28))/k**1.6*(.8+.2*np.sin(2*np.pi*.11*t+c))
 dr[:,c]=norm(x,-36)
dnen=np.interp(t,[0,3,5.9,6.35,6.8,9.2,12.5,15.7,19.5,20.4,26,29.5,30],[.15,.6,.85,.1,.03,.38,.8,.95,1.3,.65,.85,.3,0])
music=dr*dnen[:,None]
# cloth, creak and low cue; effects quieter than narration
sfx=np.zeros((N,2))
for tt,d in [(6.38,.47),(13.8,.65),(17.7,.7),(18.6,.37)]:
 n=int(d*SR);x=band(rng.normal(size=n),600,2800)*np.sin(np.linspace(0,np.pi,n))**1.8
 add(sfx,norm(x,-30),tt,.28)
creak=norm(decode(AS/'ket.ogg'),-36);add(sfx,fade(creak),12.5,.25)
d=np.arange(int(1.2*SR))/SR;low=np.sin(2*np.pi*(78*d-14*d*d))*np.exp(-d*3)*np.sin(np.pi*np.clip(d/.11,0,1)/2)
add(sfx,norm(low,-29),19.25,.10)
out=voice+amb+music+sfx
wavfile.write(sys.argv[3],SR,fade(out,.035).astype(np.float32))
print('relative RMS dB voice/amb/music/sfx',*[round(20*np.log10(rms(x)),1) for x in (voice,amb,music,sfx)])
