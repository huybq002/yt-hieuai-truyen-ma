"""Layered 48 kHz stereo. CC0 field recordings + original repo-style drone.
Usage: python mix_v2.py narrator.wav dialogue.wav output.wav
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import gaussian_filter1d
from scipy.io import wavfile
SR=48000; N=30*SR; t=np.arange(N)/SR
rng=np.random.default_rng(444)
HERE=Path(__file__).resolve().parent
SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
AS=SK/'assets/am-thanh'; CC=HERE.parent/'am-thanh'
OLD=SK.parents[2]/'Nắm cơm sau lễ bỏ mả/3. Dựng/am-thanh'
def decode(path,n=1):
 b=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac',str(n),'-ar',str(SR),'-f','f32le','-'])
 return np.frombuffer(b,np.float32).astype(float).reshape(-1,n).squeeze()
def rms(x):return np.sqrt(np.mean(x*x)+1e-12)
def db(a):return 10**(a/20)
def band(x,a,b):return sosfilt(butter(2,[a,b],fs=SR,btype='band',output='sos'),x,axis=0)
def level(x,a):return x*(db(a)/max(rms(x),1e-8))
def fade(x,d=.06):
 k=min(int(SR*d),len(x)//2);x=x.copy();shape=(k,)+(1,)*(x.ndim-1)
 x[:k]*=np.linspace(0,1,k).reshape(shape);x[-k:]*=np.linspace(1,0,k).reshape(shape);return x
def add(buf,x,at,pan=0):
 i=int(at*SR);x=x[:max(0,N-i)]
 if x.ndim==1:x=np.stack([x*np.sqrt(1-pan),x*np.sqrt(1+pan)],axis=1)
 buf[i:i+len(x)]+=x
def env(points):return np.interp(t,*zip(*points))
def tiled(x):
 return np.tile(x,(N//len(x)+1,1) if x.ndim==2 else N//len(x)+1)[:N]
def speech(x):
 # High-pass rumble, reduce harsh sibilance smoothly, gentle peak compression.
 y=band(x,85,10500)
 y-=.24*band(y,5500,9200)
 active=y[np.abs(y)>max(.002,np.percentile(np.abs(y),75)*.3)]
 y=y*db(-16)/max(rms(active),1e-8)
 return .65*np.tanh(y/.65)
voice=np.zeros((N,2))
vo=decode(sys.argv[1])[:N]; wh=decode(sys.argv[2]); add(voice,fade(speech(vo),.045),0);add(voice,fade(speech(wh),.025),6.50,.04)
# Voice-driven ducking on ambience; 30ms fast detection, smoother attack/release.
block=480
vr=np.sqrt(np.mean(voice.reshape(-1,block,2)**2,axis=(1,2))+1e-12)
duck=np.interp(t,np.arange(len(vr))*.01,gaussian_filter1d(np.clip((vr-.013)/.10,0,1),3))
amb=np.zeros((N,2))
rain=decode(CC/'rain_cc0.ogg',2)[:N]
if len(rain)<N:rain=tiled(rain)
out=env([(0,.85),(3.25,.9),(3.55,.43),(6.35,.22),(6.85,.12),(9.3,.36),(12.48,.30),(13.1,.12),(15.55,.23),(18.15,.09),(19.4,.13),(20.55,.26),(28,.20),(30,0)])
amb+=level(band(rain,110,7200),-27)*out[:,None]
wind=level(band(tiled(decode(AS/'gio.ogg')),100,1800),-34)
amb+=np.stack([wind,np.roll(wind,973)],axis=1)*out[:,None]
# Existing licensed sounds: subtle stream under house, distant thunder, insects.
if (OLD/'suoi.ogg').exists():
 water=level(band(tiled(decode(OLD/'suoi.ogg')),190,3900),-31)
 amb+=np.stack([water,np.roll(water,1311)],axis=1)*env([(0,1),(3.1,.85),(3.6,.19),(13,.1),(28,.11),(30,0)])[:,None]
thunder=level(band(decode(AS/'sam.ogg'),48,850),-33);add(amb,fade(thunder[:int(2.8*SR)],.3),.55,-.55)
insects=level(band(tiled(decode(AS/'de.ogg')),1800,6400),-38)
amb+=np.stack([insects,np.roll(insects,700)],axis=1)*out[:,None]*.65
sfx=np.zeros((N,2))
def cue(path,at,lev,pan=0,cut=None,bandpass=(95,8500)):
 x=decode(path)
 if cut:x=x[int(cut[0]*SR):int(cut[1]*SR)]
 x=fade(.24*np.tanh(level(band(x,*bandpass),lev)/.24),.018)
 add(sfx,x,at,pan)
 # diffuse early reflections (short, low); place rather than swamp speech
 add(sfx,x*.17,at+.056,-pan*.35)
 add(sfx,x*.09,at+.114,pan*.2)
cue(CC/'cloth_cc0.mp3',6.13,-27,.55)
cue(CC/'creak_cc0.mp3',12.53,-25,.62)
cue(CC/'cloth_cc0.mp3',16.2,-29,.63)
cue(CC/'cloth_cc0.mp3',19.36,-24,.18)
if (OLD/'que.ogg').exists():cue(OLD/'que.ogg',17.55,-31,.72,cut=(0,.85),bandpass=(180,5200))
cue(AS/'khuc.ogg',19.78,-31,.42,cut=(0,.5))
# Carefully placed breath, only nonverbal field recording and no extra dialogue.
if (OLD/'tho_nang.ogg').exists():cue(OLD/'tho_nang.ogg',20.5,-34,-.27,cut=(0,1.25),bandpass=(120,3700))
# Low-frequency heartbeat and an original sustained score, using existing repo method.
dr=np.zeros((N,2))
for c in range(2):
 x=np.zeros(N)
 for f in [49.0,73.4,97.9,103.8]:
  for k in (1,2,3):x+=np.sin(2*np.pi*f*k*t*(1+rng.uniform(-.0018,.0018))+rng.uniform(0,6.28))/k**1.6*(.8+.2*np.sin(2*np.pi*.11*t+c))
 dr[:,c]=level(x,-31)
music=dr*env([(0,0),(3.4,.13),(6.1,.32),(6.65,0),(9.3,.23),(12.5,.54),(15.4,.75),(17.9,.85),(18.5,.22),(19.4,.0),(20.53,.7),(23.8,.89),(28,1),(29.5,.28),(30,0)])[:,None]
for at in (14.7,15.7,16.7,17.55,18.25,19.04,19.63,20.55):
 d=np.arange(int(.32*SR))/SR
 x=np.sin(2*np.pi*(63*d-24*d*d))*np.exp(-d*11)*np.sin(np.pi*np.clip(d/.04,0,1)/2)
 add(sfx,level(x,-31),at,0)
# Shadow rising: nonmelodic reverse texture and restrained low stinger at touch.
dur=1.75; d=np.arange(int(dur*SR))/SR
x=band(rng.normal(size=len(d)),340,1650)*np.sin(np.pi*d/dur)**2
add(sfx,level(x,-35),17.8,.65)
d=np.arange(int(1.1*SR))/SR
x=np.sin(2*np.pi*(84*d-18*d*d))*np.exp(-d*4)*np.sin(np.pi*np.clip(d/.08,0,1)/2)
add(sfx,level(x,-25),19.65,.12)
amb*= (1-.35*duck)[:,None];music*=(1-.48*duck)[:,None];sfx*=(1-.12*duck)[:,None]
out=voice+amb+music+sfx
# Rare remaining peaks, softly shaped; no hard clipping.
peak=np.abs(out);out=np.sign(out)*np.where(peak>.55,.55+.21*np.tanh((peak-.55)/.21),peak)
wavfile.write(sys.argv[3],SR,fade(out,.035).astype(np.float32))
print('RMS dB voice/ambient/music/effects:',*[round(20*np.log10(rms(x)),1) for x in (voice,amb,music,sfx)])
