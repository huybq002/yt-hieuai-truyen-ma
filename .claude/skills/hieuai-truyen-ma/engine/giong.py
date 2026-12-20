"""Đo đặc điểm giọng: cao độ, độ lên xuống, nhịp, màu giọng (phổ trung bình), độ sáng."""
import numpy as np,subprocess,sys
SR=16000
def doc(f,ss=None,t=None):
    c=['ffmpeg','-nostdin','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).astype(float)
def f0(x,lo=65,hi=400,N=1024,H=160):
    n=(len(x)-N)//H; 
    if n<1: return np.array([]),np.array([]),np.array([])
    i=np.arange(N)[None]+H*np.arange(n)[:,None]; fr=x[i]*np.hanning(N); fr=fr-fr.mean(1,keepdims=True)
    e=10*np.log10((fr**2).mean(1)+1e-12); S=np.fft.rfft(fr,2*N); ac=np.fft.irfft(np.abs(S)**2)[:,:N]; w=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(N),2*N))**2)[:N]
    ac=ac/(ac[:,:1]+1e-12)/(w/w[0]+1e-3); a,b=SR//hi,SR//lo; seg=ac[:,a:b]; 
    # chọn đỉnh đầu tiên đủ mạnh để tránh lệch quãng tám
    mx=seg.max(1); k=np.array([next((j for j in range(1,s.size-1) if s[j]>=.88*m and s[j]>=s[j-1] and s[j]>=s[j+1]),int(s.argmax())) for s,m in zip(seg,mx)])
    return SR/(k+a),mx,e
BANDS=[(80,200),(200,400),(400,700),(700,1100),(1100,1700),(1700,2600),(2600,3800),(3800,5500),(5500,7800)]
def do(x):
    f,c,e=f0(x); v=(c>.55)&(e>np.percentile(e,95)-28); fv=f[v]; m=np.median(fv); st=12*np.log2(fv/m); st=st[np.abs(st)<11]
    N=1024;n=len(f);i=np.arange(N)[None]+160*np.arange(n)[:,None];P=(np.abs(np.fft.rfft(x[i]*np.hanning(N)))**2)[v].mean(0);fq=np.fft.rfftfreq(N,1/SR)
    B=np.array([10*np.log10(P[(fq>=a)&(fq<b)].mean()+1e-15) for a,b in BANDS]); B-=B.mean()
    # nhịp: đỉnh năng lượng âm tiết
    en=np.convolve(10**(e/20),np.hanning(9)/np.hanning(9).sum(),'same'); pk=sum(1 for j in range(2,n-2) if en[j]==en[j-2:j+3].max() and en[j]>.25*np.percentile(en,95))
    sil=(e<np.percentile(e,95)-30).mean()
    return dict(f0=round(float(m),1),len_xuong=round(float(st.std()),2),sang=int((P*fq).sum()/P.sum()),lang=round(float(sil*100)),dinh_phut=round(pk/(n*.01)*60),pho=B.round(1))
