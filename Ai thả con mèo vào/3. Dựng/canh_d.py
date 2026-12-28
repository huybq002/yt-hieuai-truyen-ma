"""Góc máy đoạn 31–44."""
import random
from khung_canh import *
from canh_c import _liep,_cuaso,_bo_lui,_vai_nen,khang_quy,den_gam_nho
C3={}
def _nen(o=.2,c='#04040C'): return L(D.phu_,c,o)
def _me_nam(x=900,y=950,sc=1.3,bieu='hon',liec=0,mo=0.0):
    return lambda t,u:D.chieu(x,y,1100,90)+D.nam('me',x,y,sc,bieu=bieu,liec=liec,mo=mo,nhap=3*math.sin(t*1.2))
def _xanh(x,y,sc=1.0): return den(x,y,sc,.85,'#5CFFB0')
def _moi_loc(t,u,x=760,y=520,s=3.0,bieu='buon',vai='LOC'):
    return mt('loc',x,y,s,bieu,vai,liec=5,lech=18)(t,u)
# ---------- 31 ----------
def _loc_bet(t,u): return ng('loc',760,1000,1.6,'lua',vai='LOC',bieu='buon',dang='quy',lech=18,nghieng=-16,tt=(150,-30),tp=(-150,-20))(t,u)+D.cuoc(1140,1000,1.1,r=86)
def _cong_con(t,u):
    k=14*abs(math.sin(t*7))
    s=p('M-10,830 C500,780 1400,790 1930,840 V1100 H-10Z','#1E1A12',10)+H._n('M-10,830 C500,780 1400,790 1930,840','#3A3424',16)
    x=820+200*em(u/5.0)
    return s+ng('me',x,830+k*0,1.45,'dem',bieu='khoc',nghieng=16,flip=False,tt=(30,70),tp=(-30,70))(t,u)+ng('khang_be',x-70,700-k,0.9,'dem',bieu='nham',nghieng=30)(t,u)
def _cai_bong(t,u):
    v=em(u/2.4)
    return (D.bong_nguoi(t,960,1080,1.9+.1*v,mieng=False,o=.88)+mt('khang',360,720,2.0,'buon',liec=6,ls='dem')(t,u)+mt('loc',1580,760,1.9,'nham',ls='dem',lech=16)(t,u))
C3[31]=[
 (188,B('buong_mo',_loc_bet,_xanh(1500,1040,.9),z=(1.02,1.14),at=(860,700))),
 (189,B('ngo',ky_uc(_cong_con),mua_(.45,240),z=(1.02,1.16),at=(960,640))),
 (190,B('buong_mo',mt('khang',960,500,3.0,'gian','KHANG',liec=-7),om(1400,880,2.0,xoay=30),z=(1.02,1.14),at=(980,540))),
 (191,B('buong_mo',lambda t,u:mt('loc',960,520+80*em(u/.8),3.1,'nham',rot=12*em(u/.8),lech=18)(t,u),z=(1.02,1.14),at=(960,560))),
 (192,B('buong_mo',_cai_bong,L(D.phu_,'#04060E',.12),z=(1.0,1.14),at=(960,440))),
]
# ---------- 32 ----------
def _thim(t,u,x=960,**k):
    k.setdefault('bieu','buon')
    return ng('hoi',x,1020,1.7,'dem',vai='HOI',**k)(t,u)+D.non(x,1020-1.7*440-16,.85)+D.den_bao(t,x+170,860,.9)
def _thim_vao(t,u):
    k=math.sin(t*3.2)*26
    x=1500-500*em(u/4.0)
    return ng('hoi',x,940,1.1,'dem',vai='HOI',bieu='buon',di=(1500,1000),dur=4.0)(t,u)+D.non(x,940-1.1*440-12,.55)+D.den_bao(t,x-100+k,840,.7)
def _cua_go(mo=0.0):
    def f(t,u):
        return (p('M-20,-20 H760 V1100 H-20Z','#3E2614',12)+''.join(H._n(f'M{x},-20 V1100','#24150A',8) for x in range(150,720,140))+p('M700,-20 h70 v1120 h-70Z','#4A2E1A',10))
    return f
def _xac_cuoi(t,u): return D.mat_xam(960,450,1.75,mo=min(1,.25+1.4*am('XAC',t)),xoay=-20*(1-em(u/.6))+2,fx=-40*(1-em(u/.6)),liec=4)
def _thim_day(t,u):
    v=em(u/1.6)
    return (_cua_go()(t,u)+_thim(t,u,1320,bieu='cuoi')+H.canh_tay((1330,760),(1060,720),(800-30*v,660),'#C99470','#46403A',4))
def _vo_chau(t,u):
    v=em(u/.6)
    return (mt('khang',760,500,3.0,'sung',liec=9,run=5)(t,u)+D.tay_xam((2100,1300),(1700,900),(1500-200*v,760),'#D9A67E','#4C3B2C',5)+D.chau(1360-200*v,760,1.6))
def _go_chau(t,u):
    k=abs(math.sin(u*9.0)); j=14*math.sin(t*50)*(k<.3)
    return (mt('khang',960,420,2.4,'khoc','KHANG',run=6)(t,u)+D.chau(960+j,860,2.2)+H.canh_tay((180,1200),(380,900),(640,830),'#D9A67E','#4C3B2C',5)+D.dao_cau(1180+60*k,700-120*k,1.8)
            +H.canh_tay((1760,1200),(1600,820-60*k),(1300+60*k,700-120*k),'#D9A67E','#4C3B2C',5)+(''.join(H._n(f'M{960+a},{760+b} l{a*.3:.0f},{b*.3:.0f}','#F4E8C8',10,.9) for a,b in ((-330,-110),(-360,30),(350,-120),(380,40))) if k<.25 else ''))
def _thim_chay(t,u):
    v=em(u/1.8)
    x=1100+800*v
    roi=em((u-.3)/.7)
    return (ng('hoi',x,940-150*v,1.3-.4*v,'dem',bieu='so',nghieng=18,run=4,tt=(140,10),tp=(-140,-30),o=1-.5*v)(t,u)+D.den_bao(t,1000,700+280*roi,1.0,tat=roi>.95))
def _tat_cuoi(t,u):
    v=em((u-.3)/.8)
    return D.mat_xam(960,450,1.8+.25*v,mo=.7*(1-v),xoay=30*(1-em(u/.6))*0,liec=0,fx=-30*(1-em(u/.7)))+D.phu_('#000',.45*v)
C3[32]=[
 (193,B('ngo',_thim_vao,mua_(.4,240),z=(1.02,1.16),at=(1150,600))),
 (194,B('buong_mo',_xac_cuoi,Q(960,460,560,440,.18,'#E8A050'),z=(1.0,1.16),at=(960,480))),
 (195,B('ngoai_cua',_thim_day,mua_(.4,170),z=(1.02,1.14),at=(1080,620))),
 (196,B('buong_mo',_vo_chau,z=(1.02,1.14),at=(960,560))),
 (197,B('buong_mo',_go_chau,z=(1.02,1.12),at=(960,620),rung=.0)),
 (198,B('ngo',_thim_chay,mua_(.45,260),z=(1.0,1.12),at=(1100,700))),
 (199,B('buong_mo',_tat_cuoi,L(D.phu_,'#080410',.16),z=(1.0,1.14),at=(960,480))),
]
# ---------- 33 ----------
def _thoi(t,u,x=560):
    s=D.ba_ngoi(x,1000,1.15,mo=.6,quay=.9,xoay=-7,fx=40,liec=8)
    R=random.Random(3)
    for i in range(16):
        v=((t*1.3+i/16)%1); yy=640+R.uniform(-30,60)+v*180+40*math.sin(t*6+i)
        s+=H._n(f'M{x+90+v*900:.0f},{yy:.0f} q50,{14*math.sin(t*5+i):.0f} {120},6','#DCEEF4',7,.55*math.sin(v*math.pi))
    return s
def _den_det(t,u,x=960,y=1000,sc=2.2,c=None):
    lech=c if c is not None else em(u/1.0)
    f=nhieu(t,9,3)
    return (el(x,y-10,420,50,'#000',0,'opacity=".4"')+H.den(t,x,y,sc,tat=0)
            +G(x,y-134*sc,sc,f'<path d="M-14,0 C{-6+30*lech:.0f},{-30*(1-lech)-8:.0f} {30+80*lech:.0f},{-70*(1-lech)-12:.0f} {10+80*lech+5*f:.0f},{-92*(1-lech)-6+4*f:.0f} C{26+60*lech:.0f},{-40*(1-lech)+2:.0f} 26,-4 14,0Z" fill="#FF9A32"/>'+el(3*lech,-6,7,8,'#FFF0C0'))
            +quang(x,y-200,420,320,'#FF9A32',.3*(1-.4*lech)))
def _che(t,u,suong=0.0):
    v=em(u/.8)
    s=D.phu_('#000',0)+H.den(t,960,1030,2.3,tat=.8+.2*nhieu(t,8,2))
    for dau,lat in ((-1,False),(1,True)):
        x=960+dau*(560-330*v)
        s+=H.ban_om(x,690,3.0,'#D9A67E',lat=(dau<0),xoay=dau*16,tu=(960+dau*1100,1200),khuyu=(960+dau*700,1050),ao='#4C3B2C')
    if suong:
        k=em((u-.3)/1.8)
        for i in range(8):
            a=(720+i*24, 1200-i*24)
            for bx in (760+i*20,1160-i*20):
                s+=el(bx,520+abs(i-3.5)*16,12,9,'#EAF6FA',0,f'opacity="{k:.2f}"')
        for i in range(30):
            R=random.Random(i); bx=R.choice((R.randint(690,900),R.randint(1020,1230))); s+=el(bx,R.randint(500,720),4,4,'#F4FCFF',0,f'opacity="{k*.9:.2f}"')
        s+=D.suong_tho(t,520,600,5)
    return s
def _quy_doi(t,u):
    v=em(u/.9)
    return (D.mat_xam(960,400+140*v,1.45,mo=min(1,.15+1.4*am('XAC',t)),xoay=6)+H.den(t,960,1070,1.7)+H.ban_om(720,930,2.0,'#D9A67E',lat=True,xoay=14)+H.ban_om(1200,930,2.0,'#D9A67E',xoay=-14))
def _hai_vong(t,u):
    v=em(u/1.4)
    s=H.den(t,960,1040,2.0)
    for dau,lat in ((-1,True),(1,False)):
        s+=H.ban_om(960+dau*190,780,2.5,'#D9A67E',lat=(dau<0),xoay=dau*16)
    for dau in (-1,1):
        x=960+dau*(820-430*v)
        s+=H.ban_om(x,720,3.3,'#A2A89A',lat=(dau<0),xoay=dau*12,tu=(960+dau*1200,300),khuyu=(960+dau*900,900),ao='#CBC7BA')
    return s
def _ao_toi(t,u):
    v=em((u-.15)/.45)
    return (D.ba_ngoi(720,1000,1.2,mo=.5,khan=False,xoay=6)+D.ao_toi(720+600*(1-v),450-500*math.sin(v*math.pi)*.3+10,1.25)
            +ng('loc',1350,1010,1.55,'lua',bieu='gian',nghieng=-14*v,tt=(-60,10),tp=(-230,-40),lech=14)(t,u)+H.den(t,1680,1040,1.1,tat=.4+.6*em((u-.7)/.6)))
C3[33]=[
 (200,B('buong_mo',_thoi,L(D.chieu,1600,1010,500,60),z=(1.02,1.12),at=(960,680))),
 (201,B('gam',_den_det,L(D.phu_,'#000',.1),z=(1.0,1.18),at=(1000,800))),
 (202,B('buong_mo',_che,z=(1.02,1.14),at=(960,760))),
 (203,B('buong_mo',lambda t,u:_che(t,u,1.0),z=(1.1,1.3),at=(960,660))),
 (204,B('buong_mo',_quy_doi,z=(1.0,1.14),at=(960,600))),
 (205,B('buong_mo',_hai_vong,z=(1.02,1.16),at=(960,780))),
 (206,B('buong_mo',_ao_toi,mua_(.0),z=(1.02,1.12),at=(960,620),rung=.3)),
]
# ---------- 34 ----------
def _duoi_gam(t,u,*lop_):
    """nhìn vào gầm giường: ván giường phía trên, hai chân giường, nền đất"""
    s=p('M-10,620 H1930 V1090 H-10Z','#2A1B10',0)+''.join(H._n(f'M{a},{700+b} h{90}','#3C2918',9) for a,b in ((200,60),(700,200),(1200,90),(1600,260),(420,320),(1000,340)))
    s+=p('M-10,-10 H1930 V220 H-10Z','#1A0F08',0)+p('M-10,180 H1930 V300 H-10Z','#4A2E1A',11)+''.join(H._n(f'M{a},30 V180','#2E1D11',12) for a in range(80,1920,170))
    s+=''.join(x(t,u) if callable(x) else x for x in lop_)
    return s+p('M40,290 h120 v640 h-120Z M1760,290 h120 v640 h-120Z','#3A2416',11)
def _cuoc_gam(t,u):
    k=abs(math.sin(u*3.6))
    return _duoi_gam(t,u,D.ho(1200,980,300),H.den(t,1600,960,1.0,tat=.75,mau='#5CFFB0'),
        lambda t,u:ng('loc_tran',720,1010,1.7,'dem',bieu='gian',dang='quy',nghieng=18*k+6,voi_phai=(1040,740+170*(1-k)),voi_trai=(980,700+160*(1-k)),run=2)(t,u),
        lambda t,u:D.cuoc(1100,660+170*(1-k),1.2,r=-52+44*(1-k)))
def _cham_sanh(t,u):
    hit=.55
    y=680+220*em(u/hit) if u<hit else 900-40*math.sin(min(1,(u-hit)*5)*math.pi)
    s=_duoi_gam(t,u,D.ho(960,960,420),lambda t,u:D.hu(960,1110,1.5),lambda t,u:D.cuoc(960,y-60,1.5,r=-30))
    if u>hit: s+=''.join(H._n(f'M{960+a},{860+b} l{a*.5:.0f},{b*.5:.0f}','#FFE8B0',9,1-em((u-hit)/1.2)) for a,b in ((-150,-50),(-90,-130),(100,-130),(160,-40)))
    if u>1.0: s+=mt('loc',300,520,2.2,'cuoi',liec=9,lech=14,ls='dem')(t,u)
    return s
def _gap_nguoc(t,u):
    v=em(u/1.8)
    return (_duoi_gam(t,u,D.ho(960,1000,420),lambda t,u:D.dau_lon(t,1100,-260+720*v,1.35,mo=.25,liec=-5),mt('loc_tran',480,760,2.0,'so',liec=9,ls='dem'),H.den(t,1620,960,1.0,mau='#5CFFB0')))
def _nguoc_sat(t,u): return _duoi_gam(t,u,mt('loc_tran',520,720,2.6,'so',liec=10,run=4,ls='dem'),lambda t,u:D.dau_lon(t,1180,520,1.75,mo=min(1,.12+1.3*am('XAC',t)),liec=-9))
def _keo_chan(t,u):
    v=em((u-.5)/.9)
    return (_duoi_gam(t,u,lambda t,u:D.dau_lon(t,1500,520,1.1,mo=.2,liec=-9))+ng('loc_tran',700-520*v,1010,1.7,'dem',bieu='sung' if u>.5 else 'so',nghieng=84)(t,u)
            +H.ban_om(590-520*v,920,2.2,'#D9A67E',lat=True,xoay=-8,tu=(-300,700),khuyu=(0,900),ao='#4C3B2C'))
def _quay_theo(t,u):
    x=1200-640*em(u/1.6)
    return _duoi_gam(t,u,lambda t,u:D.dau_lon(t,960,470,1.6,mo=.2,liec=(x-960)/26),lambda t,u:mt('khang',x,880,1.7,'so',ls='dem',liec=(960-x)/40)(t,u))
C3[34]=[
 (207,B('gam',_cuoc_gam,z=(1.02,1.12),at=(960,700),rung=.1)),
 (208,B('gam',_cham_sanh,z=(1.02,1.14),at=(960,800))),
 (209,B('gam',_gap_nguoc,z=(1.0,1.1),at=(960,560))),
 (210,B('gam',_nguoc_sat,L(D.phu_,'#04100C',.14),z=(1.02,1.18),at=(1060,560))),
 (211,B('gam',_keo_chan,z=(1.02,1.1),at=(800,700),rung=.1)),
 (212,B('gam',_quay_theo,z=(1.04,1.18),at=(960,560))),
]
# ---------- 35 ----------
def _om_hu(t,u):
    x=520+620*em(u/2.6)
    return p('M1450,160 H1800 V900 H1450Z','#0E1726',10)+ng('loc_tran',x,1010,1.7,'lua',bieu='cuoi',nghieng=14,di=(520,x),dur=.1,tt=(120,60),tp=(-60,70),lech=16,run=2)(t,u)+D.hu(x+40,800,.85,niem=True)
def _chan_cua(t,u):
    v=em((u-.3)/.8)
    return (xac(960,1030,1.45,vai='XAC',mo=.1,P=(120+90*v,-210-80*v),T=(-120-40*v,-200))(t,u))
def _ngap_ngung(t,u):
    return (D.chieu(420,960,800,70)+D.nam('me',420,960,.95,bieu='hon')+mt('loc',1180,480,2.8,'buon','LOC',liec=-9 if (u%2.0)<1.0 else 6,lech=18)(t,u)+D.hu(1180,1100,1.5,niem=True))
def _gat_sau(t,u):
    k=abs(math.sin(max(0,u-.3)*2.6))
    return D.mat_xam(960,420+150*k,1.7,mo=min(1,.1+1.4*am('XAC',t)),xoay=2,liec=0)+D.phu_('#000',.1*k)
def _giat_hu(t,u):
    v=em((u-.3)/.5)
    return (mt('khang',1420-60*v,520,2.6,'gian',liec=-10,rot=8)(t,u)+mt('loc',420,520,2.5,'so',liec=10,lech=16,rot=-6)(t,u)+D.hu(860+420*v,1090,1.6)
            +H.ban_om(720+420*v,880,2.4,'#D9A67E',lat=True,xoay=-20)+H.ban_om(1010+420*v,900,2.4,'#D9A67E',xoay=24))
def _vat_lon(t,u):
    j=18*math.sin(t*11)
    return (xac(1640,900,.9,liec=-9,xoay=-12)(t,u)+ng('loc_tran',600+j,1010,1.6,'lua',vai='LOC',bieu='gian',dang='quy',nghieng=22,voi_phai=(840,900),lech=16)(t,u)
            +ng('khang',1180-j,1010,1.5,'lua',bieu='so',dang='quy',nghieng=-20,voi_trai=(940,900))(t,u)+D.hu(890+90*math.sin(t*5),1030,.75))
def _nguc(t,u):
    v=max(0,math.sin(u*2.2*(1-.12*u)))
    s=D.chieu(960,900,1900,180)+p(f'M160,900 C220,{640-70*v:.0f} 700,{500-130*v:.0f} 1100,{600-80*v:.0f} C1500,680 1760,760 1780,900Z','#4C4450',11)
    s+=H._n(f'M520,{660-60*v:.0f} q330,{-90-40*v:.0f} 640,6','#2E2832',10)
    return s+G(360,610,1.9,ron.mat_nguoi('me',bieu='hon',mo_mieng=.15*v,liec=0,chop=0),r=-76)
C3[35]=[
 (213,B('buong_mo',_om_hu,z=(1.02,1.12),at=(960,640))),
 (214,B('cua',_chan_cua,z=(1.02,1.14),at=(960,520))),
 (215,B('buong_mo',_ngap_ngung,z=(1.02,1.14),at=(940,580))),
 (216,B('buong_mo',_gat_sau,Q(960,460,520,440,.16),z=(1.0,1.16),at=(960,520))),
 (217,B('buong_mo',_giat_hu,z=(1.02,1.1),at=(960,660),rung=.3)),
 (218,B('buong_mo',_vat_lon,den(200,1040,.9),z=(1.02,1.12),at=(960,700),rung=.4)),
 (219,B('buong_mo',_nguc,den(1720,1040,.7),z=(1.02,1.18),at=(800,650))),
]
# ---------- 36 ----------
def _cot(x=420,w=240): return L(H.cot_truoc,x,w)
def _nap_cot(t,u):
    return (D.ba_ngoi(1320,1040,1.35,quay=.95,xoay=6,fx=44,liec=9,mo=.1)+mt('khang',560,640,2.1,'so',liec=9)(t,u)+H.cot_truoc(300,300))
def _xua(t,u):
    k=math.sin(t*6)
    return ('<g filter="url(#f_am)">'+D.ba_ngoi(1040,940,1.3,xac=False,T=(-30,-120),P=(46+8*k,-200+34*k),miem=True,mat_mo=True,quay=.5,xoay=5)+D.ong_trau(1000,790,1.0)+D.chia(1100,700+34*k,1.0,r=-20)
            +ng('khang_be',520,950,1.3,'am',vai=None,bieu='cuoi' if (t%1.4)<.7 else 'thuong',liec=9)(t,u)+'</g>'+D.phu_('#6A4410',.14))
def _bung(t,u):
    k=max(0,1-abs(u-.55)/.12)
    s=H.ban_om(1100,580,3.6,'#D9A67E',lat=True,xoay=-4,tu=(-200,1000),khuyu=(400,900),ao='#4C3B2C')
    if u>.5: s+=''.join(el(1340,470,60+i*70*em((u-.55)/.9),40+i*50*em((u-.55)/.9),'none',0,f'stroke="#E8DCC0" stroke-width="7" opacity="{.8*(1-em((u-.55)/1.2)):.2f}"') for i in range(3))
    return s+G(1340,470+20*k,1.0,el(0,0,18,26,'#E8C8B0',5),r=30-40*k)
def _quay_phat(t,u):
    v=em((u-.25)/.14)
    return D.mat_xam(960,450,1.7,mo=.1,xoay=26*v,fx=-60*(1-v)+44*v,liec=12*v,than_=True)
def _nuoc(t,u):
    v=em((u-.4)/1.8)
    bieu='khoc' if u<1.9 else 'gian'
    return mt('khang',960,500,3.6,bieu,liec=-4)(t,u)+D.giot(840,500+330*v,1.3)+D.giot(1085,500+300*em((u-.9)/1.8),1.1)
C3[36]=[
 (220,B('buong_mo',_nap_cot,den(1800,1040,.8),z=(1.02,1.12),at=(860,620))),
 (221,B('bep',_xua,z=(1.02,1.14),at=(880,680))),
 (222,B('buong_mo',_bung,z=(1.02,1.2),at=(1200,540))),
 (223,B('buong_mo',lambda t,u:D.mat_xam(960,450,1.7,mo=.1,xoay=24*em((u-.2)/.14),fx=-70*(1-em((u-.2)/.14))+40*em((u-.2)/.14),liec=12*em((u-.2)/.14)),_xanh(300,1040,.9),z=(1.0,1.16),at=(960,480),rung=.0)),
 (224,B('buong_mo',_nuoc,z=(1.02,1.18),at=(960,500))),
 (225,B('buong_mo',lambda t,u:D.mat_xam(960,450,1.8,mo=.55+.15*math.sin(t*2),xoay=-13,liec=6),Q(960,480,620,520,.3,'#38E8A0'),L(D.phu_,'#0A2418',.14),z=(1.0,1.2),at=(960,500))),
]
# ---------- 37 ----------
def _bung_lai(t,u):
    k=max(0,1-abs(u-.5)/.15)
    return (D.ba_ngoi(1320,1040,1.35,quay=.95,xoay=6,fx=44,liec=9,mo=.1)+mt('khang',520,660,1.9,'so',liec=10)(t,u)+H.cot_truoc(280,280)
            +H.ban_om(800,720,1.6,'#D9A67E',lat=True,xoay=-10)+(el(940,690,46,30,'none',0,'stroke="#E8DCC0" stroke-width="7" opacity=".8"') if k>0 else ''))
def _nghieng_cho(t,u):
    v=em((u-.2)/2.2)
    return D.mat_xam(960,450,1.75,mo=.08,xoay=-22*v,fx=36*v,liec=-9*v)
def _buoc_ra(t,u):
    v=em((u-.6)/1.2)
    return (D.ba_ngoi(1500,1000,1.1,xoay=-18,fx=30,liec=-9,mo=.15)+H.cot_truoc(520,200)+ng('khang',520+330*v,1020,1.75,'lua',bieu='khoc',nghieng=6*math.sin(t*3),di=(520,850),dur=2.0,o=1)(t,u))
def _liem_moi(t,u,x=960,y=430,sc=2.3):
    k=math.sin(min(max(u-.3,0)*1.7,2*math.pi)*1.0)
    s=D.mat_xam(x,y,sc,mo=.35,liec=-3,xoay=-6)
    return s+G(x,y,sc,p(f'M{-26+34*k:.0f},66 C{-20+40*k:.0f},110 {22+40*k:.0f},110 {26+34*k:.0f},68Z','#8A5A64',6)+H._n(f'M{34*k:.0f},72 v24','#5A3440',4),r=-6)
C3[37]=[
 (226,B('buong_mo',_bung_lai,den(1800,1040,.8),z=(1.02,1.14),at=(960,640))),
 (227,B('buong_mo',_nghieng_cho,L(D.phu_,'#04080E',.16),z=(1.0,1.18),at=(960,480))),
 (228,B('buong_mo',mt('khang',960,500,3.4,'so',liec=-9),z=(1.02,1.16),at=(960,480))),
 (229,B('buong_mo',mx(960,440,1.75,'XAC_BA',.12,xoay=-18),Q(960,460,560,460,.24,'#E8A050'),z=(1.0,1.16),at=(960,470))),
 (230,B('buong_mo',_buoc_ra,den(1780,1040,.8),z=(1.02,1.12),at=(900,660))),
 (231,B('buong_mo',_liem_moi,L(D.phu_,'#10060A',.12),z=(1.0,1.2),at=(960,590))),
]
# ---------- 38 ----------
def _tim_giong(t,u):
    k=.3+.3*abs(math.sin(t*7.3)*math.sin(t*2.1))
    return xac(960,1050,1.6,mo=k,xoay=8*math.sin(t*2.6),liec=6)(t,u)
def _doi_giong(vai,xoay=0):
    return lambda t,u:D.mat_xam(960,450,1.75,mo=min(1,.12+1.5*am(vai,t)),xoay=xoay+3*math.sin(t*2.2),liec=4)
def _me_im(t,u):
    return (D.chieu(960,900,1900,200)+D.co_nam('me',760,600,4.2)+G(760,600,4.2,ron.mat_nguoi('me',bieu='hon',mo_mieng=0,liec=0,chop=0),r=-70)+D.phu_('#1A1240',.2))
def _om_dau(t,u,vai='LOC'):
    j=26*math.sin(t*9)
    return (mt('loc',960+j,560,3.0,'so',vai,liec=5*math.sin(t*9),lech=18)(t,u)+H.ban_om(640+j,520,2.8,'#C28C66',lat=True,xoay=26)+H.ban_om(1280+j,520,2.8,'#C28C66',xoay=-26))
def _hit_chu(t,u):
    return (D.mat_xam(520,430,1.4,mo=em((u-.3)/.5),xoay=-6,liec=9)+mt('loc',1400,540,2.4,'sung',liec=-10,lech=16)(t,u)+D.hoi_trang(t,(1400,660),(640,500),em((u-.6)/.6)))
def _do_vat(t,u):
    v=em((u-.2)/.8)
    return (D.chieu(560,960,900,80)+D.nam('me',560,960,1.0,bieu='hon')+ng('loc_tran',1500,990,1.6,'dem',bieu='sung',nghieng=-82*v)(t,u))
C3[38]=[
 (232,B('buong_mo',_tim_giong,den(260,1040,.9),z=(1.02,1.16),at=(960,480))),
 (233,B('buong_mo',_doi_giong('XAC_ME',-8),L(D.phu_,'#100820',.14),z=(1.0,1.16),at=(960,500))),
 (234,B('buong_mo',_me_im,z=(1.02,1.18),at=(820,660))),
 (235,B('buong_mo',_doi_giong('XAC_LOC',8),L(D.phu_,'#201008',.14),z=(1.0,1.16),at=(960,500))),
 (236,B('buong_mo',_om_dau,z=(1.02,1.14),at=(960,540),rung=.1)),
 (237,B('buong_mo',_hit_chu,z=(1.02,1.12),at=(960,540))),
 (238,B('buong_mo',_do_vat,den(1000,1040,.7),z=(1.02,1.1),at=(960,700))),
]
# ---------- 39 ----------
def _dem(chi):
    def f(t,u):
        # tay chỉ: -1 trái (mẹ), 0 giữa (chú), 1 vào bóng tối
        tx,ty={1:(520,820),2:(1420,830),3:(None,None)}[chi] if chi<3 else (None,None)
        if chi==3:
            a=em(u/2.2); tx=520+1000*a; ty=420+60*math.sin(a*6)
        s=D.ba_dung(960,1060,1.25,mo=min(1,.1+1.4*am('XAC',t)),liec=(tx-960)/50,xoay=(tx-960)/70,P=(150,-240),T=(-60,-100))
        s+=D.chieu(360,1000,620,50)+D.nam('me',360,1000,.8,bieu='hon')+D.chieu(1580,1000,620,50)+D.nam('loc_tran',1580,1000,.8,bieu='hon')
        s+=D.tay_xam((1040,620),((1040+tx)/2,(600+ty)/2-40),(tx,ty),'#A2A89A','#CBC7BA',6)
        d=1 if tx>960 else -1
        s+=G(tx+d*30,ty+8,2.2,ron.union_(['M-30,-30 C-10,-44 30,-34 36,-6 C38,22 10,36 -18,28 C-40,18 -44,-14 -30,-30Z','M16,-18 C40,-18 74,-14 88,-2 C90,12 76,14 66,10 C48,8 26,12 12,10Z'],'#A2A89A',9),lat=(d<0),r=math.degrees(math.atan2(ty-620,abs(tx-1040)+1))*d)
        return s+D.phu_('#04040C',.12)
    return f
def _chum_nap(t,u,*them):
    s=D.chum_(960,1080,1.7,nap=False)
    return s+''.join(x(t,u) if callable(x) else x for x in them)
def _trong_chum(t,u,x=960,y=620,mat=True):
    """Khang co ro trong chum (mặt cắt), nia đậy hờ bên trên"""
    s=el(x,y+80,520,560,'#3A2416',14)+el(x,y+110,430,460,'#160C06',0)
    s+=ng('khang',x,y+440,1.9,'dem',bieu='so',dang='quy',nghieng=4*math.sin(t*1.5),liec=2*math.sin(t*2),run=2,tt=(70,-60),tp=(-70,-60))(t,u)
    return s+D.nia(x,y-460+4*math.sin(t*3),2.6)
def _khe_nia(t,u,noi):
    """nhìn qua khe nia: chỉ thấy một dải ngang"""
    s=f'<clipPath id="c_nia"><path d="M-20,380 H1940 V700 H-20Z"/></clipPath><rect width="1920" height="1080" fill="#070402"/><g clip-path="url(#c_nia)">'+noi(t,u)+'</g>'
    for y0,y1 in ((-20,380),(700,1100)):
        s+=p(f'M-20,{y0} H1940 V{y1} H-20Z','#6E5428',12)+''.join(H._n(f'M{x},{y0} l120,{y1-y0}','#4A3618',16) for x in range(-200,2000,110))+''.join(H._n(f'M-20,{b} H1940','#8E7038',9) for b in range(y0+60,y1,100))
    return s
def _chan_den(t,u):
    v=em(u/2.4)
    k=abs(math.sin(u*4.2))*(u<2.4)
    s=p('M-20,380 H1940 V600 H-20Z','#1C1410',0)+p('M-20,590 H1940 V700 H-20Z','#3A2A1A',0)
    sc=.9+.7*v
    return s+D.chan_xam(860,600+60*v-40*k,sc*1.2)+D.chan_xam(1080,610+60*v-40*(1-k)*(u<2.4),sc*1.2)
def _mat_ghe(t,u,nhin=False):
    def noi(t,u):
        lc=12*math.sin(u*2.2) if nhin and u<1.8 else 0
        return G(960,600,4.6,H.ba(0,0,1,mo=.1,liec=lc))+D.phu_('#0A1420',.2)
    return _khe_nia(t,u,noi)
def _nia_nhich(t,u):
    v=em((u-.3)/.7)
    return _chum_nap(t,u,lambda t,u:D.nia(960-40*v,1080-600-70*v,2.0),lambda t,u:(G(1080,1080-600-10,1.0,el(0,0,110,40,'#0A0604',0)+el(0,0,46,26,'#E8E4D0',0)+el(4*math.sin(t*4),0,16,18,'#140808',0),r=-6) if v>.5 else ''),lambda t,u:D.tay_xam((1900,100),(1500,200),(1300-20*v,470-70*v),'#A2A89A','#CBC7BA',5))
def _ha_nia(t,u):
    v=em(u/1.0)
    return _chum_nap(t,u,D.nia(960,480-70*(1-v),2.0),lambda t,u:D.chan_xam(1500+500*em((u-1.0)/2.0),1010,1.2)+D.chan_xam(1640+500*em((u-1.3)/2.0),990,1.2))
def _sat_tai(t,u):
    v=em(u/.3)
    return (el(960,700,800,800,'#3A2416',14)+el(960,720,690,700,'#120904',0)+D.mat_xam(1560-240*v,430,1.45,mo=min(1,.08+1.3*am('XAC',t)),liec=-10,xoay=-24)
            +mt('khang',720,640,3.0,'sung',liec=11,run=4,ls='dem')(t,u))
def _dap_chum(t,u):
    v=em((u-.3)/.45)
    s=D.chum_(700,1080,1.7,v=v>.3,nap=False) if v<=.3 else D.chum_(700,1080,1.7,v=True,nap=False)
    if u<.5: s+=D.mong_tay(690,280+260*em(u/.4),2.4,tu=(960,-200),khuyu=(1200,100),ao='#CBC7BA')
    if u>.3:
        for i in range(12):
            R=random.Random(i); a=R.uniform(-1,1)*600*em((u-.3)/.7); b=-R.uniform(100,500)*math.sin(min(1,(u-.3)*1.6)*math.pi)
            s+=G(700+a,800+b,1,p('M-30,-20 L34,-8 8,30Z','#6E3A22',7),r=a)
        s+=ng('khang',900+520*em((u-.3)/1.0),1000,1.6,'dem',bieu='so',nghieng=70*(1-em((u-.9)/.7)),run=3)(t,u)
    return s
C3[39]=[
 (239,B('buong_mo',_dem(1),z=(1.02,1.12),at=(760,640))),
 (240,B('buong_mo',_dem(2),z=(1.02,1.12),at=(1180,640))),
 (241,B('buong_mo',_dem(3),z=(1.0,1.14),at=(960,520))),
 (242,B('bep',_trong_chum,z=(1.0,1.14),at=(960,640))),
 (243,B('bep',lambda t,u:_khe_nia(t,u,_chan_den),z=(1.0,1.12),at=(960,540))),
 (244,B('bep',_nia_nhich,z=(1.02,1.18),at=(1040,480))),
 (245,B('bep',lambda t,u:_mat_ghe(t,u,True),z=(1.0,1.14),at=(960,540))),
 (246,B('bep',_ha_nia,z=(1.02,1.1),at=(1100,620))),
 (247,B('bep',_sat_tai,z=(1.02,1.14),at=(960,560),rung=.4)),
 (248,B('bep',_dap_chum,z=(1.02,1.12),at=(960,700),rung=.5)),
]
# ---------- 40 ----------
def _bo_gam(t,u):
    v=em(u/2.2)
    return _duoi_gam(t,u,H.den(t,1500,960,1.2),lambda t,u:ng('khang',300+760*v,1010,1.6,'lua',bieu='so',dang='quy',nghieng=28,voi_phai=(380+760*v,930),voi_trai=(470+760*v,940))(t,u),lambda t,u:D.hu(470+760*v,990,.7))
def _toc(x,n,y0,dai,t,o=1.0,c='#D8D4C8'):
    R=random.Random(n)
    s=''
    for i in range(n):
        a=x+R.randint(-120,120); l=dai*R.uniform(.6,1.0); k=26*math.sin(t*1.4+i)
        s+=f'<path d="M{a},{y0} C{a+k:.0f},{y0+l*.35:.0f} {a-k:.0f},{y0+l*.7:.0f} {a+k*.6:.0f},{y0+l:.0f}" fill="none" stroke="{c}" stroke-width="{R.randint(4,11)}" stroke-linecap="round" opacity="{o}"/>'
    return s
def _toc_ru(t,u):
    v=em(u/2.6)
    return _duoi_gam(t,u,H.den(t,1600,960,1.0),mt('khang',760,720,2.2,'so',liec=8)(t,u),lambda t,u:_toc(760-60,16,290,120+430*v,t,c='#D8D4C8')+_toc(1180,20,290,180+520*v,t))
def _toc_mui(t,u):
    v=em(u/1.6)
    return mt('khang',960,640,4.2,'nham' if u>1.6 else 'so',liec=0,than_=True)(t,u)+_toc(930,7,-20,330+400*v,t)+_toc(1300,14,-20,700,t)+D.suong_tho(t,980,860,4)
def _tren_giuong(t,u,*them):
    s=D.chong_tre(960,620,1500)
    return s+''.join(x(t,u) if callable(x) else x for x in them)
def _noi_tren(t,u):
    return _tren_giuong(t,u,lambda t,u:D.ba_ngoi(960,620,.95,mo=min(1,.05+1.4*am('XAC',t)),xoay=9,liec=0),ng('khang',960,1060,1.1,'dem',bieu='so',dang='quy',liec=3*math.sin(t*2),tt=(30,-10),tp=(-30,-10))(t,u))
def _vong(t,u):
    v=em((u-.2)/.9)
    return (p(f'M-10,-10 H1930 V{250+120*v:.0f} Q960,{420+260*v:.0f} -10,{250+120*v:.0f}Z','#4A2E1A',14)+''.join(H._n(f'M{a},20 V{240+100*v}','#2E1D11',12) for a in range(80,1920,170))
            +mt('khang',960,860,2.6,'so',liec=4*math.sin(t*3),run=3,ls='dem')(t,u)+''.join(el(400+i*300+40*math.sin(i+t),420+((t*260+i*170)%600),5,8,'#8A7A5A',0,f'opacity="{v:.2f}"') for i in range(5)))
def _tay_lan(t,u):
    v=em(u/2.6)
    x=300+760*v
    return (mt('khang',720,620,2.8,'so',liec=9 if v>.3 else 0,run=3)(t,u)+D.hu(1420,1100,1.3)+D.mong_tay(x+60,600+90*math.sin(t*5)+260*em((u-2.0)/.8),2.3,-30,tu=(x-300,-300),khuyu=(x-140,200),ao='#CBC7BA'))
def _lan_ra(t,u):
    v=em((u-.2)/1.2)
    return _duoi_gam(t,u,lambda t,u:D.tay_xam((300,100),(400,400),(520,700),'#A2A89A','#CBC7BA',6),lambda t,u:ng('khang',820+760*v,1000,1.5,'dem',bieu='so',nghieng=90+360*v,voi_trai=(890+760*v,880))(t,u),lambda t,u:D.hu(960+760*v,1000,.6))
C3[40]=[
 (249,B('gam',_bo_gam,z=(1.02,1.14),at=(960,720))),
 (250,B('gam',_toc_ru,z=(1.02,1.14),at=(940,620))),
 (251,B('gam',_toc_mui,z=(1.02,1.2),at=(960,640))),
 (252,B('buong_mo',_noi_tren,z=(1.02,1.14),at=(960,520))),
 (253,B('gam',_vong,z=(1.02,1.1),at=(960,600),rung=.0)),
 (254,B('gam',_tay_lan,z=(1.02,1.16),at=(900,640))),
 (255,B('gam',_lan_ra,z=(1.02,1.1),at=(1000,720),rung=.2)),
]
# ---------- 41 ----------
def _bac_lui(t,u):
    f=max(.12,.6-.2*u)+.08*nhieu(t,11,4)
    return (el(960,860,620,110,'#000',0,'opacity=".4"')+el(960,760,480,140,'#6E5A3A',12)+el(960,740,420,100,'#2A1E10',9)+H._n('M960,750 q30,-30 60,-90','#2A2018',26)
            +G(1022,650,2.6*f,'<path d="M-16,0 C-32,-20 -20,-50 -5,-64 C-7,-44 2,-40 7,-46 C9,-60 1,-78 -5,-92 C20,-78 34,-40 16,0Z" fill="#FF9A32"/>')+quang(1020,620,520*f+120,380*f+90,'#FF8A30',.35))
def _ban(t,u): return D.ban_tho(t,960,940,1.25,chai=True)
def _chai_sau(t,u):
    return (D.ban_tho(t,1180,940,1.1,chai=True)+xac(1340,1050,1.25,liec=-7)(t,u)+mt('khang',320,760,2.2,'so',liec=9,run=4)(t,u)+H.ban_om(660,900,1.8,'#D9A67E',lat=True,xoay=-10))
def _cho(t,u):
    return (D.ban_tho(t,960,900,1.0,chai=True)+xac(960,1070,1.45,xoay=10,liec=0,cong=.35,mo=.2+.1*math.sin(t*1.5))(t,u)+H.den(t,1520,1040,1.3,tat=.45+.4*nhieu(t,10,3)))
def _phut(t,u):
    tat=1 if u<.55 else 0
    s=H.den(t,960,900,2.4,tat=tat)
    if not tat: s+=''.join(el(960+20*math.sin(u*3+i),560-i*90-u*60,26+i*14,20+i*10,'#9A9A92',0,f'opacity="{max(0,.5-i*.1-(u-.55)*.2):.2f}" filter="url(#r_mo9)"') for i in range(4))
    return s+D.phu_('#000',.68*em((u-.6)/.7))
def _toi_vong(t,u):
    a=u*2.0
    x=960+620*math.sin(a); y=760+150*math.cos(a); k=abs(math.sin(t*9))
    s=D.phu_('#000',.55)+mt('khang',960,600,2.0,'so',ls='dem',liec=12*math.sin(a),run=2)(t,u)
    r=G(x,y,.7+.35*max(0,math.cos(a)),D.ong_trau(0,0,1.0)+D.chia(30,-60+22*k,1.0,r=-24))
    return s+r+D.phu_('#000',.14)+quang(960,540,620,430,'#7A90B0',.2)+(''.join(el(x,y-90,40+i*40,24+i*24,'none',0,f'stroke="#B8C8D8" stroke-width="6" opacity="{(1-k)*.5-i*.12:.2f}"') for i in range(3)))
def _chop_mat(t,u):
    sang=(.3<u<.75) or (1.15<u<2.6)
    return D.mat_xam(960,470,2.3,mo=1.0,liec=0,xoay=6,than_=True)+D.phu_('#C8E0F0' if sang and ((u*14)%1<.2) else '#000',.2 if sang else .94)
def _cham_chan(t,u):
    v=em(u/1.2)
    return (D.phu_('#000',.2)+D.chan_xam(1200,900,3.4,nhon=True)+H.ban_om(690+400*v,890,2.2,'#D9A67E',lat=True,xoay=-4,tu=(-200,1300),khuyu=(200,1000),ao='#4C3B2C')+D.phu_('#04061A',.3))
def _tui_co(t,u):
    v=em((u-1.0)/.9)
    ao=p(f'M{560-240*v:.0f},470 C700,400 900,420 1000,470 L{1060-200*v:.0f},900 L{480-240*v:.0f},920Z','#4C3B2C',11)
    return (ng('khang',960+620*v,1040,1.9,'dem',bieu='so',nghieng=18+10*v,run=3)(t,u)+(ao if u>.9 else '')+H.ban_om(900-260*v,520,2.8,'#A2A89A',lat=True,xoay=14,tu=(-200,100),khuyu=(150,300),ao='#CBC7BA'))
C3[41]=[
 (256,B('gam',_bac_lui,z=(1.02,1.2),at=(960,720))),
 (257,B('buong_mo',_chai_sau,z=(1.02,1.14),at=(1000,620))),
 (258,B('buong_mo',_cho,z=(1.0,1.14),at=(960,500))),
 (259,B('gam',_phut,z=(1.04,1.14),at=(960,620))),
 (260,B('gam',_toi_vong,z=(1.02,1.08),at=(960,700))),
 (261,B('buong_mo',_chop_mat,z=(1.02,1.12),at=(960,520),rung=.3)),
 (262,B('gam',_cham_chan,z=(1.02,1.16),at=(1040,820))),
 (263,B('buong_mo',_tui_co,z=(1.02,1.1),at=(900,620),rung=.3)),
]
# ---------- 42 ----------
def _hai_hoi(t,u):
    v=em((u-1.0)/1.2)
    return (D.phu_('#02030A',.35)+mt('khang',640,560,2.8,'nham',ls='dem',than_=True)(t,u)+(D.suong_tho(t,1360,700,7))
            +f'<g opacity="{.10+.3*v:.2f}">'+D.mat_xam(1420,520,1.6,mo=.3+.25*math.sin(t*2.6),liec=-9,xoay=-10)+'</g>'+D.phu_('#000',.2)+quang(700,520,640,460,'#7A90B0',.16))
def _so_mat(t,u):
    v=em(u/3.2)
    return (mt('khang',960,540,3.6,'nham',ls='dem')(t,u)+D.tay_xam((2100,-300),(1600,0),(1210,170+470*v),'#A2A89A','#CBC7BA',5)
            +G(1120,200+470*v,2.6,ron.union_(['M50,-40 C80,-20 76,30 40,36 C10,30 6,-6 20,-30Z','M20,-30 C-10,-44 -70,-40 -96,-22 C-100,-6 -80,-6 -66,-12 C-40,-20 -4,-12 20,-6Z','M16,-6 C-20,-10 -80,-2 -104,18 C-106,34 -86,30 -72,22 C-44,8 -6,12 22,14Z','M20,14 C-10,18 -60,34 -78,54 C-78,70 -60,64 -48,56 C-24,40 4,34 32,32Z'],'#A2A89A',8))+D.phu_('#04061A',.42))
def _can_moi(t,u):
    return mt('khang',960,540,4.0,'khoc',ls='dem',run=3)(t,u)+D.giot(830,520+200*em(u/2),1.3)+D.mat_xam(1700,400,1.0,mo=.1+1.3*am('XAC',t),liec=-10,xoay=-14)+D.phu_('#04061A',.4)
def _cung_nguoi(t,u):
    v=(max(0,math.sin(min(u,1.0)*math.pi*2))*(u<1.0))
    return mt('khang',960,500+60*v,3.6,'sung' if u>.9 else 'nham',ls='dem')(t,u)+D.phu_('#02030A',.46)
def _cuoi_chop(t,u):
    sang=(.25<u<.65) or u>1.0
    return D.mat_xam(960,450,2.0,mo=.85,xoay=-12,liec=0)+D.phu_('#E8F4FF' if sang and u<1.15 else '#000',.22 if sang and u<1.15 else (.3 if sang else .93))
def _keo_hoi(t,u):
    v=em((u-.2)/.8)*(1-em((u-2.0)/.8))
    s=D.phu_('#02040E',.3)+mt('khang',700,540,3.2,'sung' if u<2.0 else 'nham',ls='dem',run=4)(t,u)+D.hoi_trang(t,(720,710),(1900,520),v)
    if u>1.8:
        k=em((u-1.8)/.4)
        s+=H.ban_om(690,720+500*(1-k),3.0,'#D9A67E',lat=True,xoay=-70)
    return s
C3[42]=[
 (264,B('gam',_hai_hoi,z=(1.02,1.14),at=(960,560))),
 (265,B('gam',_so_mat,z=(1.02,1.14),at=(960,500))),
 (266,B('gam',lambda t,u:D.mat_xam(1180,470,2.4,mo=min(1,.08+1.3*am('XAC',t)),liec=-10,xoay=-18),mt('khang',360,700,2.4,'so',liec=11,ls='dem'),L(D.phu_,'#04061A',.45),z=(1.02,1.14),at=(900,560))),
 (267,B('gam',_can_moi,z=(1.02,1.18),at=(960,560))),
 (268,B('buong_mo',_cuoi_chop,z=(1.0,1.14),at=(960,490),rung=.2)),
 (269,B('gam',_keo_hoi,z=(1.02,1.12),at=(900,580))),
]
# ---------- 43 ----------
def _bao(t,u):
    v=em(u/1.4)
    return D.phu_('#000',.2)+D.bao_diem(960,720,3.4,que=2 if u>1.2 else 0)+H.ban_om(690+100*v,820,2.4,'#D9A67E',lat=True,xoay=-18,tu=(-200,1300),khuyu=(200,1000),ao='#4C3B2C')+D.phu_('#04061A',.25)
def _tay_diem(t,u,x=960,y=900,lua=1.0,nghieng=0.0):
    return (H.ban_om(x-110,y,2.4,'#D9A67E',lat=True,xoay=-20,tu=(-200,1300),khuyu=(200,1100),ao='#4C3B2C')+G(x,y-90,2.6,D.diem(t,0,0,1.0,lua),r=nghieng))
def _que1(t,u):
    lua=em((u-.3)/.2)
    s=D.chieu(560,900,800,80)+D.nam('me',560,900,.95,bieu='hon')+D.chieu(1400,900,800,80)+D.nam('loc_tran',1400,900,.95,bieu='hon')
    return s+D.phu_('#000',.92*(1-lua)+.05)+quang(960,700,900,520,'#FF9A32',.3*lua)+_tay_diem(t,u,960,980,lua)
def _nghieng_lua(t,u):
    k=max(0,math.sin(t*2.6))
    return D.phu_('#000',.25)+quang(960,500,620,480,'#FF9A32',.34)+G(960,760,6.0,D.diem(t,0,0,1.0,1.0),r=22*k)+D.suong_tho(t,960,-20,6)+H.ban_om(850,880,3.0,'#D9A67E',lat=True,xoay=-18)+mt('khang',330,760,2.0,'so',liec=8,ls='lua')(t,u)
def _nhin_len(t,u):
    lua=1-em((u-1.7)/.4)
    s=p('M-10,120 H1930 V260 H-10Z','#3A2416',12)+_toc(1060,22,250,520,t)+D.tay_xam((2100,100),(1700,60),(1500,220),'#A2A89A','#CBC7BA',5)
    return s+mt('khang',520,830,2.2,'so',liec=7,ls='lua')(t,u)+quang(820,700,560,420,'#FF9A32',.34*lua)+_tay_diem(t,u,820,1000,lua)+D.phu_('#000',.9*(1-lua))
def _quet_hut(t,u):
    q=u%0.9
    chay=u>1.9
    x=900+260*em(min(q,.3)/.3)*(not chay)
    s=D.phu_('#000',.55 if not chay else .15)+D.bao_diem(960,820,3.0,que=0)
    if chay: s+=quang(1040,560,700,500,'#FF9A32',.34)+_tay_diem(t,u,1040,840,em((u-1.9)/.2))
    else: s+=H.ban_om(x-90,700,2.4,'#D9A67E',lat=True,xoay=-20+6*math.sin(t*40))+H._n(f'M{x},{690} L{x+150},{640}','#C8A878',14)+el(x+160,636,14,12,'#8A2A1A',5)+(''.join(el(x+170+a,620+b,6,6,'#FFD070',0) for a,b in ((0,-30),(30,-10),(24,24))) if q<.22 else '')
    return s
def _soi_mat(t,u):
    lua=1.0
    return (D.dau_lon(t,1060,430,1.75,mo=.02,liec=-4)+el(1060,286,34,30,'#1A070A',8)+quang(700,700,620,480,'#FF9A32',.3)+_tay_diem(t,u,520,960,lua,18)
            +mt('khang',220,520,2.0,'sung',liec=12,ls='lua')(t,u))
def _thoi_tat(t,u):
    tat=em((u-1.6)/.25)
    s=D.dau_lon(t,1060,430,1.9,mo=min(.3,am('XAC',t)),liec=-4)+el(1060,270,34,30,'#1A070A',8)
    if .9<u<1.9: s+=''.join(H._n(f'M{1000-i*40-(u-.9)*200:.0f},{300+i*70+(u-.9)*300:.0f} l-90,60','#DCEEF4',8,.6) for i in range(4))
    return s+_tay_diem(t,u,520,960,1-tat,-30*em((u-.9)/.6))+D.phu_('#000',.74*tat)+quang(960,460,700,500,'#6A80A8',.18*tat)
C3[43]=[
 (270,B('gam',_bao,z=(1.02,1.14),at=(960,760))),
 (271,B('buong_mo',_que1,z=(1.02,1.1),at=(960,720))),
 (272,B('gam',_nghieng_lua,z=(1.02,1.14),at=(960,520))),
 (273,B('gam',_nhin_len,z=(1.02,1.1),at=(960,520),to=(1020,440))),
 (274,B('gam',_quet_hut,z=(1.02,1.12),at=(960,680))),
 (275,B('gam',_soi_mat,z=(1.02,1.14),at=(860,520))),
 (276,B('gam',_thoi_tat,z=(1.04,1.14),at=(860,540))),
]
# ---------- 44 ----------
def _ga_toi(t,u):
    v=em((u-.4)/.8)
    return D.phu_('#000',.75)+mt('khang',960,540,3.2,'sung' if u<1.4 else 'cuoi',ls='dem')(t,u)+D.phu_('#04061A',.36-.16*v)+quang(960,500,620,460,'#7A90B0',.14)
def _thao_then(t,u):
    v=em((u-.6)/1.8)
    return (p('M-10,100 H1930 V1090 H-10Z','#3E2614',12)+''.join(H._n(f'M{x},110 V1090','#24150A',8) for x in range(140,1920,170))+p('M700,500 H1500 V590 H700Z','#2A1A0E',10)
            +p(f'M{760+520*v:.0f},510 h520 v70 h-520Z','#8E6438',10)+H.ban_om(860+520*v,560,2.6,'#D9A67E',lat=True,xoay=8,tu=(2200,1300),khuyu=(1800,900),ao='#4C3B2C')
            +mt('khang',360,520,2.6,'cuoi',liec=10,ls='dem')(t,u)+D.phu_('#04061A',.3))
def _den_dac(t,u):
    v=em(u/1.8)
    w=40+520*v
    return (p('M-10,-10 H1930 V1090 H-10Z','#3E2614',12)+''.join(H._n(f'M{x},0 V1090','#24150A',8) for x in range(120,1920,170))
            +p(f'M{960-w/2:.0f},80 H{960+w/2:.0f} V1090 H{960-w/2:.0f}Z','#010102',12)+mua(t,.16*v,60)+mt('khang',380,600,2.4,'so',liec=10,ls='dem')(t,u)+D.phu_('#04061A',.08)+quang(520,520,760,560,'#E8A862',.24))
def _sau_lung(t,u):
    v=em((u-.5)/.9)
    return (p('M560,40 H1360 V1090 H560Z','#010102',12)+mt('khang',760,560,3.0,'sung',liec=11 if u>.8 else 0,run=4)(t,u)+f'<g opacity="{v:.2f}">'+D.mat_xam(1520,430,1.35,mo=.9*abs(math.sin(t*5)),liec=-10,xoay=-12)+'</g>'+D.phu_('#04061A',.25))
C3[44]=[
 (277,B('gam',_ga_toi,z=(1.02,1.14),at=(960,520))),
 (278,B('cua',_thao_then,z=(1.02,1.12),at=(900,560))),
 (279,B('cua',_den_dac,mua_(.0),z=(1.0,1.2),at=(960,520))),
 (280,B('cua',_sau_lung,z=(1.02,1.14),at=(1000,520),rung=.0)),
]
