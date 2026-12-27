"""Đoạn 8–17."""
from goc_tap import *
from canh_cau import gian,mat_can,MX,MY,MS,_thia_dut,M_

def L(bg,ve): return lambda t,a,b: mau(anh_sang(bg),ve(t,t-a))
def dinh_day(x,y,s=1.7,n=2.0,t=0): return H.day_vai(t,x,y,n) if n>0 else H.dinh_(x,y,s)
def soi(t,n='phu_sach',bieu='thuong',o=.82,s=1.0,x=0,y=20,liec=0):
    """bóng mặt dưới nước (toạ độ trong chậu)"""
    return f'<g transform="translate({x+5*math.sin(t*2.1):.1f},{y+4*math.sin(t*1.6):.1f}) scale({s},{s*.82})" opacity="{o}">{ron.mat_nguoi(n,bieu=bieu,liec=liec,chop=0)}</g>'+el(x,y,330*s,170*s,'#3A6A8A',0,'opacity=".22"')
def soi_go(t,o=.9,s=.66,y=10,**k):
    kk=dict(toc=0,day=False,ruoi=False); kk.update(k)
    return f'<g transform="translate({5*math.sin(t*2.1):.1f},{y+4*math.sin(t*1.6):.1f}) scale({s},{s*.84})" opacity="{o}">{H.mat_go(t,**kk)}</g>'
def deo(x,y,s,**k):   # mặt nạ úp trên mặt người (vẽ rời để thấy rõ là đồ vật)
    kk=dict(toc=0,ruoi=False); kk.update(k)
    return lambda t,a,b: mau('lua',H.mat_o(t,x,y,s,**kk))
def mat_vach(c0,c1,bg='vach',y=520,s=1.45,**k):
    kk=dict(toc=0); kk.update(k)
    return MAT(bg=bg,c0=c0,c1=c1,y=y,s=s,**kk)
def noi_mat(v,k=1.0): return lambda u: 0

# ================= ĐOẠN 8 =================
def d8():
    def den_ngoi(c0,c1):
        return CANH('nha_thay_mo',P('phu_sach',760,1000,1.6,dang='quy',bieu='buon',liec=9),
            sau=lambda t,a,b:mau('lua',H.den_bat(t,1080,1010,1.3)),c0=c0,c1=c1)
    def bong(t,u):
        k=.75+1.15*em(u/1.9)
        bg_=f'<g transform="translate({1100+30*math.sin(t*6):.0f},{430}) scale({k*1.25})" opacity=".86" filter="url(#r_mo9)"><path d="{H.MAT_D}" fill="#050202"/>'+''.join(el(x,-48,44,30,'#7A3A14',0) for x in(-70,70))+'</g>'
        nho=f'<g transform="translate(420,840) scale(.34)" opacity=".8" filter="url(#r_mo3)">{el(0,0,180,220,"#050202",0)}{p("M-260,500 C-250,180 250,180 260,500Z","#050202",0)}</g>'
        return bg_+nho+H.den_bat(t,400,1060,1.2,yeu=.7)+quang_(t,400,880,600,460,.3)
    def giuong(t,u):
        return (p('M560,560 H1640 V640 H560Z','#4A2E1A',10)+p('M590,640 h44 v330 h-44Z M1566,640 h44 v330 h-44Z','#3A2414',8)+p('M560,520 Q1100,470 1640,520 V570 H560Z','#3A2430',9)
                +H.cho(t,1960-1000*em(u/1.3),960,1.35,'rut',flip=True))
    def go_day(t,u):
        n=2*(1-em(u/1.4)); s=H.mat_o(t,960,640,1.0,toc=0,ruoi=False,day=False)+H.day_vai(t,960,210,n)+ln(f'M{910-200*(1-n/2):.0f},{300} Q{930:.0f},250 960,212',c='#2A2E55',w=20)
        return s+H.tay(640+60*math.sin(u*5),520,1.05,48,nam=.6)+''.join(el(930+90*math.sin(i*2.1),220+(u*90+i*37)%260,5,5,'#C8B898',0,'opacity=".7"') for i in range(18))
    def ap_mat(t,u):
        v=em(u/1.2); return mau('lua',H.mat_o(t,975,1300-715*v,1.1,toc=0,ruoi=False,day=False))+H.tay(600,1520-620*v,1.0,30,nam=.55)+H.tay(1350,1520-620*v,1.0,-30,nam=.55,flip=True)
    def nhom(t,u,dung=False,quay=None,nhinda=False):
        s=''
        ds=((380,940,.95),(690,830,.72),(1230,830,.72),(1540,940,.95),(960,790,.62))
        for i,(x,y,k) in enumerate(ds):
            if dung:
                v=em((u-.12*i)/1.0); s+=H.nguoi_mo(t,x,y+90+230*(1-v)*k,k*1.45,o=.8,pha=i)
            else: s+=H.nguoi_ngoi_mo(t,x,y,k*1.15,o=.62,pha=i)
        return quang_(t,960,940,420,200,.5,'#8AA0B8')+H.lua_to(t,960,990,.6)+s
    def pov(ve,o=1.0,bg='nha_thay_mo'):
        return VE(bg,lambda t,u: f'<g transform="translate(-190,-300) scale(1.2)">{ve(t,u)}</g>'+H.lo_mat(t,o,8),c0=c_(1.0),c1=c_(1.07),loc='')
    def quay_dau(t,u):
        v=em((u-.3)/.9)
        return nhom(t,u)+H.nguoi_ngoi_mo(t,960-20*v,1020,1.9,o=.9)+el(960-90+70*v,1020-505,26,34,'#FFFFFF',0,f'opacity="{.55*v:.2f}" filter="url(#r_mo9)"')
    def mat_tron(t,u):
        return H.nguoi_mo(t,581,1464,2.0,o=.94)+H.nguoi_mo(t,1352,1464,2.0,o=.94,pha=2)
    def tay_xam(k):
        def ve(t,u):
            v=em(u/1.4)
            return nhom(t,u,dung=True)+H.tay(1500-500*v*k,1360-560*v*k,1.2+1.0*v*k,-36+10*math.sin(t*5),da='#AEB8C0',ao='#5A6474',vien='#5A6474',nam=.15+.2*math.sin(t*7))
        return ve
    deo_ = dict(sau=deo(975,585,1.06,mo=0))
    CAU[8]=[
     ('Hai hôm sau',CANH('duong_ngay',lambda t,a,b:P('thay',930+30*(t-a),1040-34*(t-a),1.6-.11*(t-a),lung=True),sau=lambda t,a,b:mau('ngay',H.G(930+30*(t-a)+60,760-10*(t-a),1.0-.07*(t-a),p('M-40,-90 Q60,-110 76,0 Q70,90 -30,84Z','#2A2E55',8))),c0=c_(1.05,960,620),c1=c_(1.15,1000,640))),
     ('dặn tôi giữ',VE('nha_thay',lambda t,u: ban_tho(960,640,1.8)+H.den_bat(t,720,900,1.4)+H.tay(560+100*em(u/1.0),1000-60*em(u/1.0),1.0,50,nam=.5),loc='lua',c0=c_(1.05),c1=c_(1.2,900,650))),
     ('Đến đầu dốc',CANH('duong_ngay',P('thay',960,1040,1.55,bieu='buon',liec=-8),c0=c_(1.3,960,720),c1=c_(1.55,960,690))),
     ('nhìn cái vách',VE('sau_chieu',lambda t,u:'',c0=c_(1.3,500,520),c1=c_(1.9,300,450))),
     ('Đèn đừng',CM('thay','buon',vai='THAY',bg='san_ngay',liec=-4,c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Đinh đừng động',VE('nha_thay',lambda t,u: H.mat_o(t,700,640,.95,toc=0,ruoi=False)+H.dinh_(1360,360,2.6),loc='lua',c0=c_(1.0),c1=c_(1.5,1240,420))),
     ('Con nghe',CM('thay','gian',vai='THAY',bg='san_ngay',liec=-3,c0=(1.3,960,500),c1=(1.45,960,490))),
     ('Đêm ấy',den_ngoi(c_(1.1,900,700),c_(1.25,900,710))),
     ('Cái mặt trên',mat_vach(c_(1.0),c_(1.35,960,480),mat=0,loc='lua',ruoi=False)),
     ('Đèn lay',VE('vach',bong,loc='',c0=c_(1.0),c1=c_(1.08,1000,500))),
     ('to hơn cả',VE('vach',bong,loc='',c0=c_(1.3,1000,430),c1=c_(1.55,1000,390),rung=.3)),
     ('Con Vện không',CANH('nha_thay_mo',sau=lambda t,a,b:mau('lua',H.cho(t,960-60*em((t-a)/1.2),990,1.6,'rut',tai=1)),c0=c_(1.2,900,760),c1=c_(1.4,880,780))),
     ('chui xuống gầm',VE('nha_thay_mo',giuong,c0=c_(1.0),c1=c_(1.12,1000,700))),
     ('Thầy bảo con',CM('phu_sach','gian',vai='PHU',bg='nha_thay_mo',liec=10,c0=(1.1,960,520),c1=(1.22,960,500))),
     ('Để con xem',CANH('nha_thay',P('phu_sach',760,1000,1.7,bieu='gian',tp=(-120,-20),liec=10),sau=lambda t,a,b:mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False)),c0=c_(1.25,940,600),c1=c_(1.45,1000,520))),
     ('Tôi gỡ nó',VE('vach',go_day,loc='lua',c0=c_(1.05),c1=c_(1.2,960,400))),
     ('Nhẹ hơn',VE('toi',lambda t,u: H.mat_o(t,960,500+14*math.sin(u*2.4),1.0,toc=0,ruoi=False,day=False)+H.tay(720,1080,1.15,40,nam=.3)+H.tay(1200,1080,1.15,-40,nam=.3,flip=True)+quang_(t,400,900,600,500,.25),loc='lua',c0=c_(1.0),c1=c_(1.1))),
     ('Mặt trong',VE('toi',lambda t,u: H.mat_trong(960,540,1.5)+quang_(t,500,900,600,520,.3),loc='',c0=c_(1.0),c1=c_(1.14,960,540))),
     ('Đã có người',VE('toi',lambda t,u: H.mat_trong(960,540,1.5)+H.tay(1500-250*em(u/1.2),1080-200*em(u/1.2),1.0,-52,nam=.35),loc='',c0=c_(1.7,900,480),c1=c_(2.0,1000,620))),
     ('Tôi úp',CM('phu_sach','nham',bg='nha_thay_mo',sau=lambda t,a,b:ap_mat(t,t-a),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('Qua hai lỗ',pov(nhom)),
     ('Chẳng ai có',VE('nha_thay_mo',lambda t,u: f'<g transform="translate(-190,-300) scale(1.2)">{nhom(t,u)}</g>'+H.lo_mat(t,1.0,8),c0=c_(1.35,620,520),c1=c_(1.5,1300,520),loc='')),
     ('Gỗ ấm',CM('phu_sach','nham',bg='nha_thay_mo',sau=lambda t,a,b:mau('lua',H.mat_o(t,975,585,1.08,toc=0,ruoi=False,day=False))+H.tay(560,1180,1.0,36,nam=.5)+H.tay(1390,1180,1.0,-36,nam=.5,flip=True),c0=(1.02,960,540),c1=(1.12,960,540))),
     ('vừa khít',CM('phu_sach','nham',bg='nha_thay_mo',sau=lambda t,a,b:mau('lua',H.mat_o(t,975+46*(1-em((t-a)/.8)),585,1.08,toc=0,ruoi=False,day=False)),c0=(2.2,1130,590),c1=(2.7,1140,590))),
     ('Một người trong',pov(quay_dau)),
     ('Rồi tất cả',pov(lambda t,u:nhom(t,u,dung=True))),
     ('Mặt họ',pov(mat_tron)),
     ('Cho xin cái mũi',pov(tay_xam(.75))),
     ('Cho xin cái miệng',pov(lambda t,u:tay_xam(.75)(t,u+1.4),bg='nha_thay_mo')),
    ]
# ================= ĐOẠN 9 =================
def d9():
    def giat(t,u):
        v=em((u-.25)/.45); return mau('lua',H.mat_o(t,975+620*v,590-60*v,1.08,toc=0,ruoi=False,day=False))+H.tay(620+600*v,1150-200*v,1.0,34,nam=.6)+H.tay(1340+600*v,1150-200*v,1.0,-34,nam=.6,flip=True)
    def chau_(m,c0,c1,sau=None):
        return VE('san_dem',lambda t,u: H.chau(960,640,1.6,nuoc='#24384A',m=m(t,u)+H.gon_(t,0,0,340,2,o=.3))+(sau(t,u) if sau else ''),loc='dem',c0=c0,c1=c1)
    def cuoi_cham(t,u): return soi(t,bieu='cuoi' if u>1.25 else 'thuong')
    def chay_cuoi(t,a,b):
        u=t-a; return P('phu_sach',960,1000,1.7,bieu='cuoi')
    CAU[9]=[
     ('Tôi hoảng',CM('phu_sach','so',bg='nha_thay_mo',run=4,sau=lambda t,a,b:giat(t,t-a),c0=(1.0,960,540),c1=(1.08,960,540))),
     ('Nó rời ra',CANH('nha_thay',P('phu_sach',760,1080,1.7,dang='quy',bieu='sung',nghieng=-16,tt=(60,30),tp=(-60,-30)),sau=lambda t,a,b:mau('lua',H.mat_o(t,1320,900,.5,toc=0,ruoi=False,day=False)),c0=c_(1.25,1000,780),c1=c_(1.35,1020,790))),
     ('Tôi chạy ra',CANH('san_dem',lambda t,a,b:P('phu_sach',420+240*(t-a),1000,1.6,bieu='so',nghieng=10,liec=8),sau=lambda t,a,b:mau('dem',H.chau(1400,960,.5,nuoc='#24384A')),c0=c_(1.15,900,720),c1=c_(1.3,1050,740))),
     ('Vẫn mặt tôi',chau_(lambda t,u:soi(t),c_(1.05,960,620),c_(1.3,960,640))),
     ('Tôi cười một',chau_(lambda t,u:soi(t,bieu='cuoi'),c_(1.35,960,660),c_(1.45,960,660))),
     ('Chỉ có một',CM('phu_sach','cuoi',bg='san_dem',loc='dem',c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Mặt trong nước',chau_(cuoi_cham,c_(1.35,960,660),c_(1.6,960,660))),
     ('Tôi đứng dậy',CANH('san_dem',lambda t,a,b:P('phu_sach',760-130*(t-a),1000,1.6,lung=True),sau=lambda t,a,b:mau('dem',H.chau(1100,960,.62,nuoc='#24384A',m=soi(t,bieu='cuoi',s=.9))),c0=c_(1.15,900,760),c1=c_(1.25,880,780))),
     ('Cái mặt dưới',chau_(lambda t,u:soi(t,bieu='cuoi',liec=10*em(u/1.0)),c_(1.2,960,650),c_(1.4,960,650))),
     ('Nó nằm lại',chau_(lambda t,u:soi(t,bieu='cuoi',liec=-10*em(u/.9)),c_(1.9,960,560),c_(2.3,960,560))),
     ('Tôi treo vội',VE('vach',lambda t,u: H.dinh_(1200,260,1.6)+H.mat_o(t,1600-400*em(u/.8),900-300*em(u/.8),.95,toc=0,ruoi=False)+H.dinh_(720,260,1.6)+H.tay(1760-400*em(u/.8),1140-300*em(u/.8),1.0,-38,nam=.5),loc='lua',c0=c_(1.0),c1=c_(1.08),rung=.3)),
     ('Vội đến mức',VE('vach',lambda t,u: H.dinh_(720,260,2.0)+H.mat_o(t,1200,600,.95,toc=0,ruoi=False),loc='lua',c0=c_(1.0),c1=c_(1.2,960,460))),
     ('Sợi dây tự',VE('vach',lambda t,u: H.mat_o(t,960+9*math.sin(u*9)*math.exp(-u*.7),640,1.0,toc=0,ruoi=False,day=False)+ln('M830,450 Q900,320 960,225 Q1020,320 1090,450',c='#2A2E55',w=18)+H.day_vai(t,960,210,min(2,u*1.1)),loc='lua',c0=c_(1.3,960,360),c1=c_(1.6,960,300))),
     ('Tôi không quấn',CM('phu_sach','so',bg='nha_thay_mo',liec=4,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Con Vện không',CANH('nha_thay',sau=lambda t,a,b:mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False))+mau('lua',H.cho(t,960,985,1.35,'ngoi')),c0=c_(1.35,1000,680),c1=c_(1.45,1020,660))),
     ('và ngoáy đuôi',CANH('nha_thay',sau=lambda t,a,b:mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False,mat=.35*em((t-a)/1.0),liec=-.4))+mau('lua',H.cho(t,860,985,1.5,'dung',vay=1)),c0=c_(1.25,940,700),c1=c_(1.4,980,660))),
    ]
# ================= ĐOẠN 10 =================
def d10():
    bep=lambda *ds,**kw: CANH('nha_dao',*ds,**kw)
    def thot(t,a,b):
        u=t-a; y=880-46*abs(math.sin(u*9))
        return mau('lua',p('M560,940 H1100 L1140,1000 H520Z','#7A5A30',8)+''.join(el(640+i*60,920+12*(i%2),34,14,'#4E6A34',4,f'transform="rotate({i*40} {640+i*60} 920)"') for i in range(7))+ln(f'M1100,{y} l200,-40',c='#1A120A',w=30))
    cam_sang=lambda x,y,s: (lambda t,a,b: mau('lua',H.sang(x,y+4*math.sin(t*11),s,-8)))
    def go_dau(t,u):
        d=rung_lac(u,.55,10)
        return H.go_vang(t,1000,330,u-.5,2,.3)
    def tran(t,a,b):
        u=t-a; v=em(u/.5)-.6*em((u-.62)/.3)
        return mau('lua',H.tay(1600-520*v,720-330*v,1.05,-52,da='#E6C4A8',ao='#1C1F38',nam=.72))+go_dau(t,u)
    def thot_go(t,u):
        return el(960,600,620,330,'#6A4424',12)+''.join(f'<ellipse cx="960" cy="600" rx="{560-k*80}" ry="{290-k*42}" fill="none" stroke="#43260F" stroke-width="6"/>' for k in range(6))+H.tay(1280-250*abs(math.sin(u*4.5)),420+90*abs(math.sin(u*4.5)),1.1,-60,da='#E6C4A8',ao='#1C1F38',nam=.75)+H.go_vang(t,930,560,(u%.7),2,.2)
    CAU[10]=[
     ('Sáng ra',bep(P('me',760,1000,1.6,dang='quy',bieu='thuong',tp=(-30,-60),liec=8),P('phu',1380,1000,1.6,bieu='cuoi',tp=(-20,-10),liec=-9),sau=thot,c0=c_(1.15,1000,740),c1=c_(1.25,1020,730))),
     ('Ai đấy',CM('me','sung',vai='ME',bg='nha_dao_mo',liec=11,c0=(1.05,960,540),c1=(1.2,960,520))),
     ('Con đây mà',CM('phu','cuoi',vai='PHU',bg='nha_dao_mo',sau=lambda t,a,b:mau('lua',H.tay(1260,1100-90*em((t-a)/.5),1.0,-70,da='#B98F68',ao='#232842',vien='#7E2028',nam=.45)),c0=(1.02,960,540),c1=(1.1,960,540))),
     ('Mẹ nghe giọng',bep(lambda t,a,b:P('me',760-150*em((t-a-.6)/.6),1000,1.65,bieu='so',liec=9,tt=(-60,-100),tp=(-20,-60),nghieng=-6*em((t-a-.6)/.6)),P('phu',1260,1000,1.65,bieu='buon',liec=-9),c0=c_(1.15,900,700),c1=c_(1.22,860,700))),
     ('Mẹ cầm cái sàng',CANH('nha_dao',P('me',960,1060,2.1,bieu='so',liec=8,tt=(-70,-110),tp=(70,110)),sau=cam_sang(960,800,1.45),c0=c_(1.0,960,560),c1=c_(1.15,960,600))),
     ('như che một',CM('me','so',bg='nha_dao_mo',liec=10,sau=lambda t,a,b:mau('lua',H.sang(960,1190,1.9)),c0=(1.1,960,520),c1=(1.25,960,490))),
     ('Sao con đeo',CM('me','so',vai='ME',bg='nha_dao_mo',liec=8,run=2,c0=(1.1,960,520),c1=(1.2,960,510))),
     ('cái mặt gỗ',CM('phu_sach','sung',bg='nha_dao_mo',sau=lambda t,a,b:mau('lua',H.mat_o(t,975,590,1.08,toc=0,ruoi=False,day=False)),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('Tôi sờ mặt',CM('phu_sach','so',bg='nha_dao_mo',liec=-4,sau=lambda t,a,b:mau('lua',H.tay(1300+20*math.sin(t*4),960-80*em((t-a)/.7),1.0,-46,nam=.25)),c0=(1.02,960,540),c1=(1.12,980,540))),
     ('Râu vẫn',CM('phu_sach','thuong',bg='nha_dao_mo',sau=lambda t,a,b:''.join(f'<circle cx="{900+(i*37)%150}" cy="{725+(i*13)%50}" r="3.4" fill="#4A362C"/>' for i in range(46))+mau('lua',H.tay(1180+40*math.sin(t*5),1150,1.0,-52,nam=.35)),c0=(1.9,960,700),c1=(2.2,960,720))),
     ('Mẹ đưa tay',bep(P('phu',1060,1040,2.1,bieu='sung',liec=-6),sau=tran,c0=c_(1.1,1050,480),c1=c_(1.2,1060,450))),
     ('Nghe cốc',VE('nen_chieu',thot_go,c0=c_(1.0),c1=c_(1.14,960,590))),
     ('Con Vện chạy',CANH('nha_dao',P('phu',1330,1000,1.6,bieu='sung',liec=-9),sau=lambda t,a,b:mau('lua',H.cho(t,240+330*em((t-a)/.8),990,1.4,'dung',sua=.35,tai=1)),c0=c_(1.2,900,760),c1=c_(1.3,880,760))),
     ('gầm vào chính',VE('nha_dao_mo',lambda t,u: H.cho(t,800,1420,3.0,'dung',sua=.5+.2*math.sin(u*17),tai=1),loc='lua',c0=c_(1.0),c1=c_(1.14,1150,560),rung=.4)),
    ]
# ================= ĐOẠN 11 =================
def d11():
    ganh=lambda x,y: (lambda t,a,b: mau('ngay',H.gui_cui(x,y,.9)))
    def nem(t,a,b):
        u=t-a; return mau('ngay',H.dat_roi(t,520,720,1300,700,1.0)+H.dat_roi(t,700,700,1360,860,1.3,.4)+H.dat_roi(t,420,760,1280,560,1.15,.7))
    def mang(m):
        return lambda t,u: p('M-20,760 H1940 V1100 H-20Z','#4A3A22',9)+H.chau(960,700,1.55,nuoc='#46606E',m=m(t,u))
    def vo_nuoc(t,u):
        d=abs(math.sin(u*5.5))
        return mang(lambda t,u:H.gon_(t,0,0,360,4,o=.8,cy_=.7))(t,u)+H.nuoc_ban(t,960,640,420,(u*1.6)%1)+H.tay(640,900-330*d,1.2,26,nam=.35)+H.tay(1290,900-330*d,1.2,-26,nam=.35,flip=True)
    khan=lambda u,x=975,y=640,s=1.0: H.G(x,y+420*(1-u),s,p('M-280,-60 Q0,-130 280,-60 L240,280 Q0,340 -240,280Z','#5A5E78',10)+''.join(ln(f'M{a},-70 q{a*.1:.0f},180 {a*.05:.0f},340',c='#3E425A',w=8) for a in(-190,-80,60,170)))
    CAU[11]=[
     ('Tôi ra đường',CANH('duong_ngay',P('nam1',430,1000,1.45,bieu='sung',liec=10),P('nu2',1520,1000,1.45,flip=True,bieu='so'),lambda t,a,b:P('phu',960,940+40*(t-a),1.45+.08*(t-a),bieu='buon'),sau=ganh(430,760),c0=c_(1.05,960,620),c1=c_(1.14,960,660))),
     ('dạt cả sang',CANH('duong_ngay',lambda t,a,b:P('nam1',600-190*em((t-a)/.9),1000,1.5,bieu='so',liec=10,nghieng=-10),lambda t,a,b:P('nu2',1340+200*em((t-a)/.9),1000,1.5,flip=True,bieu='so',nghieng=10),P('phu',960,1040,1.9,bieu='buon'),c0=c_(1.1,960,660),c1=c_(1.16,960,660))),
     ('Thằng Phú',CM('lang','gian',vai='LANG',bg='duong_ngay',liec=8,c0=(1.02,960,540),c1=(1.14,960,520))),
     ('Ai cho mày',CANH('duong_ngay',P('lang',640,1000,1.7,bieu='gian',vai='LANG',tp=(-92,0),liec=8),P('phu',1330,1000,1.6,bieu='buon',liec=-9),c0=c_(1.15,960,660),c1=c_(1.25,940,660))),
     ('Đứa bạn gái',CANH('duong_ngay',lambda t,a,b:P('co',700-90*(t-a),1000-12*(t-a),1.55,bieu='buon',flip=True,nghieng=-8),lambda t,a,b:P('tre2',900-90*(t-a),1010-12*(t-a),1.2,bieu='so',liec=8),P('phu',1500,1000,1.5,bieu='buon',liec=-9),c0=c_(1.15,900,720),c1=c_(1.25,800,720))),
     ('Mấy đứa trẻ',CANH('duong_ngay',P('tre1',420,1000,1.3,bieu='cuoi',tp=(-140,-20),liec=8),P('tre2',650,1000,1.25,bieu='so',liec=8),P('phu',1420,1000,1.6,bieu='buon',tt=(150,30),nghieng=10),sau=nem,c0=c_(1.05,960,680),c1=c_(1.12,960,690))),
     ('Không đứa nào',CANH('duong_ngay',lambda t,a,b:P('tre1',520-260*(t-a),1000-20*(t-a),1.25,lung=True),lambda t,a,b:P('tre2',760-240*(t-a),980-18*(t-a),1.15,lung=True),P('phu',1500,1010,1.6,bieu='buon',liec=-10),c0=c_(1.1,900,700),c1=c_(1.2,1000,700))),
     ('Tôi vỗ nước',VE('duong_ngay',vo_nuoc,loc='ngay',c0=c_(1.0),c1=c_(1.1,960,600),rung=.35)),
     ('kỳ cọ',CM('phu_sach','khoc',bg='duong_ngay',run=4,sau=lambda t,a,b:mau('ngay',H.tay(600+50*math.sin(t*16),1060+40*math.cos(t*16),1.05,34,nam=.3)+H.tay(1340-50*math.sin(t*16),1060-40*math.cos(t*16),1.05,-34,nam=.3,flip=True)),c0=(1.02,960,540),c1=(1.14,960,540))),
     ('Nước lặng',VE('duong_ngay',mang(lambda t,u:H.gon_(t,0,0,360,3,o=.8*(1-em(u/1.2)))+soi_go(t,o=.92*em((u-.8)/.9))),loc='lanh',c0=c_(1.0),c1=c_(1.6,960,700))),
     ('Ngón tay tôi',CM('phu_sach','so',bg='duong_ngay',run=2,sau=lambda t,a,b:mau('ngay',H.tay(640,1130-60*em((t-a)/.5),1.1,30,nam=.3)+H.tay(1310,1130-60*em((t-a)/.5),1.1,-30,nam=.3,flip=True)),c0=(1.15,960,540),c1=(1.3,960,540))),
     ('Mắt tôi thấy',VE('duong_ngay',mang(lambda t,u:soi_go(t,s=.66)),loc='lanh',c0=c_(2.0,960,660),c1=c_(2.3,960,660))),
     ('Tôi lấy khăn',CM('phu_sach','so',bg='duong_ngay',liec=9,sau=lambda t,a,b:mau('ngay',khan(em((t-a)/.8))),c0=(1.0,960,540),c1=(1.1,960,540))),
     ('Rồi tôi chợt',CM('thay','sung',bg='sau_chieu',ky=True,sau=lambda t,a,b:mau('chieu',khan(1,960,640)),c0=(1.05,960,540),c1=(1.2,960,500))),
    ]
# ================= ĐOẠN 12 =================
def d12():
    def mep(c0,c1,**k): return mat_vach(c0,c1,loc='lua',**k)
    M=dict(mo=0,day=True)
    def cham(t,u):   # chấm đen nhích dần
        return H.mat_o(t,960,520,1.45,toc=0,ruoi=-52+52*em((u-.3)/1.4)+4*math.sin(u*14)*(u<1.7))
    CAU[12]=[
     ('Tôi chạy sang',CANH('san_ngay',lambda t,a,b:P('phu_sach',560+230*em((t-a)/1.0),1000,1.7,bieu='so',nghieng=10,tp=(-70,-20),liec=8),c0=c_(1.2,800,700),c1=c_(1.4,840,690))),
     ('Cái mặt vẫn',CANH('nha_thay_ngay',sau=lambda t,a,b:mau('am',H.mat_o(t,1500,400,.46,toc=0,ruoi=False)),c0=c_(1.0),c1=c_(1.6,1400,420))),
     ('Trên cái đinh',VE('vach',lambda t,u: H.dinh_(700,300,2.2)+H.mat_o(t,1250,600,.95,toc=0,ruoi=False),loc='lua',c0=c_(1.0),c1=c_(1.2,900,480))),
     ('Mép trái',mep(c_(1.8,1040,640),c_(2.6,1090,690),ruoi=True)),
     ('Hôm qua chưa',mep(c_(3.2,1085,695),c_(3.8,1090,697),ruoi=True)),
     ('Chấm đen nhích',VE('vach',cham,loc='lua',c0=c_(3.0,1060,695),c1=c_(3.3,1070,695))),
     ('Tôi sờ mép',CM('phu_khong_ruoi','so',bg='nha_thay_mo',sau=lambda t,a,b:mau('lua',H.tay(1190-20*math.sin(t*5),1060-130*em((t-a)/.8),.95,-44,nam=.55)),c0=(1.15,980,560),c1=(1.4,990,600))),
     ('Nốt ruồi của',CM('phu_khong_ruoi','sung',bg='nha_thay_mo',liec=-6,c0=(2.1,990,690),c1=(2.4,990,700))),
     ('Cái miệng gỗ',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=0,cuoi=.55*em((u-.2)/1.0),mat=0),loc='lua',c0=c_(1.7,960,660),c1=c_(2.1,960,680))),
     ('giống hệt cách',CM('phu_sach','cuoi',bg='nha_dao_mo',ky=True,c0=(1.6,960,640),c1=(1.9,960,660))),
     ('Tôi lùi lại',CANH('nha_thay',lambda t,a,b:P('phu_sach',900-360*em((t-a)/1.0),1000,1.6,bieu='sung',liec=9,nghieng=-8),sau=lambda t,a,b:mau('lua',H.mat_o(t,1140,400,.46,toc=0,cuoi=.55)),c0=c_(1.15,800,720),c1=c_(1.3,700,760),rung=.3)),
     ('Trong rương',VE('nha_thay_mo',lambda t,u: H.ruong_dong(t,960,740,1.5,rung=7*(u%.5<.14)*(u<1.6))+H.go_vang(t,960,640,u-.1,3,.5),loc='lua',c0=c_(1.0,960,620),c1=c_(1.2,960,700))),
    ]
# ================= ĐOẠN 13 =================
def d13():
    nam=lambda **kw: CANH('nha_thay_mo',sau=lambda t,a,b:mau('dem',nguoi_nam(t,'phu_sach',620,800,1.3,bieu='sung',liec=9,dap=1,ao='#2E2A40')),**kw)
    def toc_moc(t,u,a=.1,b=1.0,y=330):
        return H.mat_o(t,960,500,1.0,toc=.02,ruoi=True)+H.toc_bo(t,a+(b-a)*em(u/2.6),960,320,30,700)
    def nam_toc(t,u):
        return H.tay(960,760-40*em(u/.8),1.7,4,nam=.28)+H.toc_chum(960,330-30*em(u/.8),1.5)
    def thuc(mo_):
        def f(t,a,b):
            u=t-a
            return P('phu_sach',900,1000,1.7,dang='quy',bieu='nham' if mo_(u) else 'so',tt=(-34,-80),tp=(34,80),nghieng=10*em(u/1.4))
        return CANH('nha_thay_mo',f,sau=lambda t,a,b:mau('lua',ln('M920,1010 L1010,420',c='#140D08',w=30)+ln('M920,1010 L1010,420',c='#8A5A2A',w=18)+el(1012,410,36,36,'#8E2430',7)+H.den_bat(t,1300,1010,1.0,yeu=.3)),c0=c_(1.2,940,740),c1=c_(1.35,940,720))
    def mat_noi(c0,c1,mat_=lambda u:0.0,v='MAT'):
        def ve(t,u): return quang_(t,400,900,520,420,.18)+H.mat_o(t,960,520,1.45,toc=.6,mo=min(1,1.5*am(v,t)),mat=mat_(u))
        return VE('vach',ve,c0,c1,loc='lanh')
    CAU[13]=[
     ('Đêm ấy',nam(c0=c_(1.05,900,700),c1=c_(1.15,850,720))),
     ('Tôi nằm lại',nam(c0=c_(1.9,660,790),c1=c_(2.2,660,800))),
     ('Đèn leo lét',VE('nha_thay_mo',lambda t,u: H.den_bat(t,960,900,2.4,yeu=.75),loc='lua',c0=c_(1.0),c1=c_(1.12,960,620))),
     ('Cái mặt treo',VE('vach',lambda t,u: H.mat_o(t,960,540,.95,toc=0)+quang_(t,500,900,500,400,.16),loc='lanh',c0=c_(1.0),c1=c_(1.14,960,520))),
     ('Nửa đêm',VE('vach',lambda t,u: toc_moc(t,u,0,.55),loc='lanh',c0=c_(1.0),c1=c_(1.08,960,560))),
     ('Từng sợi đen',VE('vach',lambda t,u: toc_moc(t,u,.55,1.0),loc='lanh',c0=c_(1.6,900,760),c1=c_(1.8,900,820))),
     ('Tôi đưa tay lên',CM('phu_sach','so',bg='nha_thay_mo',sau=lambda t,a,b:mau('dem',H.tay(1300-80*em((t-a)/.9),640-240*em((t-a)/.9),1.0,-42,nam=.45)),c0=(1.0,960,540),c1=(1.1,980,500))),
     ('Một nắm tóc',VE('toi',lambda t,u: quang_(t,520,860,760,560,.55)+nam_toc(t,u),loc='dem',c0=c_(1.0),c1=c_(1.16,960,520))),
     ('Tôi thức canh',thuc(lambda u:u>1.5)),
     ('bụng thì đói',VE('nen_chieu',lambda t,u: H.bat_com(t,960,640,2.2,com=0,dua_=True),loc='dem',c0=c_(1.0),c1=c_(1.15,960,620))),
     ('nhưng không dám',CM('phu_sach','so',bg='nha_thay_mo',loc='dem',run=3,c0=(1.5,960,500),c1=(1.65,960,500))),
     ('Gần sáng',CANH('nha_thay_mo',P('phu_sach',760,1080,2.0,bieu='so',nghieng=20,liec=10),c0=c_(1.25,900,640),c1=c_(1.45,940,620))),
     ('lặp đi lặp lại',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=.6,mo=.1+.3*abs(math.sin(u*6.5))),loc='lanh',c0=c_(1.8,960,660),c1=c_(2.0,960,670))),
     ('Cho tôi mượn',mat_noi(c_(1.15,960,560),c_(1.45,960,580))),
     ('mượn một lúc',mat_noi(c_(2.2,960,455),c_(2.5,960,455),mat_=lambda u:.7*em((u-.2)/.7))),
     ('Tôi quay lưng',CANH('nha_thay_mo',P('phu_sach',760,1050,1.8,lung=True),sau=lambda t,a,b:mau('dem',H.mat_o(t,1400,460,.62,toc=.5)),c0=c_(1.1,960,620),c1=c_(1.15,1000,600))),
     ('Sau lưng',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=.6,mat=.6,nham=1.0 if (.5<u<.75 or 1.15<u<1.4) else 0.0),loc='lanh',c0=c_(2.0,960,455),c1=c_(2.2,960,455))),
     ('Tôi ngoảnh lại',CM('phu_sach','so',bg='nha_thay_mo',liec=10,rot=8,c0=(1.0,960,540),c1=(1.14,960,520))),
     ('Nó đang nhắm',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=.6,nham=1.0),loc='lanh',c0=c_(1.3,960,500),c1=c_(1.6,960,470))),
     ('Nó đã biết',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=.6,nham=1.0,cuoi=.25*em(u/1.0)),loc='lanh',c0=c_(2.4,890,455),c1=c_(2.8,890,455))),
     ('Tôi sờ má',CM('phu_van1','so',bg='nha_thay_mo',sau=lambda t,a,b:mau('lua',H.tay(1310+14*math.sin(t*3),1100-130*em((t-a)/.8),.95,-48,nam=.3)),c0=(1.3,1000,560),c1=(1.6,1040,600))),
     ('Má gợn lên',CM('phu_van2','so',bg='nha_thay_mo',c0=(2.4,1110,620),c1=(2.9,1130,630))),
     ('Vân gỗ đã bò',VE('nha_thay_mo',lambda t,u: H.chau(960,640,1.6,nuoc='#2A3844',m=soi(t,'phu_van2','so')+H.gon_(t,0,0,340,2,o=.25)),loc='lua',c0=c_(1.25,960,620),c1=c_(1.6,960,600))),
     ('Móng tay tôi',VE('nen_chieu',lambda t,u: tay2(t,960,720,1.35,go=.01,cach=260,nam=.12,goc_=16),loc='dem',c0=c_(1.0),c1=c_(1.3,960,520))),
     ('Tôi không dám',CM('phu_van1','nham',bg='nha_thay_mo',loc='dem',c0=(1.0,960,540),c1=(1.12,960,560))),
    ]
# ================= ĐOẠN 14 =================
def d14():
    DA=dict(da=1.0,toc=.55,ruoi=True)
    def mat_da(c0,c1,bg='nha_thay_mo',sau=None,**k):
        kk=dict(DA); kk.update(k)
        def ve(t,u):
            q={a_:(v(u) if callable(v) else v) for a_,v in kk.items()}
            return H.mat_o(t,960,520,1.45,**q)+(sau(t,u) if sau else '')
        return VE('vach',ve,c0,c1,loc='ngay')
    hoi=lambda t,u: ''.join(f'<path d="M{x},{y} q-13,22 0,30 q13,-8 0,-30Z" fill="#CFE8F4" stroke="#5A8AA0" stroke-width="3" transform="translate(0,{(u*30+i*23)%70:.0f})"/>' for i,(x,y) in enumerate(((850,250),(905,214),(990,240),(1070,222),(1120,280),(800,310),(1150,340))))
    def giat(t,u):
        k=em(u/.5)-.9*em((u-1.1)/.3)
        return H.mat_o(t,960,520+90*k,1.45,da=1.0,toc=.55)+H.tay(560,1090+90*k,1.05,40,nam=.65,go=.01)+H.tay(1360,1090+90*k,1.05,-40,nam=.65,go=.01,flip=True)+H.go_vang(t,960,520,u-.5,2,.25)
    CAU[14]=[
     ('Sáng hôm sau',CANH('nha_thay_ngay',sau=lambda t,a,b:mau('am',H.mat_o(t,1140,400,.46,da=1.0,toc=.55)),c0=c_(1.0),c1=c_(1.5,1140,420))),
     ('không còn màu',mat_da(c_(1.0),c_(1.16,960,520))),
     ('Nó ấm',mat_da(c_(1.0),c_(1.25,960,420),sau=lambda t,u:hoi(t,u)+H.tay(1580-260*em(u/1.0),1000-230*em(u/1.0),1.0,-54,nam=.2,go=.01)+''.join(ln(f'M{x},{150} q-24,-40 0,-80 q24,-40 0,-80',c='#FFFFFF',w=9,e='opacity=".5"') for x in(820,960,1100)))),
     ('lông mày của',mat_da(c_(2.3,860,400),c_(2.5,880,400))),
     ('gò má của',mat_da(c_(2.3,1070,590),c_(2.5,1070,590))),
     ('vết nứt môi',mat_da(c_(3.0,970,680),c_(3.5,975,690))),
     ('Môi nó mấp',mat_da(c_(2.0,960,690),c_(2.2,960,690),mo=lambda u:.05+.22*abs(math.sin(u*8)))),
     ('Môi nó khép',mat_da(c_(2.6,960,695),c_(2.8,960,695),mo=lambda u:0 if (u%1.1)<.3 else .28)),
     ('gọi một tiếng',mat_da(c_(1.6,960,620),c_(2.0,960,660),mo=lambda u:0 if u<.45 else .45*em((u-.45)/.25)*(1-em((u-1.5)/.4)))),
     ('Tôi định giật',VE('vach',giat,loc='ngay',c0=c_(1.0),c1=c_(1.08),rung=.45)),
     ('Vừa kéo',CM('phu_van2','khoc',bg='nha_thay_ngay',run=3,sau=lambda t,a,b:el(1160,620,110,86,'#D0382A',0,f'opacity="{.55*abs(math.sin((t-a)*7)):.2f}" filter="url(#r_mo9)"')+mau('ngay',H.tay(1420,1090-120*em((t-a)/.5),1.0,-52,nam=.2,go=.01)),c0=(1.15,980,540),c1=(1.3,1000,540))),
     ('Rồi nó mở',mat_da(c_(2.0,960,460),c_(2.3,960,455),mat=lambda u:em((u-.35)/.8),toc=.55)),
     ('Đó là mắt',CM('phu_sach','so',bg='nha_thay_ngay',liec=4,c0=(2.4,860,500),c1=(2.7,860,500))),
     ('Tôi soi vào',VE('nha_thay_ngay',lambda t,u: H.chau(960,640,1.6,nuoc='#46606E',m=H.gon_(t,0,0,340,3,o=.6*(1-em(u/1.4)))+soi_go(t,o=.95*em(u/1.2))),loc='lanh',c0=c_(1.05,960,620),c1=c_(1.3,960,640))),
     ('chỉ còn hai',VE('nha_thay_ngay',lambda t,u: H.chau(960,640,1.6,nuoc='#2A3844',m=soi_go(t,s=.66)),loc='lanh',c0=c_(2.2,960,600),c1=c_(2.9,960,600))),
    ]
# ================= ĐOẠN 15 =================
def d15():
    theo=lambda t,a,b,x=640,y=1000,s=1.5: P('phu',x,y,s,bieu='buon',liec=8)
    def me_goi(bg,x=1150,**kw):
        return CANH(bg,P('phu',620,1000,1.5,bieu='buon',liec=9),lambda t,a,b:P('me',x+20*(t-a),1000,1.55,bieu='khoc',tp=(-150,-30),tt=(150,30)),**kw)
    mat_toi=lambda c0,c1: VE('toi',lambda t,u: H.mat_o(t,960,520,1.3,toc=.55,da=1.0,mo=min(1,1.7*am('MAT',t)),mat=.8)+quang_(t,400,900,500,400,.14),c0,c1,loc='dem')
    def ap(c0,c1,liec_=0.0,mat_=None):
        def sau(t,a,b):
            u=t-a
            m=H.mat_o(t,1180,460,.95,toc=.55,da=1.0,mat=.9,liec=-.8*em(u/1.0) if liec_ else 0)
            me=ron.mat_nguoi('me_dem',bieu='nham',chop=0)
            return mau('lua',m)+mau('lua',p('M520,1100 C540,780 700,720 880,760 C960,800 980,900 990,1100Z','#1C1F38',9)+f'<g transform="translate(900,580) rotate(20) scale(2.1)">{me}</g>'+H.tay(1500,900,.9,-70,da='#DDB896',nam=.3))
        return CANH('nha_dao_mo',sau=sau,c0=c0,c1=c1)
    CAU[15]=[
     ('Chiều đó',CANH('san_ngay',lambda t,a,b:P('me',1150+70*(t-a),1000,1.5,bieu='buon',tp=(-150,-30),liec=9),lambda t,a,b:P('phu',520+70*(t-a),1010,1.55,bieu='buon',liec=9),c0=c_(1.1,900,700),c1=c_(1.2,1050,700))),
     ('Tôi đi ngay',CANH('duong_ngay',lambda t,a,b:P('me',1080+60*(t-a),960-14*(t-a),1.45,lung=True),lambda t,a,b:P('phu',760+60*(t-a),1090-14*(t-a),2.0,lung=True),c0=c_(1.05,960,620),c1=c_(1.14,1020,620))),
     ('Mẹ gõ cửa',CANH('san_ngay',P('me',640,1000,1.6,bieu='buon',tp=(-86,-40),liec=9),P('nu1',1180,1000,1.55,flip=True,bieu='buon',nghieng=0),sau=lambda t,a,b:H.go_vang(t,830,640,(t-a)%1.2,3,.22),c0=c_(1.25,900,700),c1=c_(1.35,920,700))),
     ('có ai thấy',CM('nu1','buon',bg='san_ngay',rot=0,liec=-4,c0=(1.0,960,540),c1=(1.12,960,540),sau=lambda t,a,b:'')),
     ('Tôi đứng cách',CANH('san_ngay',P('phu',420,1000,1.55,bieu='buon',liec=9),P('me',1180,1000,1.5,lung=True),P('nu1',1520,990,1.4,flip=True,bieu='buon'),c0=c_(1.0,960,600),c1=c_(1.1,800,700))),
     ('Trời sập tối',me_goi('rung_dem',c0=c_(1.05,960,640),c1=c_(1.2,1000,660))),
     ('Cái tiếng ấy',CM('phu_gia','buon',bg='nha_dao_mo',ky=True,c0=(1.05,960,540),c1=(1.2,960,520))),
     ('Phú ơi',CM('me','khoc',vai='ME',bg='rung_dem',loc='dem',c0=(1.1,960,520),c1=(1.25,960,500))),
     ('Mẹ ơi con đây',CM('phu','khoc',vai='PHU',bg='rung_dem',loc='dem',liec=8,c0=(1.05,960,540),c1=(1.2,960,520))),
     ('Mẹ quay lại',CM('me','so',bg='rung_dem',loc='dem',liec=-11,run=2,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('rồi bước nhanh',CANH('rung_dem',P('phu',420,1020,1.7,lung=True),lambda t,a,b:P('me',1050+260*(t-a),1000-30*(t-a),1.5-.12*(t-a),lung=True),c0=c_(1.05,960,620),c1=c_(1.14,1050,640))),
     ('Qua nhà thầy',CANH('san_dem',lambda t,a,b:P('me',420+240*em((t-a)/1.0),1000,1.6,bieu='sung',liec=10,nghieng=12*em((t-a-1.0)/.4)),c0=c_(1.15,800,700),c1=c_(1.35,780,680))),
     ('Mẹ ơi Con ở',mat_toi(c_(1.0,960,540),c_(1.18,960,560))),
     ('ở trong này',mat_toi(c_(1.9,960,660),c_(2.3,960,670))),
     ('Mẹ cười ra',CM('me','khoc',bg='nha_dao_mo',sau=lambda t,a,b:'',c0=(1.2,960,520),c1=(1.4,960,500))),
     ('Mẹ chạy vào',CANH('nha_dao',truoc=lambda t,a,b:mau('lua',H.mat_o(t,1100,440,.9,toc=.55,da=1.0,mat=.7)),sau=lambda t,a,b:mau('lua',H.tay(760-60*em((t-a)/.7),780,1.0,24,ao='#1C1F38',da='#E6C4A8')+H.tay(1440+60*em((t-a)/.7),780,1.0,-24,ao='#1C1F38',da='#E6C4A8',flip=True)),c0=c_(1.0,1100,540),c1=c_(1.15,1100,520))),
     ('Mẹ áp má',ap(c_(1.05,1000,560),c_(1.2,1020,540))),
     ('Nó nhìn qua',ap(c_(1.8,1180,440),c_(2.3,1180,420),liec_=1.0)),
     ('Giọng ấy',CM('phu','buon',bg='cua_dem',loc='dem',liec=3,c0=(1.05,960,540),c1=(1.14,960,540))),
     ('Tôi đứng ở cửa',CANH('cua_dem',P('phu',960,1010,1.7,lung=True),c0=c_(1.0,960,560),c1=c_(1.2,960,580))),
    ]
# ================= ĐOẠN 16 =================
def d16():
    def be_mat(t,u):
        x=420+420*em(u/1.6)
        return mau('lua',H.mat_o(t,x+200,620,.6,toc=.55,da=1.0))
    def chai(t,u):
        y=700+190*math.sin(u*3.4)
        return H.mat_o(t,960,330,.9,toc=1.0,da=1.0,nham=1.0)+H.toc_bo(t,1.0,960,420,34,620)+H.luoc(880,y,1.0,-6)+H.tay(560,y+190,1.1,62,da='#E6C4A8',ao='#1C1F38',nam=.7)
    def dua_roi(t,u):
        y=min(960,520+1000*max(0,u-.5)**2); r=min(70,200*max(0,u-.5))
        return p('M-20,980 H1940 V1100 H-20Z','#241811',8)+H.G(1000,y,1,ln('M-220,0 L220,-30',c='#140D08',w=26)+ln('M-220,0 L220,-30',c='#B8894E',w=15),r*.6)+H.G(1010,y+40,1,ln('M-220,0 L220,-30',c='#140D08',w=26)+ln('M-220,0 L220,-30',c='#B8894E',w=15),-r*.4)+H.tay(560,520,1.45,66,da='#8A5A34',ao='#232842',vien='#7E2028',nam=.18,go=1.0)
    def gac(t,u):
        v=em(u/1.0)
        return ln('M-20,300 H1940',c='#3A2414',w=60)+''.join(ngo(x,330,2.0,i) for i,x in enumerate((220,520,1400,1720)))+H.G(960,620-400*v,1,ln('M-200,0 L200,-26 M-200,44 L200,18',c='#B8894E',w=17))+H.tay(1200,1000-420*v,1.1,-40,da='#E6C4A8',ao='#1C1F38',nam=.6)
    def viet(u_of):
        def ve(t,u):
            k=u_of(u); n=int(k*7.99); xs=(-90,-20,70,190,270,290,360,370)
            x=960+xs[n]*2.1; y=690+40*math.sin(u*9)
            return p('M-20,-20 H1940 V1100 H-20Z','#8A6A44',0)+''.join(el(200+(i*397)%1600,200+(i*233)%800,30,12,'#6A4E30',0,'opacity=".6"') for i in range(30))+H.chu_than(720,600,2.1,u=k)+H.G(x+30,y-30,1,ln('M0,0 l60,-70',c='#0C0806',w=54))+H.tay(x+190,y+40,1.15,-44,da='#8A5A34',ao='#232842',vien='#7E2028',nam=.7,go=1.0)
        return ve
    def quet(t,u):
        x=200+1500*em(u/1.5)
        return p('M-20,-20 H1940 V1100 H-20Z','#8A6A44',0)+H.chu_than(720,600,2.1,xoa=em(u/1.5))+H.choi(x,700+30*math.sin(u*12),1.6,-24)+H.tay(x+200,330,1.1,-132,da='#E6C4A8',ao='#1C1F38',nam=.8)
    def gap_thit(t,u):
        v=em(u/1.2); x=520+620*v
        thit=H.G(x,640-90*math.sin(v*3.14),1.4,p('M-60,-20 C-40,-60 50,-50 62,-10 C66,30 10,44 -40,30Z','#9A4A2A',7)+p('M-42,-30 Q0,-44 40,-26 Q0,-16 -42,-30Z','#E8C8A0',0))
        return H.mat_o(t,1440,460,.8,toc=.55,da=1.0,mat=.8,liec=-.6,mo=.35*em((u-.7)/.5))+H.bat_com(t,520,900,1.0,com=1,khoi=False,dua_=False)+thit+ln(f'M{x-20},{640-90*math.sin(v*3.14)} L{x-380},{960} M{x+20},{660-90*math.sin(v*3.14)} L{x-340},{1000}',c='#B8894E',w=17)+H.tay(x-360,1000,1.1,42,da='#E6C4A8',ao='#1C1F38',nam=.75)
    ngoai_chu=lambda lac: CANH('nha_dao',P('me',620,1000,1.6,bieu='sung',liec=(lambda t,a,b:0) and 9,tp=(-20,-30)),sau=lambda t,a,b:mau('lua',H.mat_o(t,1420+(46*math.sin((t-a)*9) if lac else 0),445,.56,toc=.55,da=1.0,mat=.9,liec=-.8)+H.chu_than(900,990,.55)),c0=c_(1.0,1000,620),c1=c_(1.15,1100,600))
    CAU[16]=[
     ('Đêm thứ hai',CANH('san_dem',lambda t,a,b:P('me_dem',420+210*(t-a),1000,1.6,tp=(-30,-70),tt=(-70,-40),bieu='thuong'),sau=lambda t,a,b:mau('dem',H.mat_o(t,430+210*(t-a),770,.36,toc=.55,da=1.0,day=False)),c0=c_(1.15,800,720),c1=c_(1.25,960,720))),
     ('treo lên vách',VE('vach',lambda t,u: H.dinh_(1200,250,1.6)+H.mat_o(t,1200,940-330*em(u/1.0),.9,toc=.55,da=1.0)+H.tay(900,1200-330*em(u/1.0),1.0,30,da='#E6C4A8',ao='#1C1F38',nam=.5)+H.tay(1500,1200-330*em(u/1.0),1.0,-30,da='#E6C4A8',ao='#1C1F38',nam=.5,flip=True),loc='lua',c0=c_(1.0),c1=c_(1.12,1100,500))),
     ('Mẹ đút cơm',goc('nha_dao',gian(con=False,me_liec=9,mat_=.8,lc=-.3),(1.34,1250,590),(1.5,1310,550),amb='nha_dem')),
     ('Cái miệng há',M_(mat_can(x=960,y=470,s=1.5,thia=_thia_dut,mo=.62,mat_=.8,com=5,day=False),(1.0,960,540),(1.12,960,560))),
     ('nhai',M_(mat_can(x=960,y=470,s=1.5,nhai=True,mat_=.8,com=8,liec=-.5,day=False),(1.25,960,620),(1.45,960,640))),
     ('Miếng thịt ngon',VE('nha_dao_mo',gap_thit,loc='lua',c0=c_(1.0),c1=c_(1.14,1150,560))),
     ('Mọi khi miếng',CANH('nha_dao',P('me_tre',700,1000,1.6,dang='quy',bieu='cuoi',tp=(-70,-20),liec=8),P('phu_sach',1200,1000,1.6,dang='quy',bieu='cuoi',liec=-8),sau=lambda t,a,b:mau('lua',H.bat_com(t,1050,960,.45,com=1)),ky=True,c0=c_(1.25,950,750),c1=c_(1.4,1000,750))),
     ('Ăn xong',VE('vach',chai,loc='lua',c0=c_(1.0),c1=c_(1.1,960,560))),
     ('Mẹ vừa chải',CANH('nha_dao',P('me_dem',660,1000,1.75,bieu='cuoi',tp=(-100,-20),liec=9),sau=lambda t,a,b:mau('lua',H.mat_o(t,1190,420,.62,toc=1.0,da=1.0,nham=1.0)+H.luoc(1110,520+70*math.sin((t-a)*3.4),.5,-8)),c0=c_(1.25,940,560),c1=c_(1.4,980,540))),
     ('như hồi tôi',CANH('nha_dao',P('me_tre',860,1000,1.7,dang='quy',bieu='cuoi',tp=(-64,-30),liec=9),P('phu_be',1150,1010,1.5,dang='quy',bieu='nham'),sau=lambda t,a,b:mau('lua',H.luoc(1150+8*math.sin((t-a)*4),640+26*math.sin((t-a)*4),.4)),ky=True,c0=c_(1.3,1000,750),c1=c_(1.45,1020,750))),
     ('Ngủ đi con',CM('me_dem','cuoi',vai='ME',bg='nha_dao_mo',liec=8,c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Mai mẹ đồ',mat_vach(c_(1.3,960,500),c_(1.5,960,480),bg='vach',da=1.0,toc=.8,nham=1.0,cuoi=.3)),
     ('Tôi định cầm',VE('nen_chieu',lambda t,u: H.mam(t).join(('<g transform="translate(960,640) scale(1.05,.8)">','</g>'))+H.tay(400+200*em(u/1.0),1000-230*em(u/1.0),1.3,56,da='#8A5A34',ao='#232842',vien='#7E2028',nam=.1,go=1.0),loc='lua',c0=c_(1.0),c1=c_(1.14,800,700))),
     ('Ngón tay cứng',VE('nen_chieu',dua_roi,loc='lua',c0=c_(1.0),c1=c_(1.1,960,620))),
     ('Mẹ nhặt đũa',CANH('nha_dao',lambda t,a,b:P('me_dem',900,1000,1.65,dang='quy',bieu='buon',nghieng=22*em((t-a)/.5),tp=(-20,-10),liec=6),sau=lambda t,a,b:mau('lua',ln('M1060,985 L1300,960 M1070,1010 L1310,990',c='#B8894E',w=12)),c0=c_(1.3,1000,760),c1=c_(1.45,1040,780))),
     ('cất luôn lên',VE('nha_dao_mo',gac,loc='lua',c0=c_(1.0),c1=c_(1.14,960,380))),
     ('Tôi nhặt cục',VE('toi',viet(lambda u:min(.99,.05+u*.42)),loc='lua',c0=c_(1.0),c1=c_(1.08,960,560))),
     ('Tay cứng',VE('toi',viet(lambda u:min(.99,.72+u*.14)),loc='lua',c0=c_(1.15,1000,640),c1=c_(1.28,1060,640),rung=.3)),
     ('Nó viết đấy',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,toc=.55,da=1.0,mo=min(1,1.7*am('MAT',t)),mat=.9,liec=-.8),loc='lua',c0=c_(1.05),c1=c_(1.2,960,560))),
     ('Nó muốn lừa',ngoai_chu(False)),
     ('Mẹ cầm chổi',CANH('nha_dao',lambda t,a,b:P('me_dem',760+260*em((t-a)/1.4),1000,1.65,bieu='buon',nghieng=14,tp=(-30,-20),tt=(-50,-30)),sau=lambda t,a,b:mau('lua',H.chu_than(1000,980,.5,xoa=em((t-a)/1.6))+H.choi(900+260*em((t-a)/1.4),900,.75,-30)),c0=c_(1.2,960,740),c1=c_(1.3,1050,760))),
     ('Chữ nhòe',VE('toi',quet,loc='lua',c0=c_(1.0),c1=c_(1.08,960,580))),
    ]
# ================= ĐOẠN 17 =================
def d17():
    choi_tay=lambda t,a,b: mau('lua',H.choi(1000+6*math.sin(t*13),560,.9,-72))
    def vuot(t,u):
        trong_=p('M-20,-20 H1940 V1100 H-20Z','#4A2E1A',0)+quang_(t,960,700,500,500,.4,'#FFB060')+H.mat_o(t,1010,480,.95,toc=.6,da=1.0,mat=.9,liec=-1.0*em((u-.9)/.5))+H.tay(820-10,760+110*math.sin(u*2.4),.7,40,da='#DDB896',ao='#1C1F38')
        return H.khe(trong_,330)
    def cuoi_(t,u): return H.mat_o(t,960,520,1.45,toc=.6,da=1.0,mat=1,cuoi=2.1*em((u-.15)/1.1))
    def phong(t,u):
        k=em(u/1.8); rx=170+250*k; ry=120+230*k; cy=800
        g=H.mat_o(t,960,300,.68,toc=.55,da=1.0,mat=.8)
        g+=f'<radialGradient id="g_ph" cx="42%" cy="36%" r="62%"><stop offset="0" stop-color="#C08A54"/><stop offset=".6" stop-color="#7A4E2C"/><stop offset="1" stop-color="#1A0E06"/></radialGradient>'
        g+=el(960,cy+30*k,rx*1.12,ry*1.12,'#000',0,f'opacity="{.55*k:.2f}" filter="url(#r_mo30)"')+el(960,cy,rx,ry,'url(#g_ph)',0)
        for i in range(-5,6):
            x=960+i*rx/5.6; cong=i*rx*.09*k
            g+=ln(f'M{960+i*92:.0f},430 C{x:.0f},{cy-ry*.8:.0f} {x+cong:.0f},{cy:.0f} {x:.0f},{cy+ry*.8:.0f} S{960+i*92:.0f},1060 {960+i*92:.0f},1100',c='#24140A',w=9)
        if k>.45:
            g+=ln(f'M{960-60},{cy-ry*.5:.0f} l46,70 -30,60 58,80 -34,70 26,90',c='#0A0502',w=8+22*(k-.45))+''.join(p(f'M{960+a},{cy+b} l{26},{-70*k:.0f} {18},{74*k:.0f}Z','#C89864',4) for a,b in((-90,-40),(30,60),(-20,140)))
        return g+H.go_vang(t,960,cy,u%.9,2,.3)
    def ngon(t,u,c=0.0):   # mẹ nằm ngủ sát vách; bàn tay gỗ thò qua khe, đặt lên tóc, rồi gõ ba cái
        v=em(u/1.2)
        khe_=p('M-20,-20 H1940 V250 H-20Z','#2A1A0E',10)+''.join(ln(f'M{a},-20 V250',c='#47301A',w=22) for a in range(40,1940,92))+p('M620,-20 H780 L768,250 H634Z','#050302',9)
        go=c*em((u-.5)/1.2)
        return khe_+nguoi_nam(t,'me_dem',900,860,2.6,bieu='nham',dap=1)+H.tay(700,150+300*v-46*go*abs(math.sin((u-.5)*7)),1.45,168,da='#8A5A34',ao='#2A1C10',vien='#43260F',nam=.3*go,go=1.0)
    def goi_(t,u):   # ngồi bó gối dưới trời rét: thân áo, hai đầu gối, bàn tay gỗ gõ lên gối phải ba cái
        nang=1-abs(math.sin(u*math.pi*2.4)) if u<1.25 else 0
        g=p('M-20,860 C500,800 1420,800 1940,860 V1100 H-20Z','#0E1220',0)
        g+=p('M680,-30 H1240 C1290,160 1330,330 1350,470 C1130,540 790,540 570,470 C590,330 630,160 680,-30Z','#232842',12)+ln('M960,-30 L968,500',c='#10142A',w=8)+''.join(ln(f'M944,{y} h44',c='#7E2028',w=12) for y in(70,170,270,370))+p('M590,420 Q960,500 1332,420 L1346,478 Q960,560 574,478Z','#7E2028',9)
        chan='M870,520 C740,470 540,480 450,580 C370,680 410,820 470,900 L430,990 C520,1030 640,1020 690,980 L700,900 C800,850 900,740 910,640 C912,580 900,540 870,520Z'
        for k_ in(chan,):
            g+=p(k_,'#242A46',12)+f'<g transform="translate(1920,0) scale(-1,1)">{p(k_,"#2A3152",12)}</g>'
        g+=ln('M470,640 Q600,560 790,560 M520,760 Q640,720 760,640 M1450,640 Q1320,560 1130,560 M1400,760 Q1280,720 1160,640',c='#39406A',w=9,e='opacity=".7"')
        return g+H.tay(1240,250-80*nang,1.3,162,da='#8A5A34',ao='#232842',vien='#7E2028',nam=.35,go=1.0)+H.go_vang(t,1150,610,u-.2,3,.42)+H.hoa_roi(t,30,5)
    CAU[17]=[
     ('Ra khỏi nhà',CANH('nha_dao',P('me_dem',720,1000,1.9,bieu='so',vai='ME',tp=(-80,-10),tt=(-50,-60),liec=10,run=2),P('phu',1390,1000,1.6,bieu='buon',liec=-10),sau=choi_tay,c0=c_(1.05,960,640),c1=c_(1.15,900,620))),
     ('Nhà tôi không',CANH('nha_dao',P('phu',960,1060,2.1,dang='quy',bieu='khoc',tt=(-18,-40),tp=(18,40),liec=-4),c0=c_(1.0,960,620),c1=c_(1.2,960,640))),
     ('Mẹ vừa đuổi',CM('me_dem','khoc',bg='nha_dao_mo',run=2,c0=(1.5,960,480),c1=(1.8,960,475))),
     ('Mẹ tưởng thằng',CANH('nha_dao',P('me_dem',800,1000,1.75,bieu='khoc',liec=11,tt=(-20,-40),tp=(-60,-30)),sau=lambda t,a,b:mau('lua',H.mat_o(t,1420,445,.56,toc=.55,da=1.0,mat=.8,liec=-.6,cuoi=.4)),c0=c_(1.1,1100,600),c1=c_(1.3,1200,540))),
     ('Then cửa',VE('nen_chieu',lambda t,u: H.then_cua(960,540,1.35,u=em((u-.25)/.5)),loc='dem',c0=c_(1.0),c1=c_(1.15,900,540),rung=.2)),
     ('Tôi đứng ngoài',CANH('san_dem',P('phu',960,1030,1.7,lung=True),c0=c_(1.0,960,600),c1=c_(1.18,960,640))),
     ('Qua khe liếp',VE('toi',vuot,loc='lua',c0=c_(1.0),c1=c_(1.14,960,520))),
     ('Còn nó nhìn',VE('toi',lambda t,u: vuot(t,u+1.2),loc='lua',c0=c_(1.9,960,450),c1=c_(2.4,960,440))),
     ('Nó cười không',VE('vach',cuoi_,loc='lua',c0=c_(1.0),c1=c_(1.08,960,560))),
     ('đến tận mang',VE('vach',lambda t,u: cuoi_(t,u+2),loc='lua',c0=c_(1.6,960,660),c1=c_(1.9,960,670))),
     ('Nửa đêm',VE('vach',phong,loc='dem',c0=c_(1.0),c1=c_(1.14,960,660))),
     ('Năm ngón tay',VE('nha_dao_mo',ngon,loc='dem',c0=c_(1.0),c1=c_(1.12,760,600))),
     ('Nó đang mọc',VE('nha_dao_mo',lambda t,u: ngon(t,u+1.4,c=.55),loc='dem',c0=c_(1.6,720,620),c1=c_(1.9,710,640))),
     ('Đêm ấy rét',CANH('san_dem',P('phu',1560,1010,1.4,dang='quy',bieu='buon',tt=(-20,-44),tp=(20,44),nghieng=10),sau=lambda t,a,b:H.hoa_roi(t,40,3,1250,1900),c0=c_(1.6,1470,760),c1=c_(1.8,1480,770))),
     ('không biết mình',CM('phu','buon',bg='san_dem',loc='dem',sau=lambda t,a,b:H.hoa_roi(t,30,7),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('tôi gõ ngón tay',VE('toi',goi_,loc='dem',c0=c_(1.0),c1=c_(1.14,1100,620))),
    ]
for f in(d8,d9,d10,d11,d12,d13,d14,d15,d16,d17): f()
