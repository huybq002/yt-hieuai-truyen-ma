"""Đoạn 2–11."""
from chung import *
CAU={}; TIENG={}
# ================= 2 – NHÀ HAI CẦU THANG =================
def _hai_leo(t,a,b,ai):
    u=em(u_(t,a,b)); y=890-270*u
    if ai=='pan': return lung_(t,'pan',427,y,.62,.8,'ngay')
    return lung_(t,'in',1493,y,.6,.8,'ngay')
def _mesechi(t,a,b): return ho_(t,560,860,420,300)+ngoi_se(t,1040,985,1.5,nghieng=-6)
def _bui(t,a,b):   # quấn một vòng tay là xong
    v=em(((t-a)-.3)/1.1); q=v*6.28
    m=R.dung_lung('in',960,1530,2.7,t,om=True)
    hx,hy=960+150*math.cos(-1.57+q),440+70*math.sin(-1.57+q)
    m+=ln(f'M960,470 Q{(960+hx)/2:.0f},{hy-40:.0f} {hx:.0f},{hy:.0f}',c=NV['in']['toc'],w=int(70*(1-v)+6))+g(960,446,2.4*v+.01,0,g_bui(NV['in'],0,0,1.0) if v>.02 else '')
    for sx in(-1,1): X,Y=(hx,hy) if sx>0 else (900,430); m+=_ong(f'M{960+sx*200},800 Q{960+sx*360},560 {X+sx*46:.0f},{Y+34:.0f}','#2B3350',70)+el(X+sx*30,Y+18,34,28,'#EBC8AA',8)
    return mau('ngay',m)
def _bodem(t,a,b,n1='pan',n2='in',s=1.15,x0=700,x1=900,mat='so'):
    x=x0+(x1-x0)*u_(t,a,b); y=880-abs(math.sin(t*5))*7
    return mau('dem',ron.nguoi(n1,x,y,s,tt=(20,-10),tp=(-52,6),bieu='thuong',chop=chop(t,3))+ron.nguoi(n2,x+170,y+4,s*.95,tt=(52,-6),tp=(-18,8),bieu=mat,chop=chop(t,8)))+D.dom_dom(t)
def _nam(bams,**k): return lambda t,u:D.nam_tay(t,0,0,1.15,bam=xung(u,bams),**k)
CAU[2]=[
 ('Bản tôi ở Sơn La',T('ban',c0=(1.0,960,540),c1=(1.06,960,560))),
 ('Sáng nào sương',T('ban',c0=(1.5,860,640),c1=(1.62,860,600),sau=lambda t,a,b:suong_(t,560+90*u_(t,a,b),.5))),
 ('Nhà người Thái',T('san2',c0=(1.0,960,540),c1=(1.08,960,560))),
 ('Thang bên này',T('san2',c0=(1.7,520,700),c1=(1.85,500,680),sau=lambda t,a,b:_hai_leo(t,a,b,'pan'))),
 ('Thang bên kia',T('san2',c0=(1.7,1400,700),c1=(1.85,1420,680),sau=lambda t,a,b:_hai_leo(t,a,b,'in'))),
 ('Vợ tôi tên là Ín',C('in','cuoi','san2',s=2.6,y=500)),
 ('Lần nào lên nhà',goc('bac_ngay',lambda t,a,b:buoc_thang(t,a,b,8,4),(1.0,960,560),(1.06,960,500))),
 ('Bảy',goc('bac_ngay',lambda t,a,b:buoc_thang(t,a,b,5,2),(1.1,960,520),(1.2,960,460))),
 ('Em về rồi',C('in','cuoi','nha_ngay',vai='IN',s=2.5,y=510)),
 ('Mẹ tôi lòa',C('me','thuong','bep_am',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Mẹ không cần nhìn',goc('bep_am',_mesechi,(1.05,980,600),(1.22,1030,620))),
 ('Con gái Thái',C('in','thuong','nha_ngay',s=2.5,y=570,liec=-6,c0=(1.05,960,480),c1=(1.25,960,330))),
 ('Ín búi khéo',goc('nha_ngay',_bui,(1.0,960,540),(1.08,960,480))),
 ('Cô ấy chỉ sợ',goc('ruong_toi',lambda t,a,b:_bodem(t,a,b),(1.1,860,620),(1.3,900,640))),
 ('cô ấy nắm tay tôi',VR('ruong_toi',_nam([1.05,1.5]),y=560)),
 ('Bấm hai cái nghĩa là',C('in','so','ruong_toi',s=2.6,y=500,liec=-6)),
 ('Tôi bấm lại',VR('ruong_toi',_nam([.55,.95]),y=560,c0=(1.15,960,540),c1=(1.28,960,520))),
 ('có anh đây',C('pan','cuoi','ruong_toi',s=2.6,y=500,liec=6)),
 ('Mười năm vợ chồng',goc('ruong_dem',lambda t,a,b:_bodem(t,a,b,s=.8,x0=640,x1=980,mat='cuoi'),(1.0,960,540),(1.08,960,600))),
 ('Chưa bao giờ',VR('ruong_dem',_nam([]),y=560,c0=(1.1,960,540),c1=(1.3,960,560))),
 ('Cho đến mùa măng',T('rung_tre',c0=(1.0,960,540),c1=(1.14,960,560),suong=(860,.4))),
]
TIENG[2]=[('Bản tôi',.4,'ga_lang',.05,.4),('Lần nào',.2,'buoc_go',.09,0),('Bảy',-.1,'buoc_go',.10,0),('cô ấy nắm',-.2,'de_gan',.03,.4),('Cho đến mùa',-.2,'tram',.09,0)]
# ================= 3 – BUỘC ÁO GỌI VÍA =================
MAUAO=('#2A3448','#2B3350','#33304A','#34405A','#4A2F44')
def _buocao(t,a,b,x0=430,y=820,n=4,dem=True,k=.62):   # chuỗi áo tay buộc tay trên đùi / sàn
    s=''
    for i in range(n): s+=D.ao(t,x0+i*370,y+10*math.sin(i*2),k,0,MAUAO[i],nu=i%2==1)
    for i in range(n-1): X=x0+i*370+185; s+=g(X,y-6,.7,0,p('M-34,-22 Q0,-44 34,-22 Q50,6 30,26 Q0,40 -30,26 Q-50,6 -34,-22Z',MAUAO[i],8)+ln('M-18,-22 Q8,2 -10,28 M16,-26 Q-4,0 20,22',c='#0E1120',w=7))
    return mau('am',s)
def _mobuoc(t,a,b): return ho_(t,560,860,460,320)+mau('am',ron.nguoi('mo',1000,900,1.5,dang='quy',tt=(46,-58),tp=(-46,58),bieu='thuong',nghieng=5+2*math.sin(t*1.4),chop=chop(t,4)))+_buocao(t,a,b)
def _cannut(t,u):     # cận hai ống tay áo thắt vào nhau, hai tay ông mo siết
    v=em((u-.2)/1.0); d=70*(1-v)
    m=p(f'M-1000,-90 L{-90-d:.0f},-74 L{-90-d:.0f},74 L-1000,100Z','#2A3448',10)+p(f'M1000,-90 L{90+d:.0f},-74 L{90+d:.0f},74 L1000,100Z','#2B3350',10)
    m+=p(f'M{-100-d:.0f},-60 Q0,{-150+60*v:.0f} {100+d:.0f},-50 Q{70},10 {80},80 Q0,{120-30*v:.0f} -80,70 Q-60,0 {-100-d:.0f},-60Z','#2F3A58',10)+ln('M-46,-60 Q24,0 -30,76 M44,-66 Q-20,-4 52,70',c='#12162A',w=12)
    return m+H.tay(-250-d,240,1.15,34,da='#DDB08C',ao='#1C2032',nam=.6)+H.tay(250+d,240,1.15,-34,da='#DDB08C',ao='#1C2032',nam=.6,flip=True)
def _donao(t,x0,y,k=.62,n=4,phong=0,them=None):
    return D.don(x0-260,x0+n*340-60,y)+''.join(D.ao(t,x0+i*340,y+12,k,phong*(.6+.4*math.sin(t*2+i)),(them or MAUAO)[i],nu=i%2==1) for i in range(n))
def _diravban(t,a,b):  # ông mo vác áo đi trước, đuốc sau
    x=500+260*u_(t,a,b); s=D.duoc(t,x+850,560,.6)+mau('dem',ron.nguoi('nam2',x+850,960,1.15,tt=(120,-20),bieu='thuong')+ron.nguoi('lang',x+640,950,1.1,bieu='thuong'))
    return s+mau('dem',ron.nguoi('mo',x,970,1.25,tt=(30,-100),tp=(-20,90),bieu='thuong',nghieng=3)+f'<g transform="rotate(-4 {x} 600)">'+_donao(t,x-60,610,.36,3,.4)+'</g>')+ho_(t,x+850,480,420,360,.3)
def _goisuong(n,bieu='thuong',vai=None,x=700,y=1000,s=1.55,ls='dem'):  # người khum tay gọi vào sương
    return lambda t,a,b:mau(ls,ron.nguoi(n,x,y,s,tt=(150,-60),tp=(-150,60),bieu=bieu,mo_mieng=(_mieng(vai,t) if vai else .5+.5*math.sin(t*4)),nghieng=-5,chop=0))+suong_(t,960,.3)
def _chantg(t,a,b): return _goisuong('mo',x=1300,y=990,s=1.1)(t,a,b)+mau('dem',_donao(t,1120,560,.34,3,.3))
def _aogio(t,a,b,phong=.8):
    s=''.join(D.ao(t,360+i*600,330,1.12,phong*em(math.sin(t*1.5+i*.8)*.5+.5),MAUAO[i+1],nu=i%2==0) for i in range(3)); return mau('dem',D.don(-40,1960,300)+s)+suong_(t,960,.3)
def _buocchi(t,u,da='#E2B48E',xoay=0.0):  # cổ tay và sợi chỉ đen quấn, thắt nút
    v=em(u/1.5); m=D.co_tay(t,0,60,1.0,1,dau=0)
    n=int(3*v)+1
    for i in range(n): m+=ln(f'M{130+i*18},-20 Q{158+i*18},60 {126+i*18},142',c='#0C0A10',w=11)+ln(f'M{128+i*18},-16 Q{154+i*18},60 {124+i*18},136',c='#4A4456',w=3)
    m+=g(166,56,1,xoay,el(0,0,19,15,'#0C0A10',4)+ln('M4,-8 q50,-60 86,-40 M4,8 q50,50 92,34',c='#0C0A10',w=9))
    return m+H.tay(330,330,.95,-40,da='#DDB08C',ao='#1C2032',nam=.55,flip=True)
def _canha(t,a,b,mocuoi=False,ds=None,ls='am'):
    m=''.join(ron.nguoi(n,x,y,s,dang='quy',tt=(24,-30),tp=(-24,30),bieu=bi,mo_mieng=(.5+.4*math.sin(t*9+x) if bi=='cuoi' else None),nghieng=(4*math.sin(t*5+x) if bi=='cuoi' else 0),chop=chop(t,x%20)) for n,x,y,s,bi in(ds or (('pan',860,900,1.25,'cuoi'),('in',1090,900,1.2,'cuoi'),('me',1330,910,1.2,'cuoi'),('mo',300,960,1.5,'thuong'))))
    return mau(ls,m)+ho_(t,560,880,460,300)
CAU[3]=[
 ('Bản tôi tin',C('mo','thuong','bep_am',s=2.6,y=500,truoc=ho(300,900,520,420))),
 ('Vía mà lạc',C('in','thuong','cua',s=2.6,y=520,loc='dem',liec=0,c0=(1.1,960,520),c1=(1.25,960,500))),
 ('như cái nhà bỏ không',T('san2_dem',c0=(1.0,960,540),c1=(1.14,960,520),tren=lambda t,a,b:tran(.3))),
 ('Đêm cuối năm',goc('bep_am',_mobuoc,(1.0,960,540),(1.1,900,620))),
 ('buộc tay áo vào nhau',VR('bep_am',_cannut,y=520,loc='am')),
 ('Ông mo vác áo',goc('dau_ban',_diravban,(1.0,960,560),(1.08,960,600))),
 ('gọi ba lần',goc('dau_ban',_goisuong('mo'),(1.0,960,540),(1.12,860,560))),
 ('Về tới chân thang',goc('san2_dem',_chantg,(1.1,1200,620),(1.25,1280,640))),
 ('Vía nghe thấy',goc('dau_ban',_aogio,(1.0,960,560),(1.12,960,580))),
 ('Rồi ông buộc chỉ',VR('bep_am',_buocchi,x=860,y=480,loc='am')),
 ('Thế là vía',goc('bep_am',lambda t,a,b:_canha(t,a,b),(1.1,900,620),(1.2,960,640))),
 ('Thế lỡ gọi nhầm',C('pan','cuoi','bep_am',vai='PAN',s=2.6,y=500,truoc=ho(300,900,520,420))),
 ('Gọi nhầm người thì',C('mo','thuong','bep_am',vai='MO',s=2.6,y=490,truoc=ho(1650,900,520,420))),
 ('Chỉ sợ gọi trúng',C('mo','so','bep_am',vai='MO',s=3.1,y=480,truoc=ho(1650,900,520,420),c0=(1.05,960,540),c1=(1.2,960,500))),
 ('Cả nhà cười',goc('bep_am',lambda t,a,b:_canha(t,a,b),(1.0,960,560),(1.06,960,580))),
 ('Chỉ có ông mo Chựa',goc('bep_am',lambda t,a,b:_canha(t,a,b),(1.6,420,680),(1.9,330,660))),
 ('Vía rơi ở đâu',C('mo','so','bep_am',vai='MO',s=2.8,y=490,truoc=ho(1650,900,520,420))),
 ('Chú nhớ lấy',VR('bep_am',lambda t,u:_buocchi(t,9),x=860,y=480,loc='am',c0=(1.1,960,540),c1=(1.25,1000,540))),
 ('Tôi nhớ',C('pan','buon','bep_am',s=2.7,y=500,liec=-5,truoc=ho(300,900,520,420))),
 ('Vì thế tội của tôi',C('pan','so','cua',s=3.1,y=490,loc='dem',c0=(1.05,960,540),c1=(1.2,960,520))),
]
TIENG[3]=[('Đêm cuối năm',.5,'vai',.05,0),('Ông mo vác áo',-.4,'hu',.06,-.2),('Ông mo vác áo',.3,'vai',.11,.2),('Vía nghe thấy',-.2,'vai',.13,-.1),('Cả nhà cười',-.1,'cuoi',.08,.1),('Vì thế tội',-.1,'tram',.10,0)]
# ================= 4 – CHÂN ANH NHANH THẬT =================
def _chaythi(t,a,b):
    s=''
    for i,(n,x,y,k) in enumerate((('nam2',420,800,.62),('nam3',560,850,.7),('nam2',280,880,.74),('pan',1000,960,1.05))):
        X=x+(420 if n=='pan' else 210)*u_(t,a,b); f=t*(13 if n=='pan' else 11)+i; s+=el(X,y+3,60*k,9*k,'#000',0,'opacity=".3"')+f'<g transform="rotate({9} {X:.0f} {y})">'+ron.nguoi(n,X,y-abs(math.sin(f))*26*k,k,tt=(50*math.sin(f),-60),tp=(50*math.sin(f),-60),bieu='cuoi' if n=='pan' else 'so',chop=0)+'</g>'
    return mau('ngay',s)
def _chanchay(t,a,b,ls='ngay',da='#E2B48E',quan='#1C202C',v=15):
    s=''
    for i in(0,1):
        f=t*v+i*3.14; x=960+260*math.sin(f); y=850-max(0,math.cos(f))*170; r=34*math.sin(f)
        s+=_ong(f'M{960},{160} Q{960+230*math.sin(f+.5):.0f},{480-60*max(0,math.cos(f)):.0f} {x:.0f},{y-60:.0f}',quan if i else '#262C3A',104)+g(x,y,1.5,r,p('M-26,-70 L30,-70 L34,-20 Q80,-6 86,14 Q40,26 -24,20 Q-38,-10 -26,-70Z',da,8))
    s+=p('M780,-40 H1140 L1100,260 Q960,320 820,260Z','#2A3448',11)
    R_=random.Random(int(t*12)); s+=''.join(el(R_.randint(500,1000),R_.randint(860,930),R_.randint(6,20),R_.randint(4,11),'#8A7E4C',0,'opacity=".7"') for _ in range(9))
    return mau(ls,s)
def _damcoi(t,a,b):
    ds=[('nu3',420,900,1.1,'cuoi'),('bacu2',640,910,1.1,'cuoi'),('nam2',1320,900,1.15,'cuoi'),('chi',1530,910,1.1,'cuoi')]
    s=''.join(ron.nguoi(n,x,y,k,bieu=bi,tt=(60,-60),tp=(-60,60),chop=chop(t,x%30)) for n,x,y,k,bi in ds)+ron.nguoi('in',980,960,1.4,bieu='cuoi',tt=(130,40),tp=(-14,8),liec=7,chop=chop(t,5))
    return mau('ngay',s)
def _da(x=960,y=870,s=1.0): return g(x,y,s,0,p('M-190,40 Q-200,-30 -110,-46 Q0,-70 120,-44 Q200,-26 186,40Z','#7E7A6E',9)+ln('M-120,-20 q60,-16 120,-8',c='#A8A494',w=6))
def _xucca(t,a,b): return _da(960,880,1.3)+mau('som',ron.nguoi('pan',880,836,1.05,tt=(40,-50),bieu='cuoi')+ron.nguoi('in_tran',1050,836,1.0,tp=(-40,50),bieu='cuoi'))+g(1210,800,1,-20,p('M-70,-10 L70,-20 L40,70 Q0,96 -40,72Z','#8A6A38',8))
def _lu(t,a,b,h0=0,h1=1):
    v=h0+(h1-h0)*u_(t,a,b); y=1000-300*v; R_=random.Random(3)
    s=p(f'M-20,{y+20:.0f} '+' '.join(f'Q{i*160-80},{y-40-60*abs(math.sin(t*5+i)):.0f} {i*160},{y+24*math.sin(t*6+i*2):.0f}' for i in range(1,13))+' L1960,1100 H-20Z','#6E5232',9)
    s+=''.join(ln(f'M{(R_.randint(0,1900)+t*700*(1+i%3*.3))%2000-60:.0f},{y+R_.randint(30,280):.0f} q60,-24 130,0',c=R_.choice(('#C8B088','#A88A5E','#4A361E')),w=R_.choice((6,10))) for i in range(40))
    return mau('som',s)
def _inda(t,a,b): return mau('som',ron.nguoi('in_tran',1180,800,.92,tt=(70,-90),tp=(-70,90),bieu='so',nghieng=4*math.sin(t*3)))+_da(1180,830,1.0)+_lu(t,a,b,.55,.72)
def _panbo(t,a,b): return _inda(t,a,b)+mau('som',f'<g transform="translate({3*math.sin(t*9):.1f},0)">'+R.dung_lung('pan',430,1090,1.9,t)+'</g>')
def _keo(t,u):
    v=em(u/1.3); return D.nam_tay(t,-60*v,-30*v,1.15,uot=True)
def _ngoibo(t,a,b): return mau('som',ron.nguoi('pan',800,960,1.35,dang='quy',tt=(20,-60),bieu='so',mo_mieng=.4+.3*math.sin(t*6),nghieng=3)+ron.nguoi('in_tran',1080,960,1.3,dang='quy',tp=(-20,60),bieu='thuong',nghieng=-3))+''.join(VI.giot(t,x,y,965,1.3,ph,.7) for x,y,ph in((730,800,.1),(880,820,.5),(1020,800,.3),(1150,830,.9)))
CAU[4]=[
 ('Hồi trẻ tôi',goc('bai',_chanchay,(1.0,960,560),(1.06,960,560))),
 ('nhanh nhất bản',goc('bai',_chaythi,(1.0,900,560),(1.1,1060,640))),
 ('tôi cũng về đầu',C('pan','cuoi','bai',s=2.5,y=510,run=3)),
 ('Ín kể',goc('bai',_damcoi,(1.05,980,600),(1.25,980,560))),
 ('từ đôi chân ấy',goc('bai',_chanchay,(1.2,960,640),(1.3,960,660))),
 ('Cưới được một tháng',goc('suoi_lu',_xucca,(1.05,960,620),(1.2,960,660))),
 ('Đang đứng giữa suối',goc('suoi_lu',chong(_xucca,lambda t,a,b:_lu(t,a,b,-.1,.75)),(1.1,960,620),(1.2,960,640),rungm=.8)),
 ('Tôi nhảy lên bờ',goc('suoi_lu',chong(_chanchay,lambda t,a,b:_lu(t,a,b,.2,.3)),(1.1,960,640),(1.2,960,600))),
 ('Quay lại',goc('suoi_lu',_panbo,(1.05,900,600),(1.3,1080,620))),
 ('Tôi có quay lại kéo',VR('suoi_lu',_keo,y=560,loc='som')),
 ('Hôm ấy',goc('suoi_lu',_ngoibo,(1.05,940,640),(1.2,940,680))),
 ('Chân anh nhanh',C('in_tran','cuoi','suoi_lu',vai='IN',s=2.7,y=500,liec=-4)),
 ('Tôi cười theo',C('pan','cuoi','suoi_lu',s=2.6,y=500,liec=6)),
 ('Tôi tưởng đó',C('in_tran','thuong','suoi_lu',s=3.0,y=490,c0=(1.05,960,540),c1=(1.2,960,480))),
 ('Lần sau anh chạy',C('in','buon','cua',vai='IN',s=2.7,y=500,loc='dem')),
 ('cầm em theo',VR('cua',_nam([.35,.8]),y=560,loc='dem',c0=(1.1,960,540),c1=(1.22,960,540))),
]
TIENG[4]=[('Hồi trẻ tôi',.1,'chay',.08,0),('Hội xuân',.2,'cuoi',.05,.3),('Cưới được',0,'suoi',.05,-.2),('thì nước đổ',-.6,'lu',.14,0),('Quay lại Ín',0,'lu',.07,.2),('Hôm ấy',.2,'nho_giot',.06,.1)]
# ================= 5 – MÙA MĂNG =================
def _vaorung(t,a,b):
    u=u_(t,a,b); return lung_(t,'pan',900+30*u,900-60*u,1.15-.12*u,1,'som',gui=True)+lung_(t,'in',1090+20*u,930-60*u,1.1-.12*u,1,'som',gui=True)+suong_(t,900,.5)+suong_(t+7,990,.5)
def _bemang(t,u,lot=False):
    v=em((u-.5)/.3); m=g(0,260,1.0,0,mang(0,0,1.5)) if not v else g(60*v,250-70*v,1.0,26*v,mang(0,0,1.5))
    m+=''.join(ln(f'M{-30+i*20},250 q{-6+i*4},{-20-10*i%3} {i*6-12},-46',c='#C8D49A',w=6) for i in range(4)) if v>.5 else ''
    return m+H.tay(-150+90*v,250-60*v,1.25,54+10*v,da='#EBC8AA',ao='#2B3350',nam=.6)
def _lotbe(t,u):
    v=kep(u/2.2); m=p('M-60,240 C-70,60 -36,-150 0,-250 C36,-150 70,60 60,240Z','#E6E4B0',9)+ln('M-50,150 Q0,168 50,150 M-46,60 Q0,78 46,60 M-34,-40 Q0,-24 34,-40',c='#A8B070',w=6)
    for i in range(4):
        q=em(v*4-i); m+=g(-60*q-10,220-i*110,1,-70*q,p(f'M-20,20 Q-40,-120 0,-190 Q50,-110 {60},20 Q20,44 -20,20Z',('#8A6A42','#6E5232')[i%2],8)) if q<1 else ''
    return m+H.tay(180,330,1.15,-46,da='#EBC8AA',ao='#2B3350',nam=.5,flip=True)
def _chitay(t,a,b): return mau('som',ron.nguoi('in',760,960,1.45,tt=(112,-10),tp=(-20,8),bieu='so',mo_mieng=_mieng('IN',t),liec=-6)+ron.nguoi('pan',1120,970,1.5,tt=(14,-8),bieu='thuong',liec=8,chop=chop(t,7)))+suong_(t,930,.4)
def _cannam(t,a,b): return mau('som',ron.nguoi('pan',860,960,1.45,tp=(-104,-8),tt=(40,-20),bieu='cuoi',mo_mieng=_mieng('PAN',t))+ron.nguoi('in',1180,970,1.4,bieu='so',liec=-7))+suong_(t,930,.4)
def _suongra(t,a,b,m=1.0):
    u=u_(t,a,b); s=''
    for i in range(9): k=(u*1.3+i/9)%1; s+=f'<ellipse cx="{960+(i%3-1)*260*k+30*math.sin(t+i):.0f}" cy="{720+330*k:.0f}" rx="{140+520*k:.0f}" ry="{70+90*k:.0f}" fill="#DCE8E2" opacity="{.5*m*(1-k*.5)*min(1,k*6):.2f}" filter="url(#r_mo30)"/>'
    return s
def _keoao(t,a,b): return lung_(t,'pan',900,1000,1.5,.3,'som',gui=True)+mau('som',ron.nguoi('in',1190,1020,1.45,tt=(74,-30),tp=(-14,8),bieu='so',liec=-7,nghieng=-4))
def _tayao(t,u): # tay Ín túm vạt áo chồng
    k=10*math.sin(t*3); return p('M-1100,-700 L60,-700 C90,-300 80,0 120,220 L-1100,260Z','#2A3448',11)+ln('M66,-660 C94,-300 84,0 112,200',c='#141A28',w=13)+ln(f'M-300,-200 Q-60,-120 {90+k:.0f},-40 M-340,60 Q-80,0 {90+k:.0f},-20 M-200,190 Q0,80 {92+k:.0f},4',c='#141A28',w=9)+H.tay(230+k,40,1.2,-84,da='#EBC8AA',ao='#2B3350',nam=.72)
def _chansuong(t,a,b): # sương liếm qua bốn bàn chân
    u=u_(t,a,b); s=''.join(bchan(x,900,1.15,da) for x,da in((640,'#E2B48E'),(780,'#E2B48E'),(1120,'#EBC8AA'),(1250,'#EBC8AA')))+p('M560,-20 H860 L840,620 H590Z','#1C202C',10)+p('M1040,-20 H1330 L1340,660 Q1190,700 1030,660Z','#14151F',10)+ln('M1032,630 Q1190,670 1338,630',c='#6A2A34',w=12)
    return mau('som',s)+''.join(f'<ellipse cx="{-300+1700*em(u)-i*260+40*math.sin(t+i):.0f}" cy="{880+i%3*50}" rx="420" ry="90" fill="#DCE8E2" opacity=".5" filter="url(#r_mo30)"/>' for i in range(6))
CAU[5]=[
 ('Mùa măng năm ấy',T('rung_tre',c0=(1.0,960,540),c1=(1.1,960,560),sau=lambda t,a,b:''.join(ln(f'M{(x:=(i*137+t*90)%2000)},{(y:=(i*211+t*1500)%1150-60)} l-8,46',c='#D8E8E8',w=3,e='opacity=".5"') for i in range(70)))),
 ('Hai vợ chồng tôi vào',goc('rung_tre',_vaorung,(1.05,980,640),(1.12,980,620))),
 ('Ín bẻ măng nhanh',VR('rung_tre',_bemang,x=960,y=560,loc='som')),
 ('bẹ lột gọn',VR('rung_tre',_lotbe,x=930,y=540,loc='som')),
 ('Gần trưa',goc('rung_tre',lambda t,a,b:mau('som',''.join(g(x,960,1.5,0,''.join(mang(q,-150,.62) for q in(-60,-10,46))+p('M-110,-170 L110,-170 L80,0 Q0,20 -80,0Z','#8A6A3C',9)+''.join(ln(f'M{-104+i*6},{-140+i*32} Q0,{-126+i*32} {104-i*6},{-140+i*32}',c='#4A341C',w=5) for i in range(5))) for x in(720,1180))),(1.1,960,760),(1.25,960,780))),
 ('Về thôi anh',goc('rung_tre',_chitay,(1.1,920,620),(1.2,880,600))),
 ('Bên khe còn',goc('rung_tre',_cannam,(1.1,980,620),(1.22,940,580))),
 ('Bên khe ấy',T('hoc',c0=(1.0,960,540),c1=(1.1,960,580))),
 ('Người bản tôi đi rừng',T('hoc',c0=(1.25,960,640),c1=(1.35,960,650),sau=lambda t,a,b:lung_(t,'nam2',300-160*u_(t,a,b),1010,1.0,1,'som')+lung_(t,'nam3',1620+160*u_(t,a,b),1010,1.0,1,'som'))),
 ('Không phải vì có ai',T('hoc',c0=(1.5,960,660),c1=(1.75,960,660))),
 ('Mà vì chưa có ai',T('hoc',c0=(1.9,960,640),c1=(2.5,960,650),tren=lambda t,a,b:tran(.35*u_(t,a,b)))),
 ('Măng mọc thành',T('hoc',c0=(1.15,960,760),c1=(1.3,960,820))),
 ('To',T('hoc',c0=(2.2,650,860),c1=(2.4,640,820))),
 ('Ín không chịu',goc('hoc',_keoao,(1.05,1000,640),(1.15,1040,620))),
 ('Cô ấy kéo áo tôi',VR('hoc',_tayao,x=900,y=560,loc='som')),
 ('Rồi sương ở trong hốc',goc('hoc',_suongra,(1.15,960,680),(1.3,960,700))),
 ('Tôi nói đi ra',goc('hoc',_chansuong,(1.0,960,600),(1.08,960,640))),
]
TIENG[5]=[('Hai vợ chồng tôi vào',.1,'la_buoc',.09,0),('Ín bẻ măng',.42,'khuc',.13,0),('bẹ lột',.2,'xeo',.05,.1),('Bên khe ấy',-.3,'tram',.09,0),('Cô ấy kéo áo',0,'vai',.05,0),('Rồi sương',-.2,'gio_rit',.06,0)]
# ================= 6 – TRONG SƯƠNG =================
def _taymo(t,u):  # chìa tay ra, bàn tay mờ mất trong sương
    v=em(u/2.2); return f'<g opacity="{1-.0*v:.2f}">'+H.tay(-40,360,1.5,14,da='#E2B48E',ao='#2A3448',nam=.1+.1*math.sin(t*2))+'</g>'
def _namsuong(bams,**k): return lambda t,u:D.nam_tay(t,0,0,1.15,bam=xung(u,bams),**k)
def _doba(t,a,b,ba=True):
    u=u_(t,a,b); x=560+180*u; s=''
    if ba: s+=f'<g opacity="{.2+.5*em(u*1.6-.5):.2f}" filter="url(#r_mo3)">'+D.suong_ng(t,x+640,1000,1.15)+'</g>'
    s+=mau('som',ron.nguoi('pan',x,980,1.3,tp=(-56,10),tt=(30,-20),bieu='so',chop=0)+ron.nguoi('in',x+230,985,1.25,tt=(56,-10),bieu='so',liec=6,chop=0)); return s+suong_(t,930,.55)+suong_(t+9,760,.35)
def _chanla(t,a,b,ba=False):  # ba đôi chân trên lá ướt, đôi thứ ba dài và nhẵn
    s=''
    for i,(x,da) in enumerate(((430,'#E2B48E'),(860,'#EBC8AA'))+(((1330,'#A9B498'),) if ba else ())):
        n=t*4+i*1.4
        for k in(0,1): y=890-max(0,math.sin(n+k*3.14))*90; s+=bchan(x+k*140,y,1.2 if i<2 else 1.3,da)+p(f'M{x+k*140-64},{-60} H{x+k*140+64} L{x+k*140+46},{y-300:.0f} H{x+k*140-46}Z',('#1C202C','#14151F','#96A286')[i],9)
    return mau('som',s)+suong_(t,960,.6)+(f'<ellipse cx="1440" cy="560" rx="460" ry="560" fill="#C8D4CE" opacity=".5" filter="url(#r_mo30)"/>' if ba else '')
def _taythuba(t,u,**k):
    v=em(u/1.2); return D.nam_tay(t,0,40,1.1,uot=True,**k)+D.tay_tre(360-240*v,-620+390*v,1.25,112+2*math.sin(t*2),nam=.35*v)+''.join(VI.giot(t,a,b,b+230,1.4,ph,1.0) for a,b,ph in((-20,60,0),(120,80,.6)))
def _tayrong(t,u):
    v=em(u/.8); return H.tay(-60,360-30*v,1.45,8+3*math.sin(t*20)*(1-v),da='#E2B48E',ao='#2A3448',nam=.55*(1-v))
def _motminh(t,a,b,cui=True):
    ds=(('nam2',200,930,1.1),('chi',410,900,1.05),('bacu2',600,890,1.0),('lang',1320,890,1.1),('nu3',1510,900,1.05),('nam3',1720,930,1.1))
    return mau('som',''.join(ron.nguoi(n,x,y,s,bieu='buon',chop=chop(t,x%40)) for n,x,y,s in ds)+ron.nguoi('pan',960,1010,1.55,bieu='buon',tt=(4,0),tp=(-4,0),fy=10,nghieng=0))
CAU[6]=[
 ('Tôi chìa tay ra',VR('trang_',_taymo,y=560,loc='som',tren=lambda t,a,b:f'<g opacity="{.96*em((t-a)/2.2):.2f}">'+''.join(f'<ellipse cx="{960+q*170+20*math.sin(t+q)}" cy="{470+q%2*120}" rx="330" ry="250" fill="#C8D6D0" filter="url(#r_mo30)"/>' for q in(-2,-1,0,1,2))+'</g>')),
 ('Tôi chỉ còn biết',VR('trang_',_namsuong([]),y=560,loc='som',tren=lambda t,a,b:trang(t,.3))),
 ('Cô ấy bấm hai cái',VR('trang_',_namsuong([.5,.95]),y=560,loc='som',c0=(1.1,960,540),c1=(1.2,960,540))),
 ('Tôi bấm lại',C('pan','so','trang_',s=2.6,y=500,liec=7,tren=lambda t,a,b:suong_(t,900,.5))),
 ('Chúng tôi dò',goc('trang_',lambda t,a,b:_doba(t,a,b,False),(1.05,900,620),(1.12,940,620))),
 ('Tôi nghe tiếng chân mình',goc('trang_',_chanla,(1.05,700,660),(1.12,800,680))),
 ('Rồi một tiếng chân nữa',goc('trang_',lambda t,a,b:_chanla(t,a,b,True),(1.05,900,640),(1.25,1240,660))),
 ('ở phía sau Ín',goc('trang_',_doba,(1.2,1040,560),(1.35,1200,480))),
 ('Có thêm một bàn tay',VR('trang_',_taythuba,y=560,loc='som')),
 ('Lạnh',VR('trang_',lambda t,u:_taythuba(t,9),y=560,loc='som',c0=(1.35,1000,480),c1=(1.6,1010,430))),
 ('Anh ơi',C('in','sung','trang_',vai='IN',s=2.7,y=500,sau=lambda t,a,b:trang(t,.5+1.1*u_(t,a,b)))),
 ('Đường trơn',goc('trang_',lambda t,a,b:trang(t,1.2),(1.0,960,540),(1.2,960,540))),
 ('Tôi tuột mất',VR('trang_',_tayrong,y=560,loc='som')),
 ('Sau này tôi kể',goc('san2',_motminh,(1.05,960,620),(1.2,960,640),amb='im')),
 ('Tuột mất+0.15',goc('san2',_motminh,(1.7,960,560),(1.9,960,540),amb='im')),
 ('đang kể với mọi người',C('pan','thuong','toi',s=2.9,y=500,liec=0,loc='dem',c0=(1.05,960,540),c1=(1.22,960,500),amb='im')),
]
TIENG[6]=[('Chúng tôi dò',.1,'la_buoc',.09,-.4),('Rồi tiếng chân Ín',-.2,'la_buoc',.08,.1),('Rồi một tiếng chân nữa',0,'la_buoc',.12,.6),('Có thêm một bàn tay',.1,'tram',.14,0),('Có thêm một bàn tay',.6,'nho_giot',.09,0),('Đường trơn',-.35,'whoosh',.12,0)]
# ================= 7 – NĂM DẤU NGÓN TAY =================
def _vongduoc(t,a,b,cui=0):
    s=''.join(D.duoc(t,x,y,.55) for x,y in((250,520),(620,480),(1330,480),(1690,520)))
    m=''.join(ron.nguoi(n,x,y,k,bieu='so',tt=(120 if x<960 else 14,-20),tp=(-120 if x>960 else -14,20),chop=chop(t,x%40)) for n,x,y,k in(('nam2',330,930,1.15),('chi',560,890,1.05),('bacu2',780,870,1.0),('nu3',1140,870,1.0),('lang',1370,890,1.15),('nam3',1600,930,1.15)))
    s+=mau('am',m)+mau('dem',ron.nguoi('pan2',960,1030,1.4,dang='quy',bieu='so',nghieng=2*math.sin(t*9),tt=(16,-60),tp=(-16,60),chop=0))+''.join(VI.giot(t,x,860,1036,1.2,ph,.8) for x,ph in((880,0),(1040,.5)))
    return s+ho_(t,960,460,980,330,.22)
def _keotay(t,u,nguoc=False):
    v=em((u-.2)/.9); k=v if nguoc else 1-v
    return D.co_tay(t,0,0,1.25,k)+H.tay(-120+330*k*0-320*k+230*(1-k)-150,-330,1.0,176,da='#E2B48E',ao='#2A3448',nam=.6)
def _caudau(t,u): return D.co_tay(t,-60,0,1.35,1,rung=1.5)
def _bamlai(t,u): # tay ai đó bám vào cổ tay rồi rút: khớp năm dấu
    v=em((u-1.4)/.9); return D.co_tay(t,-60,0,1.35,1)+f'<g opacity="{.75*(1-v):.2f}" filter="url(#r_mo3)">'+H.tay(80,330+60*v,1.15,-10,da='#C8B8AA',ao='#1E2438',nam=.35)+'</g>'
def _anui(t,a,b): return mau('am',ron.nguoi('lang',790,980,1.6,tp=(-104,-6),bieu='buon',mo_mieng=_mieng('LANG',t),liec=6,chop=chop(t,3)))+mau('dem',ron.nguoi('pan2',1090,990,1.5,bieu='buon',fy=9,liec=-3,chop=chop(t,8)))
def _haigui(t,a,b): return _motminh2(t)
def _motminh2(t): return mau('dem',ron.nguoi('pan2',960,1010,1.55,bieu='khoc',fy=8,tt=(6,0),tp=(-6,0)))+mau('dem',''.join(g(x,1020,1.2,0,''.join(mang(q,-150,.62) for q in(-60,-10,46))+p('M-110,-170 L110,-170 L80,0 Q0,20 -80,0Z','#8A6A3C',9)+''.join(ln(f'M{-104+i*6},{-140+i*32} Q0,{-126+i*32} {104-i*6},{-140+i*32}',c='#4A341C',w=5) for i in range(5))) for x in(600,1320)))
def _chanuoc(t,u): # chậu nước, chà cổ tay
    d=70*math.sin(t*9); s=el(0,190,640,220,'#3A2416',12)+el(0,170,590,180,'#1E3A44',7)+D.co_tay(t,-40,30,1.15,1)+H.tay(30+d,-250,1.05,170,da='#E2B48E',ao='#2A3448',nam=.5)
    s+=''.join(f'<ellipse cx="{-20+d*.4:.0f}" cy="190" rx="{r}" ry="{r*.28:.0f}" fill="none" stroke="#BFE0EA" stroke-width="5" opacity="{1-(r-120)/480:.2f}"/>' for r in[120+(t*320+k*160)%480 for k in range(3)])
    return s+p('M-590,190 Q0,250 590,190 Q560,350 0,350 Q-560,350 -590,190Z','#1E3A44',0,'opacity=".55"')
CAU[7]=[
 ('Tôi chạy về',goc('san2_dem',lambda t,a,b:_chanchay(t,a,b,'dem'),(1.0,960,580),(1.08,960,600))),
 ('Mọi người vây quanh',goc('san2_dem',_vongduoc,(1.0,960,560),(1.08,960,620))),
 ('Ín đâu',C('lang','so','san2_dem',vai='LANG',s=2.6,y=500,loc='am',truoc=ho(1650,500,420,420))),
 ('Sương dày quá',C('pan2','so','san2_dem',vai='PAN',s=2.7,y=500,liec=-7,run=1.5)),
 ('Cháu tuột mất',goc('san2_dem',_vongduoc,(1.5,960,700),(1.65,960,720))),
 ('Tôi vừa nói vừa kéo',VR('toi',_keotay,x=900,y=560,loc='dem',amb='dem_kho')),
 ('Vì trên cổ tay tôi',VR('toi',_caudau,x=900,y=560,loc='am',amb='dem_kho')),
 ('Nhỏ',VR('toi',_caudau,x=900,y=560,loc='am',c0=(1.4,1040,560),c1=(1.75,1080,550),amb='dem_kho')),
 ('Tay tuột thì',C('pan2','so','toi',s=2.8,y=500,liec=-6,loc='dem',amb='dem_kho')),
 ('Phải có người bám',VR('toi',_bamlai,x=900,y=520,loc='am',amb='dem_kho')),
 ('Khổ thân chú',goc('san2_dem',_anui,(1.1,940,560),(1.25,920,500))),
 ('Thôi thắp đuốc',goc('san2_dem',lambda t,a,b:_vongduoc(t,a,b),(1.0,960,500),(1.12,960,480))),
 ('Cả bản thương tôi',goc('san2_dem',lambda t,a,b:_motminh2(t),(1.1,960,620),(1.25,960,660))),
 ('Đêm đó câu thương',C('pan2','buon','san2_dem',s=2.8,y=500)),
 ('Tôi ngâm nước',VR('toi',_chanuoc,y=520,loc='dem',amb='nha_dem')),
 ('Năm dấu ngón tay vẫn',VR('toi',_caudau,x=900,y=560,loc='dem',c0=(1.2,1000,560),c1=(1.5,1060,550),amb='nha_dem')),
]
TIENG[7]=[('Tôi chạy về',0,'chay',.12,0),('Mọi người vây',-.1,'xi_xao',.07,0),('Vì trên cổ tay',-.1,'tram',.11,0),('Thôi thắp',.1,'lua_gan',.10,.3),('Tôi ngâm nước',0,'cha_nuoc',.12,0)]
# ================= 8 – HỐC ĐÁ =================
def _hangduoc(t,a,b):
    s=''
    for i in range(9):
        x=120+i*210+16*math.sin(t+i); y=700+40*math.sin(i*2.1); k=.4+.1*(i%3); s+=mau('dem',ron.nguoi(DAN[i%6],x,y+140*k,k,tt=(130,-20),bieu='so'))+D.duoc(t+i,x-40*k,y-110*k,.4*k*1.6)
    return s+suong_(t,760,.5)+suong_(t+5,900,.4)
def _goiduoc(t,a,b): return D.duoc(t,1330,470,.9)+ho_(t,1300,420,560,460,.3)+mau('am',ron.nguoi('lang',1180,1040,1.7,tp=(-128,-20),tt=(140,60),bieu='so',mo_mieng=.5+.5*math.sin(t*5),chop=0))+suong_(t,900,.4)
def _ingoi(t,x,y,s,n='trong',ls='lanh',**k):
    k.setdefault('bieu','sung'); return mau(ls,ron.nguoi(n,x,y,s,dang='quy',tt=(22,-34),tp=(-22,34),**k))
def _thayin(t,a,b): return tran(0)+_ingoi(t,960,846,1.0,ls='som')+suong_(t,900,.3)
def _vachmang(t,a,b):
    u=em(u_(t,a,b)*1.3); return _ingoi(t,960,846,1.0,ls='som')+g(960-(180+420*u),1240,3.2,-16*u,mang(0,0,1))+g(960+(180+420*u),1240,3.2,16*u,mang(0,0,1))
def _aokho(t,a,b):
    s=mau('som',vai_ao('trong',960,330,3.6)+f'<g transform="translate(960,{330}) scale(3.6)">{ron.mat_nguoi("trong",bieu="sung",chop=0)}</g>')
    return s+''.join(ln(f'M{(i*173)%1920},{(i*97+t*1500)%1200-100:.0f} l-6,60',c='#BFD4D8',w=4,e='opacity=".55"') for i in range(60) if not 400<(i*173)%1920<1520)
def _tramdat(t,u):  # tóc xổ xuống đá, trâm bạc nằm
    r=random.Random(4); s=p('M-1000,120 Q-300,60 0,90 Q500,60 1000,130 V700 H-1000Z','#4A5450',10)+''.join(ln(f'M{-420+i*24},-620 C{-430+i*24+r.randint(-10,10)},-300 {-440+i*26},0 {-520+i*30+r.randint(-20,20)},{170+r.randint(-20,50)}',c=r.choice(('#15100F','#2A2224','#1E181A')),w=22) for i in range(26))
    k=.5+.5*math.sin(t*2.4); return s+g(420,250,1.3,-14,el(0,26,190,14,'#000',0,'opacity=".4"')+ln('M-190,0 L170,0',c='#14100E',w=26)+ln('M-190,0 L170,0',c='#DDE2E2',w=14)+el(190,0,30,30,'#EEF2F2',7)+el(190,0,12,12,'#5A7A8A',3)+f'<circle cx="184" cy="-10" r="{14*k:.0f}" fill="#fff" opacity=".8" filter="url(#r_mo3)"/>')
def _reulun(t,a,b):
    s=p('M-20,560 Q900,520 1940,570 V1100 H-20Z','#3E5236',10)+''.join(ln(f'M{(i*97)%1920},{600+(i*53)%460} q6,-16 14,-22',c='#6A8450',w=5) for i in range(170))
    s+=el(1130,790,300,120,'#1E2A1C',8)+el(1130,770,262,92,'#141E14',0)+''.join(ln(f'M{1130+290*math.cos(q):.0f},{790+112*math.sin(q):.0f} l{26*math.cos(q):.0f},{14*math.sin(q):.0f}',c='#54703E',w=7) for q in[i*.3 for i in range(21)])
    s+=p('M260,1100 C250,860 330,720 460,700 C620,690 720,860 730,1100Z','#14151F',10)+p('M300,-20 L640,-20 C690,300 700,520 640,740 Q470,800 300,740Z','#2B3350',10)+el(560,720,44,30,'#E0C4AC',8)
    return mau('som',s)
def _nhinxuyen(t,a,b): return None
def _pancan(t,a,b): return _ingoi(t,1130,1010,1.5,ls='som')+mau('som',R.dung_lung('pan',620,1080,1.75,t))
CAU[8]=[
 ('Cả bản đốt đuốc',goc('rung_tre_dem',_hangduoc,(1.0,960,560),(1.1,960,640))),
 ('Suốt đêm chỉ nghe',goc('rung_tre_dem',_goiduoc,(1.05,1120,560),(1.18,1160,520))),
 ('Gần sáng',goc('hoc',_vachmang,(1.1,960,660),(1.3,960,690))),
 ('Cô ấy ngồi trong hốc',goc('hoc',_thayin,(1.6,960,680),(1.9,960,680))),
 ('Cả đêm mưa',goc('trang_',lambda t,a,b:''.join(ln(f'M{(i*173)%1920},{(i*97+t*1700)%1200-100:.0f} l-10,80',c='#6E8488',w=5,e='opacity=".7"') for i in range(120))+mau('som',''.join(g(x,y,2.2,r_,p('M0,0 Q60,-24 130,6 Q60,26 0,0Z','#5E7A42',6))+VI.giot(t,x+230,y+16,y+300,1.1,x*.01,1) for x,y,r_ in((300,260,10),(900,160,16),(1300,420,6),(520,620,14)))),(1.0,960,540),(1.06,960,560))),
 ('áo cô ấy khô nguyên',goc('hoc_trong',_aokho,(1.05,960,560),(1.15,960,700))),
 ('Búi tóc đã xổ',VR('toi',_tramdat,y=560,loc='som',amb='rung_im')),
 ('Cái trâm bạc',VR('toi',_tramdat,y=560,loc='som',c0=(1.5,1300,760),c1=(1.7,1340,780),amb='rung_im')),
 ('Bên cạnh cô ấy',goc('hoc_trong',_reulun,(1.05,860,600),(1.15,960,660))),
 ('như vừa có ai',goc('hoc_trong',_reulun,(1.45,1100,740),(1.7,1130,770))),
 ('Ín ơi',C('pan2','khoc','hoc',vai='PAN',s=2.6,y=500)),
 ('Cô ấy nhìn tôi',C('trong','sung','hoc_trong',s=2.7,y=500,loc='som')),
 ('Nhìn như nhìn',goc('hoc_trong',_pancan,(1.1,1000,640),(1.3,1100,640))),
 ('Tôi cầm tay cô ấy',VR('hoc_trong',_nam([1.0,1.45]) ,y=560,loc='som')),
 ('Tay cô ấy không',VR('hoc_trong',lambda t,u:D.nam_tay(t,0,0,1.15,bam=0,mo=.35),y=560,loc='som',c0=(1.12,960,540),c1=(1.3,980,540))),
]
TIENG[8]=[('Cả bản đốt',0,'lua_gan',.09,-.3),('Suốt đêm',-.1,'chim_dem',.06,.5),('Gần sáng',.2,'la',.10,0),('Cả đêm mưa',.0,'mua_la',.10,0),('Cái trâm',.1,'tram',.09,0),('Cô ấy nhìn tôi',0,'gio_rit',.05,0)]
# ================= 9 – NHẦM THANG =================
def _vesan(t,a,b):
    x=960-60*u_(t,a,b); return mau('som',''.join(ron.nguoi(n,X,y,k,bieu=bi,tt=(24,-20),tp=(-24,20),liec=l,chop=chop(t,X%30)) for n,X,y,k,bi,l in(('nu3',x-330,1000,1.15,'so',6),('chi',x+300,1000,1.15,'so',-6),('lang',x+520,990,1.2,'buon',-6),('pan2',x+720,1000,1.2,'buon',-6)))+ron.nguoi('trong',x,1030,1.3,bieu='sung',tt=(4,0),tp=(-4,0),chop=0))
def _toithang(t,a,b):
    u=em(u_(t,a,b)); return lung_(t,'trong',760-280*u,960-50*u,1.0-.22*u,.6,'som')+mau('som',''.join(ron.nguoi(n,x,1010,1.15,bieu='so',liec=-7,chop=0) for n,x in(('chi',1080),('nu3',1270),('bacu2',1450))))
def _nhinnhau(t,a,b): return mau('som',ron.nguoi('chi',780,1100,1.9,bieu='sung',liec=-6,tt=(140,60))+ron.nguoi('bacu2',1180,1110,1.95,bieu='so',liec=-6))
def _me_dut(t,a,b): return ho_(t,560,860,420,300)+ngoi_se(t,1040,985,1.5,dut=(t-a)>.5,nghieng=8*em((t-a)/.5),bieu='so')
def _nammetay(t,u):  # bàn tay nhăn của mẹ lần từ cổ tay xuống bàn tay con dâu
    v=em((u-.2)/1.8); m=p('M-1100,-90 L-160,-70 L-150,76 L-1100,120Z','#2B3350',10)+p('M-170,-54 L240,-60 C330,-76 380,-50 400,-10 L400,30 C340,70 280,64 240,58 L-160,58Z','#D8BFAA',10)+''.join(_ong(f'M390,{-34+i*24} L{540-abs(i-1.5)*18:.0f},{-44+i*32}','#D8BFAA',24) for i in range(4))+_ong('M270,-60 Q330,-120 400,-126','#D8BFAA',27)
    X=-60+300*v; m+=H.tay(X-30,-330,1.12,176,da='#D2AC90',ao='#33304A',nam=.42)+ln(f'M{X-70:.0f},-190 q30,16 70,4 M{X-60:.0f},-160 q30,14 60,2 M{X-66:.0f},-222 q30,12 74,0',c='#8A5E48',w=5)
    return m
def _mamcom(t,a,b): return ho_(t,560,870,440,320)+_ingoi(t,1080,930,1.45,ls='am')+D.mam(1080,1000,.95)
def _nhen(t,a,b): return mau('ngay',p('M1500,-20 h130 V1100 h-130Z','#4A3422',10)+vai_ao('trong',760,330,3.2)+f'<g transform="translate(760,330) scale(3.2)">{ron.mat_nguoi("trong",bieu="sung",chop=0)}</g>')+D.nhen(t,1130,640,1520,470)
CAU[9]=[
 ('Về tới sân',goc('san2',_vesan,(1.05,960,660),(1.2,940,720),amb='ngay_kho')),
 ('tự đi',C('trong','sung','san2',s=2.5,y=510,loc='som')),
 ('Cô ấy đi về phía',goc('san2',_toithang,(1.05,860,640),(1.2,700,700))),
 ('Mười năm làm dâu',goc('san2',_nhinnhau,(1.1,960,560),(1.2,960,540))),
 ('chưa một lần',T('san2',c0=(1.5,1493,740),c1=(1.6,1493,720))),
 ('Bảy bậc',goc('bac_ngay',lambda t,a,b:buoc_thang(t,a,b,8,3,'#D8BFAA'),(1.0,960,560),(1.05,960,520))),
 ('Cô ấy không đếm',C('trong','thuong','san2',s=2.9,y=480,c0=(1.1,960,560),c1=(1.3,960,640))),
 ('Ai lên nhà đấy',goc('bep_am',_me_dut,(1.1,1000,600),(1.3,1040,640))),
 ('Ín đấy mẹ',C('pan','cuoi','nha_ngay',vai='PAN',s=2.6,y=500)),
 ('Mẹ lần tìm',VR('bep_am',_nammetay,x=900,y=560,loc='am')),
 ('Mẹ nắm rất lâu',C('me','buon','bep_am',s=2.8,y=490)),
 ('Tay nó đây',C('me','so','bep_am',vai='ME',s=2.9,y=490,c0=(1.05,960,540),c1=(1.22,960,520))),
 ('Hai ngày Ín',goc('bep_am',_mamcom,(1.05,1000,640),(1.15,1040,640))),
 ('Cô ấy ngồi đúng',goc('nha_ngay',lambda t,a,b:_ingoi(t,1080,930,1.45,ls='ngay'),(1.1,1040,620),(1.3,1080,560))),
 ('mắt mở suốt',C('trong','sung','bep_am',s=3.0,y=490,c0=(1.1,960,540),c1=(1.3,960,500))),
 ('Sáng thứ ba',goc('nha_ngay',_nhen,(1.0,960,540),(1.18,1200,560))),
]
TIENG[9]=[('Về tới sân',0,'xi_xao',.05,0),('Bảy bậc',-.1,'buoc_go',.13,0),('Ai lên nhà',-.25,'xeo',.08,0),('Tay nó đây',-.1,'tram',.09,0)]
# ================= 10 – GỌI VÍA =================
def _hotay(t,a,b): return ho_(t,560,870,440,320)+mau('am',ron.nguoi('mo',780,960,1.5,dang='quy',tp=(-112+8*math.sin(t*3),0),bieu='thuong',liec=6,chop=chop(t,3))+ron.nguoi('trong',1130,960,1.45,dang='quy',bieu='sung',tt=(20,-34),tp=(-20,34),chop=0)+ron.nguoi('pan',1500,980,1.4,dang='quy',bieu='so',liec=-7))
def _mohoi(t,a,b): return ''.join(VI.giot(t,x,y,y+300,2.0,ph,1.3) for x,y,ph in((800,330,0),(1130,360,.8)))
def _layao(t,u): v=em((u-.2)/1.0); return D.ao(t,120,-330-80*v,1.0,0)+H.tay(-190+60*v,260-120*v,1.3,24,da='#DDB08C',ao='#1C2032',nam=.55)
def _daubanao(t,a,b,phong=0.0,cong=0.0,ong=True,chong_='thuong',ls='dem'):
    y=560+cong; s=''
    if ong: s+=D.duoc(t,470,620,.6)+ho_(t,470,560,460,380,.26)+mau(ls,ron.nguoi('mo',360,1000,1.4,tp=(-120,-20),bieu='so' if phong else 'thuong',liec=7,chop=0))+mau(ls,ron.nguoi('pan',1560,1000,1.45,bieu=chong_,liec=-7,tt=(60,-40)))
    return s+mau(ls,''.join(tre(x,1010,480,20,'#4A5030','#14180C',x,la=False) for x in(690,1230))+D.don(620,1300,y,cong*.4)+D.ao(t,960,y+14,1.0,phong))+suong_(t,960,.4)
def _tho_ao(t): return .5-.5*math.cos(t*2.6)
def _aocan(t,u,lech=False,uot=0,v0=None): return D.don(-1000,1000,-420,14)+D.ao(t,0,-400,1.95,_tho_ao(u) if v0 is None else v0(u),lech=lech,uot=uot)
def _omao(t,a,b): return mau('dem',ron.nguoi('pan',960,1040,1.75,bieu='khoc',tt=(0,0),tp=(0,0),nghieng=8)+D.ao(t,985,610,.92,.3+.5*_tho_ao(t))+_ong('M836,720 Q800,900 1010,880','#2A3448',62)+_ong('M1090,720 Q1140,880 940,800','#2A3448',62)+el(1026,876,30,26,'#E2B48E',7)+el(926,796,30,26,'#E2B48E',7))
def _thoco(t,a,b): # áo thở vào cổ
    v=_tho_ao(t); x=560+160*u_(t,a,b); y=1040-abs(math.sin(t*5))*8
    s=mau('dem',ron.nguoi('pan',x+300,y,1.7,bieu='khoc',tt=(0,0),tp=(0,0),nghieng=-6)+D.ao(t,x+330,y-440,.86,.2+.7*v)+_ong(f'M{x+170},{y-310} Q{x+150},{y-140} {x+350},{y-170}','#2A3448',60)+el(x+366,y-172,30,26,'#E2B48E',7))
    return s+f'<ellipse cx="{x+420}" cy="{y-500:.0f}" rx="{60+90*v:.0f}" ry="{26+20*v:.0f}" fill="#E4ECEA" opacity="{.5*v:.2f}" filter="url(#r_mo9)"/>'
def _molui(t,a,b): x=960-140*em(u_(t,a,b)*1.6); return D.duoc(t+.5*math.sin(t*20),x+190,560,.8,r=6*math.sin(t*17))+ho_(t,x+190,500,520,420,.3)+mau('am',ron.nguoi('mo',x,1040,1.7,tp=(-126+3*math.sin(t*23),-20),bieu='sung',liec=7,mo_mieng=_mieng('MO',t),chop=0))
CAU[10]=[
 ('Tôi mời ông mo Chựa',goc('bep_am',_hotay,(1.05,980,640),(1.15,980,620))),
 ('hỏi tôi đúng một câu',C('mo','thuong','bep_am',s=2.7,y=490,liec=7,truoc=ho(300,900,520,420))),
 ('Vía nó rơi ở đâu',C('mo','so','bep_am',vai='MO',s=3.0,y=480,truoc=ho(300,900,520,420))),
 ('Tôi biết phải trả lời',C('pan','so','bep_am',s=2.8,y=500,liec=-7,sau=_mohoi)),
 ('ở hốc đá',T('hoc',c0=(1.4,960,650),c1=(1.6,960,650),tren=lambda t,a,b:tran(.25))),
 ('Nhưng nói thế',C('mo','so','bep_am',s=2.7,y=490,truoc=ho(300,900,520,420))),
 ('Vì sao lại rơi',VR('toi',lambda t,u:D.nam_tay(t,0,0,1.15,mo=.9*em(u/1.2)),y=560,loc='som',amb='im')),
 ('Cháu không rõ',C('pan','so','bep_am',vai='PAN',s=2.7,y=500,liec=-8,sau=_mohoi)),
 ('Ông mo nhìn cổ tay',VR('bep_am',lambda t,u:D.co_tay(t,0,0,1.25,.35),x=900,y=560,loc='am')),
 ('Tôi kéo tay áo xuống',VR('bep_am',lambda t,u:_keotay(t,u+.1),x=900,y=560,loc='am')),
 ('Ông không hỏi nữa',VR('nha_ngay',_layao,x=960,y=560,loc='am')),
 ('Đêm ấy chúng tôi',goc('dau_ban',_daubanao,(1.0,960,560),(1.1,960,620))),
 ('Ông mo bảo',C('mo','thuong','dau_ban',s=2.6,y=500,liec=6,truoc=ho(300,500,420,420))),
 ('Ín ơi Về',goc('dau_ban',_goisuong('pan','so','PAN',x=760,s=1.65),(1.05,900,580),(1.15,840,540))),
 ('về với nhà',goc('dau_ban',lambda t,a,b:_aogio2(t,a,b),(1.1,960,600),(1.2,960,600))),
 ('Tôi mới gọi',C('pan','sung','dau_ban',s=2.6,y=500,liec=6)),
 ('Cái đòn tre',goc('dau_ban',lambda t,a,b:_daubanao(t,a,b,.7*em((t-a)/.7),60*em((t-a)/.5),True,'sung'),(1.15,960,620),(1.25,960,640),rungm=.3)),
 ('Cái áo phồng lên',VR('dau_ban',_aocan,y=520,loc='dem')),
 ('Rồi xẹp',VR('dau_ban',lambda t,u:_aocan(t,u,v0=lambda q:.5+.5*math.cos(q*2.6)),y=520,loc='dem',c0=(1.1,960,560),c1=(1.2,960,600))),
 ('Như có người đang',VR('dau_ban',_aocan,y=520,loc='dem',c0=(1.4,960,560),c1=(1.7,960,540))),
 ('Nhanh quá',goc('dau_ban',_molui,(1.1,960,560),(1.3,900,520))),
 ('Tôi không nghe',goc('dau_ban',_omao,(1.05,960,600),(1.2,960,600))),
 ('Tôi ôm nó về',goc('san2_dem',_thoco,(1.05,900,600),(1.1,960,600))),
 ('Nó thở vào cổ',goc('san2_dem',_thoco,(1.55,1010,560),(1.75,1080,520))),
]
def _aogio2(t,a,b): return _daubanao(t,a,b,.12,0,False)
TIENG[10]=[('Đêm ấy chúng tôi',-.3,'hu',.07,-.2),('Đêm ấy chúng tôi',.6,'vai',.09,.1),('Cái đòn tre',-.12,'ket',.18,0),('Cái áo phồng',-.1,'tho_nang',.10,0),('Như có người đang',0,'tho_nang',.13,0),('Nó thở vào cổ',0,'tho_nang',.15,.3)]
# ================= 11 – EM VỀ RỒI =================
def _chanthang(t,a,b): return _goisuong('pan','so','PAN',x=1270,y=1000,s=1.25)(t,a,b)+mau('dem',D.ao(t,1290,640,.5,.4+.3*_tho_ao(t)))+suong_(t,960,.5)
def _khoac(t,a,b):
    v=em((t-a)/1.0); return ho_(t,560,870,440,320)+_ingoi(t,1000,1010,1.75,ls='am')+mau('am',D.ao(t,1000,560-60*(1-v)+80,1.08,.55*(1-v)+.1)+H.tay(700-60*(1-v),740-90*(1-v),.8,60,ao='#2A3448',nam=.5)+H.tay(1300+60*(1-v),740-90*(1-v),.8,-60,ao='#2A3448',nam=.5,flip=True))
def _choplech(t,a,b,ls='am',n='trong',m0=.35,m1=.95):
    u=t-a; f=lambda q:max(0,1-abs((u-q)/.16)); s=3.6
    return mau(ls,vai_ao(n,960,500,s)+f'<g transform="translate(960,500) scale({s},{s*1.06})">{D.mat_lech(n,min(1,1.5*f(m0)),min(1,1.5*f(m1)),bieu="sung")}</g>')
def _tapcuoi(t,a,b,vai=None):
    u=em(u_(t,a,b)); return mau('am',vai_ao('trong',960,430,3.9)+f'<g transform="translate(960,430) scale(3.9,4.1)">{ron.mat_nguoi("trong",bieu="sung" if u<.45 else "cuoi",mo_mieng=_mieng("TRONG",t) if vai else .1+.3*u,chop=0,lech=0)}</g>')
def _anhom(t,a,b): return _canha(t,a,b,ds=(('me',1500,950,1.35,'so'),('lang',560,900,1.2,'cuoi'),('chi',1240,900,1.2,'cuoi'),('trong',960,980,1.4,'cuoi'),('pan',800,990,1.45,'khoc')))
def _mequay(t,a,b): return mau('am',ron.nguoi('me',1080,1060,1.9,bieu='so',liec=9,fx=20,nghieng=9,flip=False))+D.g(0,0,1,0,'')
def _chiin(t,u,**k): return _buocchi(t,u,**k).replace('#E2B48E','#EBCDB2').replace('#2A3448','#2B3350')
def _nutxoay(t,u): return _chiin(t,9,xoay=180*em((u-.9)/.7))
def _aobep(t,a,b,ls='am',uot=1): return mau(ls,D.don(780,1700,330)+D.ao(t,1240,345,1.05,.06,uot=0))+(''.join(VI.giot(t,1240+dx,722,905,1.7,ph,1.0) for dx,ph in((-110,0),(20,.6),(120,1.1))) if uot else '')+el(1240,908,150,16,'#6E9AA8',0,'opacity=".35"')
def _gauao(t,u): return D.ao(t,0,-760,2.6,0)+''.join(VI.giot(t,x,192,470,1.7,ph,1.9) for x,ph in((-230,0),(60,.65),(290,1.15)))+el(40,480,420,44,'#8AB4C0',0,'opacity=".3"')
CAU[11]=[
 ('Ín ơi',goc('san2_dem',_chanthang,(1.1,1240,620),(1.25,1270,640))),
 ('Tôi khoác áo',goc('bep_am',_khoac,(1.05,980,600),(1.15,1000,580))),
 ('Mắt trái chớp',goc('bep_am',_choplech,(1.1,960,500),(1.2,960,480))),
 ('Rồi mắt phải',goc('bep_am',lambda t,a,b:_choplech(t,a,b,m0=-9,m1=.45),(1.3,960,480),(1.45,960,470))),
 ('Em Về Rồi',goc('bep_am',lambda t,a,b:_tapcuoi(t,a,b,1),(1.0,960,540),(1.2,960,560))),
 ('Cả nhà òa lên',goc('bep_am',_anhom,(1.0,960,560),(1.1,900,620))),
 ('Tôi quỳ xuống',goc('bep_am',_anhom,(1.45,880,680),(1.6,880,680))),
 ('Chỉ có mẹ',goc('bep_am',_mequay,(1.05,1040,580),(1.2,1080,540))),
 ('Như đang nghe',T('cua',c0=(1.0,960,540),c1=(1.2,960,560),suong=(930,.12))),
 ('Ông mo buộc chỉ',VR('bep_am',_chiin,x=860,y=480,loc='am')),
 ('Cái nút vừa thắt',VR('bep_am',_nutxoay,x=860,y=480,loc='am',c0=(1.5,1010,540),c1=(1.75,1020,540))),
 ('Treo cái áo này',goc('bep_am',lambda t,a,b:_aobep(t,a,b,uot=0),(1.05,1100,560),(1.15,1160,540))),
 ('Áo khô là',C('mo','thuong','bep_am',vai='MO',s=2.7,y=490,truoc=ho(300,900,520,420))),
 ('Áo còn ướt',C('mo','so','bep_am',vai='MO',s=3.0,y=480,truoc=ho(300,900,520,420))),
 ('Cái áo ấy sáng ra',goc('bep_am',_aobep,(1.05,1160,560),(1.2,1240,600))),
 ('gấu áo nhỏ nước',VR('nhabep',_gauao,y=460,loc='dem',c0=(1.0,960,560),c1=(1.1,960,600))),
]
TIENG[11]=[('Mắt trái',-.1,'tram',.12,0),('Cả nhà òa',0,'xi_xao',.07,0),('Như đang nghe',0,'gio_rit',.07,.4),('Cái nút vừa',.5,'xeo',.10,0),('Cái áo ấy',.2,'nho_giot',.10,.2),('gấu áo',.2,'nho_giot',.14,.1)]
