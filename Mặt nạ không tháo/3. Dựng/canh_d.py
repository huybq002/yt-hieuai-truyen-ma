"""Đoạn 27–34."""
from goc_tap import *

def dau_y(y,s,quy=False): return y-(258 if quy else 310)*s
def den_dan(u,m,d=.9): return den_(min(1,max(0,(u-m)/d)))
def matf(**k):
    kk=dict(toc=0,ruoi=False); kk.update(k); return kk
def ba_den(t,x,y,s,quy=True,chay=1.0,yeu=0.0):
    cy=dau_y(y,s,quy)
    return (H.den_bat(t,x,cy-92*s,.3*s,chay=chay,pha=1,yeu=yeu)+H.den_bat(t,x-96*s,cy+108*s,.3*s,chay=chay,pha=2,yeu=yeu)
            +H.den_bat(t,x+96*s,cy+108*s,.3*s,chay=chay,pha=3,yeu=yeu))
def chieu_(y=960,w=780): return p(f'M{960-w},{y} H{960+w} L{960+w+90},1090 H{960-w-90}Z','#9A7840',9)+''.join(ln(f'M{960-w-i*16},{y+22+i*26} H{960+w+i*16}',c='#6A4E26',w=5) for i in range(5))
def mam(x,y,s=1.0,m=''): return H.G(x,y,s,el(0,0,260,62,'#6A3E20',9)+el(0,-8,226,46,'#8A5A30',5)+m)
def bat(x,y,s=1.0): return H.G(x,y,s,p('M-52,-26 H52 Q46,22 0,24 Q-46,22 -52,-26Z','#D8D2C4',6)+el(0,-28,50,20,'#F4F0E4',5))
def ga_luoc(x,y,s=1.0): return H.G(x,y,s,el(0,0,86,52,'#E0A83A',7)+el(70,-34,30,26,'#E0A83A',6)+p('M94,-36 l30,8 -30,10Z','#C87A20',4)+p('M62,-62 q10,-18 18,0 q10,-14 14,6Z','#B0302A',3))
def thit(x,y,s=1.0): return H.G(x,y,s,p('M-70,-24 H60 L74,26 H-60Z','#C8786A',7)+ln('M-62,-6 H66',c='#F4DCC8',w=13)+ln('M-58,12 H68',c='#F4DCC8',w=7))
def mo_rong(x,y,o,s=1.0):   # miệng há rộng của người gỗ
    if o<=.01: return ''
    g=el(0,0,46,10+62*o,'#0A0302',8)+''.join(p(f'M{a},{-8-56*o} l10,{26*o} 10,-{26*o}Z','#E8D8B8',3)+p(f'M{a},{8+56*o} l10,-{26*o} 10,{26*o}Z','#E8D8B8',3) for a in(-32,-10,12))
    return H.G(x,y,s,g)
def mat_giay(x,y,s=1.0): return H.G(x,y,s,p('M-52,-56 Q0,-78 52,-56 L46,20 Q0,66 -46,20Z','#C02A24',7)+p('M-30,-44 Q0,-58 30,-44 L24,-28 Q0,-40 -24,-28Z','#E8B83A',4)+el(-20,-8,13,8,'#1A0A06',3)+el(20,-8,13,8,'#1A0A06',3)+ln('M-18,26 Q0,38 18,26',c='#E8B83A',w=7)+ln('M-52,-56 L-84,-20 M52,-56 L84,-20',c='#E8B83A',w=6))
def khoi_xoay(t,x,y,s=1.0,n=3,o=1.0):
    return f'<g opacity="{o}">'+''.join(H.khoi_huong(t+i*2.3,x+math.cos(t*.9+i*2.1)*190*s,y+math.sin(t*.9+i*2.1)*60*s,1.2*s,.5,i) for i in range(n))+'</g>'
def mat_tron(x,y,s=1.0): return H.G(x,y,s,p(H.MAT_D,'#7A4E2C',11)+''.join(ln(f'M{a},-220 q{a*.25:.0f},220 0,440',c='#3A2210',w=5) for a in(-120,-55,15,80,140)))
def nguoi_(n,x,y,s,**k): return P(n,x,y,s,**k)
def doi_mat(ds,T,bg,c0,c1,bieu='nham',s=2.7,y=575,sau=None,loc=None):
    """cận mặt đổi dần qua các bản vẽ ds trong T giây"""
    def nguoi(t,a,b):
        i=min(len(ds)-1,int(max(0,t-a)/T*len(ds)))
        return P(ds[i],960,540+368*s,s,bieu=bieu)
    return CANH(bg,nguoi,sau=sau,c0=c0,c1=c1,loc=loc)

# ================= ĐOẠN 27 =================
def d27():
    def sac(moi=False):
        def ve(t,u): return H.dao_sac(960,540,1.3,mo=min(1,.35+u*.45),cu=0 if moi else 1)
        return ve
    CAU[27]=[
     ('Năm sau',CANH('le',P('lin_tre',960,1010,1.8,dang='quy',bieu='nham'),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8)),ky=True,c0=c_(1.0,960,540),c1=c_(1.16,960,520))),
     ('Thầy có tên âm',VE('nen_chieu',sac(),loc='lua',ky=True,c0=c_(1.0),c1=c_(1.2,960,540))),
     ('nhưng là tên',CM('lin_tre','buon',bg='le_mo',ky=True,liec=-6,c0=(1.15,960,520),c1=(1.34,960,500))),
     ('Phùng nuôi mẹ',CANH('nha_dao',P('melin',1240,1010,1.6,dang='quy',bieu='cuoi',liec=-9),P('lin_tre',760,1010,1.65,dang='quy',bieu='buon',tp=(-96,0),liec=9),sau=lambda t,a,b:mau('lua',bat(1000,790,.95)),ky=True,c0=c_(1.2,980,740),c1=c_(1.32,990,740))),
     ('Còn mẹ đẻ',CANH('nha_dao',P('bamay_tre',960,1010,1.7,dang='quy',bieu='khoc',tt=(70,40),tp=(-70,40)),sau=lambda t,a,b:mau('lua',mam(960,990,1.0)+H.bat_com(t,780,960,.55)+H.bat_com(t+1,1140,960,.55)),ky=True,c0=c_(1.1,960,700),c1=c_(1.3,960,760))),
     ('Lúc nhắm mắt',CANH('nha_dao',P('lin_tre',1180,900,1.6,dang='quy',bieu='khoc',nghieng=-14,liec=-9),sau=lambda t,a,b:mau('lua',nguoi_nam(t,'melin',600,900,1.45,bieu='nham')+H.tay(880,940,.8,-70,da='#D8A982',ao='#2A2438',nam=.6)),ky=True,c0=c_(1.15,860,720),c1=c_(1.3,800,740))),
     ('gọi Lìn ơi',CANH('nha_dao',sau=lambda t,a,b:mau('lua',nguoi_nam(t,'melin',760,720,2.5,bieu='nham',dap=1)),ky=True,c0=c_(1.0,900,660),c1=c_(1.2,800,680))),
     ('Ngày nào thầy',CANH('duong_ngay',lambda t,a,b:P('thay',520+190*(t-a),960,1.55,bieu='buon',nghieng=9,tt=(30,-30),tp=(-30,-30)),ky=True,c0=c_(1.05,900,620),c1=c_(1.14,1040,640))),
     ('mà không dám',CM('thay','khoc',bg='duong_ngay',ky=True,rot=8,liec=9,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Tết nào thầy',CANH('san_ngay',P('bamay',1380,990,1.4,dang='quy',bieu='buon'),lambda t,a,b:P('thay',640,1060,1.75,bieu='buon',liec=11,nghieng=8),sau=lambda t,a,b:mau('ngay',H.bat_com(t,1210,975,.45)+cui(280,0,1.0,.9)),ky=True,c0=c_(1.05,940,640),c1=c_(1.2,1000,680))),
     ('nhìn bà đặt',CANH('san_ngay',P('bamay',960,1000,2.1,dang='quy',bieu='khoc',tp=(-60,30),tt=(60,30)),sau=lambda t,a,b:mau('ngay',H.bat_com(t,960,1000,.75)),ky=True,c0=c_(1.15,960,720),c1=c_(1.3,960,760))),
     ('Nửa đêm thầy',CANH('san_dem',P('thay',960,1000,1.8,dang='quy',bieu='khoc',tp=(-44,-90),tt=(44,90),run=2),sau=lambda t,a,b:mau('dem',H.bat_com(t,985,790,.5,com=max(.1,1-.4*(t-a)),khoi=False)),c0=c_(1.2,960,680),c1=c_(1.4,970,660))),
     ('Bà tưởng con',CANH('san_ngay',P('bamay',960,1000,2.0,dang='quy',bieu='cuoi'),sau=lambda t,a,b:mau('som',H.bat_com(t,960,1000,.8,com=0,khoi=False,dua_=False)),ky=True,c0=c_(1.15,960,700),c1=c_(1.35,960,660))),
     ('Chỉ trong nước',VE('nha_dao_mo',lambda t,u: H.chau(960,640,1.6,nuoc='#2A3844',m=f'<g transform="translate(0,20) scale(1,.82)" opacity="{em(u/1.2):.2f}">{ron.mat_nguoi("phung_tre",bieu="buon",chop=0)}</g>'+H.gon_(t,0,0,340,3,o=.35)),loc='lua',c0=c_(1.05,960,620),c1=c_(1.5,990,590))),
     ('Thầy không rửa',VE('san_dem',lambda t,u: H.chau(960,720,1.6,nuoc='#2A3844',m=H.gon_(t,0,0,300,4,o=.8),duc=em(u/1.4))+H.tay(960+200*math.sin(u*6),520+60*math.cos(u*6),1.1,172,da='#D9A77E',ao='#2B2733',nam=.1),loc='lua',c0=c_(1.0),c1=c_(1.14,960,640))),
     ('Đừng làm như',CANH('nha_thay',P('thay',1150,1000,1.8,bieu='gian',vai='THAY',tt=(92,10),liec=-9),P('phu',720,1000,1.65,dang='quy',bieu='so',liec=9),c0=c_(1.25,940,660),c1=c_(1.38,940,650))),
     ('Ba năm ta',CM('thay','khoc',vai='THAY',bg='nha_thay_mo',liec=-5,run=1,c0=(1.15,960,520),c1=(1.4,960,500))),
     ('Thầy con viết',VE('nen_chieu',lambda t,u: sac(True)(t,u)+H.tay(1500-90*em(u/1.2),900-60*em(u/1.2),1.0,-44,da='#C99672',ao='#17131C',nam=.55),loc='lua',c0=c_(1.0),c1=c_(1.18,960,540))),
     ('Ngày nào cũng mở',CM('thayca','buon',vai='THAYCA',bg='nha_thay_mo',liec=-7,c0=(1.1,960,520),c1=(1.26,960,500))),
    ]
# ================= ĐOẠN 28 =================
def d28():
    def trong_(t,u): return H.trong(t,620,760,1.6,dap=max(0,math.sin(u*9)))+H.chieng(t,1380,640,1.3,dap=max(0,math.sin(u*9+2)))
    khach=[P('nam1',240,990,1.3,bieu='so'),P('nu2',460,960,1.2,bieu='so'),P('nam2',1520,970,1.25,bieu='so'),P('nu1',1720,990,1.3,bieu='so')]
    def mua(t,a,b):
        k=t-a; return P('thayca',960+360*math.sin(k*1.3),960+40*math.cos(k*1.3),1.45,bieu='nham',tt=(70+30*math.sin(k*6),10),tp=(-70-30*math.sin(k*6),10),nghieng=7*math.sin(k*4))
    def giay_tren(t,a,b):
        k=t-a; x=960+360*math.sin(k*1.3); y=960+40*math.cos(k*1.3)
        return mau('lua',mat_giay(x,dau_y(y,1.45)-92,1.05))
    def ruong_bat(t,u,x=1240,y=1040):
        v=em((u-.1)/.25)
        return H.G(x-300-130*v,y-230-170*v,1.0,p('M-270,-64 H270 L256,58 H-256Z','#5A3A22',11)+ln('M-240,-22 H240 M-236,22 H236',c='#2E1A0E',w=9),-64*v)
    def len_(u): return em(u/1.8)
    hai=[P('phu',620,1010,1.6,dang='quy',bieu='nham'),P('nguoi_go_mat',1300,1010,1.6,dang='quy',bieu='nham')]
    den2=lambda t,a,b:mau('lua',ba_den(t,620,1010,1.6)+ba_den(t,1300,1010,1.6))
    CAU[28]=[
     ('Trống nổi lên',VE('le',trong_,loc='lua',c0=c_(1.0),c1=c_(1.16,960,640),rung=.35)),
     ('Ba bức tranh',CANH('le',sau=lambda t,a,b:khoi_xoay(t,960,780,1.2),c0=c_(1.15,960,620),c1=c_(1.5,960,360))),
     ('Đèn đặt lên',CANH('le',P('phu',960,1010,1.8,dang='quy',bieu='nham'),sau=lambda t,a,b:mau('lua',(H.den_bat(t,960-173,dau_y(1010,1.8,True)+194,.54) if t-a>.1 else '')+(H.den_bat(t,960+173,dau_y(1010,1.8,True)+194,.54) if t-a>.8 else '')+(H.den_bat(t,960,dau_y(1010,1.8,True)-166,.54) if t-a>1.5 else '')),c0=c_(1.05,960,560),c1=c_(1.2,960,540))),
     ('Mẹ tôi cũng',CANH('le',*khoch_(khach),lambda t,a,b:P('me',620+240*em((t-a)/1.8),1000,1.55,bieu='so',tp=(-52,-84),tt=(52,84),liec=9),sau=lambda t,a,b:mau('lua',H.bat_com(t,620+240*em((t-a)/1.8),815,.4)),c0=c_(1.05,900,640),c1=c_(1.18,940,660))) if False else
     ('Mẹ tôi cũng',CANH('le',*khach,lambda t,a,b:P('me',700+200*em((t-a)/1.8),1000,1.6,bieu='so',tp=(-44,-90),tt=(44,90),liec=9),sau=lambda t,a,b:mau('lua',H.bat_com(t,700+200*em((t-a)/1.8),805,.4)),c0=c_(1.05,900,640),c1=c_(1.18,940,660))),
     ('Mẹ đi tìm',CM('me','so',bg='le_mo',liec=10,sau=lambda t,a,b:khoi_xoay(t,960,900,1.6,3,.8),c0=(1.15,900,540),c1=(1.3,1030,520))),
     ('Thầy cả đeo',CANH('le',mua,sau=giay_tren,truoc=lambda t,a,b:mau('lua',chieu_()),c0=c_(1.05,960,620),c1=c_(1.14,960,640))),
     ('vừa đi vừa',CANH('le',P('thayca',960,1060,2.3,bieu='nham',vai=None,mo_mieng=None) if False else P('thayca',960,1060,2.3,bieu='nham'),sau=lambda t,a,b:mau('lua',mat_giay(960,dau_y(1060,2.3)-150+6*math.sin(t*8),1.7))+khoi_xoay(t,960,860,1.5),c0=c_(1.0,960,560),c1=c_(1.14,960,520))),
     ('Tôi ngồi giữa',CANH('le',P('phu',960,1010,1.8,dang='quy',bieu='nham'),truoc=lambda t,a,b:mau('lua',chieu_(930)),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8)),c0=c_(1.0,960,540),c1=c_(1.12,960,520))),
     ('không còn mở',CM('phu','nham',bg='le_mo',c0=(2.2,960,690),c1=(2.6,960,700))),
     ('Đúng lúc ấy',CANH('le',truoc=ruong_bat,sau=lambda t,a,b:mau('lua',H.ruong_dong(t,1240,1040,.7,rung=1 if t-a<.6 else 0))+vet_den(t,t-a),c0=c_(1.0,960,600),c1=c_(1.2,1100,700),rung=.6)),
     ('Một người bằng',CANH('le',lambda t,a,b:P('nguoi_go_mat',1240,1520-480*len_(t-a),1.7,bieu='nham',nghieng=4*math.sin((t-a)*9)*(1-len_(t-a))),truoc=lambda t,a,b:mau('lua',ruong_bat(t,9)),sau=lambda t,a,b:mau('lua',H.ruong_dong(t,1240,1040,.7)),c0=c_(1.15,1200,640),c1=c_(1.3,1220,600),rung=.3)),
     ('mang mặt tôi',CM('nguoi_go_mat','cuoi',bg='le_mo',liec=-9,c0=(1.0,960,540),c1=(1.4,960,520))),
     ('Nó ngồi xuống',CANH('le',P('phu',620,1010,1.6,dang='quy',bieu='so',liec=9),lambda t,a,b:P('nguoi_go_mat',1300,900+110*em((t-a)/1.4),1.6,dang='quy' if t-a>.7 else 'dung',bieu='nham'),truoc=lambda t,a,b:mau('lua',chieu_(940)),sau=lambda t,a,b:mau('lua',ba_den(t,620,1010,1.6)),c0=c_(1.05,960,640),c1=c_(1.14,1000,660))),
     ('sắp đúng kiểu',CANH('le',*hai,sau=lambda t,a,b:mau('lua',ba_den(t,620,1010,1.6)+(H.den_bat(t,1300-154,dau_y(1010,1.6,True)+173,.48) if t-a>.2 else '')+(H.den_bat(t,1300+154,dau_y(1010,1.6,True)+173,.48) if t-a>.8 else '')+(H.den_bat(t,1300,dau_y(1010,1.6,True)-147,.48) if t-a>1.4 else '')),c0=c_(1.3,1200,660),c1=c_(1.4,1220,650))),
     ('Một người thì',CM('phu','buon',bg='le_mo',x=960,liec=10,sau=lambda t,a,b:mau('lua',H.tay(560,1140,1.0,30,da='#E2AE86',ao='#232842',nam=.4)+H.tay(1360,1140,1.0,-30,da='#E2AE86',ao='#232842',nam=.4,flip=True)),c0=(1.0,960,540),c1=(1.12,960,540))),
     ('Một người mặt',CM('nguoi_go_mat','cuoi',bg='le_mo',liec=-11,sau=lambda t,a,b:mau('lua',H.tay(560,1120,1.2,30,go=1.0,da='#8A5A34',ao='#231812',nam=.2)+H.tay(1360,1120,1.2,-30,go=1.0,da='#8A5A34',ao='#231812',nam=.2,flip=True)),c0=(1.0,960,540),c1=(1.12,960,540))),
     ('Con đây mẹ',CM('nguoi_go_mat','cuoi',vai='MAT',bg='le_mo',c0=(1.1,960,520),c1=(1.45,960,500))),
     ('Mẹ quỳ bên',CANH('le',P('nguoi_go_mat',1100,1010,1.7,dang='quy',bieu='cuoi',liec=-9),lambda t,a,b:P('me',720,1010,1.65,dang='quy' if t-a>.4 else 'dung',bieu='cuoi',tp=(-96,-6) if t-a>.9 else (0,0),liec=9),c0=c_(1.2,920,700),c1=c_(1.35,940,700))),
     ('Mẹ tin nó',CM('me','cuoi',bg='le_mo',liec=8,c0=(1.15,960,520),c1=(1.34,960,500))),
     ('Nó ngả đầu',CANH('le',P('me',760,1010,1.75,dang='quy',bieu='cuoi',liec=9),P('nguoi_go_mat',1060,1030,1.7,dang='quy',bieu='cuoi',nghieng=-24,liec=11),c0=c_(1.35,900,640),c1=c_(1.6,940,600))),
     ('như tôi vẫn',CANH('nha_dao',P('me_tre',860,1010,1.75,dang='quy',bieu='cuoi',liec=9),P('phu_be',1140,1020,1.55,dang='quy',bieu='cuoi',nghieng=-22),ky=True,c0=c_(1.3,980,720),c1=c_(1.45,990,700))),
    ]
def khoch_(ds): return ds
def vet_den(t,u): return ''
# ================= ĐOẠN 29 =================
def d29():
    hai=[P('phu',460,1010,1.55,dang='quy',bieu='so',liec=10),P('nguoi_go_mat',1460,1010,1.55,dang='quy',bieu='nham',liec=-10)]
    def den_nho(t,a,b):
        y=max(0,min(.75,(t-a)*.4))
        return mau('lua',ba_den(t,620,1010,1.6,yeu=y)+ba_den(t,1300,1010,1.6,yeu=y))
    def mam_dua(x=960,y=930,s=1.3): return mam(x,y,s,bat(-110,-14)+bat(120,-8)+ga_luoc(0,-34,.55))
    def go_dua(n_hit):
        def ve(t,u):
            g=H.G(960,800,1.0,el(0,0,620,170,'#6A3E20',10)+el(0,-14,560,136,'#8A5A30',6))+bat(560,720,1.5)+bat(1420,760,1.4)
            if n_hit: k=(u%.62)/.62; lift=170*abs(math.sin(math.pi*k)) if u<1.86 else 0
            else: lift=150*(1-em(u/1.2))
            for dx in(-26,26):
                g+=ln(f'M{960+dx*4},{330-lift*.6:.0f} L{960+dx},{760-lift:.0f}',c='#140A04',w=26)+ln(f'M{960+dx*4},{330-lift*.6:.0f} L{960+dx},{760-lift:.0f}',c='#C89A5A',w=15)
            g+=H.tay(720,560-lift*.6,1.25,104,go=1.0,da='#8A5A34',ao='#232842',nam=.35)+H.tay(1200,560-lift*.6,1.25,-104,go=1.0,da='#8A5A34',ao='#232842',nam=.35,flip=True)
            if n_hit and u<1.86+.4: g+=H.go_vang(t,960,780,u%.62,1,.5)
            return g
        return ve
    om=CANH('le',P('phu',1060,1010,1.75,dang='quy',bieu='nham'),P('me',760,1030,1.8,dang='quy',bieu='khoc',vai='ME',tp=(-100,-30),nghieng=22,run=2),c0=c_(1.35,940,640),c1=c_(1.55,950,610))
    def gam(t,u): return ''
    CAU[29]=[
     ('Thầy cả đứng',CANH('le',*hai,P('thayca',960,960,1.55,bieu='buon',tp=(-52,-60),tt=(52,60)),sau=lambda t,a,b:mau('lua',H.dao_sac(960,720,.35,mo=.9,cu=1)),c0=c_(1.0,960,560),c1=c_(1.14,960,600))),
     ('không biết đọc',CM('thayca','buon',bg='le_mo',liec=10,c0=(1.15,900,520),c1=(1.3,1040,510))),
     ('Đèn của hai',CANH('le',P('phu',620,1010,1.6,dang='quy',bieu='so'),P('nguoi_go_mat',1300,1010,1.6,dang='quy',bieu='nham'),sau=den_nho,c0=c_(1.1,960,600),c1=c_(1.2,960,560))),
     ('Gà ngoài chuồng',VE('sau_dem',lambda t,u: H.ga(960,760,2.0,gay=.3*abs(math.sin(u*2.6)))+''.join(ln(f'M{x},300 V1100',c='#2A1C10',w=34) for x in range(120,1900,210)),loc='dem',c0=c_(1.0),c1=c_(1.2,960,600))),
     ('Mẹ nó đâu',CM('thayca','nham',vai='THAYCA',bg='le_mo',liec=-4,c0=(1.15,960,520),c1=(1.34,960,500))),
     ('Mẹ nhìn nó',CM('me','buon',bg='le_mo',liec=11,c0=(1.1,960,530),c1=(1.26,960,520))),
     ('Tay mẹ đang',CANH('le',P('me',640,1010,1.75,bieu='buon',tp=(-92,0),liec=10),lambda t,a,b:P('nguoi_go_mat',1280,1010,1.6,dang='quy',bieu='cuoi',liec=-10),c0=c_(1.2,920,660),c1=c_(1.35,1000,640))),
     ('Từ bé',CANH('nha_dao',P('phu_be',960,1000,1.9,dang='quy',bieu='cuoi',tp=(-72,-40),tt=(72,40),run=3),sau=lambda t,a,b:mau('lua',mam(960,990,1.1,bat(-110,-14))+''.join(ln(f'M{960+dx},{760-80*abs(math.sin((t-a)*8))} L{960+dx*.3},{940-80*abs(math.sin((t-a)*8))}',c='#C89A5A',w=13) for dx in(-90,90))+H.go_vang(t,960,950,(t-a)%.4,1,.25)),ky=True,c0=c_(1.2,960,760),c1=c_(1.35,960,760))),
     ('Mẹ mắng suốt',CANH('nha_dao',P('me_tre',700,1010,1.75,bieu='gian',tp=(-92,-10),liec=10),P('phu_be',1220,1020,1.5,dang='quy',bieu='cuoi',liec=-9),sau=lambda t,a,b:mau('lua',mam(960,1030,.8,bat(-90,-14))+H.G(905+14*math.sin((t-a)*9),505,1.0,ln('M0,0 L150,-30',c='#8A6A3A',w=20)+el(176,-34,44,30,'#8A6A3A',8),0)),ky=True,c0=c_(1.2,940,700),c1=c_(1.3,940,700))),
     ('Cả bản này',CM('me_tre','cuoi',bg='nha_dao_mo',ky=True,liec=9,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('chỉ có thằng',CM('phu_be','cuoi',bg='nha_dao_mo',ky=True,liec=-9,s=3.2,y=520,c0=(1.0,960,540),c1=(1.16,960,540))),
     ('Tôi kẹp đũa',VE('le_mo',go_dua(False),loc='lua',c0=c_(1.0),c1=c_(1.12,960,620))),
     ('Gõ Gõ Gõ',VE('le_mo',go_dua(True),loc='lua',c0=c_(1.1,960,660),c1=c_(1.3,960,720),rung=.3)),
     ('Tay mẹ khựng',CANH('le',P('me',640,1010,1.75,bieu='sung',tp=(-92,0),liec=-10),P('nguoi_go_mat',1280,1010,1.6,dang='quy',bieu='so',liec=-10),c0=c_(1.4,800,560),c1=c_(1.6,760,540))),
     ('Mẹ quay sang',CM('me','sung',bg='le_mo',liec=-11,c0=(1.0,960,540),c1=(1.5,960,500))),
     ('Cái thằng này',om),
     ('Ăn chưa mời',CM('me','khoc',vai='ME',bg='le_mo',run=2,rot=-14,c0=(1.15,960,540),c1=(1.35,960,520))),
     ('Người bằng gỗ',CM('nguoi_go_mat','gian',bg='le_mo',run=5,sau=lambda t,a,b:mau('lua',mo_rong(960,700,em((t-a)/.5),2.2)),c0=(1.0,960,540),c1=(1.35,960,600))),
     ('Mẹ nhắm mắt',CM('me','nham',bg='le_mo',c0=(1.3,960,520),c1=(1.5,960,500))),
     ('Nó chồm sang',CANH('le',P('me',330,1010,1.55,dang='quy',bieu='nham'),lambda t,a,b:P('nguoi_go_mat',1560-260*em((t-a)/.6),1000,1.75,bieu='gian',tp=(-92,6),tt=(92,-30),nghieng=-18,run=4),sau=lambda t,a,b:mau('lua',mo_rong(1390-260*em((t-a)/.6),dau_y(1000,1.75)+94,.8,.9)),c0=c_(1.05,960,620),c1=c_(1.18,1000,620),rung=.6)),
     ('Thầy đứng chắn',CANH('le',P('me',330,1010,1.55,dang='quy',bieu='so',liec=9),P('nguoi_go_mat',1600,1000,1.65,bieu='gian',nghieng=-10,liec=-10),P('thay',960,1010,1.9,bieu='gian',tt=(88,0),tp=(-88,0),liec=10),c0=c_(1.0,960,600),c1=c_(1.14,960,620))),
    ]
# ================= ĐOẠN 30 =================
def d30():
    def doc(t,u): return H.dao_sac(960,560,1.3,mo=min(1,.3+u*.6),cu=0)+H.tay(330,900,1.0,52,da='#C99672',ao='#17131C',nam=.6)+H.tay(1590,900,1.0,-52,da='#C99672',ao='#17131C',nam=.6,flip=True)
    def vet_nuoc(t,u):
        y=300+700*em(u/2.0)
        return ''
    ra=doi_mat(['phu','phu','phu_van2','phu_van2','phu_van1','phu_van1','phu_khong_ruoi','phu_khong_ruoi'],2.4,'le_mo',(1.15,960,560),(1.3,960,580))
    def bam(t,a,b): return mau('lua',H.tay(1310-150*em((t-a)/1.0),880-90*em((t-a)/1.0),1.1,-58,da='#E6C4A8',ao='#1C1F38',nam=.8))
    CAU[30]=[
     ('Thầy cả đọc',VE('le_mo',doc,loc='lua',c0=c_(1.0),c1=c_(1.2,960,520))),
     ('Cái tên thầy',CANH('le',P('phu',960,1010,1.8,dang='quy',bieu='nham'),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8,yeu=.6-.3*em((t-a)/2)))+khoi_xoay(t,960,760,1.5,4),c0=c_(1.1,960,560),c1=c_(1.25,960,500))),
     ('Vân gỗ rút',ra),
     ('Ba ngọn đèn',CANH('le',P('phu_khong_ruoi',960,1010,1.8,dang='quy',bieu='sung'),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8,yeu=.75*(1-em((t-a)/1.0)))),c0=c_(1.05,960,560),c1=c_(1.2,960,520))),
     ('Tôi thấy hơi',CM('phu_khong_ruoi','sung',bg='le_mo',loc='lua',sau=lambda t,a,b:quang_(t,820,640,150,110,.35*em((t-a)/.8),'#F06A40')+quang_(t,1100,640,150,110,.35*em((t-a)/.8),'#F06A40'),c0=(1.25,960,560),c1=(1.45,960,570))),
     ('Nốt ruồi về',doi_mat(['phu_khong_ruoi','phu_khong_ruoi','phu_sach','phu_sach','phu_sach'],2.0,'le_mo',(1.9,1020,620),(2.5,1030,640),bieu='nham')),
     ('Mẹ lấy ngón',CM('phu_sach','khoc',bg='le_mo',sau=bam,c0=(1.5,1010,640),c1=(1.75,1030,660))),
     ('Người gỗ bên',doi_mat(['nguoi_go_mat','nguoigo'],1.2,'le_mo',(1.0,960,540),(1.15,960,560))) if False else
     ('Người gỗ bên',CANH('le',lambda t,a,b:P('nguoi_go_mat' if t-a<.7 else 'nguoigo',960,1010,1.8,dang='quy',bieu='so'),sau=lambda t,a,b:mau('lua',el(960,dau_y(1010,1.8,True)+8,120,112,'#8A5A34',0,f'opacity="{em((t-a-.6)/1.2):.2f}" filter="url(#r_mo9)"')),c0=c_(1.3,960,560),c1=c_(1.5,960,540))),
     ('Nó co lại',CANH('le',P('nguoigo',960,1010,1.25,dang='quy',bieu='nham',tt=(-30,-70),tp=(30,70),nghieng=14,run=3),sau=lambda t,a,b:mau('lua',el(970,dau_y(1010,1.25,True)+6,84,78,'#8A5A34',0,'filter="url(#r_mo9)"')),c0=c_(1.0,960,560),c1=c_(1.3,960,760))),
     ('Nó đưa tay',CANH('le',P('nguoigo',960,1040,2.2,dang='quy',bieu='nham',run=2),sau=lambda t,a,b:mau('lua',el(960,dau_y(1040,2.2,True),150,142,'#8A5A34',0,'filter="url(#r_mo9)"')+H.tay(800+30*math.sin((t-a)*5),640+40*math.cos((t-a)*4),1.1,28,go=1.0,da='#8A5A34',ao='#231812',nam=.25)+H.tay(1120-30*math.sin((t-a)*5),640+40*math.sin((t-a)*4),1.1,-28,go=1.0,da='#8A5A34',ao='#231812',nam=.25,flip=True)),c0=c_(1.15,960,520),c1=c_(1.3,960,500))),
     ('rồi òa lên',CM('nguoigo','nham',bg='le_mo',c0=(1.0,960,540),c1=(1.16,960,520),run=3,sau=lambda t,a,b:el(960,545,262,245,'#8A5A34',0,'filter="url(#r_mo9)"')+''.join(ln(f'M{x},500 q{d},110 {d},{230+22*math.sin((t-a)*8+x):.0f}',c='#CFE4F2',w=17,e='opacity=".75"') for x,d in((850,-18),(1070,18))))),
     ('Còn thầy bước',CANH('le',P('nguoigo',1280,1010,1.3,dang='quy',bieu='nham'),lambda t,a,b:P('thay',520+160*em((t-a)/1.0),1010,1.75,dang='quy' if t-a>1.1 else 'dung',bieu='buon',liec=9),sau=lambda t,a,b:mau('lua',el(1280,dau_y(1010,1.3,True),88,82,'#8A5A34',0,'filter="url(#r_mo9)"')),c0=c_(1.1,960,660),c1=c_(1.22,960,680))),
     ('Thầy cả Đọc',CM('thay','nham',vai='THAY',bg='le_mo',liec=-9,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Tên này là',CANH('le',P('nguoigo',1220,1010,1.35,dang='quy',bieu='nham'),P('thay',700,1010,1.8,dang='quy',bieu='cuoi',vai='THAY',tp=(-80,10),liec=9),sau=lambda t,a,b:mau('lua',el(1220,dau_y(1010,1.35,True),90,84,'#8A5A34',0,'filter="url(#r_mo9)"')),c0=c_(1.3,940,720),c1=c_(1.42,960,720))),
     ('Tên gọi đến',VE('nen_chieu',lambda t,u: H.dao_sac(960,540,1.3,mo=1,cu=1)+H.tay(560,900,1.05,40,da='#D9A77E',ao='#2B2733',nam=.3)+H.tay(1360,900,1.05,-40,da='#D9A77E',ao='#2B2733',nam=.3,flip=True),loc='lua',c0=c_(1.0),c1=c_(1.3,1050,500))),
     ('Mặt thầy đang',CM('thay','buon',bg='le_mo',liec=4,c0=(1.4,960,540),c1=(1.8,1000,560))),
     ('Đọc thì mặt',CM('thayca','buon',vai='THAYCA',bg='le_mo',liec=-8,c0=(1.1,960,520),c1=(1.26,960,500))),
     ('Anh còn lại',CANH('le',P('thayca',620,1000,1.75,bieu='buon',vai='THAYCA',liec=10),P('thay',1320,1010,1.7,dang='quy',bieu='buon',liec=-10),c0=c_(1.2,970,660),c1=c_(1.3,1000,660))),
     ('Còn mặt gỗ',CM('thay','cuoi',vai='THAY',bg='le_mo',liec=-6,c0=(1.15,960,520),c1=(1.34,960,500))),
     ('Ta đáng',VE('le_mo',lambda t,u: H.mat_o(t,960,540,1.3,**matf(day=True)),loc='lua',c0=c_(1.0),c1=c_(1.2,960,540))),
    ]
# ================= ĐOẠN 31 =================
def d31():
    mo_ruoi=lambda t,a,b: mau('lua',el(960,0,1,1,'none',0))
    def lin(bieu='cuoi',y=1010,s=1.7,x=960,**k): return P('nguoi_go_lin_mat',x,y,s,bieu=bieu,**k)
    def bay(t,a,b):
        u=t-a; return khoi_xoay(t,1100-200*em(u/2.4),760-360*em(u/2.4),1.2,4)+H.khoi_huong(t,960,900,1.8,.7,3)
    CAU[31]=[
     ('Thầy cả đọc',CM('thayca','nham',bg='le_mo',run=1,sau=lambda t,a,b:khoi_xoay(t,960,900,1.6,3,.8),c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Nốt ruồi trên',doi_mat(['thay','thay','thay_nua','thay_nua'],2.2,'le_mo',(1.9,1060,560),(2.5,1090,560),bieu='nham')),
     ('Vân gỗ lan',doi_mat(['thay_nua','thay_go','thay_go'],1.5,'le_mo',(1.3,960,520),(1.6,960,480),bieu='nham')),
     ('Người gỗ ngẩng',CANH('le',lambda t,a,b:P('nguoi_go_lin_mat',960,1010,1.8,dang='quy',bieu='cuoi',nghieng=18*(1-em((t-a)/1.2))),c0=c_(1.2,960,600),c1=c_(1.35,960,560))),
     ('Nó mang gương',CM('nguoi_go_lin_mat','cuoi',bg='le_mo',c0=(1.0,960,540),c1=(1.25,960,530))),
     ('Phùng ơi Sắn',CM('nguoi_go_lin_mat','cuoi',vai='LIN',bg='le_mo',liec=-9,c0=(1.3,960,540),c1=(1.45,960,540))),
     ('Thầy khóc',CM('thay_go','khoc',bg='le_mo',run=1,c0=(1.1,960,520),c1=(2.2,890,660))),
     ('Ta còn nợ',CANH('le',P('thay_go',640,1010,1.75,dang='quy',bieu='khoc',vai='THAY',tp=(-92,0),liec=10),lin(x=1300,dang='quy',liec=-10),c0=c_(1.25,970,700),c1=c_(1.38,980,700))),
     ('Thế thì gọi',CM('nguoi_go_lin_mat','cuoi',vai='LIN',bg='le_mo',liec=-8,c0=(1.15,960,520),c1=(1.34,960,500))),
     ('Lìn đứng dậy',CANH('le',lambda t,a,b:lin(x=1000+120*(t-a)*.3,y=1010-70*(t-a),s=1.6-.06*(t-a),opa=max(.12,1-.4*(t-a))),sau=bay,c0=c_(1.05,960,560),c1=c_(1.2,980,480))),
     ('Lần này nó',CANH('le',sau=bay,c0=c_(1.3,960,420),c1=c_(1.55,960,340))),
     ('Con Vện đứng',CANH('le',sau=lambda t,a,b:mau('lua',H.cho(t,960,990,2.0,'ngoi',vay=1.0))+H.khoi_huong(t,1260,560,1.3,.6,1),c0=c_(1.15,980,720),c1=c_(1.3,990,740))),
     ('Từ đó nó',CANH('nha_dao',sau=lambda t,a,b:mau('lua',H.cho(t,960,990,2.2,'nam',vay=.6)),c0=c_(1.0,960,720),c1=c_(1.2,960,780))),
     ('Ông ơi',CANH('le',P('thayca',1180,1000,1.75,bieu='buon',liec=-9),P('phu_sach',780,1010,1.65,dang='quy',bieu='khoc',vai='PHU',tp=(-104,-10),liec=10),c0=c_(1.25,980,660),c1=c_(1.38,990,650))),
     ('Tên thật',CANH('le',P('thay_go',960,1010,1.8,dang='quy',bieu='nham',nghieng=8),c0=c_(1.0,960,560),c1=c_(1.3,960,520))),
     ('Người đã lớn',CM('thayca','buon',vai='THAYCA',bg='le_mo',liec=10,c0=(1.1,960,520),c1=(1.26,960,500))),
     ('Nhưng phải có',CANH('san_le',P('bamay',960,1000,1.8,dang='quy',bieu='buon'),sau=lambda t,a,b:mau('lua',H.duoc(t,380,760,1.0)+H.gay(1130,1010,.8,6)),c0=c_(1.15,960,700),c1=c_(1.4,960,680))),
    ]
# ================= ĐOẠN 32 =================
def d32():
    def so_(ra=False):
        def sau(t,a,b):
            u=t-a; v=em(u/.9)
            if ra: x,y=860-200*em(u/.3),640+120*em(u/.3)
            else: x,y=600+260*v,860-220*v
            return mau('lua',H.tay(x,y,1.15,52,da='#C99E7E',ao='#1D2236',nam=.15))
        return sau
    def ho(t,a,b):
        u=t-a; return mau('lua',H.tay(1110,880-60*em(u/.25),1.0,-34,go=1.0,da='#B08660',ao='#2B2733',nam=.75))
    def giat(t,u): return rung_lac(u,.35,26)+rung_lac(u,.95,26)
    CAU[32]=[
     ('Tôi chạy ra',CANH('san_le',lambda t,a,b:P('phu_sach',560+190*(t-a),1000,1.65,bieu='buon',tt=(80,20),liec=9),lambda t,a,b:P('bamay',300+190*(t-a),1000,1.6,bieu='nham',tp=(-80,-20)),c0=c_(1.05,800,640),c1=c_(1.14,960,660))),
     ('dắt vào giữa',CANH('le',lambda t,a,b:P('bamay',500+120*em((t-a)/1.2),1000,1.65,bieu='nham'),P('phu_sach',300,1000,1.55,bieu='so',liec=9),P('thay_go',1200,1010,1.75,dang='quy',bieu='nham'),c0=c_(1.05,900,640),c1=c_(1.18,940,660))),
     ('Bà sờ mặt',CM('thay_go','nham',bg='le_mo',x=1060,sau=so_(),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('Chỉ thấy gỗ',CM('thay_go','nham',bg='le_mo',x=1060,sau=lambda t,a,b:mau('lua',H.tay(860+30*math.sin(t*2),640+20*math.cos(t*2),1.15,52,da='#C99E7E',ao='#1D2236',nam=.2)),c0=(1.9,960,620),c1=(2.2,940,610))),
     ('Bà rụt tay',CM('thay_go','buon',bg='le_mo',x=1060,sau=so_(True),c0=(1.15,960,540),c1=(1.1,960,540))),
     ('Cả sân nín',dam_dong_le(c0=c_(1.0,960,560),c1=c_(1.18,960,660))),
     ('Thầy quay mặt',CM('thay_go','khoc',bg='le_mo',rot=13,liec=12,run=2,c0=(1.1,960,520),c1=(1.3,1010,520))),
     ('Rồi thầy ho',CM('thay_go','nham',bg='le_mo',run=3,sau=ho,c0=(1.15,960,540),c1=(1.2,960,540))),
     ('Hai tiếng',CANH('le',P('thay_go',960,1010,1.85,dang='quy',bieu='nham',tp=(-40,-104),run=6),c0=c_(1.25,960,600),c1=c_(1.3,960,600),rung=.5)),
     ('Mặt thì mượn',CM('bamay','nham',bg='le_mo',rot=-14,liec=11,c0=(1.0,900,560),c1=(1.34,960,500))),
     ('Cái tật thì',CM('thay_go','buon',bg='le_mo',x=1060,sau=lambda t,a,b:mau('lua',H.tay(860,640,1.15,52,da='#C99E7E',ao='#1D2236',nam=.2)),c0=(1.5,940,600),c1=(1.9,920,610))),
     ('Phùng Con ho',CANH('le',P('thay_go',1080,1010,1.8,dang='quy',bieu='khoc'),P('bamay',820,1040,1.85,dang='quy',bieu='khoc',vai='BAMAY',tp=(-104,-20),nghieng=20,run=1),c0=c_(1.35,960,660),c1=c_(1.55,960,620))),
     ('Ba ngọn đèn',CANH('le',P('thay_go',960,1010,1.8,dang='quy',bieu='nham'),sau=lambda t,a,b:mau('lua',(H.den_bat(t,787,dau_y(1010,1.8,True)+194,.54) if t-a>.2 else '')+(H.den_bat(t,1133,dau_y(1010,1.8,True)+194,.54) if t-a>.8 else '')+(H.den_bat(t,960,dau_y(1010,1.8,True)-166,.54) if t-a>1.4 else '')),c0=c_(1.0,960,540),c1=c_(1.14,960,520))),
     ('cho một ông',CM('thay_go','nham',bg='le_mo',liec=0,c0=(1.3,960,420),c1=(1.45,960,400))),
     ('Ông cúi đầu',CANH('le',lambda t,a,b:P('thay_go',960,1010,1.8,dang='quy',bieu='nham',nghieng=30*em((t-a)/1.2)),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8)),c0=c_(1.1,960,560),c1=c_(1.22,960,540))),
     ('ba mươi năm trước',CANH('le',lambda t,a,b:P('phung_tre',960,1010,1.8,dang='quy',bieu='nham',nghieng=30*em((t-a)/1.0)),sau=lambda t,a,b:mau('lua',ba_den(t,960,1010,1.8)),loc='lanh',c0=c_(1.1,960,560),c1=c_(1.25,960,540))),
     ('Vân gỗ rút',doi_mat(['thay_go','thay_go','thay_nua','thay_nua','thay_that'],2.2,'le_mo',(1.1,960,520),(1.3,960,500))),
     ('Hiện ra một',CM('thay_that','buon',bg='le_mo',c0=(1.0,960,540),c1=(1.3,960,530))),
     ('Lông mày trái',CM('thay_that','buon',bg='le_mo',c0=(2.6,1060,450),c1=(3.3,1080,440))),
     ('Phùng ơi Con ăn',CM('thay_that','khoc',bg='le_mo',sau=lambda t,a,b:mau('lua',H.tay(1330-130*em((t-a)/1.0),760-120*em((t-a)/1.0),1.1,-55,da='#C99E7E',ao='#1D2236',nam=.75)),c0=(1.4,1020,520),c1=(1.6,1030,500))),
     ('Con ăn cơm',CM('bamay','cuoi',vai='BAMAY',bg='le_mo',run=2,c0=(1.15,960,520),c1=(1.35,960,500))),
    ]
def dam_dong_le(**kw):
    ds=[P(n,x,y,s,bieu='so') for n,x,y,s in (('nam1',200,1010,1.35),('nu1',480,970,1.25),('tre1',690,1030,1.0),('lang',930,960,1.3),('nu2',1180,975,1.25),('tre2',1420,1030,1.0),('nam2',1700,1010,1.35))]
    return CANH('san_le',*ds,sau=lambda t,a,b:mau('lua',H.duoc(t,80,760,.8)+H.duoc(t+2,1850,760,.8)),**kw)
# ================= ĐOẠN 33 =================
def d33():
    def toe(t,u,x=960,y=700):
        R=random.Random(int(u*8)); return ''.join(el(x+R.randint(-330,330),y+R.randint(-260,80),(k:=R.randint(7,13)),k*1.6,'#BFDCE6',3) for _ in range(14))
    def rua(t,a,b):
        u=t-a; up=abs(math.sin(u*4))
        return mau('som',H.chau(960,990,.85,nuoc='#3A6A80')+H.tay(840,880-190*up,.95,24,da='#DCAE86',ao='#2B2733',nam=.5)+H.tay(1080,880-190*up,.95,-24,da='#DCAE86',ao='#2B2733',nam=.5,flip=True)+(toe(t,u,960,dau_y(1000,1.8,True)+60) if up>.6 else ''))
    def lua_mat(t,u):
        return H.lua_to(t,960,1040,2.1)+f'<g opacity="{1-.5*em((u-.8)/1.6):.2f}">'+mat_tron(960,620+20*em(u/2),.9)+'</g>'+H.lua_to(t+2,960,1090,1.3)
    def dinh_(t,u):
        v=em((u-.4)/.6)
        return H.dinh_(960,460-190*v,3.2)+(ln(f'M960,{470-190*v:.0f} v{90}',c='#5A5A60',w=30) if v>.05 else '')+H.tay(1150-60*em(u/.4)+0,720-190*v-90*em(u/.4),1.25,-56,da='#DCAE86',ao='#2B2733',nam=.75)
    CAU[33]=[
     ('Sáng ra thầy',CANH('san_ngay',P('thay_that',960,1000,1.8,dang='quy',bieu='cuoi'),sau=rua,c0=c_(1.05,960,660),c1=c_(1.2,960,640))),
     ('vốc nước vỗ',CM('thay_that','nham',bg='san_ngay',sau=lambda t,a,b:mau('som',H.tay(760,1060-380*abs(math.sin((t-a)*4)),1.2,30,da='#DCAE86',ao='#2B2733',nam=.3)+H.tay(1160,1060-380*abs(math.sin((t-a)*4)),1.2,-30,da='#DCAE86',ao='#2B2733',nam=.3,flip=True)+toe(t,t-a,960,620)),c0=(1.1,960,540),c1=(1.22,960,540))),
     ('Lần đầu thầy',VE('san_ngay',lambda t,u: H.chau(960,720,1.6,nuoc='#4A8AA0',m=H.gon_(t,0,0,300,4,o=.8*(1-em(u/1.6)))),loc='som',c0=c_(1.0),c1=c_(1.2,960,680))),
     ('Thầy để nó',VE('san_ngay',lambda t,u: H.chau(960,640,1.6,nuoc='#4A8AA0',m=f'<g transform="translate(0,20) scale(1,.82)" opacity="{.55+.4*em(u/1.2):.2f}">{ron.mat_nguoi("thay_that",bieu="cuoi",chop=0)}</g>'+H.gon_(t,0,0,340,3,o=.3*(1-em(u/2)))),loc='som',c0=c_(1.1,960,620),c1=c_(1.5,990,600))),
     ('Người trong bản',CANH('duong_ngay',P('nu1',640,1000,1.55,bieu='so',tp=(-96,-10),liec=10),P('nu2',980,1000,1.5,bieu='so',liec=10),P('thay_that',1560,930,1.15,bieu='cuoi'),sau=lambda t,a,b:mau('som',H.gui_cui(600,730,.7)+H.gui_cui(940,740,.7)) if False else '',c0=c_(1.05,960,620),c1=c_(1.14,900,640))),
     ('ông ấy là',CM('nu1','so',bg='duong_ngay',liec=11,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Trưởng bản đứng',CANH('duong_ngay',P('lang',660,1000,1.75,bieu='so',liec=10),P('thay_that',1300,1000,1.75,bieu='buon',liec=-10),c0=c_(1.15,960,640),c1=c_(1.35,960,600))),
     ('rồi cúi đầu',CANH('duong_ngay',lambda t,a,b:P('lang',660,1000,1.75,bieu='nham',nghieng=26*em((t-a)/1.0)),lambda t,a,b:P('thay_that',1300,1000,1.75,bieu='cuoi',nghieng=-18*em((t-a-.7)/.9),liec=-10),c0=c_(1.2,970,620),c1=c_(1.3,980,620))),
     ('Chỉ con Vện',CANH('san_ngay',P('thay_that',820,1000,1.75,bieu='cuoi',liec=9),sau=lambda t,a,b:mau('som',H.cho(t,1190-60*em((t-a)/.8),1000,1.45,'dung',flip=True,vay=em((t-a-.8)/.4))),c0=c_(1.25,980,780),c1=c_(1.45,990,800))),
     ('Thầy nhổ cái',VE('vach',dinh_,loc='lua',c0=c_(1.0),c1=c_(1.18,980,440))),
     ('Cái mặt gỗ',VE('nha_dao_mo',lua_mat,loc='lua',c0=c_(1.0),c1=c_(1.14,960,640))),
     ('Trên nó chẳng',VE('nha_dao_mo',lambda t,u: lua_mat(t,u+.6),loc='lua',c0=c_(1.6,960,600),c1=c_(2.0,960,580))),
     ('Giờ thì ông',CANH('nha_thay_ngay',P('bamay',1240,1010,1.65,dang='quy',bieu='cuoi',liec=-9),P('thay_that',700,1010,1.75,dang='quy',bieu='cuoi',liec=9),sau=lambda t,a,b:mau('ngay',mam(960,1010,1.0)+H.bat_com(t,790,985,.55)+H.bat_com(t+1,1130,985,.55)),c0=c_(1.15,960,720),c1=c_(1.3,960,740))),
    ]
# ================= ĐOẠN 34 =================
def d34():
    def be_mam(x,y): return mam(x,y,.9,ga_luoc(-80,-44,.85)+thit(110,-22,.85))
    def tro_(x=960,y=1000,s=1.9,bieu='nham',**k): return P('tro',x,y,s,bieu=bieu,dang='quy',**k)
    def phan_chieu(go=False):
        def ve(t,u):
            if go: m=f'<g transform="translate(0,6) scale(.62,.52)" opacity="{em((u-.6)/1.4):.2f}">{H.mat_go(t,**matf(day=False,mat=em((u-1.6)/.8)))}</g>'
            else: m=''
            return H.chau(960,640,1.6,nuoc='#3A6A80',m=f'<g transform="translate(0,20) scale(1,.82)" opacity="{1-(em((u-.6)/1.4) if go else 0):.2f}">{ron.mat_nguoi("tro",bieu="buon",chop=0)}</g>'+m+H.gon_(t,0,0,340,3,o=.3))
        return ve
    def go_an(t,u):
        k=(u%.62)/.62; lift=130*abs(math.sin(math.pi*k)) if u<1.86 else 0
        g=H.G(960,820,1.0,el(0,0,600,160,'#6A3E20',10)+el(0,-14,540,128,'#8A5A30',6))+H.bat_com(t,620,780,.8,dua_=False)+H.bat_com(t+1,1330,800,.8,dua_=False)
        for dx in(-24,24):
            g+=ln(f'M{1180+dx*3},{470-lift*.5:.0f} L{960+dx},{780-lift:.0f}',c='#140A04',w=24)+ln(f'M{1180+dx*3},{470-lift*.5:.0f} L{960+dx},{780-lift:.0f}',c='#C89A5A',w=14)
        g+=H.tay(1270,560-lift*.5,1.15,-50,da='#DDB08C',ao='#232842',nam=.7)
        if u<2.3: g+=H.go_vang(t,960,800,u%.62,1,.5)
        return g
    def tro_than(u):
        if u<.01: return ''
        g=p('M-20,700 C360,560 700,620 960,640 C1300,610 1620,560 1940,700 V1100 H-20Z','#3A342E',8)+''.join(el(200+(i*397)%1560,720+(i*173)%300,26,10,'#5A544C',0,'opacity=".8"') for i in range(40))
        g+=''.join(el(120+(i*613)%1700,700+(i*211)%340,7,5,'#E8742A',0,f'opacity="{.3+.5*abs(math.sin(u*2+i))*max(0,1-u/4):.2f}"') for i in range(26))
        return g
    def hoc(t,u,den=1.0):
        o=em((u-.3)/1.0)
        return p('M-20,-20 H1940 V1100 H-20Z','#0A0604',0)+tro_than(u+.02)+''.join(el(x,800,96,46,'#000',0,f'opacity="{o:.2f}"')+el(x,808,14,9,'#E8742A',0,f'opacity="{em((u-1.6)/.6):.2f}"') for x in(830,1090))
    def khan(t,a,b):
        v=em((t-a)/.8); cy=dau_y(1000,1.9,True)
        return mau('som',p(f'M{960-150},{cy-90-200*(1-v)} Q960,{cy-160-200*(1-v)} {960+150},{cy-90-200*(1-v)} L{960+130},{cy+150-200*(1-v)} Q960,{cy+200-200*(1-v)} {960-130},{cy+150-200*(1-v)}Z','#2E3A6A',9)+ln(f'M{960-132},{cy+112-200*(1-v)} Q960,{cy+158-200*(1-v)} {960+132},{cy+112-200*(1-v)}',c='#C02A34',w=16)
                  +H.tay(960-150,cy+240-200*(1-v),.9,24,da='#E8BC94',ao='#24383A',nam=.7)+H.tay(960+150,cy+240-200*(1-v),.9,-24,da='#E8BC94',ao='#24383A',nam=.7,flip=True))
    CAU[34]=[
     ('Tết năm ấy',CANH('duong_ngay',lambda t,a,b:P('phu_sach',960,960+26*(t-a),1.5+.05*(t-a),bieu='cuoi',tt=(30,84),tp=(-30,-84)),sau=lambda t,a,b:mau('som',be_mam(960,790+30*(t-a))),c0=c_(1.05,960,620),c1=c_(1.14,960,660))),
     ('đúng lệ của',VE('nen_chieu',lambda t,u: H.G(960,620,1.0,el(0,0,620,230,'#6A3E20',10)+el(0,-14,560,190,'#8A5A30',6))+ga_luoc(760,580,2.2)+thit(1260,640,2.0),loc='lua',c0=c_(1.0),c1=c_(1.14,960,600))),
     ('Một người lạ',CANH('nha_thay_ngay',P('thay_that',960,1000,1.8,bieu='buon'),sau=lambda t,a,b:mau('ngay',''.join(p(f'M{960+sx*(40+560*em((t-a)/1.0))},0 h{sx*640} V1100 h{-sx*640}Z','#4A2E1A',10) for sx in(-1,1))),c0=c_(1.0,960,540),c1=c_(1.2,960,520))),
     ('Tôi quỳ xuống',CANH('san_ngay',P('thay_that',1220,1000,1.8,bieu='sung',liec=-10),lambda t,a,b:P('phu_sach',700,1010,1.65,dang='quy' if t-a>.4 else 'dung',bieu='nham',nghieng=18*em((t-a-.5)/.6)),sau=lambda t,a,b:mau('som',be_mam(700,1030)) if t-a>.6 else '',c0=c_(1.15,960,660),c1=c_(1.3,940,690))),
     ('Con chào thầy',CM('phu_sach','cuoi',vai='PHU',bg='san_ngay',c0=(1.1,960,520),c1=(1.3,960,500))),
     ('Ba mươi năm',CANH('nha_thay_ngay',P('bamay',1420,990,1.35,dang='quy',bieu='cuoi'),P('thay_that',760,1010,1.9,bieu='khoc'),sau=lambda t,a,b:mau('ngay',H.bat_com(t,1300,1010,.4)+H.bat_com(t+1,1540,1010,.4)),c0=c_(1.05,960,620),c1=c_(1.18,940,640))),
     ('gọi đúng ông',CM('thay_that','khoc',bg='san_ngay',liec=-8,c0=(1.1,960,530),c1=(1.34,960,500))),
     ('Bây giờ tôi',CANH('nha_dao',P('phu_gia',700,1010,1.7,dang='quy',bieu='cuoi',liec=9),P('tro',1260,1020,1.55,dang='quy',bieu='nham',liec=-9),sau=lambda t,a,b:mau('lua',H.lua_to(t,980,1070,.75)),c0=c_(1.0,960,560),c1=c_(1.16,960,640))),
     ('Trò nào đến',CANH('nha_dao',P('phu_gia',640,1010,1.7,dang='quy',bieu='cuoi',tp=(-88,0),liec=9),P('tro',1340,1020,1.55,dang='quy',bieu='so',tt=(88,0),liec=-9),sau=lambda t,a,b:mau('lua',H.chau(990,860+10*math.sin(t*2),.5,nuoc='#3A6A80')),c0=c_(1.2,990,720),c1=c_(1.34,990,740))),
     ('Tôi bảo nó',VE('sau_ngay',phan_chieu(),loc='som',c0=c_(1.05,960,620),c1=c_(1.4,960,610))),
     ('và nhớ lấy',CM('tro','buon',bg='sau_ngay',c0=(1.2,960,520),c1=(1.45,960,510))),
     ('Còn tôi',CM('phu_gia','cuoi',bg='nha_dao_mo',c0=(1.05,960,540),c1=(1.16,960,520))),
     ('vẫn gõ đũa',VE('nha_dao_mo',go_an,loc='lua',c0=c_(1.05,960,640),c1=c_(1.2,960,700))),
     ('Để mẹ khỏi',CM('me_dem','cuoi',bg='nha_dao_mo',ky=True,sau=lambda t,a,b:den_dan(t-a,1.2,1.0),c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Sáng nay đứa',CANH('sau_ngay',lambda t,a,b:P('tro',960,1000,1.9,dang='quy',bieu='nham' if t-a<1.6 else 'sung',nghieng=16*(1-em((t-a-1.6)/.15))),sau=lambda t,a,b:mau('som',H.chau(960,1010,.75,nuoc='#3A6A80')),c0=c_(1.0,960,600),c1=c_(1.2,960,640))),
     ('Nó nhìn xuống',VE('sau_ngay',phan_chieu(True),loc='som',c0=c_(1.05,960,620),c1=c_(1.5,960,640))),
     ('Rồi nó khoắng',VE('sau_ngay',lambda t,u: H.chau(960,720,1.6,nuoc='#3A6A80',m=H.gon_(t,0,0,300,4,o=.9),duc=em(u/1.2))+H.tay(960+230*math.sin(u*11),520+70*math.cos(u*11),1.05,172,da='#E8BC94',ao='#24383A',nam=.1),loc='som',c0=c_(1.0),c1=c_(1.16,960,660),rung=.25)),
     ('lấy khăn che',CANH('sau_ngay',tro_(),sau=khan,c0=c_(1.05,960,580),c1=c_(1.25,960,540))),
     ('Mà cái mặt',VE('toi',lambda t,u: hoc(t,0),loc='',c0=c_(1.0),c1=c_(1.14,960,760))),
     ('chính tay thầy',VE('nha_dao_mo',lambda t,u: H.lua_to(t,960,1040,1.8*(1-.8*em(u/1.8)))+mat_tron(960,660,.8),loc='lua',ky=True,c0=c_(1.0),c1=c_(1.14,960,660))),
     ('đã đốt từ',VE('toi',hoc,loc='',c0=c_(1.14,960,760),c1=c_(1.7,960,790))),
    ]
for f in(d27,d28,d29,d30,d31,d32,d33,d34): f()
