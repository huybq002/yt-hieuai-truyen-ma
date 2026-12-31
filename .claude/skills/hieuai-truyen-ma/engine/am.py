"""Nhạc nền + tiếng động TỰ TỔNG HỢP (không dùng âm thanh của ai), trộn với thoại → ra/mix.wav và các lớp ra/gi_*.wav
Tự suy từ doan.py: cột 3–4 của mỗi cảnh = không gian tiếng + kiểu nhạc; ma(M) = lúc ma mở mắt/cất tiếng; tieng(M) = tiếng động đúng lúc; chinh_am(M) = chỉnh tay."""
import numpy as np,json,os,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
from nap import doan,tap,RA,lay
from moc import J,PD,T,M,CANH,CAT,MA,TOI
SR=48000; TG=J['tong']; N=round(TG*SR); tt=np.arange(N)/SR; HAT=lay('HAT_NHAC',7); R=np.random.default_rng(HAT)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x); hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
db=lambda d:10**(d/20)
def chuan(x): return x/(np.sqrt(np.mean(x**2))+1e-9)
def dat_(buf,x,t,g=1,pan=0):
    i=int(t*SR);
    if i>=N or i<0: return
    x=x[:N-i]; buf[0,i:i+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.414; buf[1,i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.414
def ir(rt,cat=4500,pre=.015,n2=2):
    n=int(rt*SR*1.15);d=np.arange(n)/SR; return [np.concatenate([np.zeros(int(pre*SR)),lp(R.standard_normal(n)*10**(-3*d/rt),cat)])/np.sqrt(n/6) for _ in range(n2)]
def vang(b,rt,wet,cat=4500): k=ir(rt,cat); return b+wet*np.stack([fftconvolve(b[c],k[c])[:N] for c in(0,1)])
def nhieu_hong(n): # ồn nâu nhẹ
    x=np.fft.rfft(R.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); return chuan(np.fft.irfft(x/np.maximum(f,30)**.5,n))
Z=np.zeros; SFX=Z((2,N)); NEN=Z((2,N)); NH=Z((2,N))
# ---------- các lớp không gian (dB; -80 = tắt) ----------
AMB={'dem_nuoc':dict(de=4,nuoc=2),'dem':dict(de=4,gio=-8),'trong_nha':dict(lua=-3,de=-18,nuoc=-22),'nha_den':dict(de=-12,gio=-16),'ngay_mua':dict(mua=-1,nuoc=-4),'ngay_nuoc':dict(chim=-2,nuoc=0,gio=-6),'ngay':dict(chim=0,gio=-3),'mua_dem':dict(muato=0,de=-22),'rung_dem':dict(de=0,gio=2),'im':{}}
AMB.update(lay('AMB_THEM',{}))
NHAC={'im':{},'mo':dict(d1=-9),'tram':dict(d1=-2),'cang':dict(d1=-2,d2=-5,day=-9),'am':dict(d3=-1,dan=0),'am_nhe':dict(d3=-6,dan=-3)}
LECH={}   # phần cộng thêm theo mốc: lớp → [(giây,dB)…]
def them(lop,moc): LECH.setdefault(lop,[]).append(sorted(moc))
def duong(lop,bang,cot,len_,xuong):
    """đường âm lượng của một lớp theo từng cảnh, có lên/xuống mềm"""
    x=[];y=[];cu=None
    for c in CANH:
        v=bang[c[cot]].get(lop,-80) if c[cot] in bang else None
        if v is None: raise SystemExit(f'Không có kiểu “{c[cot]}” – chọn trong {list(bang)}')
        if v!=cu:
            if cu is None: x+=[0];y+=[v]
            else: k=len_ if v>cu else xuong; x+=[max(x[-1]+.001,c[0]-.05),max(x[-1]+.002,c[0]-.05)+k];y+=[cu,v]
            cu=v
    d=np.interp(tt,x,y)
    nhom='nhac' if cot==3 else 'nen'
    for k in (lop,nhom):
        for m in LECH.get(k,[]): a,b=zip(*m); d=d+np.interp(tt,a,b)
    return db(d)*(d>-75)
# ---------- tiếng thu thật CC0 (assets/am-thanh, xem NGUON.md); thiếu tệp thì dùng tiếng tự tổng hợp ----------
KHO_MO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','am-thanh')
KHO_TAP=os.path.join(os.path.dirname(os.getcwd()),'am-thanh')  # tiếng tìm riêng theo kịch bản của tập (3. Dựng/am-thanh), ưu tiên hơn tiếng của skill
def thu(ten):
    f=next((f for f in(os.path.join(K,ten+'.ogg') for K in(KHO_TAP,KHO_MO)) if os.path.exists(f)),None)
    if not f: return None
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    k=min(int(.008*SR),len(x)//4); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); return x/(np.abs(x).max()+1e-9)
def vong(x,rms):
    """lặp một đoạn nền cho hết phim (nối chồng mờ 1 giây), hai tai lệch nhau cho rộng; đỉnh lẻ được nén mềm để không rè"""
    k=min(SR,len(x)//4); x=sosfilt(butter(2,90,'high',fs=SR,output='sos'),x); doan=x[:-k].copy(); doan[:k]=x[:k]*np.sqrt(np.linspace(0,1,k))+x[-k:]*np.sqrt(np.linspace(1,0,k))
    y=np.tile(doan,N//len(doan)+2)[:N]*rms/(np.sqrt(np.mean(doan**2))+1e-9); y=rms*6*np.tanh(y/(rms*6))
    return np.stack([y,np.roll(y,len(doan)//2)])
NEN_THU={l:thu(l) for l in('de','gio','lua')}
# ---------- con ma: im bặt rồi mới tới ----------
for m in MA:
    G,im,toi=m.get('mo'),m.get('goi'),m.get('toi'); sau=toi[1] if toi else (im or G)+3
    if G is not None: them('nen',[(0,0),(G-.9,0),(G-.35,-36),(sau,-40),(sau+.15,0)]); them('nhac',[(0,0),(G-.9,0),(G-.42,-24),(G,2),((im or sau)-1.1,0)])
    if im is not None: them('nhac',[(0,0),(im-1.1,0),(im-.35,-80),((toi[0] if toi else im+1.6)-.01,-80),((toi[0] if toi else im+1.6)+.01,0)]); them('nen',[(0,0),(im-1.0,0),(im-.2,-40),(sau,-40),(sau+.15,0)])
for a,b in lay('LANG_AM',[]) : them('nhac',[(0,0),(a-.3,0),(a+.1,-80),(b-.1,-80),(b+.4,0)]); them('nen',[(0,0),(a-.3,0),(a+.05,-40),(b-.1,-40),(b+.4,0)])
if hasattr(doan,'chinh_am'):
    for k,m in doan.chinh_am(M).items(): them(k,m)
them('nhac',[(0,0),(TG-1.2,0),(TG,-60)] if lay('TAT_DEN',True) else [(0,0),(TG,0)]); them('nen',[(0,0),(TG-1,0),(TG,-34)] if lay('TAT_DEN',True) else [(0,0),(TG,0)])
if lay('MO_DEN',True): them('nhac',[(0,-40),(.8,-9),(3,0)])
dung=lambda cot,bang,lop:any(bang.get(c[cot],{}).get(lop,-80)>-75 for c in CANH)
A_=lambda l:duong(l,AMB,2,.18,.12)
# ---- nền đêm: dế + ếch nhái + nước vỗ
def de(f,k,rate,seed):
    r=np.random.default_rng(seed); p=(tt*rate)%1; xung=(np.sin(2*np.pi*tt*k)>.1)*np.clip(1-abs(p-.3)/.28,0,1); return np.sin(2*np.pi*f*tt+.4*np.sin(2*np.pi*tt*31))*xung*(.75+.25*np.sin(2*np.pi*tt*.13+seed))
if NEN_THU['de'] is not None and dung(2,AMB,'de'): NEN+=vong(NEN_THU['de'],.006)*A_('de')
elif dung(2,AMB,'de'):
    dem=np.stack([de(4250,42,1.35,1)*.8+de(4730,55,.9,2)*.35,de(4380,45,1.2,3)*.6+de(4900,50,1.05,4)*.5])*.012
    ech=Z((2,N)); t=.3
    while t<TG and lay('ECH',True):
        k=R.integers(2,5); f=R.uniform(260,420); pan=R.uniform(-.8,.8); g=R.uniform(.25,1)
        for j in range(k):
            n=int(.13*SR); d=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*R.uniform(38,44)*d))*.5+.5; y=bp(R.standard_normal(n)*.3+np.sin(2*np.pi*f*d*(1-.4*d)),f*.7,f*2.4)*x*np.sin(np.pi*d/.13)**.7
            dat_(ech,y*.028*g,t+j*.21,1,pan)
        t+=R.uniform(.7,2.1)
    NEN+=(dem+vang(ech,1.6,.5))*A_('de')
if dung(2,AMB,'nuoc'):
    nuoc=Z((2,N)); t=0
    while t<TG-1:
        n=int(R.uniform(.7,1.3)*SR); d=np.linspace(0,1,n); y=bp(R.standard_normal(n),R.uniform(250,450),R.uniform(900,1500))*np.sin(np.pi*d)**2; dat_(nuoc,y*.022,t,1,R.uniform(-.7,.7)); t+=R.uniform(.5,1.2)
    NEN+=nuoc*A_('nuoc')
if NEN_THU['lua'] is not None and dung(2,AMB,'lua'): NEN+=vong(NEN_THU['lua'],.009)*A_('lua')
elif dung(2,AMB,'lua'):
    lu=lp(nhieu_hong(N),260)*.016*(1+.5*np.sin(2*np.pi*tt*.7)); cr=Z((2,N)); t=0
    while t<TG: n=int(R.uniform(.004,.02)*SR); y=bp(R.standard_normal(n+200),1400,7000)[:n]*np.exp(-np.linspace(0,6,n)); dat_(cr,y*R.uniform(.02,.11),t,1,R.uniform(-.5,.3)); t+=R.exponential(.11)
    NEN+=(np.stack([lu,lu])+cr)*A_('lua')
MUA_THU=thu('rain_cc0') if lay('AM_V4',False) else None
if MUA_THU is not None and dung(2,AMB,'mua'): NEN+=vong(MUA_THU,.012)*A_('mua')
elif dung(2,AMB,'mua'): NEN+=(np.stack([hp(nhieu_hong(N),1200),hp(nhieu_hong(N),1200)])*.017+np.stack([bp(nhieu_hong(N),200,700),bp(nhieu_hong(N),200,700)])*.010*(1+.5*np.sin(2*np.pi*tt*.17)))*A_('mua')
if MUA_THU is not None and dung(2,AMB,'muato'): NEN+=vong(MUA_THU,.021)*A_('muato')
elif dung(2,AMB,'muato'): NEN+=(np.stack([hp(nhieu_hong(N),700),hp(nhieu_hong(N),700)])*.035+np.stack([lp(nhieu_hong(N),300)]*2)*.021*(1+.4*np.sin(2*np.pi*tt*.11)))*A_('muato')
if NEN_THU['gio'] is not None and dung(2,AMB,'gio'): NEN+=vong(NEN_THU['gio'],.012)*A_('gio')
elif dung(2,AMB,'gio'):
    w=1+.6*np.sin(2*np.pi*tt*.09)+.4*np.sin(2*np.pi*tt*.23+1); NEN+=np.stack([bp(nhieu_hong(N),180,620),bp(nhieu_hong(N),220,700)])*.022*w.clip(.15)*A_('gio')
if dung(2,AMB,'chim'):
    ch=Z((2,N)); t=.4
    while t<TG:
        f=R.uniform(2600,4400); pan=R.uniform(-.8,.8); g=R.uniform(.2,1)
        for j in range(R.integers(2,6)): n=int(.075*SR); d=np.arange(n)/SR; dat_(ch,np.sin(2*np.pi*(f*d+R.uniform(2000,7000)*d*d))*np.sin(np.pi*d/.075)**2*.02*g,t+j*.12,1,pan)
        t+=R.uniform(.8,2.8)
    NEN+=vang(ch,1.2,.35)*A_('chim')
# ---------- tiếng động đúng lúc ----------
def whoosh(dai,a,b,k=2): n=int(dai*SR);d=np.linspace(0,1,n);x=R.standard_normal(n); return (bp(x,a,a*2.2)*(1-d)+bp(x,b,b*1.9)*d)*np.sin(np.pi*d**k)**2
def giot(f=900): n=int(.16*SR);d=np.arange(n)/SR; return np.sin(2*np.pi*(f*d+f*2.6*d*d))*np.exp(-d*34)
def tram(f0,f1,dai): n=int(dai*SR);d=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-d*7); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-d*3.2/dai)*np.minimum(1,d/.006)
def sot(dai=.35,g=1): n=int(dai*SR);d=np.linspace(0,1,n); return bp(R.standard_normal(n),500,2600)*np.sin(np.pi*d)*(.6+.4*np.sin(d*40))*g
def ket(f=34,dai=.55): n=int(dai*SR);d=np.arange(n)/SR; ph=np.cumsum(f*(1+.25*np.sin(2*np.pi*d*2.1)))/SR; return bp((ph%1<.12).astype(float)-.12,350,2400)*np.sin(np.pi*d/dai)
def _cheo(): n=int(.5*SR); return bp(R.standard_normal(n),300,1300)*np.sin(np.pi*np.linspace(0,1,n))**2
def _queo(): n=int(.5*SR); return hp(R.standard_normal(n),1800)*np.exp(-np.linspace(0,8,n))*np.minimum(1,np.arange(n)/900)
def _buoc(f=95): n=int(.2*SR);d=np.arange(n)/SR; return np.sin(2*np.pi*f*d*(1-.8*d))*np.exp(-d*30)+.3*bp(R.standard_normal(n),300,1500)*np.exp(-d*60)
def _go(f=310): n=int(.22*SR);d=np.arange(n)/SR; return (np.sin(2*np.pi*f*d)+.5*np.sin(2*np.pi*f*2.7*d))*np.exp(-d*42)
def _mo(f=520): n=int(.35*SR);d=np.arange(n)/SR; return np.sin(2*np.pi*f*d)*np.exp(-d*26)+.4*np.sin(2*np.pi*f*1.52*d)*np.exp(-d*40)
def _chuong(f=392): n=int(4.5*SR);d=np.arange(n)/SR; return sum(a*np.sin(2*np.pi*f*k*d+i)*np.exp(-d*c) for i,(k,a,c) in enumerate(((1,1,.9),(2.01,.6,1.4),(2.74,.45,1.9),(4.1,.3,2.8),(5.4,.2,4))))*np.minimum(1,d/.003)/2
def _sam(dai=3.2): n=int(dai*SR);d=np.linspace(0,1,n); return lp(R.standard_normal(n),170)*4*np.exp(-d*3.5)*(1+.7*np.sin(d*31)*np.sin(d*13))*np.minimum(1,d/.02)
def _tum(): n=int(.9*SR);d=np.arange(n)/SR; return bp(R.standard_normal(n),250,1800)*np.exp(-d*6)+tram(120,60,.9)[:n]*.6
def _huyt(hut=False,f=1400,dai=1.0,run=False): # ba nốt huýt sáo: cao, cao hơn, thả xuống; hut=True thì nốt cuối đứt thành hơi
    ra=[]
    for i,(k,l) in enumerate(((1.0,.34),(1.26,.34),(.84,.72))):
        n=int(l*dai*SR);d=np.arange(n)/SR; u=d/(l*dai); ph=2*np.pi*np.cumsum(f*k*(1+.012*np.sin(2*np.pi*5.5*d)-.05*np.exp(-d*30)))/SR
        x=(np.sin(ph)+.06*np.sin(2*ph))*np.minimum(1,d/.03)*np.minimum(1,(1-u)*8)+.03*bp(R.standard_normal(n),900,3200)
        if hut and i==2: x*=np.clip(1-(u-.12)*6,0,1); x+=.35*bp(R.standard_normal(n),900,4000)*np.sin(np.pi*np.clip((u-.1)/.6,0,1))
        if run: x*=1+.45*np.sin(2*np.pi*9*d+i)
        ra+=[x,np.zeros(int(.05*SR))]
    return np.concatenate(ra)
def _huyt1(dai=.9,f=1400): # một nốt huýt
    n=int(dai*SR);d=np.arange(n)/SR;u=d/dai; ph=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*d)+.06*u))/SR
    return np.sin(ph)*np.minimum(1,d/.05)*np.minimum(1,(1-u)*4)+.02*bp(R.standard_normal(n),900,3200)
KHO={ # tên: (hàm, độ to mặc định, giải thích)
 'giot':(giot,.10,'giọt nước'),'sot':(sot,.05,'mền, áo, lá sột soạt'),'whoosh':(lambda dai=1,a=180,b=900,k=2.4:whoosh(dai,a,b,k),.10,'gió hút / lướt'),'tram':(lambda f0=80,f1=36,dai=2.2:tram(f0,f1,dai),.18,'tiếng trầm giật mình'),
 'cheo':(_cheo,.045,'mái chèo khua'),'ket':(ket,.045,'tre, võng, cửa cọt kẹt'),'queo':(_queo,.07,'quẹt diêm, lửa bén'),'gio_lua':(lambda:whoosh(1.5,160,520,1),.20,'gió lùa tắt đèn'),'buoc':(_buoc,.12,'bước chân sàn gỗ/đất'),'go':(_go,.10,'gõ cửa, gõ gỗ'),
 'mo':(_mo,.09,'mõ'),'chuong':(_chuong,.06,'chuông đồng'),'sam':(_sam,.16,'sấm xa'),'tum':(_tum,.16,'rơi xuống nước'),'huyt':(_huyt,.12,'huýt sáo ba nốt')}
for ten,g0,mo_ta in(('go',.10,'gõ cửa, gõ gỗ'),('ket',.045,'cửa gỗ cọt kẹt'),('buoc',.12,'bước chân đất sỏi'),('sam',.16,'sấm xa'),('cu',.07,'cú kêu'),('cho',.08,'chó sủa xa')):
    x_=thu(ten)
    if x_ is not None: KHO[ten]=((lambda x_:lambda **k:x_)(x_),g0,mo_ta+' (thu thật, CC0)')
KHO['huyt1']=(_huyt1,.12,'huýt một nốt')
for ten,g0 in(('chieng',.10),('khen',.05),('xeo',.09),('tat',.3),('cao',.12),('gru',.09),('ga',.09),('ho',.1),('khuc',.12),('tho',.06)):
    x_=thu(ten)
    if x_ is not None: KHO[ten]=((lambda x_:lambda **k:x_)(x_),g0,ten+' (thu thật, CC0)')
def keu(ten,t,g=None,pan=0,**k):
    if ten not in KHO: raise SystemExit(f'Không có tiếng “{ten}” – có: {list(KHO)}')
    f,g0,_=KHO[ten]; dat_(SFX,f(**k),t,g0 if g is None else g,pan)
for m in MA:
    G,im,toi=m.get('mo'),m.get('goi'),m.get('toi')
    if G is not None: dat_(SFX,whoosh(1.0,180,900,2.4),G-.85,.10); dat_(SFX,tram(95,38,2.6),G,.21); dat_(SFX,bp(R.standard_normal(int(1.1*SR)),300,1400)*np.exp(-np.linspace(0,7,int(1.1*SR))),G,.05)
    if im is not None: dat_(SFX,whoosh(1.1,300,1600,3),im-1.12,.06)
    if toi: dat_(SFX,tram(80,34,2.2),toi[0]-.02,.22)
for f_ in sorted(os.listdir(KHO_TAP)) if os.path.isdir(KHO_TAP) else []:
    ten,duoi=os.path.splitext(f_)
    if duoi=='.ogg' and not ten.startswith('nhac-') and ten not in('de','gio','lua'):
        KHO[ten]=((lambda x_:lambda **k:x_)(thu(ten)),KHO[ten][1] if ten in KHO else .10,ten+' (của tập)')
for c in (doan.tieng(M) if hasattr(doan,'tieng') else []): c=list(c); k=c.pop() if isinstance(c[-1],dict) else {}; keu(c[0],c[1],*c[2:],**k)
SFX=vang(SFX,1.5,.22,3800)
# ---- nhạc: drone trầm → căng → im lặng → đàn gảy buồn + nền ấm
def dr(fs,seed,cat=420):
    r=np.random.default_rng(seed); o=Z((2,N))
    for f in fs:
        for c in(0,1):
            for k in range(1,6): o[c]+=np.sin(2*np.pi*f*k*(1+r.uniform(-.0016,.0016))*tt+r.uniform(0,6.28))/k**1.5*(1+.35*np.sin(2*np.pi*tt*r.uniform(.05,.16)+r.uniform(0,6.28)))
    return np.stack([lp(o[0],cat),lp(o[1],cat)])/len(fs)
d1=dr([55,82.4,110],1,520); d2=dr([58.27,87.3,116.5,123.5],2,900); d3=dr([73.4,110,146.8,174.6],3,1100)
A2=lambda l:duong(l,NHAC,3,1.4,1.0)
NH+=d1*.085*A2('d1')
if dung(3,NHAC,'d2'): NH+=d2*.075*A2('d2')
if dung(3,NHAC,'day'): st=sum(np.sin(2*np.pi*f*tt+2.2*np.sin(2*np.pi*tt*5.3+i))*(.6+.4*np.sin(2*np.pi*tt*(.3+.07*i)+i)) for i,f in enumerate((587.3,622.3,932.3))); st=lp(st,2400); NH+=np.stack([st,np.roll(st,400)])*.010*A2('day')
if dung(3,NHAC,'d3'): NH+=d3*.070*A2('d3')
def gay(f,dai=3.4,sang=.5): # dây đàn gảy, có luyến nhẹ
    n=int(dai*SR);d=np.arange(n)/SR; v=1+.0065*np.sin(2*np.pi*5.2*d)*np.clip((d-.25)/.5,0,1)-.018*np.exp(-d*16); ph=2*np.pi*np.cumsum(f*v)/SR
    x=sum(np.sin(ph*k)*np.exp(-d*(1.1+.75*k))/k**(1.15) for k in range(1,9)); return x*np.minimum(1,d/.004)+bp(R.standard_normal(n),1500,5000)*np.exp(-d*130)*.25
THANG={'nam':[220,261.6,293.7,329.6,392,440,523.3,587.3],'bac':[196,220,261.6,293.7,329.6,392,440,523.3],'nui':[220,246.9,293.7,329.6,370,440,493.9,587.3]}[lay('THANG_NHAC','nam')]  # miền Nam buồn · miền Bắc · miền núi
if dung(3,NHAC,'dan'): # đàn gảy: câu nhạc tự đi quanh thang âm, mỗi tập đổi HAT_NHAC để không trùng
    DAN=Z((2,N)); k=3; i=0
    for (a,b) in [(c[0],CAT[i+1]) for i,c in enumerate(CANH) if 'dan' in NHAC[c[3]]]:
        q=max(a+(1.0 if i==0 or a>cuoi+.1 else 0),locals().get('q',0)); cuoi=b
        while q<min(b,TG-1.6):
            k=int(np.clip(k+R.choice([-2,-1,-1,1,1,2]),0,7)); l=float(R.choice([1.0,1.2,1.3,1.5,2.2,2.6])); dat_(DAN,gay(THANG[k]),q,.034,.18 if l>1.3 else -.18); q+=l
        i=1
    NH+=vang(DAN,2.6,.40,3600)*A2('dan')
# ---- nhạc nguồn mở của tập: nhac-<kiểu>.ogg thay nhạc tổng hợp ở các cảnh dùng kiểu đó, khớp theo độ to nhạc tổng hợp
phu=np.zeros(N); them_=Z((2,N))
for kieu in NHAC:
    x=thu('nhac-'+kieu)
    if x is None or not dung(3,{k:({'f':0} if k==kieu else {}) for k in NHAC},'f'): continue
    A=duong('f',{k:({'f':0} if k==kieu else {}) for k in NHAC},3,1.4,1.0); A=np.clip(A,0,1); o=A>.9
    r=np.sqrt(np.mean(NH[:,o]**2)) if o.any() else 0; phu=np.maximum(phu,A); them_+=vong(x,r if r>1e-4 else .02)*A
NH=NH*(1-phu)+them_
# ---- né giọng (hạ nhạc khi có lời) và trộn
V=np.load(RA+'/thoai.npy').astype(float)[:,:N]; e=np.sqrt(sosfilt(butter(1,4,'low',fs=SR,output='sos'),V.mean(0)**2).clip(0)); co=np.clip(e/(.16*np.percentile(e,97)),0,1); co=sosfiltfilt(butter(1,1.6,'low',fs=SR,output='sos'),co).clip(0,1)
NH*=1-.42*co; NEN*=1-.5*co   # tiếng nền (nhất là mưa) phải né giọng rõ, người dùng chê mưa lấn lời kể
NH*=.72*db(lay('NHAC_DB',0)); NEN*=1.75
# chặn cuối: đang có lời thì nhạc + nền + tiếng động (kể cả sấm, móng cào) phải thấp hơn giọng ít nhất 12 dB, đo từng khúc 0,4 giây
from scipy.ndimage import uniform_filter1d,minimum_filter1d
pv=uniform_filter1d((V**2).mean(0),int(.4*SR)); pb=uniform_filter1d(((NH+NEN+SFX)**2).mean(0),int(.4*SR))
noi=co>.6
if noi.any():
    g=np.sqrt(np.minimum(1,np.median(pv[noi])*10**-1.3/(pb+1e-20))); g=1-np.clip(1.6*co,0,1)*(1-g)
    g=uniform_filter1d(minimum_filter1d(g,int(.25*SR)),int(.25*SR)); NH*=g; NEN*=g; SFX*=g
MIX=V+NH+NEN+SFX; k=.5
V=V.copy()
for ten,x in(('mix',MIX),('gi_giong',V),('gi_nhac',NH),('gi_nen',NEN),('gi_sfx',SFX)): wavfile.write(f'{RA}/{ten}.wav',SR,(x*k).T.astype(np.float32))
L=lambda x:10*np.log10(np.mean(x**2)+1e-12); n_=co>.6
so=dict(giong=L(V[:,n_]),nhac=L(NH[:,n_]),nen=L(NEN[:,n_]),sfx=L(SFX[:,n_]),nghi_nhac=L(NH[:,~n_]),nghi_nen=L(NEN[:,~n_])); so={k:round(float(v),1) for k,v in so.items()}; json.dump(so,open(RA+'/am.json','w')); print(so)
