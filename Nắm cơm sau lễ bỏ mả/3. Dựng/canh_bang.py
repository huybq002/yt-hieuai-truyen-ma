"""Góc máy của từng cảnh: BANG[đoạn][cảnh] = [góc, …]. Đoạn 1 dựng tay trong doan-01/doan.py."""
from dao_dien import *
import hinh_tap as H
import ron

def P(n,x,y=1000,s=1.7,**k): return dict(n=n,x=x,y=y,s=s,**k)
def tn(*a,**k): return ron.tuong(*a,vien=False,**k)   # tượng ban ngày: không viền trăng
ONG=dict(tt=(-18,-58),tp=(18,58))            # hai tay đưa ra trước
ONH=dict(tt=(-10,-70),tp=(10,70))            # ôm sát bụng
LANH='<rect width="1920" height="1080" fill="#3A5E82" opacity=".24"/>'   # hồi tưởng: phủ lạnh
def lop(*ds):
    """ghép nhiều lớp vẽ (chuỗi hoặc hàm (t,a,b))"""
    return lambda t,a,b:''.join(x(t,a,b) if callable(x) else x for x in ds)
def L(x,y,than_,s=1.0,loc=None,r=0):
    """đặt một đạo cụ (chuỗi hoặc hàm t) tại (x,y), có thể nhuộm theo ánh sáng"""
    def f(t,a,b):
        m=H.g(x,y,s,r,than_(t) if callable(than_) else than_)
        return f'<g filter="url(#f_{loc})">{m}</g>' if loc else m
    return f
def G(ham,loc=None):
    """lớp vẽ theo giờ: ham(t, giây từ đầu góc)"""
    def f(t,a,b):
        m=ham(t,t-a); return f'<g filter="url(#f_{loc})">{m}</g>' if loc else m
    return f
def noi_c(x,y,s=1.0,day=True,loc='lua'): return L(x,y,H.noi(0,0,1,day),s,loc)
def bat_c(x,y,s=1.0,loc=None,**k): return L(x,y,H.bat(0,0,1,**k),s,loc)
def lua_(x,y,s=1.0): return lambda t,a,b: lua(x,y,s*(1+.05*nhieu(t,3,int(x))))
def khoi_(x,y,s=.6): return lambda t,a,b: khoi(x+8*nhieu(t,.4,int(x)),y,s,.3)
def nguoi_(q,ls): return lambda t,a,b: dd.nguoi1(t,a,b,q,ls)
import dao_dien as dd
def nam(n,x,y,s=1.6,goc=-86,**k):
    """người nằm: chân ở (x,y), đầu về bên trái"""
    k.setdefault('bieu','nham'); return P(n,x,y,s,nam=goc,**k)
def chan_(x,y,s=1.0,**k): return L(x,y,H.chan(0,0,1,**k),s)
def da(x,y,s=1.0,**k):   # dăm gỗ
    return L(x,y,H.dam(**k),s)
def bay(x,y,loc=None): return G(lambda t,u:H.dam_bay(t,x,y),loc)
def riu_bo(x,y,s=1.0,nhip=1.15,loc=None):
    """lưỡi rìu bổ từng nhát vào (x,y)"""
    def ham(t,u):
        k=(t%nhip)/nhip; r=-62+62*em(min(1,k/.28)) if k<.28 else (0 if k<.5 else -62*em((k-.5)/.5))
        return f'<g transform="translate({x+200},{y+40}) rotate({-r:.1f}) scale({s})">{H.riu(-100,0,1,-90)}</g>'
    return G(ham,loc)
def vet_trang(x,y,rx=420,ry=190,o=.26): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9CC4DA" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def hai_cham(x,y,s=1.0):   # con mắt đục nhìn
    return G(lambda t,u:f'<circle cx="{x}" cy="{y}" r="{(17+3*nhieu(t,3,9))*s:.1f}" fill="#CFF5C0" opacity="{.5*em((u-.5)/.5):.2f}" filter="url(#r_mo9)"/><circle cx="{x}" cy="{y}" r="{6*s}" fill="#F8FFEA" opacity="{em((u-.5)/.5):.2f}"/>')
def go_vong(x,y,m=.5):    # vòng rung nơi có tiếng gõ
    def ham(t,u):
        s=''
        for k in(0,.42):
            v=(u-m-k)/.55
            if 0<v<1: s+=f'<ellipse cx="{x}" cy="{y}" rx="{30+170*v:.0f}" ry="{10+54*v:.0f}" fill="none" stroke="#CFE4EA" stroke-width="{7*(1-v):.1f}" opacity="{.8*(1-v):.2f}"/>'
        return s
    return G(ham)
def lien_hoan(t_,x,y,s=1.0): return L(x,y,H.kien(t_,0,0,10,10),s)

# ================================================= ĐOẠN 2 – NHÀ TÔI
def D2():
    mam=lop(lua_(960,930,1.5),khoi_(960,720,.5))
    return {
 6:[T('lang',c0=(1.0,900,540),c1=(1.14,1050,560),suong=(760,.14)), T('lang',c0=(1.5,420,620),c1=(1.62,520,640),sau=G(lambda t,u:H.ga(t,860,900,.8)))],
 7:[T('san',c0=(1.05,800,560),c1=(1.2,800,600),sau=G(lambda t,u:H.ga(t,300,800,.55)+H.ga(t,520,815,.5,flip=True),'ngay')),
    T('san',c0=(1.9,1080,800),c1=(2.05,1140,860)), T('san',[P('len',1080,760,.62,tt=(14,-8))],c0=(1.7,900,560),c1=(1.85,950,600))],
 8:[T('nha_ngay',[P('me',900,990,1.75,dang='ngoi',bieu='gian',tt=(-24,-40),tp=(24,40))],c0=(1.02,960,540),c1=(1.16,940,520),truoc=L(1340,900,H.che(0,0,1),1.5,'am')),
    C('me',bieu='gian',bg='nha_ngay',c0=(1.02,960,540),c1=(1.12,960,520))],
 9:[T('san',[P('khoi',1400,980,1.45,bieu='cuoi',di=(1700,1350),tt=(-120,-60),tp=(16,-10)),P('len',880,456,.55,bieu='thuong')],c0=(1.0,960,540),c1=(1.12,1080,640),
      sau=G(lambda t,u:H.g(1400-60*u,575,1,-8,''.join(f'<path d="M-200,{i*16} L200,{i*16-30+i*9}" stroke="#4A2E1A" stroke-width="17" stroke-linecap="round"/>' for i in range(4))),'ngay')),
    C('khoi',bieu='cuoi',bg='san',s=3.2),
    T('san_chieu',[P('len',880,470,.62)],c0=(2.0,900,400),c1=(2.15,900,420))],
 10:[T('thang',c0=(2.1,1180,850),c1=(2.3,1200,880),sau=lop(chan_(1190,950,.55),L(1330,800,H.nam_dam(0,0,1,0),.55,'dem'),go_vong(1270,800,.1)),suong=(980,.12)),
     T('thang',c0=(1.2,1050,700),c1=(1.3,1100,720),sau=nguoi_(P('khoi',1330,1010,1.15,tp=(-110,-20),bieu='cuoi',vai='KHOI'),'dem'))],
 11:[C('len',bieu='gian',bg='bepam',vai='LEN',doi=(.55,'cuoi'),sau=noi_c(1560,930,1.3,loc='am')),
     T('bepam',[P('len',760,1000,1.75,dang='quy',bieu='cuoi',**ONG)],c0=(1.1,900,620),c1=(1.25,960,640),sau=lop(L(1120,930,H.hu_muoi(0,0,.01),1),noi_c(1100,930,1.4,loc='am')))],
 12:[T('bepam',[P('khoi',480,1010,1.6,dang='ngoi',bieu='cuoi',vai='KHOI',nghieng=-6,tp=(10,86)),P('len',1400,1010,1.5,dang='ngoi',bieu='cuoi'),P('me',1700,1000,1.4,dang='ngoi'),P('din_nho',250,1010,1.55,dang='ngoi',bieu='cuoi')],
       c0=(1.0,960,540),c1=(1.1,960,600),sau=mam),
     C('khoi',bieu='cuoi',bg='bepam',vai='KHOI',doi=(.6,'nham'),s=3.2)],
 13:[T('bepam',[P('ne',900,1000,2.0,bieu='cuoi',vai='NE',tt=(-40,-10),tp=(40,10)),P('khoi',1200,1040,1.55,bieu='cuoi')],c0=(1.2,980,700),c1=(1.3,960,720)),
     C('ne',bieu='cuoi',bg='bepam',vai='NE',s=3.0,y=560),
     T('san_chieu',[P('ne',900,462,.75,bieu='cuoi',vai='NE',tt=(-120,-20),tp=(120,20))],c0=(2.2,900,420),c1=(2.4,900,430)),
     T('thang',c0=(1.2,960,600),c1=(1.45,900,520),suong=(940,.18))]}
# ================================================= ĐOẠN 3 – CÂY RÌU
def D3():
    ngoi=[P('khoi',760,930,1.55,dang='ngoi',bieu='cuoi',vai='KHOI',nghieng=4),P('din_nho',1180,940,1.55,dang='ngoi',bieu='thuong',vai='DIN',nghieng=-4)]
    nuoc=G(lambda t,u:''.join(f'<circle cx="{1000+70*k+240*em((u-1)/.6):.0f}" cy="{640-90*math.sin(math.pi*em((u-1)/.7))+((k*47)%90):.0f}" r="{10+k%3*4}" fill="#CFE8EC" opacity="{.9 if 1<u<1.8 else 0}"/>' for k in range(12)))
    return {
 14:[T('suoi',ngoi,c0=(1.0,960,540),c1=(1.14,960,620),sau=L(970,940,H.riu(0,0,.5,80),1,'ngay')),
     V('suoi',lambda t,u:H.da_mai(0,60,1.1)+H.riu(-20,0,1.0,78),sang=('#FFE0A0',.2)),
     C('din_nho',bieu='thuong',bg='suoi',s=3.0)],
 15:[V('suoi',lambda t,u:H.da_mai(0,120,1.4)+H.g(math.sin(t*3.2)*110,0,1,0,H.riu(-10,-10,1.15,76)+H.tay(150,130,1.1,-52,da='#E8BE96',ao='#7A4A30')+H.tay(-190,120,.82,48,da='#F2CDAA',ao='#4E5C54',nam=.3)),x=960,y=640),
     C('khoi',bieu='cuoi',bg='suoi',vai='KHOI',x=1000),
     C('din_nho',bieu='thuong',bg='suoi',vai='DIN',s=3.0),
     T('suoi',ngoi,c0=(1.5,960,720),c1=(1.65,900,700))],
 16:[V('suoi',lambda t,u:H.tay(-190,200,1.3,20,da='#F2CDAA')+H.tay(190,200,1.3,-20,da='#F2CDAA',flip=True)+H.riu(0,-20,1.25,6),y=620,sang=('#FFE0A0',.22)),
     C('khoi',bieu='thuong',bg='suoi',vai='KHOI',doi=(.7,'cuoi')),
     T('suoi',[P('khoi',760,930,1.55,dang='ngoi',bieu='cuoi',vai='KHOI',tp=(-70,-20)),P('din_nho',1180,940,1.55,dang='ngoi',bieu='cuoi',vai='DIN')],c0=(1.2,960,650),c1=(1.3,960,640),sau=nuoc)],
 17:[T('duong_chieu',[P('khoi',1050,880,1.2,lung=False,di=(960,1120),bieu='thuong'),P('din_nho',520,980,1.4,di=(330,760),bieu='cuoi',tt=(-30,-70))],c0=(1.02,900,560),c1=(1.14,1020,560)),
     T('thang',c0=(1.6,1200,860),c1=(1.9,1230,900),sau=lop(vet_trang(1250,900),),suong=(960,.14))]}
# ================================================= ĐOẠN 4 – ĐẶT CƠM
def D4():
    return {
 18:[T('mo_ngay',[P('ba',720,960,1.45,di=(720,420),bieu='buon',flip=True)],c0=(1.05,900,600),c1=(1.14,840,620),loc='chieu',truoc=L(1010,900,H.com_la(0,0,1),1.3,'chieu'),tren='<rect width="1920" height="1080" fill="#3A1608" opacity=".2"/>'),
     V('mo_ngay',lambda t,u:H.com_la(0,0,3.2),y=700,loc='chieu',tren='<rect width="1920" height="1080" fill="#3A1608" opacity=".22"/>')],
 19:[T('duong_chieu',[P('me',900,960,1.55,di=(820,980),bieu='gian'),P('din_nho',1180,980,1.4,di=(1100,1260),bieu='so',nghieng=18)],c0=(1.02,960,540),c1=(1.1,1020,600)),
     C('din_nho',bieu='so',bg='duong_chieu',vai='DIN',s=3.0,liec=-8),
     C('me',bieu='gian',bg='duong_chieu',vai='ME',run=1.2),
     V('mo_cu',lambda t,u:tn(0,330,1.0,tay='che',moi=False),y=600,c0=(1.0,960,540),c1=(1.2,960,500),loc=None)],
 20:[T('bepam',[P('khoi',640,1010,1.6,dang='ngoi',bieu='cuoi',vai='KHOI',tp=(-150,-40)),P('len',1250,1010,1.55,dang='ngoi',bieu='gian',vai='LEN'),P('me',1640,1000,1.4,dang='ngoi'),P('din_nho',300,1010,1.5,dang='ngoi')],
       sau=lua_(960,940,1.3)),
     C('khoi',bieu='cuoi',bg='bepam',vai='KHOI'),
     C('len',bieu='gian',bg='bepam',vai='LEN')],
 21:[V('bepam',lambda t,u:H.bat(0,-40,2.0,1)+H.tay(-250,170,1.25,52,da='#E8BE96',ao='#7A4A30',nam=.45)+H.tay(250,170,1.25,-52,da='#F2CDAA',ao='#4A3A52',nam=.45,flip=True),y=640,sang=('#FFC060',.3),loc=None),
     C('len',bieu='buon',bg='bepron',s=3.3)]}
# ================================================= ĐOẠN 5 – THẦY DẠY TẠC
def D5():
    kha=P('kha',820,940,1.6,dang='ngoi',bieu='thuong',vai='KHA',tt=(-30,-60),tp=(30,60))
    khuc_=L(1020,960,H.khuc(0,0,300,170,5),1,'ngay')
    return {
 22:[T('goc_cay',[kha],c0=(1.0,960,540),c1=(1.14,900,620),sau=lop(khuc_,riu_bo(1000,760,1.0,loc='ngay'),bay(1000,760),da(880,960,1.2))),
     C('kha',bieu='thuong',bg='goc_cay',s=3.1)],
 23:[T('goc_cay',[P('din',1300,960,1.55,bieu='buon',vai='DIN',**ONG),P('kha',600,950,1.6,dang='ngoi',bieu='cuoi',vai='KHA')],c0=(1.05,960,580),c1=(1.15,960,600),
       truoc=L(940,960,H.khuc(0,0,360,190,3),1,'ngay'),sau=lop(L(1210,690,H.riu(0,0,1,-30),1,'ngay'),da(940,970,1.2))),
     C('kha',bieu='thuong',bg='goc_cay',vai='KHA',rot=4),
     C('din',bieu='buon',bg='goc_cay',vai='DIN'),
     C('kha',bieu='cuoi',bg='goc_cay',vai='KHA')],
 24:[T('mo_cu',[P('kha',640,990,1.4,bieu='thuong',di=(460,720)),P('din',420,1000,1.4,di=(240,500))],c0=(1.0,960,540),c1=(1.16,1060,600),suong=(860,.16)),
     V('mo_cu',lambda t,u:tn(-430,420,.95,tay='che',moi=False)+tn(60,380,.82,tay='nguc',moi=False,flip=True)+tn(500,430,.98,tay='che',moi=False),y=600,c0=(1.0,900,540),c1=(1.1,1040,540),loc=None),
     V('mo_cu',lambda t,u:tn(0,560,1.6,tay='che',moi=False),y=600,c0=(1.05,960,500),c1=(1.3,960,420),loc=None),
     C('din',bieu='buon',bg='mo_cu',vai='DIN'),
     C('kha',bieu='gian',bg='mo_cu',vai='KHA')],
 25:[C('kha',bieu='thuong',bg='goc_cay',vai='KHA',s=3.6,c0=(1.0,960,540),c1=(1.22,960,500),tren='<rect width="1920" height="1080" fill="#061006" opacity=".3"/>'),
     C('din',bieu='cuoi',bg='goc_cay',vai='DIN'),
     TG('mo_cu',x=960,y=940,s=1.35,tay='che',moi=False,mo=None),
     C('kha',bieu='buon',bg='goc_cay',vai='KHA',s=4.0,y=520)],
 26:[V('goc_cay',lambda t,u:H.che(-280,150,1.25)+H.ga(t,200,200,1.6,flip=True),y=660,loc='ngay'),
     T('goc_cay',[P('kha',760,960,1.5,dang='quy',bieu='nham',**ONG),P('din',300,1000,1.45,bieu='buon')],c0=(1.05,900,600),c1=(1.15,960,600),sau=lop(L(1080,930,H.che(0,0,1),.9,'ngay'),G(lambda t,u:H.ga(t,1250,970,.8),'ngay')))]}
# ================================================= ĐOẠN 6 – CHÒI RẪY
def D6():
    bep_tat=L(1420,930,''.join(f'<ellipse cx="{a}" cy="{b}" rx="44" ry="12" fill="#8A8A84"/>' for a,b in((-40,0),(30,-6),(0,10))),1)
    nam_=nam('khoi',1280,900,1.75,-92,bieu='nham')
    return {
 27:[T('choi',c0=(1.0,900,540),c1=(1.2,1100,600),suong=(800,.3)),
     T('choi',c0=(1.7,1150,560),c1=(1.95,1150,600),suong=(860,.2)),
     T('choi',[P('lang',420,990,1.3,di=(200,560),bieu='so'),P('lang2',220,1000,1.25,di=(0,360),bieu='buon')],c0=(1.1,900,600),c1=(1.2,960,620))],
 28:[T('choi_trong',c0=(1.0,960,540),c1=(1.12,900,620),sau=lop(G(lambda t,u:f'<g filter="url(#f_lanh)">'+nguoi_lung(0,'khoi',0,0,1)+'</g>' if False else ''),
       L(820,900,H.g(0,0,1,0,''),1),
       G(lambda t,u:H.g(880,900,1.9,0,f'<path d="M-230,-20 C-240,-96 -150,-132 -60,-118 C20,-140 130,-108 190,-64 C236,-28 214,12 160,14 L-180,16 C-216,16 -228,0 -230,-20Z" fill="#6A4230" stroke="#201210" stroke-width="5"/><path d="M-150,-110 q60,40 40,104 M20,-118 q50,50 34,112" fill="none" stroke="#3E2418" stroke-width="5"/><circle cx="-258" cy="-52" r="54" fill="#1E1614" stroke="#120C0A" stroke-width="5"/><path d="M180,-30 q70,0 96,30 l-24,18 -70,-8Z" fill="#B08A6C" stroke="#201210" stroke-width="5"/>'),'lanh'),bep_tat)),
     V('choi_trong',lambda t,u:H.g(0,0,1,0,'<path d="M-960,-40 L-250,-4 L-262,150 L-960,240Z" fill="#33363F" stroke="#120B08" stroke-width="11"/>'
        '<path d="M-260,8 C-140,26 -40,28 40,4 C90,-12 130,-4 170,30 C240,70 330,72 420,84 C470,96 476,150 420,164 C300,186 170,176 90,160 C0,150 -120,140 -268,140Z" fill="#A68E80" stroke="#201210" stroke-width="10" stroke-linejoin="round"/>'
        '<ellipse cx="30" cy="74" rx="150" ry="70" fill="#4A1E52" opacity=".7" filter="url(#r_mo9)"/><ellipse cx="44" cy="70" rx="60" ry="34" fill="#2A0C34" opacity=".8" filter="url(#r_mo9)"/>'
        +''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#A68E80" stroke="#201210" stroke-width="8"/>' for x,y,rx,ry in((452,92,44,24),(462,128,34,17),(452,154,28,14),(428,172,24,11)))
        +'<circle cx="24" cy="62" r="14" fill="#1E040A"/><circle cx="88" cy="68" r="14" fill="#1E040A"/><path d="M24,72 q-2,30 8,42 M88,78 q4,20 -4,36" stroke="#5A0C12" stroke-width="9" fill="none" stroke-linecap="round"/>'),y=580,loc='lanh',sang=('#8AB0C8',.25)),
     V('choi_trong',lambda t,u:H.tay(-130,260,1.5,62,da='#B8A090',ao='#5E3A28',nam=.6)+H.tay(150,200,1.5,-66,da='#B8A090',ao='#5E3A28',nam=.6,flip=True),y=560,loc='lanh')],
 29:[T('choi',[P('len',1110,792,.78,bieu='sung',**ONH)],c0=(2.2,1140,640),c1=(2.45,1140,620),loc='som',suong=(900,.2)),
     C('len',bieu='sung',bg='choi_trong',vai='LEN',s=3.4,c0=(1.0,960,540),c1=(1.14,960,500)),
     V('choi_trong',lambda t,u:''.join(f'<ellipse cx="{a}" cy="{b}" rx="90" ry="24" fill="#9A9A92" stroke="#4A4A46" stroke-width="5"/>' for a,b in((-90,20),(60,-10),(-10,50),(130,34)))+'<path d="M-200,60 L180,-20 M-170,-30 L190,70" stroke="#2A1C12" stroke-width="30" stroke-linecap="round"/>',y=700,loc=None,sang=('#A8C4D0',.2))],
 30:[C('din',bieu='buon',bg='choi_trong',s=3.3,y=560,rot=14,c0=(1.0,960,540),c1=(1.14,960,560)),
     V('choi_trong',lambda t,u:H.tay(-95,230,1.7,18,nam=.85)+H.tay(95,230,1.7,-18,nam=.85,flip=True),y=620,loc='som'),
     C('len',bieu='buon',bg='choi_trong',s=3.3,rot=-12)],
 31:[T('bepron',[P('len',380,1010,1.6,dang='ngoi',bieu='buon',nghieng=-12),P('din',1560,1010,1.6,dang='ngoi',bieu='buon',nghieng=12,flip=True)],c0=(1.0,960,540),c1=(1.12,960,620),sau=lua_(960,940,.5)),
     C('len',bieu='nham',bg='bepron',x=800,rot=-10),
     C('din',bieu='buon',bg='bepron',x=1120,rot=10),
     T('bepron',[P('me',600,1000,1.5,dang='ngoi',bieu='buon'),P('len',1200,1010,1.6,dang='ngoi',bieu='thuong')],c0=(1.15,900,620),c1=(1.25,960,620))]}
# ================================================= ĐOẠN 7 – MỘT NĂM NUÔI MẢ
def D7():
    quy=P('len',700,980,1.55,dang='quy',bieu='buon',**ONG)
    do=lop(L(960,950,H.bat(0,0,.8,1),1,'chieu'),L(1100,940,H.ong_nuoc(0,0,.7),1,'chieu'))
    return {
 32:[T('mo_ngay',[quy],c0=(1.05,860,640),c1=(1.18,880,660),sau=do)],
 33:[T('duong_chieu',[P('len',900,960,1.55,di=(560,1240),bieu='buon',**ONH)],c0=(1.02,900,560),c1=(1.12,1060,580),sau=G(lambda t,u:H.g(560+680*kep(u/5)-70,800,1,0,H.g(0,0,1,0,'<path d="M-52,-40 C-86,0 -70,74 -10,80 C50,74 60,6 34,-40Z" fill="#2E2436" stroke="#120B08" stroke-width="7"/><circle cx="-14" cy="-62" r="42" fill="#F2CDAA" stroke="#120B08" stroke-width="7"/><path d="M-56,-70 q42,-52 86,0 q-42,-22 -86,0Z" fill="#1E1614"/>')),'chieu')),
     V('duong_chieu',lambda t,u:H.com_la(-190,40,1.9)+H.ong_nuoc(150,0,1.4)+H.ong_ruou(340,30,1.0),y=680,sang=('#FFB060',.2))],
 34:[T('mo_ngay',[P('len',720,980,1.55,dang='ngoi',bieu='thuong',vai='LEN',tp=(-60,-30))],c0=(1.1,860,640),c1=(1.2,900,640),sau=do,loc='chieu',tren='<rect width="1920" height="1080" fill="#3A1608" opacity=".18"/>'),
     C('len',bieu='cuoi',bg='mo_ngay',vai='LEN',loc='chieu',doi=(.75,'buon'),tren='<rect width="1920" height="1080" fill="#3A1608" opacity=".2"/>'),
     T('mo_dem',[P('len',900,990,1.45,di=(980,700),bieu='buon')],c0=(1.1,900,650),c1=(1.2,860,660),suong=(900,.14))],
 35:[C('me',bieu='buon',bg='bepron',vai='ME'),
     T('bepron',[P('me',500,1000,1.55,dang='ngoi',bieu='buon',vai='ME'),P('len',1150,1010,1.55,dang='ngoi',bieu='buon',vai='LEN'),P('din',1650,1010,1.45,dang='ngoi',bieu='buon')],sau=lua_(840,950,.7)),
     C('len',bieu='buon',bg='bepron',vai='LEN',doi=(.6,'nham'),liec=7)],
 36:[T('bepron',[P('me',800,1010,1.7,dang='quy',bieu='thuong',vai='ME',**ONG)],c0=(1.05,900,600),c1=(1.16,900,620),sau=lop(L(1070,930,H.bo_gao(0,0,.9,True),1,'lua'),L(1420,930,H.che(0,0,1),.9,'lua'),L(1640,940,H.che(0,0,1),.8,'lua'))),
     V('gam',lambda t,u:H.bo_con(t,-40,0,2.1),y=900,loc='lua',sang=('#C87030',.22)),
     V('bep_ong',lambda t,u:''.join(H.che(x,y,s) for x,y,s in((-560,150,1.0),(-380,190,1.1),(-180,160,1.0),(30,200,1.15),(250,170,1.0),(450,195,1.1),(640,160,.95))),y=640,loc='lua'),
     C('me',bieu='gian',bg='bepron',vai='ME',s=3.6,c0=(1.0,960,540),c1=(1.14,960,500))],
 37:[C('len',bieu='nham',bg='bepron',rot=12,y=560),
     V('bepron',lambda t,u:'<path d="M-460,-60 Q0,-140 460,-60 L560,420 L-560,420Z" fill="#2E2436" stroke="#120B08" stroke-width="12"/><path d="M-60,40 q10,180 -40,360 M80,40 q10,200 60,360" stroke="#1A1420" stroke-width="12" fill="none"/>'+H.tay(-20,260,1.6,8,ao='#4A3A52',nam=.8+.06*math.sin(t*14))+'<path d="M-150,40 q60,40 130,10 q60,-30 130,10" stroke="#8A3A2A" stroke-width="16" fill="none"/>',y=620,loc='lua')]}
# ================================================= ĐOẠN 8 – KHUÔN MẶT TRÊN GỖ
def D8():
    hai=lop(L(820,960,H.khuc(0,0,560,200),1,'ngay'),L(1180,960,H.khuc(0,0,520,190),1,'ngay'))
    dang=ron.tuong
    def tac(x=1180): return lop(G(lambda t,u:tn(x,970,.92,tay='che',moi=True,mat_mo=0),'ngay'),riu_bo(x+20,560,.9,.95,'ngay'),bay(x+10,560),da(x,970,1.3,n=110))
    gay=G(lambda t,u:(lambda v:H.tay_go(120+90*v,-60+620*v*v,1.5,20+240*v)+''.join(f'<circle cx="{120+a*v*3:.0f}" cy="{-60+b*v*3:.0f}" r="7" fill="#C89A60" opacity="{1-v:.2f}"/>' for a,b in((-60,-20),(40,-50),(70,30),(-30,60))))(em((u-.8)/.8)))
    return {
 38:[T('goc_cay',[P('kha',360,970,1.55,vai='KHA',bieu='thuong',tp=(-70,-20)),P('din',1600,975,1.55,vai='DIN',bieu='thuong',flip=True)],c0=(1.0,960,540),c1=(1.1,960,600),truoc=hai),
     C('kha',bieu='thuong',bg='goc_cay',vai='KHA'),
     C('din',bieu='sung',bg='goc_cay',vai='DIN',doi=(.5,'cuoi')),
     V('goc_cay',lambda t,u:tn(0,470,1.3,tay='che',moi=True,mat_mo=0),y=640,c0=(1.0,960,540),c1=(1.18,960,460),loc=None)],
 39:[T('san',[P('din',820,980,1.55,dang='quy',bieu='thuong',**ONG)],c0=(1.15,980,720),c1=(1.3,1000,740),sau=tac(1150)),
     V('san',lambda t,u:H.khuc(0,330,640,340,9)+H.dam(70,330,40),y=600,loc='ngay',tren=None),
     V('san',lambda t,u:tn(-60,560,1.55,tay='che',moi=True,mat_mo=0)+H.dam_bay(t,-40,-260)+H.g(260,-260,1,-60+40*abs(math.sin(t*3.3)),H.riu(0,0,1.1,-70)),y=600,loc=None)],
 40:[T('san_chieu',[P('len',1160,952,1.15,dang='ngoi',bieu='khoc',tt=(-30,-150),tp=(30,150),nghieng=10)],c0=(1.25,1050,720),c1=(1.45,1120,760),
       sau=lop(L(420,1120,H.g(0,0,1,0,'<circle cx="0" cy="-250" r="150" fill="#1A1210"/><path d="M-260,120 C-250,-60 -130,-120 0,-120 C150,-120 250,-40 270,120Z" fill="#26302A"/>'),1))),
     C('len',bieu='khoc',bg='san_chieu',rot=10,run=1.0),
     V('san_chieu',lambda t,u:H.tay(-95,250,1.9,14,ao='#4A3A52')+H.tay(95,250,1.9,-14,ao='#4A3A52',flip=True),y=600,loc='chieu',sang=('#FFB060',.2))],
 41:[V('thang_toi',lambda t,u:tn(-40,1010,2.35,tay='che',moi=True,mat_mo=1),y=540,c0=(1.0,960,540),c1=(1.14,990,450),loc=None,sang=('#C87838',.3)),
     V('goc_cay',lambda t,u:tn(0,330,1.15,tay='che',moi=True,mat_mo=0)+riu_bo(150,70,.8,1.6)(t,0,0)+gay(t,t-u,0),y=600,loc=None),
     V('goc_cay',lambda t,u:H.dam(120,520,90)+H.tay_go(0,0,2.4,104),y=760,loc='ngay'),
     C('din',bieu='so',bg='goc_cay',vai=None,s=3.5,run=2.0)],
 42:[V('goc_cay',lambda t,u:H.tay_go(0,60-80*max(0,1-u),1.5,100)+H.dam(int(30+90*kep(u/2.5)),360,int(60+60*kep(u/2.5)))+H.tay(-260+90*math.sin(t*5),230,1.3,48,nam=.3)+H.tay(260-90*math.sin(t*5+1),230,1.3,-48,nam=.3,flip=True),y=720,loc='ngay'),
     C('din',bieu='so',bg='goc_cay',liec=14,s=3.3),
     V('goc_cay',lambda t,u:tn(0,480,1.45,tay='che',moi=True,mat_mo=0),y=620,c0=(1.25,960,600),c1=(1.4,1020,640),loc=None)],
 43:[T('goc_cay',[P('kha',720,970,1.65,bieu='gian',vai='KHA'),P('din',300,990,1.5,bieu='so',vai='DIN')],c0=(1.02,900,560),c1=(1.14,960,580),sau=G(lambda t,u:tn(1300,975,.95,tay='che',moi=True,mat_mo=0),'ngay')),
     C('kha',bieu='gian',bg='goc_cay',vai='KHA',s=3.6,c0=(1.0,960,540),c1=(1.14,960,500)),
     C('din',bieu='so',bg='goc_cay',vai='DIN'),
     V('goc_cay',lambda t,u:tn(0,900,2.1,tay='che',moi=True,mat_mo=0),y=560,c0=(1.0,960,540),c1=(1.1,960,480),loc=None),
     C('din',bieu='nham',bg='goc_cay',doi=(.6,'cuoi'))]}
# ================================================= ĐOẠN 9 – BỎ MẢ
def D9():
    DS=('lang','co','lang2','ba','lang','co','lang2','lang','co','lang2')
    def hoi(cx=960,cy=900,rx=560,ry=125,s=.62):
        def f(t,a,b):
            sau,truoc=H.mua(t,cx,cy,rx,ry,DS,s=s)
            return f'<g filter="url(#f_lua)">{sau}</g>'+lua(cx,cy+40,2.2*(1+.06*nhieu(t,3,1)))+khoi(cx,cy-300,.8,.25)+f'<g filter="url(#f_lua)">{truoc}</g>'
        return f
    chi=G(lambda t,u:H.chieng(t,240,760,1.0)+H.chieng(t,420,800,.8,2)+H.chieng(t,1700,770,1.0,4),'lua')
    return {
 44:[T('le_hoi',c0=(1.0,960,540),c1=(1.14,960,620),sau=hoi()),
     T('le_hoi',c0=(1.7,700,780),c1=(1.85,1160,800),sau=lop(chi,hoi())),
     V('le_hoi',lambda t,u:'<path d="M-600,-250 H640 M-560,-250 V520 M600,-250 V520" stroke="#3A2414" stroke-width="34" fill="none"/><path d="M-330,-250 V-140 M40,-250 V-80 M380,-250 V-150" stroke="#8A6840" stroke-width="10"/>'+H.chieng(t,-330,0,2.3)+H.chieng(t,40,60,1.9,2)+H.chieng(t,380,-20,2.1,4),y=560,loc='lua',sang=('#FF8A2A',.35))],
 45:[T('mo_ngay',c0=(1.0,960,540),c1=(1.25,960,460)),
     TG('mo_ngay',x=1500,y=900,s=.62,tay='che',c0=(2.0,1500,700),c1=(2.3,1500,660),loc='ngay'),
     V('mo_ngay',lambda t,u:'<path d="M-520,120 L520,90 L540,180 L-500,210Z" fill="#6A4A2A" stroke="#120B08" stroke-width="9"/>'+H.riu(-330,60,.9,82)+H.g(-30,60,1,-12,'<path d="M-90,0 L60,0 Q100,-6 96,-52 L62,-52 L58,-24 L-90,-20Z" fill="#8A8E88" stroke="#120B08" stroke-width="8"/>')+H.noi(190,40,1.0,False)+H.bat(400,60,.9,0,go=True),y=700,loc='ngay')],
 46:[V('mo_ngay',lambda t,u:H.bat(0,-60*max(0,1-u/2.5),2.3,0,go=True)+H.tay(-290,180-30*max(0,u-2.8),1.35,56,ao='#4A3A52',nam=.4)+H.tay(290,180-30*max(0,u-2.8),1.35,-56,ao='#4A3A52',nam=.4,flip=True),y=640,loc='ngay',sang=('#FFE0A0',.2))],
 47:[T('le_sang',[P(n,0,990-i*14,1.3-i*.07,di=(1500-i*330,200-i*330),bieu='thuong',flip=True) for i,n in enumerate(('lang','co','lang2','ba','me'))],c0=(1.0,960,540),c1=(1.08,860,560),suong=(900,.2)),
     T('rao',[P('lang2',1150,930,1.0,di=(1150,1380)),P('co',860,950,1.1,di=(860,1100)),P('din',560,975,1.2,di=(560,800)),P('len',300,1000,1.3,di=(300,520),bieu='buon')],c0=(1.02,900,560),c1=(1.1,980,560),suong=(900,.2)),
     C('len',bieu='buon',bg='le_sang',liec=-6)],
 48:[T('duong_ngay',[P('kha',1250,970,1.65,bieu='gian',vai='KHA',tp=(-76,-10)),P('len',640,980,1.6,bieu='thuong',vai='LEN')],c0=(1.02,960,560),c1=(1.12,960,580)),
     C('kha',bieu='gian',bg='duong_ngay',vai='KHA'),
     C('len',bieu='buon',bg='duong_ngay',vai='LEN')],
 49:[C('kha',bieu='thuong',bg='mo_ngay',vai='KHA',s=3.5,c0=(1.0,960,540),c1=(1.18,960,500)),
     C('len',bieu='nham',bg='duong_ngay',doi=(.5,'thuong'),liec=8),
     C('din',bieu='so',bg='duong_ngay',liec=-12),
     TG('thang',x=1340,y=1010,s=.82,tay='che',c0=(1.5,1280,760),c1=(1.75,1330,780),mo=None),
     C('kha',bieu='gian',bg='mo_ngay',vai='KHA',s=4.0,y=520),
     C('len',bieu='cuoi',bg='duong_ngay',c0=(1.0,960,540),c1=(1.14,960,500))]}
# ================================================= ĐOẠN 10 – NẮM CƠM THỨ NHẤT
def D10():
    ngu=lambda:[nam('me',720,840,1.5,-90),nam('din',1780,890,1.55,-92),nam('ne',1140,870,1.6,-90)]
    tro=lambda t: '<path d="M-260,20 Q0,-110 260,20 Q0,70 -260,20Z" fill="#8A8680" stroke="#3A342E" stroke-width="8"/>'+''.join(f'<circle cx="{(i*67)%360-180}" cy="{-8-(i*29)%40}" r="{5+i%3*3}" fill="{"#FF9A3C" if i%4==0 else "#6A645E"}"/>' for i in range(20))
    return {
 50:[T('nha_toi',ngu(),c0=(1.0,960,540),c1=(1.1,1000,640),sau=lop(lua_(960,960,.35),khoi_(960,860,.4)))],
 51:[V('nha_toi',lambda t,u:H.g(0,40,1,0,tro(t))+H.com_la(0,-10-90*em((u-1.6)/1.2),1.9)+H.tay(90+50*math.sin(t*5)*(1-em((u-1.6)/.6)),230-120*em((u-1.6)/1.2),1.35,-38,ao='#4A3A52',nam=.35,flip=True),y=720,loc='lua',sang=('#C8601A',.3)),
     C('din',bieu='sung',bg='nha_toi',rot=-12),
     V('nha_toi',lambda t,u:'<path d="M-420,-240 C-220,-300 220,-300 420,-240 L480,420 L-480,420Z" fill="#4A3A52" stroke="#120B08" stroke-width="12"/><path d="M-40,-280 L-10,420" stroke="#2E2436" stroke-width="30"/>'+H.com_la(40*(1-em(u/1.5)),120-60*em(u/1.5),1.7)+H.tay(-170,300,1.4,52,ao='#4A3A52',nam=.5),y=640,loc='dem')],
 52:[T('thang',[P('len',0,0,.95,bieu='thuong',di=(900,1150))],c0=(1.3,1050,700),c1=(1.45,1100,760),loc='dem',suong=(970,.16)) if False else
     T('thang',c0=(1.35,1050,700),c1=(1.55,1120,780),sau=G(lambda t,u:ron.nguoi('len',930+80*u,520+128*u,.72,tt=(-10,-70),tp=(10,70),bieu='thuong',mo_mieng=_m('LEN',t),vai=None) if False else ron.nguoi('len',930+80*u,520+128*u-abs(math.sin(t*5))*7,.72+.05*u,tt=(-10,-70),tp=(10,70),bieu='thuong',mo_mieng=min(1,1.7*am('LEN',t))),'dem'),suong=(970,.16)),
     C('din',bieu='so',bg='nha_toi',vai='DIN'),
     C('len',bieu='thuong',bg='vach',vai='LEN',rot=-8,liec=-9)],
 53:[C('din',bieu='buon',bg='vach',s=3.5,rot=-16,c0=(1.0,960,540),c1=(1.14,980,540)),
     C('din',bieu='nham',bg='vach',s=3.4,rot=-68,y=620,c0=(1.05,960,540),c1=(1.18,1000,560))],
 54:[T('rang',[P('len',900,985,1.55,di=(760,1020),bieu='cuoi')],c0=(1.02,900,560),c1=(1.12,940,620),loc='som'),
     V('san_som',lambda t,u:H.chan(0,0,1.7,bun=1.0),y=1000,c0=(1.0,960,640),c1=(1.12,960,700),loc='som'),
     T('nha_toi',[nam('len',1400,860,1.75,-90,bieu='cuoi'),nam('ne',1200,900,1.5,-88)],c0=(1.15,900,720),c1=(1.3,880,740),sau=vet_trang(700,800,500,240,.14))],
 55:[T('rang',c0=(1.0,960,540),c1=(1.1,1100,600),sau=G(lambda t,u:H.ga(t,1180,690,1.6,keu=(t-u)+((u)//2.4)*2.4+.6))),
     V('rang',lambda t,u:H.ga(t,0,260,3.4,keu=(t-u)+(u//2.6)*2.6+.7),y=600,c0=(1.0,960,540),c1=(1.12,1000,500),loc=None),
     C('din',bieu='sung',bg='rang',liec=8)]}
# ================================================= ĐOẠN 11 – CÁI BÁT SẠCH
def D11():
    def quy(**k): return P('len',760,985,1.55,dang='quy',**k)
    la_=L(1030,975,H.la(0,0,1),.9,'dem')
    la_to=lambda t,u:H.la(0,0,2.9)+H.kien(t,0,-6,500,150,90)
    return {
 56:[T('rung_dem',[P('len',1180,900,1.05,di=(1000,1360),bieu='thuong')],c0=(1.02,960,560),c1=(1.14,1100,600),sau=lop(nguoi_(P('din',330,1070,1.9,bieu='so',liec=9),'dem'),L(160,1100,H.khuc(0,0,900,300,4),1,'dem')),suong=(760,.16)),
     V('rung_dem',lambda t,u:H.chan(0,0,1.5)+''.join(f'<path d="M{(i*137)%760-380},{(i*53)%50-20} q26,-30 58,-8 q-24,26 -58,8Z" fill="#5A3A1E" stroke="#1A0E06" stroke-width="4" transform="rotate({i*37%40-20})"/>' for i in range(40)),y=960,loc='dem',sang=('#8AB0C8',.2))],
 57:[T('mo_dem',c0=(1.0,960,540),c1=(1.16,900,600),suong=(820,.2))],
 58:[T('mo_gan',[quy(bieu='thuong',**ONG)],c0=(1.05,900,640),c1=(1.18,920,700),sau=la_,tren=vet_trang(960,900,600,260,.14)),
     V('mo_gan',lambda t,u:H.la(0,0,2.6)+H.tay(-440,190,1.3,66,ao='#4A3A52'),y=720,loc='dem',sang=('#9CC4DA',.28))],
 59:[V('mo_gan',la_to,y=660,c0=(1.0,960,560),c1=(1.14,960,600),loc=None,sang=('#9CC4DA',.34)),
     V('mo_gan',lambda t,u:H.la(-260,0,3.4)+H.kien(t,-260,-6,600,184,80),y=640,c0=(1.3,500,600),c1=(1.45,420,600),loc=None,sang=('#9CC4DA',.34))],
 60:[T('mo_gan',[quy(bieu='cuoi',vai='LEN',**ONG)],c0=(1.2,900,700),c1=(1.28,920,710),sau=lop(la_,L(1030,965,H.com_la(0,0,.9),1,'dem')),tren=vet_trang(900,900,600,260,.14)),
     C('len',bieu='cuoi',bg='mo_gan',vai='LEN',tren=vet_trang(960,400,500,400,.1))],
 61:[T('mo_gan',[P('len',700,990,1.55,di=(760,360),bieu='thuong',flip=True)],c0=(1.02,900,600),c1=(1.08,860,600),sau=L(1030,965,H.com_la(0,0,.9),1,'dem'),suong=(900,.14)),
     C('len',bieu='thuong',bg='rung_dem',vai='LEN',liec=12,doi=(.55,'buon'),x=900),
     T('rung_dem',[P('len',1000,940,1.2,bieu='buon',nghieng=8,liec=10)],c0=(1.05,960,620),c1=(1.2,1000,640),suong=(820,.14)),
     T('rung_dem',[P('len',1200,900,.95,di=(1200,1750),bieu='buon')],c0=(1.0,960,540),c1=(1.08,1040,560),sau=nguoi_(P('din',330,1070,1.9,dang='quy',bieu='so',liec=9),'dem'),suong=(760,.2)),
     C('din',bieu='so',bg='rung_dem')],
 62:[TG('mo_gan',x=900,y=990,s=1.15,tay='che',quay=(-.55,.9,.8,5.5),c0=(1.05,900,640),c1=(1.3,900,520),mo=None),
     C('din',bieu='sung',bg='rung_dem',s=3.5,run=1.0),
     TG('thang_toi',x=960,y=1420,s=2.2,tay='che',quay=(-.2,1.0,.3,3.5),c0=(1.0,960,480),c1=(1.14,960,420),mo=.2,suong=None)],
 63:[TG('thang_toi',x=960,y=1500,s=2.5,tay='che',quay=.25,c0=(1.0,960,480),c1=(1.3,1040,360),mo=.6,suong=(1000,.1),sau=hai_cham(1076,322,1.6)) if False else
     TG('thang_toi',x=940,y=1480,s=2.4,tay='che',c0=(1.0,960,480),c1=(1.28,1020,370),mo=.6),
     V('rung_dem',lambda t,u:H.tay(0,230,2.3,70,nam=.55)+f'<g transform="translate(170,-20) scale(3.3) rotate(96)">{ron.mat_nguoi("din",bieu="nham")}</g>',y=660,loc='dem')],
 64:[T('rung_dem',[P('din',0,1010,1.5,di=(1750,250),bieu='so',nghieng=-14,flip=True,run=3,tt=(60,-70),tp=(-60,-70))],c0=(1.15,1100,640),c1=(1.15,800,640),suong=(900,.2)),
     V('rung_dem',lambda t,u:H.g(math.sin(t*11)*90,-abs(math.sin(t*11))*60,1,0,H.chan(0,0,1.6))+''.join(f'<path d="M{((i*137+t*900)%900)-450:.0f},{(i*53)%90-90} q26,-30 58,-8 q-24,26 -58,8Z" fill="#6A4422" stroke="#1A0E06" stroke-width="4"/>' for i in range(22)),y=980,loc='dem',rungm=.1,sang=('#8AB0C8',.2)),
     C('din',bieu='so',bg='rung_dem',s=3.4,run=7.0)]}
def _m(v,t): return min(1,1.7*am(v,t))
# ================================================= ĐOẠN 12 – MỘT BỮA MỘT ĐOẠN
def D12():
    kha=lambda **k:P('kha',720,960,1.6,dang='ngoi',tp=(-30,-40),**k)
    din=lambda **k:P('din',1280,975,1.6,flip=True,**k)
    return {
 65:[T('goc_cay',[kha(bieu='thuong'),din(bieu='so',vai='DIN')],c0=(1.02,960,560),c1=(1.14,980,600),sau=L(900,860,H.riu(0,0,.5,60),1,'ngay')),
     C('din',bieu='so',bg='goc_cay',vai='DIN')],
 66:[V('goc_cay',lambda t,u:H.chan(0,0,1.75,xuoc=True),y=1000,c0=(1.0,960,640),c1=(1.14,960,720),loc='ngay'),
     C('kha',bieu='gian',bg='goc_cay',vai='KHA'),
     C('din',bieu='so',bg='goc_cay',vai='DIN',liec=-8)],
 67:[V('goc_cay',lambda t,u:H.vach_dat(0,0,1.6,7,2 if u>2.6 else 0,kep(u/2.0))+H.que(-270+90*7*kep(u/2.0)*1.6 if u<2.2 else 180,-60,1.2,6),y=720,loc='ngay'),
     C('kha',bieu='thuong',bg='goc_cay',vai='KHA')],
 68:[V('goc_cay',lambda t,u:H.vach_dat(-120,80,1.3,7,2)+H.que(230,60,1.1,4)+H.tay(330+5*math.sin(t*21),230,1.5,-34,da='#D8AA84',ao='#3A2E28',nam=.6,flip=True),y=680,loc='ngay'),
     C('kha',bieu='thuong',bg='goc_cay',vai='KHA',s=3.5),
     C('din',bieu='buon',bg='goc_cay',vai='DIN'),
     C('din',bieu='so',bg='goc_cay',rot=-16,x=800)],
 69:[T('san',[P('len',760,975,1.55,bieu='thuong',vai='LEN',tt=(-70,-30),tp=(30,40)),P('din',1260,975,1.55,bieu='so',vai='DIN',flip=True,tp=(-80,-10))],c0=(1.1,1000,660),c1=(1.22,1000,680),truoc=G(lambda t,u:H.coi(t,560,790,1.0),'ngay')),
     C('din',bieu='so',bg='san',vai='DIN'),
     C('len',bieu='sung',bg='san',vai='LEN',doi=(.45,'cuoi')),
     C('len',bieu='cuoi',bg='san',vai='LEN',c0=(1.0,960,540),c1=(1.15,960,500))],
 70:[T('san',[P('len',920,975,1.65,bieu='cuoi',tt=(-44,-50),tp=(44,50))],c0=(1.12,960,660),c1=(1.25,960,680),sau=G(lambda t,u:H.coi(t,1100,790,1.05),'ngay')),
     V('san',lambda t,u:H.coi(t,0,0,2.3),y=640,loc='ngay',sang=('#FFE0A0',.2))]}
# ================================================= ĐOẠN 13 – MẸ CỦA ÔNG KHA
def D13():
    muc=lambda t,u:tn(0,520,1.55,tay='che',moi=False)
    def muc_(x,y,s): return G(lambda t,u:tn(x,y,s,tay='che',moi=False),'ngay')
    lf=dict(loc='lanh')
    return {
 71:[T('mo_cu',[P('kha',600,975,1.55,dang='ngoi',bieu='buon',tp=(-84,-8)),P('din',300,995,1.45,bieu='thuong')],c0=(1.02,960,560),c1=(1.12,1060,620),sau=muc_(1300,975,.95)),
     V('mo_cu',muc,y=600,c0=(1.0,960,540),c1=(1.22,960,440),loc='lanh',sang=('#A8C0A0',.16)),
     C('kha',bieu='buon',bg='mo_cu',vai='KHA')],
 72:[T('nha_toi',[nam('kha_nho',1350,960,1.8,-90),P('mekha',520,990,1.55,dang='quy',bieu='buon',**ONG)],c0=(1.0,960,540),c1=(1.12,860,640),sau=L(690,900,H.com_la(0,0,.8),1,'lanh'),tren=LANH,**lf),
     C('kha_nho',bieu='sung',bg='nha_toi',tren=LANH,rot=-70,y=620,s=3.0,**lf),
     C('mekha',bieu='cuoi',bg='nha_toi',vai='MEKHA',tren=LANH,c0=(1.0,960,540),c1=(1.16,960,500),**lf)],
 73:[T('nha_ngay',[P('chakha',760,1000,1.7,dang='ngoi',bieu='cuoi',**ONG),P('kha_nho',1450,1000,1.6,bieu='thuong',flip=True)],c0=(1.02,960,560),c1=(1.12,900,620),sau=lop(bat_c(900,860,.8,'am',day=1),lua_(1100,940,.8)),tren=LANH,loc='am'),
     T('nha_ngay',[P('chakha',960,1000,1.9,bieu='cuoi'),P('kha_nho',930,1020,1.8,bieu='cuoi',tt=(-90,-50),tp=(90,50))],c0=(1.2,960,650),c1=(1.35,960,600),tren=LANH,loc='am'),
     V('nha_ngay',lambda t,u:'<path d="M-520,-40 L460,-70 L560,90 L-480,130Z" fill="#8A7048" stroke="#120B08" stroke-width="10"/>'+''.join(f'<path d="M{a},-52 L{a+90},92" stroke="#5E4A30" stroke-width="12"/>' for a in range(-440,420,110))+'<ellipse cx="-20" cy="30" rx="200" ry="60" fill="#B89868" opacity=".5"/>',y=800,loc='am',tren=LANH)],
 74:[T('san_chieu',[P('chakha',900,465,.72,bieu='thuong',vai='CHAKHA',tp=(-100,-40))],c0=(1.9,900,420),c1=(2.2,900,380),tren=LANH),
     C('chakha',bieu='thuong',bg='san_chieu',vai='CHAKHA',tren=LANH),
     T('san_chieu',[P('chakha',900,465,.72,bieu='buon')],c0=(1.0,960,540),c1=(1.14,900,500),tren=LANH)],
 75:[T('mo_cu',[P('kha_nho',420,990,1.55,bieu='sung',vai=None),P('mekha',1100,960,1.45,dang='ngoi',bieu='nham',tt=(-30,-150),tp=(30,150),nghieng=10)],c0=(1.02,960,580),c1=(1.14,1040,640),
       truoc=lop(muc_(830,940,.6),muc_(1420,945,.66),muc_(1660,900,.5)),tren=LANH,**lf),
     C('mekha',bieu='nham',bg='mo_cu',rot=12,tren=LANH,sau=L(960,620,H.g(0,0,1,0,H.tay(-105,190,1.6,16,da='#C8B8A8',ao='#22242C')+H.tay(105,190,1.6,-16,da='#C8B8A8',ao='#22242C',flip=True)),1,'lanh'),**lf),
     C('kha_nho',bieu='khoc',bg='mo_cu',tren=LANH,s=3.0,**lf)],
 76:[T('bepron',[P('chakha',820,1010,1.75,dang='ngoi',bieu='thuong',**ONG)],c0=(1.02,960,560),c1=(1.12,1000,580),sau=lop(bat_c(960,860,.8,'lua',day=1),lua_(1220,950,1.4),
       G(lambda t,u:'<ellipse cx="560" cy="620" rx="210" ry="330" fill="#C86A20" opacity=".12" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>')),tren=LANH),
     V('bepron',lambda t,u:'<ellipse cx="0" cy="0" rx="520" ry="430" fill="#D0762A" opacity=".42" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'+''.join(f'<path d="M{a},-560 V420" stroke="#1A100A" stroke-width="10" opacity=".7"/>' for a in range(-700,760,120)),y=520,loc=None,c0=(1.0,960,540),c1=(1.12,900,520),tren=LANH)],
 77:[V('mo_cu',lambda t,u:tn(0,900,2.2,tay='che',moi=False)+H.tay(330-240*em(u/2.6),40+110*math.sin(t*1.4),1.35,-62,da='#D8AA84',ao='#3A2E28',flip=True),y=560,c0=(1.0,960,540),c1=(1.12,960,480),loc=None),
     C('kha',bieu='buon',bg='mo_cu',vai='KHA'),
     C('din',bieu='buon',bg='mo_cu',vai='DIN'),
     C('kha',bieu='khoc',bg='mo_cu',vai='KHA',s=3.5),
     V('nha_ngay',lambda t,u:f'<g transform="scale(3.0)">{ron.mat_nguoi("kha_nho",bieu="sung")}</g>',y=560,loc='lanh',tren=LANH),
     T('mo_cu',[P('kha',700,975,1.55,dang='ngoi',bieu='nham'),P('din',350,995,1.45,bieu='buon')],c0=(1.05,900,600),c1=(1.2,1000,640),sau=muc_(1300,975,.95))]}
# ================================================= ĐOẠN 14 – CƠM NHẠT
def D14():
    cua_=lambda:[nam('din',1360,915,1.75,-90,bieu='thuong',vai='DIN')]
    riu_om=L(830,830,H.riu(0,0,1,-74),1,'dem')
    def vai_dat(o=1.0):
        return lambda t,u:nguoi_lung(t,'len',0,0,3.4)+H.tay_da_mat(-150,-545,1.25,-24,o)
    return {
 78:[T('cua',cua_(),c0=(1.02,960,560),c1=(1.12,900,620),sau=riu_om,tren=vet_trang(960,700,600,400,.1)),
     T('cua',[P('len',960,930,1.55,bieu='thuong',vai='LEN')],c0=(1.0,960,540),c1=(1.1,960,560),sau=lop(nguoi_(nam('din',1520,950,2.0,-90,bieu='so',vai='DIN'),'dem'),riu_om)),
     C('len',bieu='thuong',bg='vach',vai='LEN',y=470,rot=10,liec=-4)],
 79:[C('din',bieu='sung',bg='cua',s=3.7,c0=(1.0,960,540),c1=(1.14,960,500)),
     V('cua',lambda t,u:H.riu(0,40+200*em((u-1.6)/2.4),1.5,78+20*em((u-1.6)/2.4))+H.tay(-40-60*em((u-1.6)/2),150+120*em((u-1.6)/2),1.6,26,nam=.75-.7*em((u-1.6)/2)),y=620,loc='dem',sang=('#8AB0C8',.2)),
     T('cua',[P('len',1000,860,1.4,di=(820,1150),bieu='thuong')],c0=(1.0,960,540),c1=(1.06,1000,560),sau=nguoi_(nam('din',1480,950,2.0,-90,bieu='sung'),'dem'))],
 80:[T('rang',[P('len',420,1000,1.5,di=(300,900),bieu='cuoi')],c0=(1.1,800,620),c1=(1.2,860,640),loc='som'),
     C('len',bieu='cuoi',bg='bepron',vai='LEN'),
     V('bepron',lambda t,u:H.noi(0,60,2.2)+H.tay(90,-40-130*em((u-1)/1.4),1.0,158,ao='#4A3A52',nam=.6,flip=True),y=700,loc='lua')],
 81:[V('bepron',vai_dat(),y=1080,c0=(1.0,960,540),c1=(1.18,900,420),loc='lua'),
     V('bepron',lambda t,u:H.tay_da_mat(0,100,3.6,-8),y=600,c0=(1.0,960,540),c1=(1.14,960,480),loc='lua',sang=('#8A7058',.3)),
     V('bepron',lambda t,u:H.hu_muoi(0,0,2.6)+H.tay(150+30*math.sin(t*2),-60,1.0,-140,ao='#4A3A52',nam=.55,flip=True),y=740,loc='lua'),
     T('bepron',[P('len',760,1010,1.7,dang='ngoi',bieu='cuoi',vai='LEN',tp=(-60,-30)),P('din',1300,1010,1.6,dang='ngoi',bieu='so',vai='DIN',flip=True)],c0=(1.1,1000,650),c1=(1.2,1000,660),sau=lua_(1030,950,.6)),
     C('len',bieu='cuoi',bg='bepron',vai='LEN')],
 82:[C('len',bieu='nham',bg='bepron',rot=17,x=930,vai='LEN',sau=L(1150,790,H.tay_da_mat(0,0,1.7,-38),1,'lua'),c0=(1.0,960,540),c1=(1.16,1000,560)),
     C('din',bieu='so',bg='bepron',run=1.4,s=3.4)]}
# ================================================= ĐOẠN 15 – NGÃ BA SUỐI
def D15():
    TUONG=lambda x,y,s,**k:G(lambda t,u:tn(x,y,s,tay=k.get('tay','ha'),moi=True,mat_mo=k.get('mo',0)),'ngay')
    loi=vet_trang(960,900,500,200,.0)
    return {
 83:[T('suoi',[P('co',600,950,1.3,bieu='so',vai='LANG',tp=(-86,-6),flip=False),P('ba',860,940,1.3,bieu='so'),P('co',1120,955,1.35,bieu='so',tp=(-90,0))],c0=(1.02,960,560),c1=(1.14,1000,620),
       sau=lop(L(420,980,H.ong_nuoc(0,0,.7),1,'ngay',r=74),L(1340,990,H.ong_nuoc(0,0,.7),1,'ngay',r=-82))),
     T('suoi',[P('co',300,990,1.55,di=(900,200),bieu='so',flip=True,run=2),P('ba',760,980,1.4,di=(1300,600),bieu='so',flip=True)],c0=(1.05,960,600),c1=(1.05,900,600))],
 84:[T('duong_ngay',c0=(1.0,960,540),c1=(1.18,960,640),sau=lop(TUONG(960,960,1.0),L(330,900,'<path d="M-260,0 Q0,-40 260,10 Q0,70 -260,0Z" fill="#4E7480" stroke="#2A3A40" stroke-width="6"/>',1,'ngay'))),
     V('duong_ngay',lambda t,u:tn(0,330,1.3,tay='ha',moi=True,mat_mo=0)+'<path d="M-560,340 Q0,315 560,345" stroke="#9A5A38" stroke-width="30" fill="none" opacity=".6"/>',y=640,c0=(1.0,960,560),c1=(1.12,960,640),loc='ngay')],
 85:[T('duong_ngay',[P('lang',260,960,1.3,bieu='gian',liec=8,tp=(-90,-4)),P('lang2',480,940,1.2,bieu='so',liec=8),P('lang',1640,950,1.25,bieu='so',liec=-8,flip=True)],c0=(1.0,960,540),c1=(1.12,960,600),sau=TUONG(1040,900,.62))],
 86:[TG('duong_ngay',x=960,y=1270,s=1.85,tay='ha',c0=(1.0,960,540),c1=(1.2,960,430),loc='ngay',suong=None),
     TG('duong_ngay',x=960,y=1900,s=3.1,tay='ha',c0=(1.0,960,540),c1=(1.1,960,480),loc='ngay',suong=None),
     C('len',bieu='nham',bg='duong_ngay',loc='lanh',s=3.4,tren=LANH),
     C('din',bieu='sung',bg='duong_ngay')],
 87:[TG('duong_ngay',x=1250,y=1700,s=2.9,tay='ha',c0=(1.0,960,540),c1=(1.14,900,560),loc='ngay',suong=None),
     V('duong_ngay',lambda t,u:H.khuc(-280,120,0,0)+f'<g transform="rotate(84)"><rect x="-70" y="-60" width="140" height="520" rx="60" fill="#6A4E34" stroke="#120B08" stroke-width="10"/></g><path d="M40,-66 l40,30 -30,26 44,24 -36,30 40,30 -46,6 -40,-20Z" fill="#E8D8B8" stroke="#120B08" stroke-width="6"/><path d="M-60,-80 L50,-70 L40,90 Q20,150 -20,230 L-44,88Z" fill="#8A3A2A" stroke="#120B08" stroke-width="8" transform="rotate({6*math.sin(t*2.4):.1f})"/>',y=600,loc='ngay')],
 88:[T('duong_ngay',[P('kha',760,975,1.65,bieu='buon',vai='KHA',liec=10),P('din',1180,985,1.6,bieu='buon',vai='DIN',flip=True)],c0=(1.05,960,600),c1=(1.16,960,620),truoc=TUONG(1650,900,.6)),
     C('kha',bieu='gian',bg='duong_ngay',vai='KHA',liec=9),
     C('din',bieu='so',bg='duong_ngay',vai='DIN'),
     C('kha',bieu='nham',bg='duong_ngay',vai='KHA',doi=(.6,'buon'),s=3.5),
     TG('mo_dem',x=960,y=1000,s=1.2,tay=None and 'ha' or 'che',dung=(0,.65,.8,2.5),c0=(1.0,960,540),c1=(1.12,960,480),mo=None,loc=None,tren=LANH)],
 89:[T('san',[P('kha',1340,985,1.5,bieu='thuong',vai='KHA',flip=True,tp=(-20,-10)),P('len',800,470,.66,dang='ngoi',bieu='thuong',vai='LEN')],c0=(1.02,960,540),c1=(1.14,1000,560),
       sau=lop(L(1420,985,H.gay_chong(0,0,1.0),1,'ngay'),G(lambda t,u:H.sang(t,800,440,.36),'ngay'))),
     V('nha_ngay',lambda t,u:H.sang(t,0,0,2.5)+H.tay(-420,130,1.3,58,ao='#4A3A52',nam=.5)+H.tay(420,130,1.3,-58,ao='#4A3A52',nam=.5,flip=True),y=640,loc='am'),
     C('kha',bieu='buon',bg='san',vai='KHA'),
     C('len',bieu='thuong',bg='nha_ngay',vai='LEN',rot=14,y=540),
     C('kha',bieu='nham',bg='san',vai='KHA')]}
# ================================================= ĐOẠN 16 – HỎI THĂM
def D16():
    TG_=lambda x,y,s,**k:G(lambda t,u:ron.tuong(x,y,s,tay='ha',moi=True,mat_mo=0))
    def com_tr(x=900,y=960): return lop(L(x,y,H.la(0,0,.8),1,'dem'),L(x,y-10,H.bat(0,0,.62,1),1,'dem'))
    len_=lambda **k:P('len',480,990,1.55,dang='quy',**k)
    def sau_tuong(tay_u):   # bóng ngồi xổm sau tượng, cánh tay luồn qua nách gỗ
        def f(t,a,b):
            v=tay_u(t-a)
            m=ron.ma_doi(1400,1010+4*math.sin(t*1.3),.9,tay='buong',cui=1,sang=0,mieng=0,ngoi=True)
            x2,y2=1090+(1230-1090)*(1-v),850+(720-850)*(1-v)
            return m+ron.tuong(1230,980,1.05,tay='ha',moi=True,mat_mo=0)+dd.tay_xam(1360,700,(1300+x2)/2,(760+y2)/2+30,x2,y2,1.0,145)
        return f
    boc=lambda u:em(u/1.4) if u<1.4 else (1-em((u-2.6)/1.0) if u<4 else em((u-4)/1.2))
    return {
 90:[T('nga_ba',[len_(bieu='thuong',**ONG)],c0=(1.0,900,560),c1=(1.14,940,660),sau=lop(TG_(1230,980,1.05),com_tr()),tren=vet_trang(1150,880,560,260,.14),suong=(700,.2)),
     T('nga_ba',[len_(bieu='cuoi',**ONG)],c0=(1.45,850,800),c1=(1.55,900,800),sau=lop(TG_(1230,980,1.05),com_tr()),tren=vet_trang(950,900,500,240,.14))],
 91:[T('nga_ba',c0=(1.35,1250,760),c1=(1.6,1220,800),sau=lop(com_tr(),sau_tuong(boc)),tren=vet_trang(1150,880,560,300,.16)),
     V('nga_ba',lambda t,u:H.bat(0,200,2.0,1)+H.tay_ma(560-360*em(boc(u)),-260+340*em(boc(u)),2.4,138),y=640,loc=None,sang=('#8AB0C8',.3)),
     C('len',bieu='cuoi',bg='nga_ba',vai='LEN',tren=vet_trang(960,400,500,400,.1))],
 92:[V('nga_ba',lambda t,u:H.bat(0,220,2.0,1)+H.tay_ma(230+2*math.sin(t*40)*(u<.4),-70,2.4,140),y=640,c0=(1.04,960,540),c1=(1.22,1000,520),loc=None,sang=('#8AB0C8',.3)),
     T('nga_ba',c0=(1.6,1250,740),c1=(1.75,1260,700),sau=G(lambda t,u:ron.ma_doi(1530,1060-90*em((u-1.5)/3),.9,cui=1,sang=0,mieng=0,ngoi=True)+ron.tuong(1230,980,1.05,tay='ha',moi=True,mat_mo=0)),tren=vet_trang(1350,700,460,300,.2))],
 93:[DAUMA('nga_ba',vai='KHOI_MA',s=3.0,x=1010,y=560,nua=True,hien=1.6,to=.5,truoc=None),
     DAUMA('nga_ba',vai='KHOI_MA',s=3.9,x=940,y=600,nua=True,hien=.3,to=.4)],
 94:[C('len',bieu='so',bg='nga_ba',s=3.5,run=1.5,c0=(1.0,960,540),c1=(1.14,960,500),tren=vet_trang(960,450,520,420,.12)),
     DAUMA('nga_ba',vai='KHOI_MA',s=3.0,x=1180,y=580,nua=True,hien=.2,to=.6),
     C('din',bieu='so',bg='rung_dem',s=3.6,run=3.0)],
 95:[T('nga_ba',[nam('din',1150,990,1.7,-112,bieu='so',run=4,tt=(-60,-140),tp=(60,140))],c0=(1.2,900,760),c1=(1.4,880,800),tren=vet_trang(800,850,520,260,.14)),
     V('nga_ba',lambda t,u:f'<g transform="rotate({64+2*math.sin(t*19):.1f}) scale(3.4)">{ron.mat_nguoi("din",bieu="khoc")}</g>'+H.tay(-190,250,1.5,56,nam=.2)+H.tay(260,120,1.5,-118,nam=.2,flip=True),y=600,loc='dem',sang=('#8AB0C8',.24)),
     C('din',bieu='nham',bg='rung_dem',rot=-30,run=4.0)],
 96:[T('nha_ngay',[nam('din',1420,900,1.9,-90,bieu='nham',run=3)],c0=(1.02,900,640),c1=(1.14,860,700),sau=G(lambda t,u:H.chan_dap(1000,850,1.0,3)),loc='som',tren='<rect width="1920" height="1080" fill="#0A1420" opacity=".3"/>'),
     V('nha_toi',lambda t,u:H.then(0,0,1.5)+H.tay(-640+430*abs(math.sin(t*1.7)),330-90*abs(math.sin(t*1.7)),1.4,38,nam=.15),y=520,loc='lanh',tren=LANH),
     C('din',bieu='khoc',bg='nha_ngay',rot=-64,y=620,loc='som',run=2.0)]}
# ================================================= ĐOẠN 17 – PHẦN CỦA CHA
def D17():
    ne=lambda **k:P('ne',720,960,2.0,dang='ngoi',**k)
    com=lambda x,y,s=1.0:L(x,y,'<ellipse cx="0" cy="0" rx="26" ry="22" fill="#E8E4D0" stroke="#4A463A" stroke-width="5"/>'+H.com_hat(0,-4,18,12,10,3),s,'chieu')
    toi_=G(lambda t,u:'<ellipse cx="1300" cy="820" rx="300" ry="330" fill="#000" opacity=".58" filter="url(#r_mo30)"/>')
    def bay_(t,a,b):   # nắm cơm rời tay, đi ngang vào chỗ tối
        u=t-a; v=em((u-2.0)/3.0); x=900+440*v
        return f'<g opacity="{1-em((v-.75)/.25):.2f}"><circle cx="{x:.0f}" cy="{790-20*math.sin(v*3):.0f}" r="34" fill="#E8E4D0" stroke="#4A463A" stroke-width="6"/>'+H.com_hat(x,786-20*math.sin(v*3),24,16,12,3)+'</g>'
    return {
 97:[T('gam',[ne(bieu='thuong',**ONG)],c0=(1.02,900,600),c1=(1.16,860,680),sau=lop(bat_c(940,940,.55,'chieu',day=.6),com(800,810,1.4)),loc='chieu'),
     V('gam',lambda t,u:H.bat(0,60,2.2,.9-.25*kep(u/4))+f'<g transform="translate({330},{-60-10*math.sin(t*6):.1f})"><circle r="86" fill="#E8E4D0" stroke="#4A463A" stroke-width="9"/>'+H.com_hat(0,-8,60,44,30,3)+'</g>'+H.tay(420,110,.9,-30,da='#F8DCC0',ao='#A8463C',nam=.6,flip=True),y=680,loc='chieu'),
     T('san_chieu',[P('ne',0,975,1.6,di=(1150,620),bieu='thuong',flip=True,**ONG)],c0=(1.2,900,700),c1=(1.3,800,720))],
 98:[T('gam',[ne(bieu='cuoi',vai='NE',tp=(-90,-6))],c0=(1.1,960,660),c1=(1.22,1000,680),sau=lop(toi_,com(948,780,1.5)),loc='chieu'),
     C('din',bieu='so',bg='gam',vai='DIN',loc='chieu'),
     C('ne',bieu='cuoi',bg='gam',vai='NE',s=3.0,y=560,loc='chieu',liec=10)],
 99:[T('gam',[ne(bieu='cuoi',tp=(-90,-6))],c0=(1.2,1050,700),c1=(1.4,1150,720),sau=lop(toi_,bay_),loc='chieu'),
     V('gam',lambda t,u:'<ellipse cx="0" cy="-200" rx="420" ry="520" fill="#000" opacity=".8" filter="url(#r_mo30)"/><path d="M-330,150 Q-140,90 40,130 Q240,160 340,110 Q260,230 -20,220 Q-260,230 -330,150Z" fill="#8A8C86" opacity=".85" filter="url(#r_go)"/>'+H.tay_da_mat(60,150,1.5,70,.8,.8),y=720,c0=(1.0,960,560),c1=(1.2,960,640),loc=None),
     C('din',bieu='so',bg='gam',vai='DIN'),
     C('ne',bieu='thuong',bg='gam',vai='NE',s=3.0,y=560,loc='chieu'),
     T('gam',c0=(1.5,1250,700),c1=(1.75,1300,680),sau=lop(toi_,hai_cham(1290,640,.8),hai_cham(1350,642,.8)))],
 100:[C('ne',bieu='thuong',bg='gam',s=3.0,y=560,loc='chieu',sau=L(848,560,H.tay(0,0,1.5,6,da='#F8DCC0',ao='#A8463C',dai=1.4),1,'chieu'),c0=(1.0,960,540),c1=(1.2,960,500)),
      TG('nga_ba',x=960,y=1180,s=1.7,tay='che',c0=(1.0,960,540),c1=(1.16,960,460),mo=None,suong=None,tren=LANH),
      C('din',bieu='sung',bg='gam',loc='chieu')],
 101:[T('bepron',[P('din',560,1010,1.6,dang='ngoi',bieu='so',nghieng=8),P('me',1250,1010,1.65,dang='ngoi',bieu='gian',flip=True)],c0=(1.02,900,580),c1=(1.14,940,640),sau=lua_(900,950,.8)),
      C('din',bieu='buon',bg='bepron',liec=10),
      C('me',bieu='gian',bg='bepron',s=3.6,c0=(1.0,960,540),c1=(1.18,960,500))]}
# ================================================= ĐOẠN 18 – MẸ KHÓA GẠO
def D18():
    ca_nha=lambda b='sung':[nam('me',560,800,1.35,-90,bieu=b),nam('len',1180,850,1.45,-90,bieu=b),nam('ne',1320,900,1.5,-88),nam('din',1850,920,1.45,-92,bieu=b)]
    def mat4(t,a,b):
        s=''
        for i,(n,x,y) in enumerate((('me',330,300),('len',880,640),('din',1500,330))):
            s+=(f'<g transform="translate({x},{y}) rotate({(-4,3,-2)[i]})"><rect x="-190" y="-190" width="900" height="380" rx="24" fill="#6A5636" stroke="#1A1208" stroke-width="9"/>'
                +''.join(f'<path d="M-180,{k} H700" stroke="#3A2C18" stroke-width="4" opacity=".7"/>' for k in range(-150,180,38))
                +f'<path d="M80,-150 Q430,{-185+8*tho(t,i):.0f} 730,-130 V150 Q420,185 80,140 Q40,0 80,-150Z" fill="{("#3E3A48","#57323A","#33424A")[i]}" stroke="#120B08" stroke-width="10"/><path d="M120,-100 Q400,-60 700,-90 M130,70 Q420,110 700,60" stroke="#120B08" stroke-width="6" fill="none" opacity=".6"/></g>')
            s+=f'<g transform="translate({x},{y+4*tho(t,i)}) rotate(-78) scale(2.2)">{ron.mat_nguoi(n,bieu="sung",liec=6*math.sin(t*.9+i*2),chop=chop(t,i*5+3))}</g>'
        return f'<g filter="url(#f_dem)">{s}</g>'
    cao=lambda x0,x1:G(lambda t,u:''.join(f'<path d="M{x0+(x1-x0)*kep(u/6)-k*60:.0f},{900+k*24} q-40,-10 -90,4" stroke="#D8CDB8" stroke-width="{9-k*2}" fill="none" opacity="{.6-k*.12:.2f}" stroke-linecap="round"/>' for k in range(4)))
    return {
 102:[T('bepron',[P('me',700,990,1.75,bieu='gian',vai='ME',**ONG),P('len',1250,1010,1.6,dang='quy',bieu='khoc',vai='LEN',flip=True)],c0=(1.0,960,540),c1=(1.1,940,600),sau=L(780,760,H.bo_gao(0,0,.7),1,'lua')),
      V('nha_toi',lambda t,u:H.bo_gao(-200,0,1.7)+H.bo_gao(220,30,1.5)+f'<path d="M-420,-60 Q0,40 420,-40 M-380,60 Q0,150 390,70" stroke="#2A1A0E" stroke-width="20" fill="none"/>',y=760,loc='lua'),
      C('me',bieu='gian',bg='bepron',vai='ME',s=3.5),
      C('len',bieu='khoc',bg='bepron',vai='LEN',run=1.2),
      C('me',bieu='buon',bg='bepron',vai='ME')],
 103:[T('nha_toi',[P('len',640,1000,1.7,dang='ngoi',bieu='khoc'),nam('ne',1620,960,1.8,-90)],c0=(1.1,1000,680),c1=(1.25,960,700),sau=vet_trang(1000,850,500,240,.14)),
      C('len',bieu='khoc',bg='nha_toi',run=1.4)],
 104:[T('nha_toi',ca_nha(),c0=(1.0,960,540),c1=(1.12,960,620),sau=L(960,960,'<ellipse rx="120" ry="28" fill="#120C0A" stroke="#2A1A10" stroke-width="8"/>',1)),
      goc('toi',mat4,(1.0,960,540),(1.1,960,540)),
      T('rao',c0=(1.1,500,620),c1=(1.3,380,700),loc='dem',tren='<rect width="1920" height="1080" fill="#02060E" opacity=".45"/>',suong=(880,.16)),
      V('mo_gan',lambda t,u:'<path d="M-700,60 Q-200,30 240,70" stroke="#0C0706" stroke-width="44" fill="none"/><path d="M-700,60 Q-200,30 240,70" stroke="#4A3326" stroke-width="12" fill="none"/>'+ron.tuong(330+34*em((u%2.2)/1.0)+34*int(u/2.2),90,.55,tay='che',moi=True,mat_mo=0),y=860,c0=(1.05,960,660),c1=(1.2,1050,700),loc='dem'),
      T('lang',[],c0=(1.2,900,700),c1=(1.3,860,720),sau=G(lambda t,u:H.g(700,900,1.4,0,'<ellipse cx="0" cy="0" rx="120" ry="44" fill="#4A3A2A" stroke="#120B08" stroke-width="8"/><circle cx="-110" cy="-20" r="40" fill="#4A3A2A" stroke="#120B08" stroke-width="8"/><path d="M-134,-44 l-10,-30 30,18Z" fill="#3A2A1C"/>'),'dem'),tren='<rect width="1920" height="1080" fill="#02060E" opacity=".45"/>')],
 105:[T('nha_toi',ca_nha(),c0=(1.3,1400,860),c1=(1.45,1500,900),sau=go_vong(1500,1000,.3)),
      V('gam',lambda t,u:'<path d="M-640,-120 H640 V20 H-640Z" fill="#2A1D15" stroke="#0C0705" stroke-width="12"/>'+go_vong(0,10,.3)(t,t-u,0)+H.tay_ma(-20,330-200*abs(math.sin(min(u,1.3)*7.5)),2.6,-90),y=420,loc=None,rungm=.35,sang=('#8AB0C8',.2))],
 106:[V('nha_toi',lambda t,u:f'<g transform="translate(-60,-30) scale(3.0)">{ron.mat_nguoi("ne",bieu="sung")}</g>'+H.tay(70,230+4*math.sin(t*17),1.6,-52,da='#E6BE9E',ao='#2E3448',nam=.25,flip=True),y=560,loc='dem',sang=('#C87030',.14)),
      V('gam',lambda t,u:'<path d="M-960,-260 H960 V40 H-960Z" fill="#2A1D15" stroke="#0C0705" stroke-width="12"/>'+''.join(f'<path d="M{a},-260 V40" stroke="#0C0705" stroke-width="8"/>' for a in range(-800,900,230))+H.tay_ma(-700+1300*kep(u/8),150+18*math.sin(t*9),2.2,-70),y=380,loc=None,sang=('#8AB0C8',.2)),
      T('nha_toi',[nam('len',1350,940,1.75,-90,bieu='so',vai='LEN'),P('me',500,1010,1.6,dang='quy',bieu='so',tp=(-90,0))],c0=(1.1,1000,680),c1=(1.22,900,720),sau=cao(1700,900)),
      C('me',bieu='so',bg='nha_toi',s=3.4,liec=-9)],
 107:[V('nha_toi',lambda t,u:'<path d="M-960,140 H960 V520 H-960Z" fill="#2A1D15" stroke="#0C0705" stroke-width="12"/>'+f'<g transform="translate(-20,-80) rotate(-84) scale(3.3)">{ron.mat_nguoi("len",bieu="khoc")}</g>',y=640,c0=(1.0,960,540),c1=(1.18,940,520),loc='dem',sang=('#8AB0C8',.2)),
      T('gam',c0=(1.0,960,560),c1=(1.12,960,480),sau=G(lambda t,u:ron.ma_doi(940,1080,.82,cui=1,sang=0,mieng=0,ngoi=True)),suong=(960,.14)),
      T('rang',c0=(1.0,960,540),c1=(1.1,1100,560))]}
# ================================================= ĐOẠN 19 – ĐI THẾ
def D19():
    lang_=[P('lang',260,990,1.35,bieu='gian',vai='LANG',tp=(-140,-10)),P('lang2',520,1000,1.3,bieu='gian',tp=(-150,0)),P('co',760,1010,1.3,bieu='so')]
    do_=lambda x,y,s:G(lambda t,u:ron.tuong(x,y,s,tay='nguc',moi=True,mat_mo=0),'som')
    return {
 108:[T('rao',c0=(1.0,960,540),c1=(1.25,900,660),sau=do_(900,990,.82),suong=(900,.2)),
      TG('rao',x=960,y=1280,s=1.85,tay='nguc',c0=(1.0,960,540),c1=(1.22,960,420),loc='som',suong=None),
      C('len',bieu='cuoi',bg='rao',loc='lanh',tren=LANH,s=3.5,c0=(1.0,960,540),c1=(1.16,960,500))],
 109:[T('san',lang_+[P('me',880,465,.7,bieu='gian',tt=(-90,-4),tp=(90,4))],c0=(1.0,960,540),c1=(1.12,860,600)),
      C('lang',bieu='gian',bg='san',vai='LANG'),
      C('me',bieu='buon',bg='san'),
      V('gam',lambda t,u:H.com_hat(0,0,260,70,40,21)+H.tay(330-130*em(u/1.6),250-130*em(u/1.6),1.3,-46,da='#D8AA84',ao='#3A2E28',nam=.45,flip=True),y=780,loc='chieu',sang=('#E0B060',.24)),
      C('kha',bieu='gian',bg='gam',vai='KHA',loc='chieu'),
      T('san',[P('kha',960,960,1.65,bieu='gian',vai='KHA',tt=(-80,-6),tp=(80,6))]+lang_,c0=(1.05,800,640),c1=(1.15,760,660),sau=L(1080,960,H.gay_chong(0,0,1.1),1,'ngay')),
      C('kha',bieu='gian',bg='san',vai='KHA',s=3.6),
      T('san',[P('lang',200,1000,1.35,di=(420,120),bieu='so'),P('lang2',520,1000,1.3,di=(700,380),bieu='so'),P('co',820,1010,1.3,di=(900,640),bieu='so'),P('kha',1250,970,1.6,bieu='thuong')],c0=(1.0,900,560),c1=(1.06,900,560))],
 110:[T('bepron',[P('len',620,1010,1.65,dang='ngoi',bieu='thuong',vai='LEN',**ONH),P('din',1300,1010,1.65,dang='ngoi',bieu='so',vai='DIN',flip=True)],c0=(1.02,960,600),c1=(1.14,940,640),sau=L(700,900,H.g(0,0,1,0,''),1)),
      C('len',bieu='thuong',bg='bepron',vai='LEN',liec=5),
      C('din',bieu='so',bg='bepron',vai='DIN',run=1.2),
      C('len',bieu='cuoi',bg='bepron',vai='LEN'),
      C('din',bieu='sung',bg='bepron',vai='DIN')],
 111:[C('len',bieu='buon',bg='bepron',vai='LEN',rot=14,y=540,doi=(.6,'cuoi')),
      V('nha_toi',lambda t,u:f'<g transform="scale(3.1) rotate(-80)">{ron.mat_nguoi("ne",bieu="nham")}</g>'+H.tay(190-160*(.5+.5*math.sin(t*1.6)),-150,1.2,-128,ao='#4A3A52',flip=True),y=620,loc='lua'),
      T('choi_trong',[nam('len',1400,940,1.7,-90,bieu='nham')],c0=(1.05,960,700),c1=(1.2,900,720),loc='lanh',tren=LANH),
      C('len',bieu='khoc',bg='bepron',vai='LEN',s=3.6,c0=(1.0,960,540),c1=(1.14,960,500)),
      T('bepron',[P('len',900,1010,1.7,dang='ngoi',bieu='nham',nghieng=26)],c0=(1.05,940,640),c1=(1.14,940,660),sau=lua_(1300,950,.4)),
      T('rung_dem',[P('din',300,980,1.4,di=(200,1500),bieu='so',run=2,tt=(40,-60),tp=(-40,-60))],c0=(1.05,960,600),c1=(1.1,1060,600),suong=(860,.16))]}
# ================================================= ĐOẠN 20 – ĐÊM ẤY
def D20():
    ca=lambda **k:[P('kha',420,1000,1.6,dang='ngoi',**k.get('k',{})),P('len',1100,1010,1.6,dang='ngoi',**k.get('l',{})),P('din',1600,1010,1.55,dang='ngoi',bieu='buon')]
    lf=dict(loc='lanh')
    return {
 112:[T('bep_ong',ca(k=dict(bieu='thuong'),l=dict(bieu='buon')),c0=(1.0,960,540),c1=(1.12,860,620),sau=lua_(760,960,.9)),
      T('cua',c0=(1.0,960,540),c1=(1.2,960,500),tren=vet_trang(960,500,500,400,.12)),
      T('bepron',[P('kha',720,1000,1.65,dang='ngoi',bieu='thuong',vai='KHA'),P('len',1200,1010,1.65,dang='ngoi',bieu='buon',flip=True)],c0=(1.05,960,620),c1=(1.16,940,640),sau=lua_(960,950,.6)),
      C('kha',bieu='gian',bg='bepron',vai='KHA'),
      C('len',bieu='nham',bg='bepron',rot=8),
      C('kha',bieu='buon',bg='bepron',vai='KHA',s=3.6)],
 113:[C('len',bieu='buon',bg='bepron',liec=0,s=3.5,sau=lua_(960,1100,2.0),c0=(1.0,960,540),c1=(1.16,960,500))],
 114:[T('nha_toi',[P('len',720,1000,1.65,dang='ngoi',bieu='gian',**ONH),nam('ne',1500,960,1.8,-90,bieu='buon',run=2)],c0=(1.05,1000,660),c1=(1.18,960,680),sau=lop(lua_(1680,960,.4),noi_c(980,930,.9,loc='lanh')),tren=LANH,**lf),
      V('nha_toi',lambda t,u:f'<g transform="scale(3.0) rotate(-82)">{ron.mat_nguoi("ne",bieu="buon",mo_mieng=.4+.2*math.sin(t*5))}</g>'+''.join(f'<path d="M{a},{b} q-12,20 0,28 q12,-8 0,-28z" fill="#CFE4EA" opacity=".85"/>' for a,b in((-160,-150),(-90,-190),(60,-170))),y=580,loc='lua',tren=LANH),
      T('rang',c0=(1.0,960,540),c1=(1.12,500,600),tren=LANH)],
 115:[T('thang',c0=(1.2,1050,700),c1=(1.35,1180,760),sau=lop(nguoi_(P('khoi',1350,1010,1.15,bieu='cuoi',vai='KHOI',nghieng=12,tp=(-112,-20),run=5),'lanh'),go_vong(1280,800,.05)),tren=LANH,suong=(970,.14))],
 116:[C('len',bieu='gian',bg='nha_toi',vai='LEN',tren=LANH,liec=8,**lf),
      V('nha_toi',lambda t,u:'<path d="M-330,40 Q0,-150 330,40 Q0,100 -330,40Z" fill="#8A8680" stroke="#3A342E" stroke-width="9"/>'+H.noi(0,-20,2.0,True),y=780,loc='lua',sang=('#C8601A',.26),tren=LANH),
      C('khoi',bieu='buon',bg='thang',vai='KHOI',tren=LANH,**lf),
      C('len',bieu='gian',bg='nha_toi',vai='LEN',s=3.7,tren=LANH,**lf)],
 117:[T('thang',[P('khoi',1400,990,1.1,bieu='buon')],c0=(1.3,1300,760),c1=(1.4,1340,760),loc='lanh',tren=LANH,suong=(970,.14)),
      T('rung_dem',c0=(1.0,960,540),c1=(1.14,960,600),sau=G(lambda t,u:ron.nguoi('khoi',960+40*math.sin(t),900-30*u,max(.2,1.0-.14*u),bieu='buon'),'lanh'),tren=LANH,suong=(760,.3))],
 118:[T('bepron',[P('len',960,1010,1.75,dang='ngoi',bieu='khoc',vai='LEN',nghieng=30,tt=(-20,-120),tp=(20,120))],c0=(1.1,960,660),c1=(1.3,960,700),sau=lua_(1420,950,.6)),
      C('len',bieu='khoc',bg='bepron',vai='LEN',rot=16,y=580,run=2.0),
      C('me',bieu='khoc',bg='vach',run=2.0,sau=L(960,790,H.tay(0,0,1.7,-14,da='#E6BE9E',ao='#2E3448',flip=True),1,'dem'))]}
# ================================================= ĐOẠN 21 – CÁI THEN CỬA
def D21():
    lf=dict(loc='lanh')
    def liep(bong_o):
        """cửa liếp nhìn từ trong: bóng người đứng ngoài hắt qua khe"""
        def f(t,a,b):
            o=bong_o(t-a)
            if o<=0: return ''
            return f'<g opacity="{o:.2f}" filter="url(#r_mo9)"><ellipse cx="960" cy="330" rx="92" ry="108" fill="#000"/><path d="M790,860 C780,560 850,440 960,436 C1070,440 1140,560 1130,860Z" fill="#000"/></g>'
        return f
    return {
 119:[C('din',bieu='khoc',bg='bepron',s=3.5,c0=(1.0,960,540),c1=(1.16,960,500),run=1.0,tren=None),
      T('bepron',[P('len',520,1010,1.6,dang='ngoi',bieu='buon'),P('din',1250,1010,1.65,dang='ngoi',bieu='so',flip=True),P('kha',1700,1000,1.45,dang='ngoi',bieu='thuong')],c0=(1.02,960,600),c1=(1.12,1000,640),sau=lua_(880,950,.7)),
      C('din',bieu='so',bg='bepron',vai='DIN')],
 120:[C('len',bieu='sung',bg='bepron',vai='LEN',s=3.7,run=1.0)],
 121:[T('cua',[nam('din',1420,900,1.75,-90,bieu='thuong')],c0=(1.02,960,560),c1=(1.12,960,600),tren=LANH,**lf),
      C('din',bieu='thuong',bg='vach',rot=-20,liec=9,tren=LANH,**lf),
      T('cua',c0=(1.0,960,540),c1=(1.25,960,500),truoc=liep(lambda u:.85*em((u-1.2)/1.0)),tren=LANH),
      T('cua',[nam('din',1420,870,1.75,-90,bieu='sung',vai=None)],c0=(1.1,960,560),c1=(1.2,960,540),truoc=liep(lambda u:.85),tren=LANH,**lf)],
 122:[V('cua',lambda t,u:H.then(0,0,1.7)+H.tay(-600+460*em(u/1.6)-460*em((u-5.2)/.8),430-180*em(u/1.6)+180*em((u-5.2)/.8),1.6,36,nam=.1+.5*em((u-5.2)/.6)),y=520,c0=(1.0,960,540),c1=(1.14,930,540),loc='lanh',tren=LANH),
      T('cua',c0=(1.4,960,560),c1=(1.5,960,540),truoc=liep(lambda u:.85),tren=LANH),
      T('nha_toi',[nam('din',1500,870,1.85,-90,bieu='nham')],c0=(1.1,900,720),c1=(1.22,880,740),sau=G(lambda t,u:H.chan_dap(1000,900-60*(1-em(u/1.2)),1.0,1),'lanh'),tren=LANH,**lf),
      C('din',bieu='nham',bg='nha_toi',rot=-70,y=640,tren=LANH,**lf)],
 123:[T('cua',c0=(1.0,960,540),c1=(1.14,960,520),truoc=liep(lambda u:.9*(1-em((u-2.4)/1.2))),tren=LANH)],
 124:[C('din',bieu='khoc',bg='bepron',vai='DIN',run=1.6),
      C('len',bieu='buon',bg='bepron',liec=8),
      T('bepron',[P('len',800,1010,1.75,dang='ngoi',bieu='khoc',vai='LEN',tp=(-110,-60),nghieng=14),P('din',1100,1020,1.65,dang='ngoi',bieu='khoc',flip=True,nghieng=30)],c0=(1.2,950,660),c1=(1.36,950,660),sau=lua_(1500,950,.6)),
      C('len',bieu='khoc',bg='bepron',vai='LEN',rot=10),
      C('kha',bieu='buon',bg='bepron',vai='KHA')]}
# ================================================= ĐOẠN 22 – CÁCH TRẢ
def D22():
    return {
 125:[T('bep_ong',[P('kha',760,1000,1.7,dang='ngoi',bieu='thuong',vai='KHA')],c0=(1.0,900,560),c1=(1.12,860,620),sau=lua_(520,960,.9)),
      T('rang',c0=(1.0,960,540),c1=(1.14,1100,620),sau=G(lambda t,u:H.ga(t,1180,690,1.5))),
      C('kha',bieu='thuong',bg='bep_ong',vai='KHA'),
      V('thang',lambda t,u:H.bat(0,0,.95,1,ca=True),x=1180,y=930,c0=(2.3,1180,860),c1=(2.6,1180,890),loc='dem',sang=('#FFB060',.3)),
      T('bep_ong',[P('kha',760,1000,1.7,dang='ngoi',bieu='gian',vai='KHA',tp=(-90,-6)),P('len',1300,1010,1.6,dang='ngoi',bieu='buon',flip=True)],c0=(1.05,960,620),c1=(1.14,960,640),sau=lua_(520,960,.9))],
 126:[C('len',bieu='nham',bg='bep_ong',vai='LEN',doi=(.7,'khoc'),s=3.6),
      C('kha',bieu='buon',bg='bep_ong',vai='KHA')],
 127:[V('bep_ong',lambda t,u:H.riu(0,-80+80*em(u/1.2),1.5,82)+H.tay(-40,150,1.6,20,nam=.7)+H.tay(280-80*em(u/1.2),-40+90*em(u/1.2),1.4,-120,da='#D8AA84',ao='#3A2E28',nam=.6,flip=True),y=660,loc='lua'),
      C('din',bieu='thuong',bg='bep_ong',vai='DIN'),
      C('kha',bieu='thuong',bg='bep_ong',vai='KHA',s=3.5),
      TG('mo_gan',x=960,y=1120,s=1.6,tay='bat',c0=(1.0,960,540),c1=(1.16,960,480),loc=None,tren=LANH,suong=None),
      C('din',bieu='sung',bg='bep_ong')],
 128:[V('bep_ong',lambda t,u:H.tay(0,240,2.4,-8+3*math.sin(t*9),da='#C88A70',ao='#3A2E28',nam=.35),y=660,loc='lua'),
      C('kha',bieu='buon',bg='bep_ong',vai='KHA'),
      V('bep_ong',lambda t,u:H.tay_go(-60,0,2.0,-12)+f'<rect x="-190" y="150" width="240" height="330" rx="50" fill="#5E4A38" stroke="#120B08" stroke-width="10"/><path d="M-190,160 l40,-30 30,34 36,-40 40,36 50,-26 44,28" fill="#E8D8B8" stroke="#120B08" stroke-width="7"/>',y=520,loc='lua'),
      C('din',bieu='buon',bg='bep_ong',c0=(1.0,960,540),c1=(1.14,960,500))]}
# ================================================= ĐOẠN 23 – ĐÊM THỨ BẢY
def D23():
    dung_=lambda v,x=1330,y=1010,s=.8:G(lambda t,u:ron.tuong(x,y,s,tay='che',moi=True,dung=v(u),mat_mo=1))
    def dung_ma(t,a,b):
        v=em((t-a-.8)/4.0); w=em((t-a-4.0)/2.5); h=170*v*.95
        m=f'<g opacity="{w:.2f}">'+ron.ma_doi(1385,990-h*1.1,.98,cui=1,sang=0,mieng=0)+'</g>'
        return m+ron.tuong(1300,1010,.95,tay='che',moi=True,dung=v,mat_mo=1)
    def leo(k0,k1,dai):
        """bàn tay xám đặt lên từng bậc thang"""
        def f(t,a,b):
            u=t-a; k=k0+(k1-k0)*(1 if dai is None else 0)
            def cho(i): return 1200-i*86,930-i*95
            if dai is None: i=k0; x,y=cho(i)
            else:
                v=em((u-dai)/.5); x0,y0=cho(k0); x1,y1=cho(k1); x,y=x0+(x1-x0)*v,y0+(y1-y0)*v-90*math.sin(math.pi*v)
            return dd.tay_xam(x+360,y+40,x+190,y-60,x+40,y-10,1.15,152)
        return f
    return {
 129:[T('nha_ngay',[P('len',720,1000,1.75,dang='quy',bieu='thuong',**ONG),P('me',1350,1000,1.65,dang='quy',bieu='buon',**ONG)],c0=(1.05,960,620),c1=(1.14,960,660),sau=lop(noi_c(900,920,1.1,loc='chieu'),L(1180,930,H.bo_gao(0,0,.75,True),1,'chieu')),loc='chieu',tren='<rect width="1920" height="1080" fill="#3A1208" opacity=".2"/>'),
      V('nha_toi',lambda t,u:H.bo_gao(0,0,2.0,u>1.4)+H.tay(-260-40*em(u/1.4),-20,1.2,110,da='#E6BE9E',ao='#2E3448',nam=.4)+H.tay(260+40*em(u/1.4),-20,1.2,-110,da='#E6BE9E',ao='#2E3448',nam=.4,flip=True),y=760,loc='lua'),
      V('bepron',lambda t,u:H.noi(-320,60,2.0)+H.bat(130,100,1.5,.9,ca=True)+H.bat(470,150,.8,0)+''.join(f'<circle cx="{470+a}" cy="{104+b}" r="13" fill="#C8382A"/>' for a,b in((-30,0),(10,-10),(34,8),(-6,14))),y=700,loc=None,sang=('#FFB060',.3))],
 130:[T('bepron',[P('din',860,1010,1.75,dang='ngoi',bieu='so',run=2,**ONG)],c0=(1.1,940,660),c1=(1.24,940,700),sau=lop(G(lambda t,u:H.da_mai(1000,930,.7)+H.riu(1000+math.sin(t*7)*50,880,.8,78),'lua'),lua_(1420,950,.7))),
      V('bepron',lambda t,u:H.da_mai(0,130,1.5)+H.g(math.sin(t*7)*90+4*math.sin(t*47),0,1,0,H.riu(-10,0,1.2,78)+H.tay(-200,130,1.1,50,nam=.4)),y=660,loc='lua')],
 131:[T('cua',[P('me',420,1000,1.45,dang='ngoi',bieu='so'),P('len',960,1010,1.5,dang='ngoi',bieu='so'),P('din',1500,1005,1.45,dang='ngoi',bieu='so')],c0=(1.0,960,540),c1=(1.1,960,600),tren='<rect width="1920" height="1080" fill="#000" opacity=".16"/>'),
      T('thang',c0=(1.0,960,540),c1=(1.14,1000,620),suong=(940,.2)),
      TG('thang',x=1330,y=1010,s=.8,tay='che',c0=(1.6,1280,780),c1=(1.95,1310,790),mo=1.2),
      DAUMA('thang_toi',vai='KHOI_MA',s=3.3,y=570,hien=.5,to=1.0)],
 132:[C('len',bieu='khoc',bg='nha_toi',vai=None,sau=noi_c(960,1000,2.4,loc='dem'),run=2.5,c0=(1.0,960,540),c1=(1.16,960,500)),
      V('nha_toi',lambda t,u:f'<g transform="scale(6.4) translate(0,-52)">{ron.mat_nguoi("len",bieu="so",mo_mieng=(.6,.15,.4,.05)[int(t*5)%4])}</g>',y=560,c0=(1.0,960,560),c1=(1.12,960,600),loc='dem'),
      DAUMA('thang_toi',vai='KHOI_MA',s=3.8,y=600,hien=.2,to=.4,toi_dau=False)],
 133:[T('thang',c0=(1.5,1250,740),c1=(1.7,1260,660),sau=dung_ma,suong=(980,.18)),
      TG('thang_toi',x=960,y=1500,s=2.0,tay='che',dung=(0,.8,.2,3.0),c0=(1.0,960,540),c1=(1.14,960,460),mo=.1,suong=None),
      T('thang',c0=(1.8,1290,640),c1=(2.0,1290,610),sau=G(lambda t,u:ron.ma_doi(1385,810,.98,cui=1,sang=0,mieng=0)+ron.tuong(1300,1010,.95,tay='che',moi=True,dung=1,mat_mo=1)))],
 134:[T('thang',c0=(1.6,1150,760),c1=(1.75,1100,720),sau=lop(dung_(lambda u:1),leo(0,1,1.8)),suong=(980,.16)),
      V('thang_toi',lambda t,u:H.tay_ma(420-300*em(u/1.0),-80+220*em(u/1.0),3.2,128),y=520,c0=(1.0,960,540),c1=(1.14,940,560),loc=None,rungm=1.0,sang=('#8AB0C8',.26)),
      C('len',bieu='khoc',bg='nha_toi',vai='LEN',s=3.7,run=3.0)],
 135:[T('thang',c0=(1.9,1080,800),c1=(2.05,1080,800),sau=leo(1,1,None),tren=vet_trang(1100,800,400,300,.14)),
      C('len',bieu='khoc',bg='nha_toi',vai='LEN',s=3.5,run=1.4)]}
# ================================================= ĐOẠN 24 – BÀN TAY
def D24():
    TUONG=lambda dung,x=960,y=1000,s=1.3,tay='che':G(lambda t,u:ron.tuong(x,y,s,tay=tay,moi=True,dung=dung,mat_mo=1))
    go_=lambda t,u:'<rect x="-90" y="-60" width="180" height="420" rx="70" fill="#8A6038" stroke="#120B08" stroke-width="10"/><ellipse cx="0" cy="-58" rx="88" ry="26" fill="#C89A60" stroke="#120B08" stroke-width="8"/>'
    def got(tien,mau_=False,bong_=False):
        """cận: bàn tay gỗ mới hình dần, rìu gọt"""
        def ve(t,u):
            s=f'<rect x="-120" y="80" width="240" height="520" rx="80" fill="#6A4E34" stroke="#120B08" stroke-width="12"/>'
            s+=H.tay_go(-20,-20,2.0,-4) if tien>.3 else go_(t,u)
            if tien>=.8: s+=H.bat(10,-200,1.15,0,go=True)
            if mau_: s+=''.join(f'<path d="M{-40+i*34},{-230+((u*170+i*90)%160):.0f} q-12,22 0,30 q12,-8 0,-30z" fill="#8A0C10"/>' for i in range(3))+'<ellipse cx="10" cy="-240" rx="70" ry="16" fill="#7A0A0E"/>'
            if not bong_: k=(t%1.1)/1.1; s+=H.g(330-150*em(min(1,k/.3))+150*em((k-.5)/.5),-40,1,0,H.riu(0,0,1.25,-72))+H.dam_bay(t,120,-40,10,1.1)
            return s
        return ve
    TREN_L=vet_trang(960,500,560,440,.14)
    return {
 136:[T('thang',c0=(1.18,1100,585),c1=(1.3,1140,630),sau=G(lambda t,u:ron.ma_doi(1090,905,.86,cui=1,sang=0,mieng=0)+ron.tuong(1400,1030,.7,tay='che',moi=True,dung=1)+ron.nguoi('din',900+34*u,500+54*u,.78,bieu='so',mo_mieng=0,tt=(-18,-58),tp=(18,58))),suong=(980,.14)),
      V('thang_toi',lambda t,u:f'<g transform="translate(-250,0) scale(3.2)">{ron.mat_nguoi("din",bieu="so",liec=12,mo_mieng=.2)}</g><g transform="translate(420,40)"><g filter="url(#r_vien)"><g transform="scale(2.5) rotate(-6)"><g filter="url(#r_ban)">{ron.dau_ma(5,0,0)}</g></g></g></g>' if False else '<path d="M-900,720 C-860,380 -560,270 -290,270 C-20,270 260,380 300,720Z" fill="#2E3A46" stroke="#0C0A0E" stroke-width="12"/>'+f'<g transform="translate(-280,20) scale(3.1)">{ron.mat_nguoi("din",bieu="so",liec=12,mo_mieng=.2)}</g>'+ron.ma_doi(430,900,1.7,cui=1,sang=0,mieng=0),y=520,c0=(1.0,960,540),c1=(1.12,960,520),loc=None,sang=('#8AB0C8',.3)),
      C('din',bieu='so',bg='thang_toi',run=2.0),
      DAUMA('thang_toi',vai='KHOI_MA',s=3.4,x=1150,y=560,hien=.4,to=.5,nua=True)],
 137:[T('thang',c0=(1.6,1220,800),c1=(1.75,1240,820),sau=lop(TUONG(.55,1360,1020,.8),nguoi_(P('din',1100,1020,1.1,dang='quy',bieu='khoc',vai='DIN',run=2,**ONG),'dem'),L(1180,880,H.riu(0,0,.55,30),1,'dem')),tren=vet_trang(1250,850,460,300,.18)),
      C('din',bieu='nham',bg='thang_toi',vai='DIN',run=3.0,doi=(.6,'khoc'),s=3.5)],
 138:[V('thang_toi',got(0),y=620,loc=None,sang=('#9CC4DA',.3)),
      V('thang_toi',lambda t,u:H.tay(-60,240,1.8,22,nam=.3)+H.tay_go(60,-40,1.6,6)+H.tay(120-80*math.sin(t*1.6),120,1.2,-58,nam=.45,flip=True),y=660,loc='dem',sang=('#9CC4DA',.3)),
      V('thang_toi',got(.5),y=640,loc=None,sang=('#9CC4DA',.3)),
      V('thang_toi',got(1.0,bong_=True),y=640,c0=(1.0,960,540),c1=(1.16,960,460),loc=None,sang=('#9CC4DA',.36)),
      C('khoi',bieu='cuoi',bg='suoi',loc='lanh',tren=LANH)],
 139:[T('thang',c0=(1.6,1220,800),c1=(1.8,1180,780),sau=lop(G(lambda t,u:ron.ma_doi(1050-10*u,1040,.95,cui=1,sang=0,mieng=0,flip=False)),TUONG(.4,1400,1030,.8),nguoi_(P('din',1220,1030,1.05,dang='quy',bieu='so',run=1.5,**ONG),'dem')),tren=vet_trang(1250,850,460,300,.16)),
      V('thang_toi',got(1.0),y=640,c0=(1.1,1000,560),c1=(1.2,1040,560),loc=None,rungm=2.6,sang=('#9CC4DA',.3)),
      V('thang_toi',lambda t,u:H.tay(0,250,2.2,66,nam=.2)+H.riu(150-90*em(u/.5),-70+100*em(u/.5),1.4,-46)+(f'<path d="M-20,120 q60,40 160,20" stroke="#8A0C10" stroke-width="{34*em((u-.5)/.6):.0f}" fill="none" stroke-linecap="round"/>' if u>.5 else ''),y=600,loc=None,rungm=.45,sang=('#9CC4DA',.3))],
 140:[V('thang_toi',got(1.0,mau_=True),y=660,c0=(1.0,960,540),c1=(1.15,960,480),loc=None,sang=('#9CC4DA',.3)),
      C('din',bieu='khoc',bg='thang_toi',run=3.5,s=3.5),
      V('thang_toi',lambda t,u:H.tay(0,240,2.3,74,da='#D8B49A',nam=.05)+''.join(f'<path d="M{150+i*50},{-20+((u*230+i*110)%380):.0f} q-13,24 0,34 q13,-10 0,-34z" fill="#8A0C10"/>' for i in range(4)),y=600,loc=None,sang=('#9CC4DA',.26)),
      T('thang',c0=(2.2,1220,880),c1=(2.35,1230,880),sau=lop(TUONG(.4,1400,1030,.8),nguoi_(P('din',1180,1030,1.05,dang='quy',bieu='gian',run=1.5,**ONG),'dem'),L(1270,900,H.riu(0,0,.55,20),1,'dem')),tren=vet_trang(1250,880,400,260,.18))],
 141:[TG('thang',x=1330,y=1010,s=.95,tay='bat',dung=(1,0,.6,2.0),c0=(1.7,1300,760),c1=(1.9,1320,800),mo=None,suong=(980,.14),tren=vet_trang(1300,800,420,300,.2))]}
# ================================================= ĐOẠN 25 – NO RỒI
def D25():
    BAT=lambda x=1180,y=940,v=1.0:L(x,y,H.bat(0,0,.7,v,ca=v>0),1,'dem')
    TUONG=lambda x=1420,y=1010,s=.78:G(lambda t,u:ron.tuong(x,y,s,tay='bat',moi=True,mat_mo=0))
    bong_=lambda x,y,s,**k:G(lambda t,u:ron.ma_doi(x,y+3*math.sin(t*1.3),s,cui=1,sang=0,mieng=0,**k))
    tren=vet_trang(1200,850,520,320,.16)
    def tay_vai(o):
        def ve(t,u):
            v=em((u-o)/1.6)
            return nguoi_lung(t,'len',0,0,3.0)+H.tay_ma(-560+350*v,-560+110*v,2.2,30)+H.tay_ma(560-350*v,-560+110*v,2.2,150)
        return ve
    return {
 142:[T('thang',c0=(1.25,1100,610),c1=(1.5,1180,740),sau=lop(TUONG(),G(lambda t,u:ron.nguoi('len',900+75*min(u,3.4),505+135*min(u,3.4),.82,bieu='thuong',tt=(-18,-58),tp=(18,58),mo_mieng=0),'dem')),suong=(980,.14),tren=tren),
      V('thang',lambda t,u:H.bat(0,0,1,1,ca=True)+H.tay(-190+40*em(u/1.2),90,.7,70,ao='#4A3A52',nam=.4)+H.tay(190-40*em(u/1.2),90,.7,-70,ao='#4A3A52',nam=.4,flip=True),x=1180,y=920,c0=(2.4,1180,860),c1=(2.7,1180,880),loc='dem',sang=('#FFB060',.34)),
      C('len',bieu='cuoi',bg='thang_toi',vai='LEN',tren=vet_trang(960,450,520,420,.14))],
 143:[T('thang',c0=(1.5,1100,720),c1=(1.65,1060,660),sau=lop(bong_(1330,1020,.8,ngoi=True),TUONG(1500,1030,.75),BAT(),G(lambda t,u:ron.nguoi('len',1050-30*u,720-42*u,.8,bieu='khoc',mo_mieng=0,flip=True),'dem')),suong=(980,.14),tren=tren),
      C('len',bieu='khoc',bg='thang_toi',s=3.5,tren=vet_trang(960,450,520,420,.12)),
      T('thang',c0=(2.3,1280,880),c1=(2.5,1270,890),sau=lop(bong_(1330,1020,.85,ngoi=True),BAT(1200,940,.5),dd.tay_xam(1330,780,1270,860,1215,880,.7,110)),tren=tren)],
 144:[T('thang',[P('len',1010,660,.82,bieu='sung',vai=None,nghieng=20,liec=10)],c0=(1.7,1010,540),c1=(1.95,1010,480),loc='dem',sau=bong_(1400,1030,.8,ngoi=True),tren=tren),
      C('len',bieu='sung',bg='thang_toi',rot=18,liec=14,s=3.6,c0=(1.0,960,540),c1=(1.18,1010,500))],
 145:[V('thang_toi',lambda t,u:'<path d="M-640,120 L640,-60 L660,70 L-620,260Z" fill="#4A3424" stroke="#120B08" stroke-width="12"/>'+H.tay(0+4*math.sin(t*37),300,2.3,6+1.5*math.sin(t*29),ao='#4A3A52',nam=.72)+''.join(f'<path d="M{a},{b} l{c},{d}" stroke="#2A160A" stroke-width="7" fill="none"/>' for a,b,c,d in((-90,90,-8,70),(-20,70,4,84),(56,62,10,76))),y=520,loc='dem',sang=('#9CC4DA',.28)),
      C('len',bieu='khoc',bg='thang_toi',run=4.0,rot=8,s=3.6)],
 146:[T('thang',[P('ne',880,458,.9,bieu='cuoi',vai='NE',tt=(-96,-4),tp=(96,4))],c0=(2.3,880,400),c1=(2.6,880,390),tren=None),
      C('ne',bieu='cuoi',bg='thang_toi',vai='NE',s=3.0,y=560),
      C('me',bieu='so',bg='nha_toi',run=2.0,s=3.5)],
 147:[T('thang',c0=(1.4,1150,720),c1=(1.6,1100,640),sau=G(lambda t,u:ron.tuong(1500,1030,.75,tay='bat',moi=True,mat_mo=0)+ron.ma_doi(1280-180*em((u-.8)/1.6),1010-200*em((u-.8)/1.6),.9,cui=1,sang=0,mieng=0,ngoi=u<.7)),tren=tren,suong=(980,.16)),
      DAUMA('thang_toi',s=3.0,x=1050,y=560,nua=True,hien=1.0,to=.8)],
 148:[T('thang',c0=(1.7,1010,640),c1=(1.85,1010,620),sau=lop(bong_(1110,830,.78),G(lambda t,u:ron.nguoi('len',960,700,.84,bieu='gian',tt=(-100,-4),tp=(100,4),mo_mieng=_m('LEN',t),flip=True),'dem')),tren=vet_trang(1000,600,520,380,.18)),
      C('len',bieu='gian',bg='thang_toi',vai='LEN',s=3.6,run=1.0,tren=vet_trang(960,450,520,420,.12)),
      V('thang_toi',lambda t,u:nguoi_lung(t,'len',0,0,3.0),y=1040,c0=(1.0,960,540),c1=(1.1,960,480),loc='dem',sang=('#8AB0C8',.46)),
      C('kha_nho',bieu='sung',bg='bepron',loc='lanh',tren=LANH,s=3.0),
      C('len',bieu='khoc',bg='thang_toi',vai='LEN',s=3.4)],
 149:[V('nha_toi',lambda t,u:f'<g transform="translate(-40,-150) scale(3.2)">{ron.mat_nguoi("me",bieu="so")}</g>'+f'<g transform="translate(80,250) rotate(-24) scale(2.6)">{ron.mat_nguoi("ne",bieu="nham")}</g>'+H.tay(230,370,1.6,-62,da='#E6BE9E',ao='#2E3448',nam=.2,flip=True),y=560,loc='lua'),
      V('thang_toi',lambda t,u:nguoi_lung(t,'len',0,0,3.0)+ron.ma_doi(330,120,1.4,cui=1,sang=0,mieng=0),y=1060,c0=(1.0,960,560),c1=(1.08,960,540),loc='dem',sang=('#8AB0C8',.46))],
 150:[V('thang_toi',tay_vai(.5),y=1080,c0=(1.0,960,540),c1=(1.14,960,460),loc=None,sang=('#8AB0C8',.46)),
      C('len',bieu='nham',bg='thang_toi',s=3.4,tren=vet_trang(960,450,520,420,.14),sau=lop(L(590,900,H.tay_ma(0,0,1.9,-10),1),L(1330,900,H.tay_ma(0,0,1.9,190),1))),
      C('khoi',bieu='cuoi',bg='bepam',loc='am',tren='<rect width="1920" height="1080" fill="#FFB060" opacity=".08"/>'),
      V('thang_toi',tay_vai(-2),y=1080,c0=(1.14,960,460),c1=(1.2,960,480),loc=None,sang=('#8AB0C8',.46))],
 151:[T('thang',c0=(1.8,1300,800),c1=(2.0,1300,820),sau=lop(bong_(1190,1040,.82,ngoi=True),TUONG(1420,1020,.8),BAT(1300,990,0)),suong=(990,.14),tren=vet_trang(1280,860,460,300,.22)),
      C('khoi',bieu='nham',bg='thang_toi',vai='KHOI_MA',loc='lanh',s=3.4,c0=(1.0,960,540),c1=(1.14,960,500),tren=LANH)]}
# ================================================= ĐOẠN 26 – GÀ GÁY
def D26():
    def bac(v=1):
        def ve(t,u): return H.bat(0,0,2.4,0)+H.com_hat(0,-52,80,16,int(9*v)+1,31)+H.kien(t,0,-44,120,34,int(110*v),bam=True)+H.kien(t,0,30,260,80,26,bam=False)
        return ve
    return {
 152:[T('rang',c0=(1.0,960,540),c1=(1.16,1100,600),sau=G(lambda t,u:H.ga(t,1180,690,1.6,keu=(t-u)+(u//1.9)*1.9+.2))),
      V('rang',lambda t,u:H.ga(t,0,260,3.4,keu=(t-u)+(u//2.0)*2.0+.3),y=600,c0=(1.0,960,540),c1=(1.12,1000,500),loc=None)],
 153:[TG('san_som',x=1330,y=1000,s=.9,tay='bat',c0=(1.5,1280,760),c1=(1.9,1320,790),loc='som',mo=None,suong=(980,.14)),
      TG('san_som',x=960,y=1500,s=2.3,tay='bat',c0=(1.0,960,480),c1=(1.14,960,420),loc='som',mo=None,suong=None)],
 154:[V('san_som',bac(1),y=680,c0=(1.0,960,560),c1=(1.2,960,600),loc='som',sang=('#FFE0C0',.24)),
      C('kha',bieu='buon',bg='san_som',vai='KHA'),
      T('san_som',[P('kha',760,980,1.6,dang='ngoi',bieu='nham',vai='KHA'),P('din',1250,990,1.5,dang='ngoi',bieu='buon')],c0=(1.1,960,660),c1=(1.2,960,680))],
 155:[T('san_som',[P('len',990,740,.95,dang='ngoi',bieu='khoc',liec=-10)],c0=(1.5,1000,620),c1=(1.75,1000,600),suong=(980,.16)),
      C('len',bieu='khoc',bg='san_som',run=2.5,s=3.5),
      T('mo_dem',c0=(1.2,500,640),c1=(1.3,460,640),loc='som',tren='<rect width="1920" height="1080" fill="#FFB890" opacity=".14" style="mix-blend-mode:screen"/>')],
 156:[T('duong_ngay',[P('lang',560,980,1.45,di=(360,820),bieu='thuong',tp=(-110,-30)),P('lang2',1180,985,1.45,di=(980,1440),bieu='thuong',tt=(110,30))],c0=(1.0,900,560),c1=(1.08,1060,560),
       sau=G(lambda t,u:(lambda x:H.don_khieng(x,640,1.0)+tn(x,700-abs(math.sin(t*5.6))*9,.5,tay='bat',moi=True,mat_mo=0))(760+90*u),'ngay')),
      T('mo_ngay',c0=(1.0,960,540),c1=(1.14,800,620),sau=G(lambda t,u:tn(960,960,.85,tay='bat',moi=True,mat_mo=0),'ngay')),
      TG('mo_cu',x=960,y=940,s=1.35,tay='bat',moi=False,c0=(1.0,960,540),c1=(1.18,960,500),mo=None,loc=None,suong=(960,.16))]}
# ================================================= ĐOẠN 27 – NHIỀU NĂM SAU
def D27():
    gia=lambda **k:P('din_gia',760,1000,1.75,dang='ngoi',**k)
    return {
 157:[T('bepron',[gia(bieu='buon',tt=(-18,-50),tp=(18,70))],c0=(1.05,900,600),c1=(1.2,860,660),sau=lua_(1280,950,1.0)),
      V('bepron',lambda t,u:'<path d="M-520,80 Q0,-60 520,80 L600,420 L-600,420Z" fill="#2A343C" stroke="#120B08" stroke-width="12"/>'+H.tay(-10,250,2.0,-46,da='#D8B090',ao='#3E4A52',nam=.72+.05*math.sin(t*2.2)),y=640,loc='lua'),
      C('din_gia',bieu='buon',bg='bepron')],
 158:[T('bepron',[P('len_gia',760,1000,1.75,dang='quy',bieu='cuoi',**ONG)],c0=(1.05,940,620),c1=(1.18,960,660),sau=lop(noi_c(1010,920,1.2),lua_(1340,950,.8))),
      C('len_gia',bieu='cuoi',bg='bepron'),
      V('bepron',lambda t,u:'<path d="M-380,40 Q0,-140 380,40 Q0,120 -380,40Z" fill="#8A8680" stroke="#3A342E" stroke-width="9"/>'+H.noi(0,-40+20*em(u/2),1.9,True)+H.tay(-330,130,1.1,64,da='#E8C4A8',ao='#3E3444',nam=.4),y=760,loc='lua',sang=('#C8601A',.26))],
 159:[T('thang',[P('khach',1360,1010,1.15,bieu='thuong',tp=(-110,-20))],c0=(1.2,1150,720),c1=(1.45,1220,780),sau=go_vong(1270,800,1.0),suong=(980,.12)),
      C('ne_lon',bieu='cuoi',bg='bepam'),
      T('thang',c0=(1.0,960,540),c1=(1.1,1000,580),sau=nguoi_(P('khach',1400,1000,1.0,di=(1700,1350),bieu='thuong'),'dem'))],
 160:[C('ne_lon',bieu='khoc',bg='bepam',vai='NE_LON',doi=(.45,'cuoi'),s=3.5,c0=(1.0,960,540),c1=(1.14,960,500)),
      T('bepam',[P('ne_lon',900,1000,1.75,bieu='cuoi',vai='NE_LON',tt=(-60,-20),tp=(100,10))],c0=(1.1,940,620),c1=(1.22,960,640),sau=noi_c(1400,930,1.0,loc='am'))],
 161:[T('bepron',[nam('din_gia',660,800,1.35,-90),nam('len_gia',1180,850,1.4,-90),nam('ne_lon',1900,920,1.45,-92)],c0=(1.0,960,540),c1=(1.14,1000,640),sau=lop(lua_(1350,960,1.0),khoi_(1350,800,.4))),
      V('bepron',lambda t,u:'<path d="M-380,40 Q0,-140 380,40 Q0,120 -380,40Z" fill="#8A8680" stroke="#3A342E" stroke-width="9"/>'+H.noi(0,-30,1.9,True)+''.join(f'<circle cx="{(i*97)%620-310}" cy="{30+(i*31)%50-20}" r="{6+i%3*3}" fill="#FF9A3C" opacity="{.6+.4*math.sin(t*3+i):.2f}"/>' for i in range(14)),y=760,c0=(1.0,960,560),c1=(1.3,960,640),loc=None,sang=('#C8601A',.34)),
      goc('toi',lambda t,a,b:suong_(t,700,.06)+f'<ellipse cx="960" cy="640" rx="{170+14*nhieu(t,2,1):.0f}" ry="70" fill="#C8501A" opacity="{.6*(1-.7*em((t-a-1)/4)):.2f}" filter="url(#r_mo30)"/><circle cx="960" cy="650" r="{14+2*nhieu(t,3,2):.1f}" fill="#FFB04A" opacity="{1-.6*em((t-a-2)/4):.2f}"/>',(1.0,960,540),(1.1,960,560))]}

BANG={n:globals()[f'D{n}']() for n in range(2,28)}
# cảnh có ma hiện/ cất tiếng: (cảnh, có "mở mắt" để nhạc dồn)
MA_CANH={16:[(93,True)],23:[(131,True)]}
