"""Cắt câu từ file giọng, chỉnh nhịp, đặt lên trục thời gian → ra/thoai.npy, ra/dong.json.
Lời chuẩn là lời trong doan.py; whisper chỉ cho biết GIỜ của từng chữ (dò khớp bằng difflib nên máy nghe sai vài chữ vẫn chạy)."""
import json,subprocess,numpy as np,glob,re,os,sys,difflib
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
from nap import doan,VAI,RA,lay
SR=48000
LOI=[(d[0],d[1],d[2],(d[3] if len(d)>3 else {})) for d in doan.LOI]
chu=lambda s:re.findall(r'\w+',s.replace('|',' '),re.U)
def files(v): # vai nào có giọng thật thì dùng, chưa có thì lấy giọng nháp của riêng vai đó
    return tim('giong',v) or tim('giong-nhap',v)
def tim(kho,v): return sorted(f for f in glob.glob(f'{kho}/*') if re.fullmatch(re.escape(v)+r'(-\d+)?\.(mp3|wav|m4a)',os.path.basename(f)))
def doc48(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-af',f'aresample={SR},'+af,'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def khop(K,W): # gán giờ cho từng chữ chuẩn
    nk=[k.lower() for k in K]; nw=[re.sub(r'\W','',w[0]).lower() for w in W]; G=[None]*len(K)
    for op,a,b,c,d in difflib.SequenceMatcher(None,nk,nw,autojunk=False).get_opcodes():
        if op=='equal':
            for i in range(b-a): G[a+i]=tuple(W[c+i][1:3])
        elif b>a and d>c:
            t0,t1=W[c][1],W[d-1][2]; L=[len(x)+1 for x in K[a:b]]; q=np.cumsum([0]+L)/sum(L)*(t1-t0)+t0
            for i in range(b-a): G[a+i]=(q[i],q[i+1])
    for i in range(len(G)): # chữ bị máy bỏ sót: chen vào khe giữa hai chữ bên cạnh
        if G[i] is None:
            j=i
            while j<len(G) and G[j] is None: j+=1
            t0=G[i-1][1] if i else 0; t1=G[j][0] if j<len(G) else W[-1][2]; n=j-i
            for k in range(n): G[i+k]=(t0+(t1-t0)*k/n,t0+(t1-t0)*(k+1)/n)
    return G
W={};A={}; sai=[]; VN=[]   # VN = các vai còn giọng nháp
for v in dict.fromkeys(d[0] for d in LOI):
    fs=files(v)
    if not fs: sys.exit(f'Thiếu file giọng giong/{v}.mp3 (hoặc chạy lệnh nhap)')
    NHAP=fs[0].startswith('giong-nhap')
    if NHAP: VN.append(v)
    K=[c for d in LOI if d[0]==v for c in chu(d[1])]; o=VAI[v]; ca,nh=(o['nhap_cao'],.91/o['nhap_cao']) if NHAP else (o['cao'],o['nhip'])
    ws=[];xs=[];t=0
    for f in fs:
        x=doc48(f); j=f+'.chu.json'
        if not os.path.exists(j): sys.exit(f'Chưa dò chữ {f}: chạy lệnh chep trước')
        ws+=[(a,b+t,c+t) for a,b,c,_ in json.load(open(j))]; xs+=[x,np.zeros(int(.6*SR))]; t+=len(x)/SR+.6
    if not ws: sys.exit(f'Máy không nghe được chữ nào trong {fs}')
    tl=difflib.SequenceMatcher(None,[k.lower() for k in K],[re.sub(r'\W','',w[0]).lower() for w in ws],autojunk=False).ratio(); sai.append((v,round(tl,3)))
    if NHAP: # giọng nháp: tự ép về nhịp đọc chuẩn
        nh*=(190 if v=='KE' else 165)/(len(K)/(ws[-1][2]-ws[0][1])*60); nh=min(2,max(.55,nh))
    tmp=RA+'/_x.wav'; wavfile.write(tmp,SR,np.concatenate(xs).astype(np.float32)); A[v]=doc48(tmp,f'asetrate={int(SR*ca)},aresample={SR},atempo={nh:.4f}'); os.remove(tmp)
    r=1/(ca*nh); W[v]=[(k,b*r,c*r) for k,(b,c) in zip(K,khop(K,ws))]
def nl(x,n=480): return np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))
E_={v:nl(A[v]) for v in A}; idx={k:0 for k in A}; t=0; seg=[]; subs=[]; tu=[]
def bat_dau(e,u,hi): # whisper hay đặt giờ chữ đầu dòng vào khoảng lặng: dời tới lúc tiếng thật sự bắt đầu
    g=10**(-34/20)*np.percentile(e,99); i=int(u*SR); k=min(len(e),int(min(hi,u+.8)*SR))
    if i>=k or e[i]>g: return u
    w=np.where(e[i:k]>g)[0]; return u+max(0,w[0]/SR-.02) if len(w) else u
for v,txt,g,o in LOI:
    n=len(chu(txt)); i=idx[v]; w=W[v]; ws=w[i:i+n]; idx[v]+=n; x=A[v]; e=E_[v]
    def cat(u,s):
        a,b=int(max(0,u-.12)*SR),int((s+.25)*SR); return a+int(np.argmin(e[a:max(b,a+1)]))
    s0=0 if i==0 else cat(w[i-1][2],w[i][1]); s1=len(x) if i+n>=len(w) else cat(w[i+n-1][2],w[i+n][1])
    y=x[s0:s1].copy(); on=np.where(nl(y)>10**(-42/20)*np.abs(x).max())[0]
    if not len(on): sys.exit(f'Không tìm thấy tiếng cho câu: {txt}')
    a=max(0,on[0]-int(.05*SR)); b=min(len(y),on[-1]+int(.12*SR)); y=y[a:b]; f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3)
    t+=g; off=t-(s0+a)/SR; seg.append(dict(vai=v,bd=t,kt=t+len(y)/SR,y=y,kg=o.get('kg',VAI[v]['kg']))); t+=len(y)/SR; q=0
    for dg in txt.split('|'):
        m=len(chu(dg)); z=ws[q:q+m]; q+=m; subs.append(dict(vai=v,chu=dg.strip(),doan=len(seg)-1,bd=round(max(seg[-1]['bd'],bat_dau(e,z[0][1],z[-1][2])+off),3),kt=round(min(seg[-1]['kt'],z[-1][2]+off),3)))
    tu+=[(v,a_,round(b_+off,2),round(c_+off,2)) for a_,b_,c_ in ws]
TONG=round((t+lay('DUOI',2.4))*30)/30; N=int(round(TONG*SR)); Z=lambda:np.zeros(N)
st={v:Z() for v in A}; kh={}
for s in seg:
    a=int(s['bd']*SR); y=s['y']; y=y*(10**(-20/20)/np.sqrt((y[np.abs(y)>.02*np.abs(y).max()]**2).mean())); y=y[:N-a]; st[s['vai']][a:a+len(y)]+=y; kh.setdefault(s['kg'],Z())[a:a+len(y)]+=y
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x); lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x); R=np.random.default_rng(3)
def vang(x,rt,pre=.02,ct=5200):
    n=int(rt*1.2*SR); d=np.arange(n)/SR; out=[]
    for c in(0,1): ir=lp(hp(R.standard_normal(n)*10**(-3*d/rt),220),ct); out.append(fftconvolve(x,np.concatenate([np.zeros(int(pre*SR)),ir]))[:N])
    return np.array(out)/(np.sqrt(np.mean(np.array(out)**2))/(np.sqrt(np.mean(x**2))+1e-9)+1e-9)
KG={'ke':(70,1,.35,.05),'phong':(90,.95,.4,.08),'tre':(130,.92,.4,.08),'ngoai':(90,.95,1.1,.14)}; S_=np.zeros((2,N))
for k,x in kh.items():
    if k in KG: f,m,rt,w=KG[k]; S_+=hp(x,f)*m+vang(x,rt)*w
    elif k=='xa': S_+=lp(hp(x,220),4600)*.86+vang(x,2.4,.05)*.42
    elif k=='ap': S_+=hp(x,120)*.85+vang(x,1.6,.03)*.34+np.stack([np.roll(x,int(.021*SR)),np.roll(x,int(.034*SR))])*.22
    else: sys.exit('kg không có: '+k)
# CHỐNG RÈ: ghìm đỉnh giọng từ từ (±20 ms) ở đây, để bước chỉnh âm lượng cuối không phải ép đỉnh (ép gấp = tiếng rè)
TRAN=10**((-20+lay('TRAN_DB',0))/20)*3.4; w=int(.02*SR)
g_=np.minimum(1,TRAN/(np.abs(S_).max(0)+1e-9)); g_=uniform_filter1d(minimum_filter1d(g_,w),w); S_=S_*g_
np.save(RA+'/thoai.npy',S_.astype(np.float32))
for i,s in enumerate(subs): nx=subs[i+1]['bd'] if i+1<len(subs) else TONG; s['hien']=round(s['bd']-.04,3); s['an']=round(min(max(s['kt']+.45,s['hien']+1.1),nx-.04),3)
env={v:[round(float(q),4) for q in nl(st[v],int(SR*.035))[::SR//60]] for v in st}
json.dump(dict(tong=TONG,nhap=bool(VN),vai_nhap=VN,doan=[{k:s[k] for k in('vai','bd','kt','kg')} for s in seg],phude=subs,tu=tu,env=env,khop=sai),open(RA+'/dong.json','w'),ensure_ascii=False)
print('CÒN GIỌNG NHÁP: '+', '.join(VN) if VN else 'giọng thật','| dài',round(TONG,2),'giây | khớp lời',sai)
ke=[(d,s) for d,s in zip(LOI,seg) if d[0]=='KE']
if ke: print('người kể:',round(sum(len(chu(d[1])) for d,_ in ke)/sum(s['kt']-s['bd'] for _,s in ke)*60),'chữ/phút (chuẩn 185–195)')
