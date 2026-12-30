"""Bridge Sound draft clips already approved by user to native repo moc/am/khung.
Word boundaries estimated from previously checked cue times; do not claim ASR verification.
Usage: python nap_giong_nhap.py narrator.wav dialogue.wav
"""
import sys,re,json,subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import uniform_filter1d
HERE=Path(__file__).resolve().parent
SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
# parents[0] 3. Dựng, [1] episode, [2] repo
sys.path[:0]=[str(SK/'engine'),str(HERE.parent),str(HERE)]
from doan import LOI
SR=48000; N=30*SR
RA=HERE/'ra';RA.mkdir(exist_ok=True)
TIMES=[(.2,3.2),(3.48,6.62),(6.9,9.27),(9.38,12.42),(12.62,15.44),(15.62,20.44),(20.70,23.67),(23.85,26.1),(26.22,29.8)]
def read(f):
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
    x=sosfilt(butter(2,[85,10500],fs=SR,btype='band',output='sos'),x)
    e=x[np.abs(x)>max(.002,np.percentile(np.abs(x),75)*.3)]
    x*=.10/max(np.sqrt(np.mean(e*e)),1e-8); return .36*np.tanh(x/.36)
st={v:np.zeros(N) for v in ('KE','LANH')}
for v,f,off in [('KE',sys.argv[1],0),('LANH',sys.argv[2],6.5)]:
    x=read(f); i=int(off*SR);x=x[:N-i];st[v][i:i+len(x)]=x
# native stereo base; quiet voice reflections and soft peak control
m=st['KE']+st['LANH']
vv=np.stack([m+.015*np.roll(st['LANH'],1450),m+.015*np.roll(st['LANH'],1910)])
np.save(RA/'thoai.npy',vv.astype(np.float32))
env={v:np.sqrt(np.maximum(0,uniform_filter1d(x*x,int(.035*SR))))[::SR//60].round(5).tolist() for v,x in st.items()}
subs=[];tu=[];ds=[]
for i,((v,txt,_,*___),(a,b)) in enumerate(zip(LOI,TIMES)):
    ds.append({'vai':v,'bd':a,'kt':b,'kg':'ke' if v=='KE' else 'phong'})
    subs.append({'vai':v,'chu':txt,'doan':i,'bd':a,'kt':b})
    words=re.findall(r'\w+',txt,re.U); weights=[len(w)+1 for w in words]
    q=np.cumsum([0]+weights)/sum(weights)*(b-a)+a
    tu += [(v,w,round(q[j],3),round(q[j+1],3)) for j,w in enumerate(words)]
json.dump({'tong':30.0,'nhap':True,'vai_nhap':['KE','LANH'],'doan':ds,'phude':subs,'tu':tu,'env':env,'khop':[]},open(RA/'dong.json','w'),ensure_ascii=False)
