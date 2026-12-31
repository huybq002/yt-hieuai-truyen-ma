"""Intro gốc Truyện Ma – Vùng Núi. Render 192 khung độc lập/6,4 s; không có lời truyện."""
import argparse, math, random, subprocess, tempfile, json
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

W,H,FPS,SR=1920,1080,30,48000
N=192; DUR=N/FPS
SK=Path(__file__).resolve().parents[1]
SOUND=SK/'assets/am-thanh'
FONT='Noto Serif'
def clamp(x): return max(0,min(1,x))
def ease(x):
    x=clamp(x);return x*x*(3-2*x)
def run(*cmd): subprocess.run(cmd,check=True)
def fmt(x):return f'{x:.2f}'
def ridge(points,color,dy=0,dx=0):
    return '<path d="M'+ ' L'.join(f'{x},{y}' for x,y in points)+' L1920,1080 L0,1080Z" fill="'+color+'" transform="translate('+fmt(dx)+','+fmt(dy)+')"/>'
def tree(x,y,s,ink='#101a1b',bright='#354640'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-29,0 Q-7,-119 -17,-237 L-3,-372 10,-382 17,-246 Q11,-130 23,0Z" fill="{ink}"/><path d="M2,-226 Q-90,-246 -111,-314 L-125,-322 Q-91,-234 -4,-195 M9,-280 Q82,-300 118,-365 L128,-365 Q104,-283 13,-246 M-5,-143 Q-66,-157 -105,-219" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/><path d="M17,-246 Q11,-130 23,0" stroke="{bright}" stroke-width="3.0" opacity=".6" fill="none"/><path d="M-125,-322 Q-140,-355 -169,-370 M128,-365 Q156,-386 170,-413 M-105,-219 Q-120,-247 -153,-258" stroke="{ink}" fill="none" stroke-width="6" stroke-linecap="round"/></g>'
def pine(x,y,s,color):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-3,0V-95H3V0Z M0,-177 -40,-99 -16,-103 -50,-58 -20,-64 -63,-14 63,-14 20,-64 50,-58 16,-103 40,-99Z" fill="{color}"/></g>'
def svg(i):
    t=i/FPS;u=t/DUR
    sky='<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#111c2b"/><stop offset=".5" stop-color="#344c59"/><stop offset="1" stop-color="#75908c"/></linearGradient><radialGradient id="moon"><stop stop-color="#e2e7cf" stop-opacity=".2"/><stop offset=".45" stop-color="#c6d8c6" stop-opacity=".12"/><stop offset="1" stop-color="#bdcec6" stop-opacity="0"/></radialGradient><radialGradient id="lamp"><stop stop-color="#ffdc9c" stop-opacity=".8"/><stop offset=".23" stop-color="#ecad61" stop-opacity=".28"/><stop offset="1" stop-color="#b87b39" stop-opacity="0"/></radialGradient><linearGradient id="fog" x2="0" y2="1"><stop stop-color="#9fbabb" stop-opacity="0"/><stop offset=".45" stop-color="#a7c0bb" stop-opacity=".24"/><stop offset="1" stop-color="#9fbabb" stop-opacity="0"/></linearGradient><linearGradient id="land" x2="0" y2="1"><stop stop-color="#243c3e"/><stop offset="1" stop-color="#0b1518"/></linearGradient><radialGradient id="vign"><stop offset=".44" stop-color="#091012" stop-opacity="0"/><stop offset="1" stop-color="#05090e" stop-opacity=".72"/></radialGradient><linearGradient id="title" x2="0" y2="1"><stop stop-color="#f2e9d6"/><stop offset="1" stop-color="#b6bdac"/></linearGradient></defs>'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+sky+'<rect width="1920" height="1080" fill="url(#sky)"/>'
    s+='<circle cx="1458" cy="207" r="264" fill="url(#moon)"/><circle cx="1458" cy="207" r="68" fill="#d5dfcb" opacity=".8"/>'
    for x,y,r in [(1450,204,14),(1475,230,9),(1428,184,11)]:s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#aabeb3" opacity=".30"/>'
    s+=ridge([(-50,540),(110,411),(238,462),(387,261),(510,413),(653,330),(804,431),(960,235),(1045,300),(1138,208),(1275,353),(1395,311),(1576,464),(1695,338),(1940,520)],'#526b70',3*u,-8*u)
    s+=ridge([(-50,630),(135,445),(275,429),(415,572),(545,394),(730,477),(875,432),(1048,565),(1205,365),(1340,402),(1475,542),(1648,411),(1935,542)],'#39545a',8*u,-18*u)
    s+=ridge([(-40,750),(179,548),(347,593),(496,508),(688,635),(865,568),(1024,663),(1220,540),(1477,606),(1590,514),(1935,645)],'#2a4548',10*u,-27*u)
    # Curved road and mountain settlement. Motion is real parallax at each 1/30 s.
    s+='<path d="M0,796 Q245,688 450,725 T933,780 Q1280,630 1500,700 T1920,738V1080H0Z" fill="url(#land)"/><path d="M1103,1080 Q922,1008 1042,945 Q1119,895 1011,839 Q955,802 1080,755 Q995,793 1042,832 Q1185,898 1090,961 Q1003,1007 1301,1080Z" fill="#52615b" opacity=".4"/>'
    rng=random.Random(1947)
    for j in range(57):
        x=rng.uniform(-20,1940);y=rng.uniform(630,790);sc=rng.uniform(.22,.75)
        if 880<x<1200:continue
        s+=pine(x-13*u,y,sc,'#213b3a' if j%3 else '#294744')
    for j in range(3):
        x=1170+j*154; y=784+j*12
        s+=f'<g transform="translate({x},{y}) scale(.8)"><path d="M-95,3V-66H88V3Z" fill="#17272a" stroke="#41524b" stroke-width="3"/><path d="M-111,-63 -18,-130 107,-62Z" fill="#111f22" stroke="#53625b" stroke-width="3"/><path d="M-57,0V42 M52,0V42" stroke="#142326" stroke-width="9"/><rect x="-14" y="-47" width="25" height="32" fill="#e4b66c" opacity="{.58+.1*math.sin(t*3+j):.2f}"/><circle cx="-3" cy="-30" r="80" fill="url(#lamp)" opacity=".32"/></g>'
    for j in range(3):
        y=540+j*130;dx=math.sin(t*.43+j)*103
        s+=f'<path d="M-200,{y} Q260,{y-55} 700,{y+15} T1480,{y+8} T2150,{y-13} V{y+130} Q1450,{y+91} 835,{y+133} T-200,{y+102}Z" transform="translate({dx:.1f},0)" fill="url(#fog)" opacity="{.65-j*.12}"/>'
    s+=tree(70-44*u,1075,2.1)+tree(1884-36*u,1110,2.15)
    s+='<path d="M0,1024 Q240,986 425,1038 T792,1080H0Z M1920,995 Q1740,999 1500,1080H1920Z" fill="#0a1518"/>'
    s+='<rect width="1920" height="1080" fill="url(#vign)"/>'
    # Count in a dark, high-contrast title area, then brand lockup.
    def txt(y,size,word,weight=500,color='#e7e4d5',extra=''):
        return f'<text x="960" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="{weight}" font-size="{size}" fill="{color}" {extra}>{word}</text>'
    if t<3.6:
        num=3-min(2,max(0,int(t-.6))) if t>=.6 else 3
        stage=max(0,t-.6);frac=stage%1; al=ease(t/.35)
        s+=f'<g opacity="{al:.3f}"><circle cx="960" cy="495" r="151" fill="#071014" fill-opacity=".67" stroke="#a3ada4" stroke-width="1.5" stroke-opacity=".6"/><circle cx="960" cy="495" r="151" pathLength="100" stroke-dasharray="{100*(1-frac):.2f} 100" transform="rotate(-90 960 495)" stroke="#b7cfbe" stroke-width="4" fill="none" stroke-linecap="round"/>'
        s+=txt(551,142,str(num),700)+txt(741,32,'TRUYỆN SẮP BẮT ĐẦU',600,'#e0e4d7','letter-spacing="3"')+'</g>'
    else:
        a=ease((t-3.6)/.38);y=11*(1-a)
        s+=f'<g opacity="{a:.3f}" transform="translate(0,{y:.2f})"><rect x="428" y="350" width="1064" height="335" rx="12" fill="#0a1317" opacity=".43"/><path d="M710,510 L1210,510" stroke="#8eaa97" stroke-width="1.5" opacity=".55"/>'
        s+=txt(480,110,'TRUYỆN MA',700,'url(#title)','stroke="#172326" stroke-width="1.5" paint-order="stroke"')+txt(580,52,'VÙNG NÚI',600,'#c9d5c6','letter-spacing="10"')+'</g>'
    fade=ease((t-(DUR-.33))/.33)
    s+=f'<rect width="1920" height="1080" fill="#070b10" opacity="{fade:.3f}"/></svg>'
    return s
def pcm_read(path,secs):
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-t',str(secs),'-ac','2','-ar',str(SR),'-f','f32le','-'])
    return np.frombuffer(raw,dtype=np.float32).reshape(-1,2)
def envelope(t,attack=.25,release=.5):return np.minimum(1,t/attack)*np.minimum(1,(t[-1]-t)/release)
def audio(path):
    # Original non-melodic drone, and verified locally available CC0 wind/knock.
    t=np.arange(N*1600)/SR; mix=np.zeros((len(t),2),np.float32)
    wind=pcm_read(SOUND/'gio.ogg',DUR)
    if len(wind)<len(t):wind=np.tile(wind,(math.ceil(len(t)/len(wind)),1))
    wind=signal.sosfilt(signal.butter(2,[90,1800],btype='bandpass',fs=SR,output='sos'),wind[:len(t)],axis=0)
    wind=wind/max(.001,np.sqrt(np.mean(wind**2)));mix+=wind*.035
    drone=(.50*np.sin(2*np.pi*47*t)+.24*np.sin(2*np.pi*71.2*t+.18*np.sin(2*np.pi*.4*t))+.14*np.sin(2*np.pi*119.4*t))*.08
    mix+=np.column_stack((drone,drone*.92))
    knock=pcm_read(SOUND/'go.ogg',.42);knock=knock/max(.001,np.max(abs(knock)))
    for k,p in enumerate([.65,1.65,2.65]):
        a=int(p*SR);x=knock*np.exp(-np.arange(len(knock))/SR*5)[:,None]*.12
        mix[a:a+len(x)]+=x*np.array([.85,1.0]) if k%2 else x*np.array([1.0,.85])
    z=np.maximum(t-3.6,0);sting=(np.sin(2*np.pi*62*z)+.38*np.sin(2*np.pi*110*z))*np.exp(-z*2.6)*np.minimum(1,z/.04)*(t>=3.6)*.12
    mix+=np.column_stack((sting,sting))
    mix*=envelope(t,.25,.45)[:,None]
    wavfile.write(path,SR,(np.clip(mix,-.8,.8)*32767).astype(np.int16))
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
def render(output):
    output=Path(output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        p=Path(tmp)
        for i in range(N):(p/f'{i:04d}.svg').write_text(svg(i),encoding='utf8')
        audio(p/'intro.wav')
        run('ffmpeg','-y','-v','error','-framerate','30','-i',str(p/'%04d.svg'),'-i',str(p/'intro.wav'),'-map','0:v','-map','1:a','-vf','format=yuv420p','-c:v','libx264','-threads','6','-preset','fast','-crf','17','-frames:v',str(N),'-af','loudnorm=I=-17:TP=-2:LRA=7,aresample=48000','-c:a','aac','-b:a','192k','-t',str(DUR),'-movflags','+faststart',str(output))
    v=next(x for x in probe(output)['streams'] if x['codec_type']=='video')
    assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(W,H,'30/1',N)
    print('Intro 6,4s / 192 frames verified',flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('output',type=Path);a.add_argument('--svg',type=int);o=a.parse_args()
    if o.svg is not None:o.output.write_text(svg(o.svg),encoding='utf8')
    else:render(o.output)
