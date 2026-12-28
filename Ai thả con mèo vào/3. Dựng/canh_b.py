"""Góc máy đoạn 3–15. Khóa = số cảnh trong kịch bản hoặc cụm chữ."""
import random
from khung_canh import *
C3={}
def cot_(x=1300,w=74): return L(H.cot_truoc,x,w)
def beo(x,y,sc,**k):   # bà còn sống, ngồi
    return lambda t,u:D.ba_ngoi(x,y,sc,xac=False,**k)

C3[3]=[
 (14,B('bep',Q(700,800),beo(760,900,1.25,T=(-40,-150),P=(56,-150),miem=True,mat_mo=True),L(D.khoai,700,712,1.1,be=True),
       ng('khang_be',1330,1010,1.35,bieu='buon',dang='quy',voi_trai=(1130,780),nghieng=-5),z=(1.04,1.16),at=(960,700))),
 (15,B('bep',mx(960,430,1.55,xac_=False,nhai=True,miem=True,xoa=False),om(1105,720,1.5,xoay=20,da='#C99470'),L(D.khoai,960,690,1.7,vo=True),z=(1.02,1.14),at=(960,560))),
 (16,B('hien',beo(720,850,1.1,T=(-46,-120),P=(46,-120),mo=.2),lambda t,u:D.khoai(720,712,.9,khoi=t),
       ng('khang',1620,1020,1.5,'som',di=(1700,1240),dur=2.6,bieu='cuoi'),mua_(.12,60),z=(1.02,1.14),at=(960,620))),
]
def _quat(t,u): return D.quat_nan(t,760,600,1.0)
C3[4]=[
 (17,B('san',L(D.chong_tre,960,800,1150),F('dem',L(D.nam,'khang_be',1120,742,.66,bieu='thuong')),lambda t,u:D.ba_nam(860,806,1.1,xac=False,mat_mo=False),_quat,z=(1.02,1.14),at=(940,660))),
 (18,B('ngo',L(D.phu_,'#04060A',.25),lambda t,u:D.bong_nguoi(t,960,900,1.35),mua_(.22),z=(1.0,1.3),at=(960,560),to=(960,430))),
 (19,B('san',L(D.chong_tre,900,820,1150),beo(620,800,1.0,T=(-90,-60),P=(150,-160),mo=.15),
       ng('khang_be',860,860,1.15,'dem',bieu='so',nghieng=-10,voi_phai=(1220,560)),lambda t,u:D.bong_nguoi(t,1700,760,.42),z=(1.04,1.14),at=(1000,640))),
 (20,B('san',mx(960,430,1.6,'BA',.15,xac_=False,xoa=False),tay((1900,1200),(1560,760),(1228,470),'#C99470','#5B3A28',5),z=(1.02,1.1),at=(960,500))),
 (21,B('san',mx(1040,450,1.6,xac_=False,nghieng=-15,mo=.1,xoa=False),mt('khang_be',330,760,2.6,'thuong',ls='dem',than_=True),z=(1.0,1.18),at=(960,520),to=(1020,470))),
]
def _bac(t,u): return D.ban_go(960,780,900)+D.bat(960+8*math.sin(t*23)*(u<1.4),776-70*(1-em((u-1.4)/.2))*(u<1.6),1.5)+''.join(el(x,800,18,7,'#D9B46A',4) for x in (700,740,1180,1230,1150))
def _phen_loc(t,u): return D.phen(-40,330,150)+F('dem',mt('loc',420,520,1.9,'so',liec=6))(t,u)+D.phen(-40,300,150)
C3[5]=[
 (22,B('leu',ng('dan1',420,940,1.45,bieu='thuong',liec=6),ng('dan2',1520,940,1.45,bieu='gian',liec=-6,flip=True),mt('loc',960,460,1.75,'gian',run=2),_bac,quang(960,460,500,300,'#B02020',.16),z=(1.02,1.16),at=(960,600))),
 (23,B('ngo',ng('dan1',1060,990,1.75,'dem',bieu='gian',liec=-7),ng('dan2',1420,990,1.82,'dem',bieu='gian',liec=-9),_phen_loc,mua_(.3),z=(1.02,1.12),at=(940,600))),
 (24,B('buong',lambda t,u:D.ba_nam(720,770,1.0,xac=False,mat_mo=False),ng('loc',1250,1000,1.5,dang='quy',vai='LOC',bieu='cuoi',liec=-9,voi_trai=(1040,730),voi_phai=(1100,726)),den(1560,772,.9),z=(1.04,1.16),at=(950,720))),
 (25,B('buong_mo',mx(960,460,1.55,'BA',.05,xac_=False,miem=True,fx=-40,xoay=-9,nhai=True),den(1620,1000,.9),z=(1.02,1.1),at=(960,520))),
 (26,B('buong_mo',mt('loc',960,500,3.0,'gian','LOC',liec=-8,rot=-4),Q(300,900,500,400,.3),z=(1.0,1.18),at=(960,500))),
 (27,B('buong_mo',mx(960,450,1.75,'BA',.1,xac_=False,mat_mo=True,miem=True,nghieng=7,xoa=False),Q(1500,800,500,400,.22),z=(1.04,1.14),at=(960,450))),
 (28,B('buong',lambda t,u:D.ong_trau(640+520*em(u/1.8),1000,1.3,r=90+560*em(u/1.8)),ng('loc',1620,1010,1.5,bieu='gian',di=(1180,2050),dur=2.4),
       lambda t,u:(el(1270,940,90,40,'#C8B8A0',0,'opacity=".3"') if u<.5 else ''),z=(1.02,1.1),at=(960,720),rung=.0)),
]
def _cuoc(t,u):
    k=abs(math.sin(u*3.2))
    return (D.ho(1180,990,300)+ng('loc_tran',920,990,1.6,'dem',bieu='gian',nghieng=14*k,voi_trai=(1030,640+150*(1-k)),voi_phai=(1080,690+170*(1-k)),run=1.5)(t,u)
            +D.cuoc(1040,630+150*(1-k),1.0,r=-58+34*(1-k)))
_hos=D.ho(330,900,200)+D.ho(1640,880,220)+D.ho(620,1040,300)+D.ho(1500,1050,260)
def _hoi(x0=300,x1=1620,y=420):   # mái nhà có tường đỡ, không để nóc lơ lửng giữa trời
    g=(x0+x1)/2; chan=y+450
    s=p(f'M{x0+46},{y+165} L{g},{y+40} L{x1-46},{y+165} V{chan} H{x0+46}Z','#33231A',10)
    s+=p(f'M{g-70},{chan} V{chan-210} H{g+70} V{chan}Z','#160E0A',9)+p(f'M{x0+20},{chan} H{x1-20} v30 H{x0+20}Z','#241812',8)
    return s+p(f'M{x0},{y+130} L{g},{y-10} L{x1},{y+130} L{x1},{y+190} L{g},{y+50} L{x0},{y+190}Z','#4A261C',10)+p(f'M{g-44},{y-26} h88 v44 h-88Z','#6E3A2C',8)
def _nem(t,u):
    v=kep((u-.5)/.9)
    return (D.ong_trau(700+720*v,560-520*math.sin(v*2.4)*.8,.8,r=700*v) if u>.5 else '')+(D.meo_nhay(1520+600*em((u-1.3)/.7),250-120*em((u-1.3)/.4),.7) if u>1.25 else D.meo_ngoi(t,1520,330,.8))
C3[6]=[
 (29,B('san',_hos,lambda t,u:D.den_bao(t,1420,990,1.4),_cuoc,z=(1.0,1.14),at=(1000,720))),
 (30,B('san',ng('loc_tran',1350,1000,1.55,'dem',vai='LOC',bieu='gian',liec=-10),lambda t,u:D.den_bao(t,1620,1000,1.2),L(D.phen,-40,520,200),mt('khang',640,560,1.9,'so',liec=7,ls='dem'),L(D.phen,-40,440,200),z=(1.02,1.14),at=(940,600))),
 (31,B('san',L(D.phu_,'#04060C',.2),L(_hoi,420,1500,520),lambda t,u:D.meo_ngoi(t,960,515,1.45),L(D.ho,960,1010,420),z=(1.0,1.22),at=(960,620),to=(960,400))),
 (32,B('san',L(_hoi,1100,1940,300),_nem,lambda t,u:D.ba_dung(520,1010,1.0,xac=False,cong=.5,mo=.6,mat_mo=True,miem=True,P=(190-90*em((u-.3)/.3),-300-130*em((u-.3)/.3))),L(D.gay,350,1012,1.0,r=4),z=(1.02,1.1),at=(960,560))),
 (33,B('san',L(_hoi,1100,1940,300),lambda t,u:D.meo_nhay(1500+500*em(u/1.2),260+40*u,.5),mt('loc_tran',640,520,2.6,'thuong','LOC',liec=10,ls='dem'),z=(1.02,1.12),at=(900,520))),
 ('Rồi chú nhìn',B('cua',L(D.phu_,'#060304',.35),mt('loc_tran',960,480,3.3,'thuong',liec=0,ls='lua',run=1),z=(1.0,1.25),at=(960,470))),
]
C3[7]=[
 (34,B('buong',den(1180,900,1.1),beo(720,880,1.2,T=(-30,-130),P=(40,-70),mo=.2),Q(1180,760,500,400,.25),z=(1.04,1.18),at=(800,700))),
 (35,B('buong_mo',mx(960,450,1.6,'BA',.2,xac_=False,nghieng=6,xoa=False),den(1620,1010,1.0),z=(1.02,1.12),at=(960,480))),
 (36,B('buong_mo',mt('khang',820,520,3.0,'khoc',liec=-11,rot=-7),L(D.phu_,'#10141E',.18),z=(1.02,1.14),at=(860,500))),
 (37,B('gam',mx(960,520,1.3,'BA',.1,xac_=False,mat_mo=True,miem=True,liec=-4,xoay=9),L(D.phu_,'#020206',.2),z=(1.0,1.16),at=(960,620))),
 (38,B('gam',lambda t,u:H.meo(t,960,620+(-30 if 1.6<u<2.0 else 0),.9,mo=1 if (u<1.0 or u>1.25) else 0,than_=False),L(D.phu_,'#000',.1),z=(1.0,1.2),at=(960,620),rung=1.6)),
 (39,B('buong',beo(720,740,.95,mat_mo=True,miem=True,xoay=-12,liec=-7,T=(-40,-60),P=(40,-60)),lambda t,u:H.meo(t,720,930,.34,than_=False),den(1560,772,.8),z=(1.04,1.2),at=(780,660))),
]
def _nambuong(sang=False,**k): return lambda t,u:D.ba_nam(720,770,1.0,xac=sang,**k)
def _ba_keo(t,u): return D.mat_xam(760,430,1.35,mo=.15+.9*am('BA',t),xac=False,mat_mo=True,miem=True,xoay=8)
C3[8]=[
 (40,B('buong',_nambuong(mat_mo=False),ng('me',1180,1000,1.5,dang='quy',bieu='khoc',voi_trai=(810,716),voi_phai=(850,718),nghieng=-8),z=(1.02,1.16),at=(900,730))),
 (41,B('buong_mo',_ba_keo,mt('khang',1420,620,2.5,'so',liec=-9,rot=-14),om(1270,880,1.7,lat=True,xoay=18,da='#D2A07C',tu=(300,1300),khuyu=(800,1100),ao='#5B3A28'),z=(1.02,1.16),at=(1080,600))),
 (42,B('buong_mo',mx(960,460,1.9,'BA',.05,xac_=False,mat_mo=True,miem=True,xoa=False),z=(1.02,1.1),at=(960,440))),
 ('Đêm ấy mà',B('buong_mo',mx(960,460,2.1,'BA',.05,xac_=False,miem=True,xoa=False),L(D.phu_,'#04060E',.3),z=(1.0,1.12),at=(960,440))),
 (43,B('buong_mo',L(lambda:p('M-40,330 H1150 V470 H-40Z','#452A18',10)+p('M-40,290 H1150 V336 H-40Z','#8A7040',9)),
       lambda t,u:D.mong_tay(1120,380+220*em((u-.2)/.5),1.7,0,'#D2A07C',tu=(-200,120),khuyu=(420,260),ao='#5B3A28'),
       lambda t,u:D.ong_trau(1120+600*em((u-.7)/1.2),760+240*em((u-.6)/.4),1.5,r=40+500*em((u-.7)/1.2)),z=(1.02,1.1),at=(960,620))),
 (44,B('buong',mt('me',960,500,2.9,'khoc','ME',rot=4),om(830,640,1.8,lat=True,xoay=-62),om(1100,660,1.8,xoay=64),z=(1.0,1.14),at=(960,520))),
]
def _lau(t,u): return D.khan_uot(760+110*math.sin(t*2.2),330+40*math.cos(t*2.2),1.6)
def _ma_ba(sc=1.6,y=440,**k): return mx(960,y,sc,xac_=False,miem=True,xoa=False,mo=.05,**k)
def _ria(t,u,lau=False):
    v=em((u-.4)/2.2)
    if lau: v=(.1 if u<1.4 else em((u-1.6)/1.4))
    s=f'<path d="M1150,590 C1176,610 1180,{640+150*v:.0f} 1164,{660+240*v:.0f}" fill="none" stroke="#5A0C0C" stroke-width="{34*(.3+.7*v):.0f}" stroke-linecap="round"/>'+el(1164,664+240*v,20,26,'#6E1010',0,f'opacity="{kep(v*3)}"')+_n_(f'M1156,610 q16,30 8,{40+120*v:.0f}','#C85A4A',5,.7)
    if lau and .3<u<1.6: s+=D.khan_uot(1300-300*em((u-.3)/1.1),700,2.2,r=12)+D.tay_xam((2100,1200),(1750,900),(1400-300*em((u-.3)/1.1),760),'#DDB394','#5E4A56',5)
    return s
_n_=H._n
def _nam_tay(t,u,go=False):
    v=em((u-.3)/1.6) if not go else 1-em((u-.4)/2.4)*.7
    return (D.tay_xam((2100,900),(1620,760),(1240,640),'#B9AE98','#5B3A28',5)+H.ban_om(1010,585,2.3,'#DDB394',lat=True,xoay=-6,tu=(-160,900),khuyu=(420,760),ao='#5E4A56')
            +''.join(G(880+i*86+(1-v)*150,452-(1-v)*190-(i%2)*14,1,p('M60,-10 C40,-44 -16,-30 -28,30 C-38,96 -34,170 -10,186 C14,196 26,176 18,150 C8,100 20,60 66,44Z','#B9AE98',9),r=(1-v)*-40) for i in range(4)))
C3[9]=[
 (45,B('buong',_nambuong(mat_mo=False),ng('me',880,1000,1.5,dang='quy',bieu='buon',voi_trai=(540,700),nghieng=-10),lambda t,u:D.khan_uot(520+30*math.sin(t*2),690,.8),den(1560,772,.5,.6),z=(1.04,1.18),at=(760,700))),
 (46,B('buong_mo',_ma_ba(),lambda t,u:H.ban_om(1360-170*em(u/.8),560,1.7,'#DDB394',xoay=-12,tu=(2100,1100),khuyu=(1700,800),ao='#5E4A56'),z=(1.04,1.14),at=(1040,520))),
 (47,B('buong_mo',_ma_ba(4.2,230),_ria,z=(1.0,1.2),at=(1100,640),to=(1150,700))),
 (48,B('buong_mo',_ma_ba(4.2,230),lambda t,u:_ria(t,u,True),z=(1.1,1.2),at=(1100,660))),
 (49,B('buong_mo',_nam_tay,z=(1.0,1.2),at=(1040,600),rung=1.9)),
 (50,B('buong_mo',mt('me',960,470,2.6,'so','ME',run=3),lambda t,u:D.mong_tay(620,720,2.0,-70,'#B9AE98'),om(520,860,2.2,lat=True,da='#DDB394'),om(900,900,1.8,xoay=30,da='#DDB394'),z=(1.02,1.12),at=(900,560))),
]
def _dau_giuong(nut=0.0,do=0.0,sc=2.6,x=960,y=900):
    def f(t,u):
        n=em((u-.4)/1.4) if nut=='dan' else nut
        d=do
        if do=='do': d=em((u-.2)/.35)*(1-em((u-1.3)/.4))+em((u-2.2)/.35)
        return D.ban_go(x,y,900)+H.den(t,x+420,y,.9)+D.bat_com(x-60,y,sc,nut=n,do=d)
    return f
def _chos(t,u): return ''.join(D.cho_tru(t+k,x,y,s,lat=lt) for k,(x,y,s,lt) in enumerate(((340,1000,1.4,False),(760,930,.95,False),(1250,950,1.05,True),(1650,1020,1.5,True))))
def _cai(t,u):
    v=em((u-.2)/.8)
    return (D.phu_('#000',.0)+p('M620,160 H1300 V800 H620Z','#0B1220',10)+mua(t,.3,60)+''.join(p(f'M{x},160 h30 v640 h-30Z','#2E1D11',7) for x in (770,940,1110))
            +p(f'M{620},460 h{300+380*v:.0f} v44 h{-(300+380*v):.0f}Z','#6E4A28',9)+H.canh_tay((2100,1100),(1700,760),(950+380*v,500),'#DDB394','#5E4A56',5))
C3[10]=[
 (51,B('buong_mo',_dau_giuong(),z=(1.0,1.14),at=(960,640))),
 (52,B('buong_mo',_dau_giuong('dan',sc=4.4,x=1020,y=1200),z=(1.0,1.22),at=(960,520),to=(960,460))),
 (53,B('ngo',L(_hoi,620,1300,210),_chos,mua_(.25),z=(1.0,1.12),at=(960,620))),
 (54,B('buong_mo',_dau_giuong(do='do',sc=3.0,y=960),z=(1.02,1.12),at=(960,620))),
 (55,B('buong',mt('me',960,480,2.8,'so',liec=-10),z=(1.02,1.14),at=(960,500))),
 ('Mẹ chỉ kéo',B('buong',_cai,z=(1.04,1.18),at=(1000,480))),
]
def _cu_cua(t,u):
    v=em(u/2.0); x=1100-140*v
    return (ng('cu',x,1010,1.75,'dem',bieu='thuong',nghieng=5,voi_phai=(x+190,720))(t,u)+D.ao_toi(x,1010-1.75*440*.70,.9)+D.gay(x+200,1030,1.3,r=5)+D.non(x,310,1.0,r=4))
def _bam(t,u): return ''.join(el(1400+i*34,760-abs(i-1.5)*14,12,12,'#E8C8A0',5,f'opacity="{1 if int(u*3)%4==i else 0}"') for i in range(4))
def _den_gam(t,u): return el(960,990,520,60,'#000',0,'opacity=".4"')+H.den(t,960,1000,1.7)
C3[11]=[
 (56,B('ngoai_cua',L(lambda:p('M660,170 H1260 V900 H660Z','#140C08',0)),Q(960,560,500,500,.3),_cu_cua,mua_(.35,170),z=(1.02,1.12),at=(960,640))),
 (57,B('buong_mo',mt('cu',760,470,2.6,'buon','CU',rot=-3),om(1360,800,2.3,xoay=-24,da='#D2A880',tu=(2100,1300),khuyu=(1800,1000),ao='#46403A'),_bam,z=(1.02,1.12),at=(1000,560))),
 (58,B('hien',L(D.quan_tai,960,990,1.05),mua_(.35,90),z=(1.0,1.18),at=(960,720))),
 (59,B('buong',_nambuong(sang=False,mat_mo=False),lambda t,u:D.vai_phu(486,1000-300*em(u/1.6)-0,1.0) ,ng('cu',300,1020,1.6,bieu='buon',dang='quy',voi_trai=(440,640),voi_phai=(540,650),nghieng=6),den(1560,772,.8),z=(1.04,1.16),at=(700,720))),
 (60,B('gam',Q(960,900,600,340,.3),_den_gam,z=(1.0,1.18),at=(960,820))),
 (61,B('ngoai_cua',mt('cu',720,500,2.7,'thuong','CU',liec=11,ls='dem'),mua_(.4,200),L(D.phu_,'#06101E',.18),z=(1.02,1.14),at=(820,500))),
 (62,B('buong_mo',mt('khang',1100,500,2.9,'so','KHANG',liec=-9),den(300,1010,.9),z=(1.02,1.14),at=(1040,500))),
 (63,B('ngoai_cua',ng('cu',960,1010,1.8,'dem',vai='CU',bieu='buon',nghieng=8),lambda t,u:D.ao_toi(960,455,.95),L(D.non,960,265,1.2),mua_(.4,200),z=(1.0,1.2),at=(960,480))),
]
def _rot(t,u):
    s=D.chieu(960,880,1300,160)+el(1010,900,46,20,'#C8CCC4',7)+G(1010,860,1,p('M-30,-10 C-36,30 36,30 30,-10Z','#C8CCC4',7))
    s+=G(830,760,1,p('M-80,-50 C-110,30 -60,80 0,80 C60,80 100,30 80,-50Z','#6E3A22',9)+p('M80,-20 L150,-40 L146,-14 L84,14Z','#6E3A22',8),r=18*em(u/.6))
    if u>.6: s+=H._n('M975,730 Q1012,760 1010,868','#8A7A3A',12,.9)
    return s
def _meo_roi(t,u):
    v=em((u-1.0)/.55)
    return (D.meo_ngoi(t,1180,330,.8) if u<1.0 else D.meo_nhay(1180-220*v,300+480*v,.8,r=60*v))
_xa_tre=p('M-10,320 H1930 V372 H-10Z','#4A3820',10)
def _do_xac(t,u): return (ng('bat_xac',960,900,1.6,'am',bieu='thuong',dang='quy')(t,u)+ng('vo_bat',540,1000,1.55,'am',bieu='cuoi',voi_phai=(880,720),nghieng=8)(t,u)
                          +ng('dan1',1400,1000,1.55,'am',bieu='cuoi',voi_trai=(1060,740),flip=False,nghieng=-8)(t,u)+el(1060,740,30,36,'#C8CCC4',8))
def _nam_hang(t,u):
    s=vet=''
    for i,(n,x,y) in enumerate((('dan1',420,760),('vo_bat',1500,760),('dan2',420,960),('me',1500,960),('khang_be',960,1050))):
        s+=D.chieu(x,y,760,70)+D.nam(n,x,y,.78,bieu='hon')
    s+=ng('bat_xac',960,800,1.45,'am',bieu='cuoi',dang='quy')(t,u)+el(918,452,26,16,'#D2504A',0,'opacity=".75"')+el(1006,452,26,16,'#D2504A',0,'opacity=".75"')
    return s
C3[12]=[
 (64,B('buong',L(D.chieu,960,880,1300,160),cu(620,960,1.55),_rot,ng('khang',1420,960,1.45,bieu='so',dang='quy',liec=-8),den(1560,772,.9),z=(1.04,1.14),at=(940,720))),
 (65,B('tranh',ky_uc(L(D.chieu,960,900,1000,100),L(D.nam,'bat',960,900,1.35,phu=True),L(lambda:_xa_tre),_meo_roi),z=(1.0,1.14),at=(960,600))),
 (66,B('tranh',ky_uc(L(D.chieu,960,900,1300,120),_do_xac),z=(1.02,1.12),at=(960,660))),
 (67,B('tranh',ky_uc(lambda t,u:_nam_hang(t,u)),L(D.vet_nang,1500,0,1100,700,100,300,.28),z=(1.0,1.2),at=(960,640),to=(960,560))),
 (68,B('buong_mo',mt('cu',960,480,3.4,'thuong','CU'),L(D.phu_,'#2A1004',.18),z=(1.0,1.2),at=(960,460))),
]
def _bao_cam(t,u):
    x=1500-700*em(u/3.0)
    return (ng('loc',x,1000,1.6,'dem',bieu='gian',nghieng=-6,voi_trai=(x-190,690))(t,u)+D.bao_tai(t,x-200,960+6*math.sin(t*5),.85,dong=1 if 1.2<u%2.4<2 else 0))
def _bao_gan(t,u): return D.bao_tai(t,960,1020,2.6,dong=.7,chan_=True)
def _tay_long(t,u):
    s=H.ban_om(1440,500,2.6,'#C28C66',lat=True,xoay=-8,tu=(-200,1100),khuyu=(500,800),ao='#3E4A48')
    R=random.Random(4)
    for i in range(34):
        x=R.randint(380,1100); y=880-(x-300)*.34+R.randint(-60,60); s+=H._n(f'M{x},{y:.0f} q{R.randint(-20,30)},{R.randint(-30,10)} {R.randint(20,52)},{R.randint(-26,18)}','#040406',R.randint(3,6))
    return s+''.join(el(R.randint(420,1000),R.randint(560,820),4,8,'#9FB6C4',0,'opacity=".8"') for _ in range(8))
C3[13]=[
 (69,B('san',_bao_cam,mua_(.4,220),z=(1.02,1.12),at=(960,660))),
 (70,B('buong_mo',L(D.phu_,'#08050A',.2),_bao_gan,z=(1.02,1.2),at=(960,740),to=(1040,720))),
 (71,B('buong',lambda t,u:D.bao_tai(t,240,990,1.05,dong=.3*(u>2)),ng('loc',560,1010,1.5,vai='LOC',bieu='gian',dang='quy',voi_trai=(270,740),liec=9),z=(1.04,1.16),at=(520,720))),
 (72,B('buong',_nambuong(sang=True,phu=True),ng('loc',1220,1000,1.55,bieu='so',dang='quy',liec=-11,nghieng=-8),den(1560,772,.8),z=(1.06,1.22),at=(900,700))),
 (73,B('buong_mo',_tay_long,z=(1.04,1.2),at=(860,680),to=(720,720))),
]
def _cham_nut(t,u):
    return (D.bao_tai(t,1180,1010,1.9,dong=.8*(u<1.2))+H.ban_om(890+150*em(u/1.1),560,1.6,'#D9A67E',lat=True,xoay=-10,tu=(-200,1200),khuyu=(360,880),ao='#4C3B2C'))
def _chop_co(t,u):
    v=em((u-.15)/.25); j=5*math.sin(t*43)*v
    return (H.ban_om(1060+j,615,2.0,'#D9A67E',lat=True,xoay=-12,tu=(-200,1100),khuyu=(420,800),ao='#4C3B2C')
            +H.ban_om(1010+(1-v)*500+j,610-(1-v)*200,2.2,'#C28C66',xoay=28,tu=(2200,200),khuyu=(1700,300),ao='#3E4A48'))
C3[14]=[
 (74,B('buong_mo',_cham_nut,z=(1.0,1.12),at=(940,680))),
 (75,B('buong_mo',lambda t,u:D.bao_tai(t,960,1030,2.4,tho_=em((u-1.2)/.6)),L(D.phu_,'#04020A',.22),z=(1.0,1.2),at=(960,700))),
 (76,B('buong_mo',_chop_co,mt('loc',1460,300,1.8,'gian','LOC',liec=-9,rot=-10),z=(1.04,1.14),at=(1050,560),rung=.35)),
 (77,B('buong',L(D.bao_tai,260,990,1.0),ng('loc',480,1010,1.5,bieu='gian',dang='quy',liec=10),ng('khang',1180,1010,1.45,bieu='so',nghieng=12,di=(800,1380),dur=1.0),z=(1.02,1.12),at=(760,700))),
]
def _gian(t,u): return D.ba_nam(720,770,1.0,xac=True,phu=True)+H.den(t,800,1010,.55)
def _chuon(t,u):
    k=math.sin(t*3.4)
    return (D.bong_nguoi(t,900,940,1.25,mieng=False)+H._n(f'M{960},{640} L{1080+30*k},{780+70*k}','#08080A',30)+el(1090+30*k,800+70*k,50,24,'#2E2014',8)
            +p('M960,860 H1340 L1310,950 H990Z','#4A3420',9)+el(1150,862,190,26,'#B89A5A',7)+''.join(el(1150+x,880+((t*220+x*7)%90),9,12,'#B89A5A',0) for x in (-200,-170,190,205)))
def _chay(t,u):
    d=420*em(u/1.6)
    return (ng('vo_bat',560-d,990,1.45,'am',bieu='so',di=(560,120),dur=1.6,tt=(120,30),tp=(-120,-30))(t,u)+ng('dan1',1420+d,990,1.45,'am',bieu='so',nghieng=12,tt=(140,20),tp=(-140,-20))(t,u)
            +ng('khang_be',1640+d*.5,1010,1.2,'am',bieu='khoc',nghieng=10)(t,u))
C3[15]=[
 (78,B('buong',_gian,ng('me',180,1010,1.45,bieu='buon',dang='quy',liec=9),ng('khang',1290,1010,1.45,bieu='so',dang='quy',liec=-9),z=(1.0,1.1),at=(780,660))),
 (79,B('buong_mo',mt('me',800,500,2.8,'nham',rot=13),den(1600,1000,.8),z=(1.02,1.1),at=(860,500))),
 ('Con thức',B('buong_mo',mt('me',800,500,3.0,'so','ME',rot=3,liec=10),den(1600,1000,.8),z=(1.06,1.14),at=(860,500))),
 (80,B('bep',ky_uc(cu(560,990,1.65),lambda t,u:D.khoi_nguoi(t,1220,780,1.5,u)),z=(1.02,1.14),at=(960,660))),
 (81,B('tranh',ky_uc(L(D.khiu_xac,960,940,1.25),_chay),z=(1.0,1.14),at=(960,620),rung=.0)),
 (82,B('chuong',_chuon,lambda t,u:D.lon_(t,520,980,1.3)+D.lon_(t,1560,1000,1.2,lat=True),z=(1.02,1.16),at=(1000,700))),
 (83,B('chuong',mt('vo_bat',420,600,2.1,'khoc',liec=9,ls='dem'),mt('bat_xac',1280,500,2.6,'cuoi',ls='dem'),z=(1.02,1.14),at=(980,540))),
 ('Bà vợ thưa',B('chuong',mt('bat_xac',960,490,3.6,'cuoi',ls='dem'),lambda t,u:D.hoi_trang(t,(120,800),(940,690),em(u/.5)),z=(1.0,1.22),at=(960,500))),
]
