"""Góc máy đoạn 16–30 (đêm canh xác)."""
import random
from khung_canh import *
C3={}
# ---------- dùng lại nhiều ----------
def nam_phu(x=720,y=770): return lambda t,u:D.ba_nam(x,y,1.0,phu=True)
def den_gam_nho(x=800,y=1010,sc=.55): return den(x,y,sc)
def me_nam(x=900,y=1000,sc=1.15,liec=0.0,bieu='hon',phu=False): return lambda t,u:D.chieu(x,y,900,70)+D.nam('me',x,y,sc,bieu=bieu,liec=liec,phu=phu,nhap=4*math.sin(t*1.3))
def khang_quy(x=1420,y=1010,s=1.5,**k):
    k.setdefault('bieu','so'); return ng('khang',x,y,s,dang='quy',**k)
def mk(x=960,y=500,s=3.1,bieu='so',**k): return mt('khang',x,y,s,bieu,**k)
def nen_toi(o=.25): return L(D.phu_,'#04040C',o)
def _vai_phap(t,u,x=960,y=500,sc=1.6):
    """tấm vải trên mặt bà phập lên rồi xẹp"""
    v=max(0,math.sin(min(u,6)*2.0))**2
    return H.vai(x,y-24*v,sc*(1+.045*v),mo=.05+.2*v)
def _den_thang(t,u): return el(960,990,480,56,'#000',0,'opacity=".4"')+H.den(0.0,960,1000,1.9)   # ngọn lửa đứng im phăng phắc
def _cao(t,u): return D.cao_vach(u,80,330,1840,2.6)
# ---------- đoạn 16 ----------
C3[16]=[
 (84,B('buong_mo',_vai_phap,den(1620,1000,.7),z=(1.0,1.14),at=(960,520))),
 (85,B('buong_mo',mt('khang',960,500,3.2,'sung',liec=-9),lambda t,u:(om(700,560,1.8,lat=True,xoay=-40)(t,u) if u<1.1 else ''),z=(1.02,1.18),at=(960,480))),
 (86,B('buong',nam_phu(),ng('me',1140,1000,1.5,vai='ME',bieu='so',dang='quy',liec=-9),khang_quy(1450,1010,1.45,voi_trai=(1180,690),liec=-9),den_gam_nho(),z=(1.04,1.14),at=(1000,720))),
 (87,B('gam',Q(960,880,520,320,.25),_den_thang,z=(1.0,1.16),at=(960,840))),
 (88,B('buong',_cao,nam_phu(),khang_quy(1420,1010,1.4,liec=-10),den_gam_nho(),z=(1.0,1.1),at=(960,540),to=(1040,540))),
 (89,B('buong_mo',lambda t,u:D.bao_tai(t,960,1030,2.3,dong=1.0 if u>.5 else 0),L(D.phu_,'#04020A',.25),z=(1.02,1.2),at=(960,720),rung=.55)),
]
# ---------- đoạn 17 ----------
def _bong_giuong(t,u):
    k=30*math.sin(t*3.1)+14*nhieu(t,5,2)
    return (f'<g transform="translate({k:.0f},0) skewX({k*.12:.1f})" opacity=".62">'+p('M180,620 H1500 V660 H180Z M200,330 H260 V660 H200Z M1440,500 H1480 V660 H1440Z M300,660 h44 v220 h-44Z M1330,660 h44 v220 h-44Z','#020103',0)
            +p('M360,620 C420,520 900,500 1360,620Z','#020103',0)+'</g>'+H.den(t,1620,1000,1.2,tat=.75+.25*nhieu(t,9,4)))
def _ngu(t,u,x=1180):
    v=em(u/1.8)
    return ng('khang',x,1010,1.6,bieu='nham',dang='quy',nghieng=30*v,voi_trai=(x-60,820),voi_phai=(x+60,830))(t,u)
def _mo_ba(t,u):
    return ('<g filter="url(#f_am)">'+D.ba_ngoi(960,860,1.25,xac=False,quay=-.5 if u>.5 else 0,xoay=-8 if u>.5 else 0,mat_mo=u>.5,miem=u>.5,mo=.55*am('BA',t),T=(-20,-150),P=(30,-200))
            +D.ong_trau(935,690,1.0)+D.chia(972,600+14*math.sin(t*7)*(u<.5),1.0,r=-18)+'</g>'+D.phu_('#F4E2B0',.07))
C3[17]=[
 (90,B('buong_mo',_bong_giuong,z=(1.0,1.12),at=(960,600))),
 (91,B('buong',_ngu,nam_phu(),den_gam_nho(),lambda t,u:D.phu_('#000',.45*em((u-.6)/2.0)),z=(1.04,1.22),at=(1100,800))),
 (92,B('hien',_mo_ba,z=(1.02,1.2),at=(960,620))),
 (93,B('buong_mo',L(D.bao_tai,960,1000,2.4,xep=True),L(D.phu_,'#04020A',.2),z=(1.0,1.18),at=(960,860),rung=.1)),
 (94,B('buong_mo',lambda t,u:H.vai(960,900,1.7,mo=.06),lambda t,u:D.meo_ngoi(t,960,560,1.7,uot=True),den(1640,1010,.8),z=(1.0,1.2),at=(960,480),to=(960,420))),
 (95,B('buong_mo',mt('khang',1400,560,2.6,'so','KHANG',liec=-11),lambda t,u:D.meo_ngoi(t,520,900,1.25,uot=True),lambda t,u:H.ban_om(1180-80*em(u/1.6),770,2.0,'#D9A67E',xoay=8),z=(1.02,1.1),at=(960,600))),
]
# ---------- đoạn 18 ----------
def _vai_nen(x=960,y=1000,sc=1.5,mo=.08): return lambda t,u:H.vai(x,y,sc,mo=mo)
def _chup(t,u):
    v=em(u/.9)
    return (H.vai(960,900,1.45,mo=.1)+D.meo_nhay(520+1000*v,540-420*math.sin(v*math.pi),1.15,r=-30+70*v)
            +H.ban_om(660+260*v,610-140*math.sin(v*math.pi*.8),1.6,'#D9A67E',lat=True,xoay=-30,tu=(-200,1200),khuyu=(300,900),ao='#4C3B2C'))
def _det(t,u):
    v=em((u-.2)/1.6)
    mau='#FF9A32' if u<.8 else '#5CFFB0'
    f=1+.1*nhieu(t,8,3)
    return (el(960,990,480,56,'#000',0,'opacity=".4"')+H.den(t,960,1000,1.9,tat=0,mau=mau)
            +G(960,1000-134*1.9,1.9,f'<path d="M-16,0 C{-30-40*v:.0f},{-20+10*v:.0f} {-20-50*v:.0f},{-92*(1-v)-10:.0f} {-6-60*v:.0f},{-92*(1-v)*f-9:.0f} C{10:.0f},{-60*(1-v)-8:.0f} 30,-18 16,0Z" fill="{mau}"/>'+el(-4,-6,7,8,'#F0FFF4',0,f'opacity="{1-.4*v}"'))
            +quang(960,740,520*(1-.6*v),400*(1-.6*v),mau,.4*(1-.5*v)))
def _ngon_ut(t,u):
    v=(1 if 1.0<u<1.25 or 1.6<u else 0)
    s=D.chieu(960,620,1700,460)+H.vai(2100,820,1.3,mo=0)
    s+=G(960,420,3.0,ron.union_(['M-60,-40 C-80,10 -40,70 20,64 C60,56 76,10 66,-30Z','M-52,30 C-66,70 -68,110 -56,126 C-42,136 -36,118 -34,92Z','M-20,50 C-26,96 -26,140 -12,158 C4,170 10,150 6,126 C2,100 4,76 8,58Z','M14,54 C18,96 24,132 40,148 C56,154 60,136 50,118 C42,96 40,72 40,50Z'],'#A2A89A',9)
         +ron.union_(['M44,34 C58,60 72,90 88,108 C104,116 112,100 100,86 C86,70 80,44 66,18Z'],'#A2A89A',9).replace('<path d="M44',f'<path transform="rotate({-16*v} 55 30)" d="M44'),r=-8)
    return s+D.tay_xam((2200,-100),(1700,180),(1010,330),'#A2A89A','#CBC7BA',7)
def _go_chieu(t,u):
    k=abs(math.sin(u*4.4))
    return D.chieu(960,700,1700,380)+D.mong_tay(940,440-90*(1-k),2.2,tu=(2200,-200),khuyu=(1600,100),ao='#CBC7BA')+(''.join(el(a,830,30,8,'#C8B48A',0,'opacity=".5"') for a in (800,900,1000,1100)) if k<.25 else '')
def _ngoay_khong(t,u):
    k=math.sin(t*6.5)
    return (H.ban_om(930,690,2.2,'#A2A89A',lat=True,xoay=10,tu=(-200,1200),khuyu=(360,900),ao='#CBC7BA')
            +H.ban_om(1060+30*math.cos(t*6.5),450+90*k,2.1,'#A2A89A',xoay=24,tu=(2200,1100),khuyu=(1700,760),ao='#CBC7BA'))
C3[18]=[
 (96,B('buong_mo',_vai_nen(),lambda t,u:D.meo_cong(t,960,720-20*em(u/.5),1.7+.2*em(u/1.2)),z=(1.0,1.2),at=(960,480))),
 (97,B('buong_mo',_chup,z=(1.02,1.1),at=(960,500),rung=.5)),
 (98,B('gam',_det,z=(1.0,1.2),at=(960,820))),
 (99,B('buong',nam_phu(),L(D.phu_,'#02030A',.6),mua_(.0),z=(1.04,1.0),at=(960,540))),
 (100,B('buong_mo',_ngon_ut,z=(1.0,1.2),at=(1100,560),to=(1140,660),rung=1.0)),
 (101,B('buong_mo',_go_chieu,z=(1.02,1.1),at=(960,640))),
 (102,B('buong_mo',_ngoay_khong,z=(1.0,1.14),at=(960,600))),
]
# ---------- đoạn 19 ----------
def _dung_len(t,u):
    """cả thân xác thẳng đơ dựng lên từ lưng, không chống tay, vải còn phủ mặt"""
    a=-em((u-.3)/2.4)*90
    body=p('M0,-100 C160,-130 420,-90 620,-60 C660,-40 650,4 610,6 L0,0Z','#C2BEB0',9)
    up=G(0,0,1,p('M-10,-4 C-70,-4 -110,-40 -90,-90 L-70,-360 C-70,-400 60,-400 70,-360 L90,-90 C110,-40 60,-4 10,-4Z','#D9D6CA',9)+H.vai(0,-440,.62,mo=.1),r=-90-a)
    return G(620,760,1.0,body+up)
def _dung_nhin(t,u):
    a=em((u-.2)/2.6)
    up=p('M-100,0 C-110,-120 -90,-300 -70,-330 L70,-330 C90,-300 110,-120 100,0Z','#D9D6CA',9)+H.vai(0,-410,.7,mo=.1+.3*a)
    return G(700,760,1.0,G(0,0,1,up,r=-86*(1-a)))+p('M560,740 C640,690 900,700 1150,730 C1180,760 1160,790 1100,792 L560,790Z','#C9C5B7',9)
def _truot(t,u):
    v=em((u-.1)/1.0)
    return D.mat_xam(960,440,1.65,mo=.1,xoa=True)+(H.vai(960-60*v,440+1200*v*v,1.65,mo=.1) if v<1 else '')+G(1300+300*v,200+900*v*v,1,p('M-90,-60 L100,-40 L80,80 L-100,60Z','#E8E0C8',7),r=100*v)
def _ne(t,u): return D.phen(1560,1960,60)+mt('loc',1650,520,1.7,'so',liec=-10,run=4)(t,u)+D.phen(1700,1960,60)
def _bit(x,y,s,sc,bieu='khoc',**k):
    def f(t,u):
        return (mt('khang',x,y,s,bieu,**k)(t,u)+H.ban_om(x-110,y+150,sc,'#D9A67E',lat=True,xoay=-22)+H.ban_om(x+120,y+180,sc,'#D9A67E',xoay=22))
    return f
C3[19]=[
 (103,B('buong',_dung_nhin,den(1560,772,.9),khang_quy(1560,1010,1.35,liec=-10),z=(1.02,1.16),at=(820,620),rung=2.6)),
 (104,B('buong_mo',_truot,z=(1.02,1.14),at=(960,480))),
 (105,B('buong_mo',mx(960,450,2.0,xac_=True,nhai=True,xoa=True),L(D.phu_,'#0A1410',.14),z=(1.0,1.18),at=(960,490))),
 (106,B('buong_mo',lambda t,u:D.mat_xam(760,440,1.55,mo=min(1,.15+1.4*am('XAC',t)),xoay=(12 if u>1.2 else 5 if u>.6 else 0),fx=(30 if u>1.2 else 14 if u>.6 else 0),liec=(8 if u>.6 else 0)),_ne,z=(1.0,1.1),at=(960,520))),
 (107,B('buong_mo',mt('loc',960,500,3.0,'so',liec=-9,run=4),om(980,720,2.3,xoay=10,da='#C28C66'),lambda t,u:D.phu_('#000',.6*em(u/1.4)),z=(1.02,1.14),at=(960,500))),
 (108,B('buong_mo',lambda t,u:D.mat_xam(960,440,1.6+.25*em(u/1.6),mo=min(1,.15+1.4*am('XAC',t)),xoay=14*(1-em(u/.5)),fx=30*(1-em(u/.5))),z=(1.0,1.14),at=(960,500))),
 (109,B('buong_mo',_bit(960,500,3.2,2.4,run=3),z=(1.02,1.18),at=(960,520))),
]
# ---------- đoạn 20 ----------
def _ngoi_giuong(x=640,y=740,sc=.95,**k):
    k.setdefault('xac',True)
    return lambda t,u:D.ba_ngoi(x,y,sc,**k)
def _hit_hoi(t,u):
    """xác há miệng hút hơi trắng từ miệng mẹ"""
    return D.hoi_trang(t,(1560,760),(720,560),em(u/.6))
def _me_do(t,u):
    v=em((u-.6)/.9)
    return ng('me',1500,1000,1.6,bieu='hon' if u>.4 else 'so',dang='quy',nghieng=-62*v,voi_trai=(1380,900) if v>.5 else (1400,760))(t,u)
C3[20]=[
 (110,B('buong',_ngoi_giuong(mo=.1),ng('me',1180,1000,1.55,bieu='sung',dang='quy',liec=-10),den(1560,772,.9),z=(1.04,1.16),at=(900,660))),
 (111,B('buong_mo',mt('me',1180,500,2.7,'cuoi','ME',liec=-10),lambda t,u:H.canh_tay((2100,1200),(1600,900),(1100-200*em(u/1.2),800),'#DDB394','#5E4A56',5),lambda t,u:D.mat_xam(320,420,1.0,mo=.1,liec=8),z=(1.02,1.1),at=(960,540))),
 (112,B('buong',_ngoi_giuong(mo=.3,liec=9),ng('me',1120,1000,1.5,bieu='cuoi',dang='quy',liec=-9),ng('khang',1420,1010,1.5,bieu='so',nghieng=-16,di=(1700,1330),dur=1.0,voi_trai=(1170,640)),z=(1.04,1.14),at=(1040,660),rung=.9)),
 (113,B('buong_mo',lambda t,u:D.mat_xam(960,420,1.7+.5*em(u/2.4),mo=em(u/1.2),xoa=True),L(D.phu_,'#050308',.15),z=(1.0,1.2),at=(960,520),to=(960,600))),
 (114,B('buong_mo',lambda t,u:D.mat_xam(520,430,1.15,mo=1.0),_me_do,_hit_hoi,z=(1.02,1.1),at=(960,620))),
 (115,B('buong_mo',lambda t,u:D.mat_xam(960,450,1.75,mo=.2,xoa=True),lambda t,u:el(830,500,66,38,'#D2504A',0,f'opacity="{.7*em((u-.4)/1.4):.2f}" filter="url(#r_mo9)"')+el(1090,500,66,38,'#D2504A',0,f'opacity="{.7*em((u-.4)/1.4):.2f}" filter="url(#r_mo9)"'),Q(960,460,520,440,.2,'#C83A2A'),z=(1.02,1.16),at=(960,480))),
 (116,B('buong_mo',lambda t,u:D.chieu(960,840,1700,200)+D.nam('me',960,840,2.1,bieu='hon',nhap=8*math.sin(t*1.6)),z=(1.04,1.2),at=(760,720))),
]
# ---------- đoạn 21 ----------
def _lay(t,u):
    j=22*math.sin(t*9)*(u<2.4)
    return (D.chieu(900,900,1500,120)+D.nam('me',900+j*.4,900,1.6,bieu='hon',nhap=0)+ng('khang',1430,1030,1.6,bieu='khoc',dang='quy',nghieng=-10,voi_trai=(1030+j,790),voi_phai=(1130+j,800))(t,u))
def _mat_me(liec=0,x=960,y=560,s=5.0,trong=False):
    def f(t,u):
        lc=liec(u) if callable(liec) else liec
        return f'<g filter="url(#f_lua)">'+G(x,y,s,ron.mat_nguoi('me',bieu='hon' if not trong else 'sung',mo_mieng=0,liec=lc,chop=0))+'</g>'
    return f
def _sau_lung(t,u):
    s=ng('khang',760,1030,1.75,bieu='so' if u>.45 else 'thuong',liec=9 if u>.45 else 0,run=3 if u>.45 else 0)(t,u)
    return s
def _nuoc_mat(t,u):
    v=em((u-.5)/1.6)
    return D.chieu(960,1000,1900,120)+D.co_nam('me',740,600,4.0)+G(740,600,4.0,ron.mat_nguoi('me',bieu='hon',mo_mieng=0,liec=4),r=-74)+D.giot(575+9*v,530+287*v,1.4)
C3[21]=[
 (117,B('buong_mo',_lay,den(300,1020,.9),z=(1.02,1.14),at=(1000,800))),
 (118,B('buong_mo',_mat_me(lambda u:-9+18*em((u-.3)/1.8)),den(1700,1040,.7),z=(1.0,1.14),at=(960,520))),
 (119,B('buong_mo',_mat_me(lambda u:11 if u>.35 else 0,trong=True),den(1700,1040,.7),z=(1.0,1.3),at=(960,520),rung=.35)),
 (120,B('buong_mo',xac(1180,1520,1.75,cong=.75,mo=.2,liec=-8),_sau_lung,L(D.phu_,'#06101A',.16),z=(1.02,1.14),at=(960,560))),
 (121,B('buong_mo',_nuoc_mat,z=(1.02,1.16),at=(860,640))),
]
# ---------- đoạn 22 ----------
def _bo_lui(t,u):
    x=960+200*em(u/2.6)
    return (xac(330,1010,1.0,liec=8)(t,u)+ng('khang',x,1040,1.6,'lua',bieu='so',dang='quy',nghieng=-16,liec=-10,voi_phai=(x+260,720),voi_trai=(x-110,1000))(t,u)
            +p('M1500,200 H1800 V1010 H1500Z','#4A2E1A',10)+p('M1470,640 H1700 V690 H1470Z','#6E4A28',9))
def _gay_go(t,u):
    k=max(0,1-min(abs(u-a) for a in (.1,.5,.9))/.12)
    return (p('M560,520 H1360 V576 H560Z','#6E4A28',10)+D.gay(960+60*k,1250,2.2,r=-6+6*k)+(''.join(H._n(f'M{960+a},{420+b} l{a*.4},{b*.4}','#E8DCC0',7,k) for a,b in ((-80,-30),(-70,50),(80,-40),(90,40))) ))
def _khe(t,u,nham=False):
    """con mắt ghé khe cửa, nước mưa chảy trên mi"""
    cl=1 if nham and u>.7 else 0
    d=f'<clipPath id="c_khe"><path d="M820,-20 H1100 V1100 H820Z"/></clipPath><rect width="1920" height="1080" fill="#0C0705"/>'
    d+='<g clip-path="url(#c_khe)">'+G(960+44*2.0,520,7.2,ron.mat_nguoi('cu',bieu='nham' if cl else 'sung',mo_mieng=0,liec=-2))+D.phu_('#0A1424',.34)
    d+=''.join(G(880+i*90,((t*260+i*330)%900),1,D.giot(0,0,.5)) for i in range(3))+'</g>'
    for x0,x1 in ((-20,820),(1100,1940)):
        d+=p(f'M{x0},-20 H{x1} V1100 H{x0}Z','#3E2614',12)+''.join(H._n(f'M{x},{-20} q{12},560 {-6},1120','#24150A',8) for x in range(x0+90,x1,170))
    return d
C3[22]=[
 (122,B('buong',_bo_lui,z=(1.0,1.14),at=(1080,700))),
 (123,B('cua',_gay_go,z=(1.04,1.16),at=(960,560),rung=.1)),
 (124,B('cua',_khe,z=(1.0,1.14),at=(960,520))),
 (125,B('cua',lambda t,u:_khe(t,u,True),z=(1.14,1.2),at=(960,520))),
 (126,B('ngoai_cua',mt('cu',720,520,2.9,'thuong','CU',rot=14,ls='dem'),L(lambda:p('M1020,120 H1340 V1100 H1020Z','#3E2816',11)+p('M1140,130 h16 v960 h-16Z','#140B05',0)),mua_(.4,160),z=(1.02,1.14),at=(900,520))),
 (127,B('ngoai_cua',mt('cu',960,620,2.4,'thuong','CU',rot=-12,ls='dem'),L(D.non,960,300,1.7,r=-10),mua_(.45,200),z=(1.02,1.12),at=(960,500),to=(960,420))),
 (128,B('ngo',lambda t,u:ng('cu',960+500*em(u/3.0),860+20,1.1-.45*em(u/3.0),'dem',bieu='thuong',o=1-.55*em((u-1)/2.4))(t,u),mua_(.4,240),z=(1.02,1.14),at=(1100,700))),
]
# ---------- đoạn 23 ----------
def _cong_cu(t,u,x=520,xg=300):
    k=max(0,math.sin(t*5.2))
    return (ng('cu',x,1000,1.4,'dem',vai='CU',bieu='sung',voi_phai=(x+90,680))(t,u)+D.non(x,1000-1.4*440-18,.7)+D.gay(x+110,1010,1.2,r=18+16*k)+D.den_bao(t,x-130,860,.7))
def _liep(*lop_):
    """nhìn qua khe liếp"""
    def f(t,u):
        s=''.join(x(t,u) if callable(x) else x for x in lop_)
        return s+''.join(p(f'M{a},-20 h{w} v1120 h-{w}Z','#160D07',8) for a,w in ((-20,330),(560,90),(1180,80),(1660,300)))+H._n('M-20,250 H1940 M-20,840 H1940','#2E2012',30)
    return f
def _den_nha(t,u):
    return ''.join(f'<path d="M{x},600 h90 v90 h-90Z" fill="#F0A848" opacity="{em((u-a)/.3):.2f}"/>'+quang(x+45,645,160,120,'#FFA030',.4*em((u-a)/.3)) for x,a in ((180,.0),(500,.5),(1320,1.0),(1680,1.5)))
def _sat_vai(vai='XAC',tu=1.0,mm=None,bieu='so'):
    """Khang áp mắt khe liếp, cái xác ghé sát vai"""
    def f(t,u):
        v=em(u/.9) if tu else 1
        return (D.mat_xam(1400-180*v if tu else 1220,430,1.35,mo=min(1,.1+1.5*am(vai,t)) if mm is None else mm,liec=-8,xoay=-9)+mt('khang',640,600,2.7,bieu,liec=(-10 if u<1.0 else 11))(t,u))
    return f
def _cuoi_nhai(t,u): return D.mat_xam(960,450,1.8,mo=min(1,.25+1.3*am('XAC_CU',t)),liec=-4,xoay=10*math.sin(min(u,1.2)*1.3))
def _cu_khung(t,u):
    v=em((u-1.4)/1.2)
    x=900+700*v
    return (ng('cu',x,1000,1.45,'dem',bieu='sung',liec=(-10 if .3<u<1.4 else 0),nghieng=(-8 if u<1.4 else 10),run=(2 if u<1.4 else 0))(t,u)+D.non(x,1000-1.45*440-20,.72)+D.gay(x+100,1010,1.25,r=12)+D.den_bao(t,x-140,880,.7))
C3[23]=[
 (129,B('ngo',_liep(_cong_cu,mua_(.4,200)),z=(1.0,1.14),at=(860,640))),
 (130,B('buong_mo',_sat_vai('XAC'),den(1720,1040,.8),z=(1.02,1.14),at=(960,520))),
 (131,B('ngo',_liep(_den_nha,lambda t,u:_cong_cu(t,u,1400),mua_(.4,200)),z=(1.02,1.12),at=(960,620))),
 (132,B('buong_mo',mx(960,430,3.6,'XAC',.05,liec=0),Q(960,300,500,200,.22,'#C8F0A0'),z=(1.0,1.18),at=(960,560))),
 (133,B('buong_mo',_bit(960,500,3.2,2.3,'sung'),z=(1.02,1.2),at=(960,500))),
 (134,B('buong_mo',_cuoi_nhai,L(D.phu_,'#140604',.2),z=(1.0,1.16),at=(960,480))),
 (135,B('ngo',_liep(_cu_khung,mua_(.4,220)),z=(1.02,1.14),at=(1000,620))),
]
# ---------- đoạn 24 ----------
def _cua_buong(): return L(lambda:p('M430,120 H1180 V900 H430Z','#0C0705',0)+p('M400,90 H1210 V130 H400Z M400,90 h44 v830 h-44Z M1170,90 h44 v830 h-44Z','#3A2416',9)+p('M400,860 H1214 V912 H400Z','#4A2E1A',9))
def _ngoay_xac(t,u,x=820,y=850,sc=1.2,chia=True):
    k=math.sin(t*6)
    return (D.ba_ngoi(x,y,sc,T=(-10,-150),P=(56+8*k,-226+34*k),xoay=8,liec=0,mo=.15,quay=-.4)+D.ong_trau(x-20*sc,y-116*sc,sc*.85)+(D.chia(x+18*sc,y-190*sc+34*k*sc,sc*.8,r=-22) if chia else ''))
def _ong_day(t,u):
    k=abs(math.sin(u*4.6))
    mop=em(u/2.6)
    return (D.ong_trau(960,860,4.2,mop=mop)+H.ban_om(870,610,2.4,'#A2A89A',lat=True,xoay=6,tu=(-200,1100),khuyu=(300,900),ao='#CBC7BA')
            +D.chia(985,200+140*k,3.0,r=4)+H.ban_om(1080,180+140*k,2.0,'#A2A89A',xoay=20,tu=(2200,800),khuyu=(1700,420),ao='#CBC7BA'))
def _do_ong(t,u):
    return (D.mat_xam(960,500,1.5,mo=.55+.25*math.sin(t*5) if u>1.0 else .8,xoay=-14 if u<1.2 else 0)+D.ong_trau(1040,400 if u<1.3 else 760,2.0,r=150 if u<1.3 else 0)+D.tay_xam((2200,1200),(1700,800),(1260,480 if u<1.3 else 800),'#A2A89A','#CBC7BA',5))
def _chia_ong(t,u):
    v=em(u/1.0)
    return (D.mat_xam(960,400,1.35,mo=min(1,.3+1.3*am('XAC',t)),xoay=-7)+D.tay_xam((2100,1200),(1600,900),(1220-300*v,820),'#A2A89A','#CBC7BA',5)+D.ong_trau(1060-300*v,980,2.4+.6*v,mop=1.0))
def _guc(t,u,x=960,tai=False):
    def f(t,u):
        v=em(u/.7)
        s=ng('khang',x,1040,2.0,'lua',bieu='nham',dang='quy',nghieng=18*v,voi_trai=(x-86,620 if tai else 820),voi_phai=(x+86,630 if tai else 830))(t,u)
        return s
    return f(t,u)
C3[24]=[
 (136,B('buong_mo',_cua_buong(),lambda t,u:D.ba_ngoi(820,850,1.2,quay=-.9,xoay=11,fx=-36,liec=-7),mt('khang',1600,620,2.2,'sung',liec=-10),z=(1.0,1.14),at=(900,640))),
 (137,B('buong_mo',_cua_buong(),_ngoay_xac,z=(1.02,1.2),at=(820,640))),
 (138,B('buong_mo',_ong_day,z=(1.0,1.14),at=(960,620),rung=2.4)),
 (139,B('buong_mo',_do_ong,z=(1.02,1.14),at=(960,520))),
 (140,B('buong_mo',_chia_ong,z=(1.02,1.14),at=(960,560))),
 (141,B('buong_mo',lambda t,u:mt('khang',960,500+60*(max(0,math.sin((u-.6)*5.5)) if .6<u<1.7 else 0),3.2,'so')(t,u),z=(1.02,1.18),at=(960,520))),
 (142,B('buong_mo',lambda t,u:D.mat_xam(960,450,1.65,mo=min(1,.2+1.3*am('XAC',t)),xoay=-22*em((u-.2)/1.2)),z=(1.02,1.18),at=(960,470))),
 (143,B('buong_mo',_guc,den(1620,1030,.8),z=(1.04,1.16),at=(960,700))),
]
# ---------- đoạn 25 ----------
def _le(t,u):
    x=1700-760*em(u/3.4)
    s=D.chieu(520,1000,800,70)+D.nam('me',520,1000,.95,bieu='hon',liec=10)
    return s+G(x,940,1.6,D.chan_xam(-40+22*math.sin(t*3.2),0,1.0)+D.chan_xam(60-22*math.sin(t*3.2),10,1.0))+''.join(H._n(f'M{x+120+i*90},{960+i%2*14} h{120}','#8A7A68',8,.5) for i in range(4))
def _dap(t,u):
    v=em((u-.3)/1.8)
    return (D.chieu(900,900,1400,120)+D.nam('me',900,900,1.5,bieu='hon')
            +p(f'M{1800-1500*v:.0f},{940} C{1800-1500*v:.0f},700 {1900-1400*v:.0f},600 1500,620 C1700,640 1800,780 1800,940Z','#CFCBBE',10)
            +H.ban_om(1720-1500*v,710,2.0,'#A2A89A',xoay=-10,tu=(2200,200),khuyu=(1800,420),ao='#CBC7BA'))
def _vo(t,u):
    k=max(0,1-min(abs(u-.5),abs(u-1.1))/.22)
    return D.chieu(900,940,1500,120)+D.nam('me',900,940,1.5,phu=True)+D.mong_tay(930,480+200*k,2.0,tu=(2200,-200),khuyu=(1700,200),ao='#CBC7BA')
def _keo(t,u):
    v=em(u/.6)
    return (D.chieu(900,900,1400,120)+D.nam('me',900,900,1.5,bieu='sung')+p(f'M{500+1100*v:.0f},920 C{480+1100*v:.0f},700 {900+900*v:.0f},640 {1300+800*v:.0f},920Z','#CFCBBE',10)
            +D.tay_xam((2200,500),(1800,560),(820+900*v,700-160*v),'#D9A67E','#4C3B2C',5))
def _sau_vai(t,u,thi=False):
    v=em(u/1.0)
    return (mt('khang',760,540,3.0,'so',liec=(11 if u>.5 else 0),run=3)(t,u)+D.mat_xam(1560-240*v,520,1.45,mo=min(1,.08+1.3*am('XAC',t)),liec=-9,xoay=-13)+D.suong_tho(t,880,720,5))
C3[25]=[
 (144,B('buong_mo',_le,L(D.phu_,'#04060E',.3),z=(1.02,1.14),at=(960,760))),
 (145,B('buong_mo',_dap,L(D.phu_,'#04060E',.18),z=(1.02,1.12),at=(960,700))),
 (146,B('buong_mo',_vo,z=(1.02,1.14),at=(960,640),rung=.5)),
 (147,B('buong_mo',mt('khang',960,480,3.6,'sung',liec=-6,run=4),L(D.phu_,'#10060A',.14),z=(1.0,1.22),at=(960,450))),
 (148,B('buong_mo',_keo,z=(1.02,1.1),at=(960,700),rung=.3)),
 (149,B('buong_mo',_sau_vai,L(D.phu_,'#06101A',.16),z=(1.02,1.14),at=(1000,520))),
 (150,B('buong_mo',lambda t,u:D.mat_xam(1220,480,2.6,mo=min(1,.08+1.2*am('XAC',t)),xoay=-12),mt('khang',420,600,2.6,'khoc',liec=11),z=(1.02,1.16),at=(900,620))),
]
# ---------- đoạn 26 ----------
def _nam_nghieng(sang=True,mat_mo=True,liec=0,mo=.1): return lambda t,u:D.ba_nam(700,770,1.05,xac=True,mo=mo+.15*max(0,math.sin(t*1.9)),liec=liec,mat_mo=mat_mo)
def _vo_chieu(t,u):
    k=max(0,1-min(abs(u-.5),abs(u-1.3))/.25)
    return (D.chieu(960,700,1900,420)+D.mong_tay(860,570+150*k,2.4,-20,tu=(-300,-100),khuyu=(200,300),ao='#CBC7BA')
            +D.mat_xam(330,240,1.15,mo=.1+.9*am('XAC_BA',t),xoay=62))
def _dong_xua(t,u):
    s=D.chong_tre(960,800,1200)+D.ba_nam(860,800,1.15,xac=False,mat_mo=False)
    return '<g filter="url(#f_am)">'+s+ng('khang_be',1180,800,1.15,'am',bieu='nham',nghieng=-52,dang='quy')(t,u)+'</g>'+D.phu_('#6A4410',.14)
def _ngay_(t,u):
    v=math.sin(t*1.7)
    s=D.chieu(960,800,1800,200)+p(f'M200,800 C260,{560-60*v:.0f} 700,{460-90*v:.0f} 1100,{560-40*v:.0f} C1500,620 1700,700 1700,800Z','#D9D6CA',10)+H._n(f'M500,{600-60*v:.0f} q300,{-80-20*v:.0f} 620,20','#8A8678',9)
    return s+D.mat_xam(520,560,1.05,mo=.3+.3*v,xoay=-72)
def _diu(t,u):
    v=em(u/3.0)
    return (ng('khang',1500-380*v,1010,1.55,bieu='nham' if (t%1.6)>.5 else 'buon',nghieng=-14*v,di=(1560,1240),dur=3.0)(t,u))
def _dat_tay(t,u):
    v=em(u/.8)
    return D.chieu(960,640,1900,420)+H.ban_om(920,460+160*v,2.6,'#D9A67E',xoay=-52,tu=(2100,-100),khuyu=(1700,200),ao='#4C3B2C')+suong(t,u)
def suong(t,u): return D.suong_tho(t,500,720,6)
C3[26]=[
 (151,B('buong',_nam_nghieng(mat_mo=False),den(1560,772,.8),khang_quy(1560,1010,1.3,liec=-10),z=(1.04,1.18),at=(760,720))),
 (152,B('buong_mo',_vo_chieu,z=(1.0,1.12),at=(780,520))),
 (153,B('san',_dong_xua,z=(1.02,1.16),at=(940,680))),
 (154,B('buong_mo',_ngay_,den(1720,1040,.8),z=(1.02,1.16),at=(760,640))),
 (155,B('buong',_nam_nghieng(mat_mo=False),_diu,den(1560,772,.8),z=(1.04,1.16),at=(1000,720))),
 (156,B('buong_mo',_dat_tay,L(D.phu_,'#06101A',.2),z=(1.02,1.16),at=(960,640))),
 (157,B('buong_mo',lambda t,u:D.mat_xam(960,470,2.1,mo=.25+.25*math.sin(t*1.7),liec=0,xoay=-8),L(D.phu_,'#06101A',.12),z=(1.0,1.3),at=(960,440))),
 (158,B('buong',lambda t,u:D.ba_nam(700,770,1.05,mo=.3+.4*abs(math.sin(t*4))),ng('khang',1500,1020,1.55,bieu='sung',dang='quy',nghieng=30,di=(1180,1540),dur=.6,voi_trai=(1330,990),voi_phai=(1720,980)),den(1560,772,.8),z=(1.06,1.16),at=(1080,740),rung=.35)),
]
# ---------- đoạn 27 ----------
def _cuaso(t,u,gay=False,mat=False):
    s=p('M430,60 H1490 V940 H430Z','#0B1220',0)+mua(t,.35,70)+H.chop_trang(u,(.25,) if mat else (9,),.6)
    for i,x in enumerate((640,860,1080,1300)):
        if i==1 and gay: s+=p(f'M{x},60 h44 v300 l-20,30 -24,-40Z M{x},940 h44 v-300 l-24,40 -20,-36Z','#4A2E1A',8)
        else: s+=p(f'M{x},60 h44 v880 h-44Z','#4A2E1A',8)
    return s+p('M380,20 H1540 V980 H380Z M430,60 V940 H1490 V60Z','#3A2416',11,'fill-rule="evenodd"')
def _cay(t,u):
    j=8*math.sin(t*19)
    return (_cuaso(t,u)+H.ban_om(900+j,600,2.0,'#D9A67E',lat=True,tu=(-200,1200),khuyu=(300,900),ao='#4C3B2C')
            +H.ban_om(980+j,690,2.0,'#D9A67E',xoay=10,tu=(2200,1100),khuyu=(1500,900),ao='#4C3B2C'))
def _chen(t,u):
    v=em(u/.35)
    return _cuaso(t,u,True,True)+D.mat_xam(760,460,1.2+.4*v,mo=.45,xoa=True,than_=True)+ng('khang',1500,1500,2.6,'dem',bieu='sung',liec=-9,run=4)(t,u)
def _lom(t,u):
    return (D.chieu(960,620,1700,460)+p('M520,820 C560,700 760,680 900,700 C1100,660 1420,700 1440,800 C1420,880 1180,860 940,880 C700,900 540,900 520,820Z','#5A4426',0,'opacity=".75" filter="url(#r_mo3)"')+el(440,800,110,80,'#5A4426',0,'opacity=".75" filter="url(#r_mo3)"')+D.suong_tho(t,520,720,4))
def _dap_cua(t,u):
    return (p('M430,60 H1490 V940 H430Z','#3E2614',11)+''.join(H._n(f'M{x},70 V930','#24150A',8) for x in range(560,1490,130))+ng('khang',960,1080,2.1,'lua',bieu='so',run=4,tt=(70,-10),tp=(-70,10))(t,u))
C3[27]=[
 (159,B('cua',_cay,z=(1.04,1.14),at=(960,600),rung=.0)),
 (160,B('buong',_nam_nghieng(mat_mo=False),khang_quy(1540,1010,1.4,liec=-10),den(1560,772,.6),z=(1.0,1.2),at=(960,720),to=(700,720))),
 (161,B('cua',_chen,z=(1.02,1.14),at=(920,500),rung=.0)),
 (162,B('buong_mo',_lom,L(D.phu_,'#04080E',.28),z=(1.0,1.18),at=(900,740))),
 (163,B('cua',_dap_cua,z=(1.02,1.12),at=(960,600),rung=.2)),
]
# ---------- đoạn 28 ----------
def _chai(t,u,khan_=False):
    k=(u*.9)%1
    s=D.ba_ngoi(1150,940,1.35,P=(-40,-330+200*k) if not khan_ else (56,-410),T=(-70,-150) if not khan_ else (-56,-410),khan=khan_ and u>1.2,xoay=8,quay=-.5,mo=.08)
    if not khan_: s+=D.luoc(1100,495+270*k,1.0,r=80)
    return s
def _xam_trong():
    return (el(0,30,120,150,'#8E948C',0,'filter="url(#r_mo30)"')+el(0,-10,80,100,'#A8AEA6',0,'filter="url(#r_mo30)"')+el(-40,20,30,22,'#4A524E',0,'opacity=".6" filter="url(#r_mo9)"')+el(40,20,30,22,'#4A524E',0,'opacity=".6" filter="url(#r_mo9)"')+H._n('M-110,-90 C-60,-190 70,-190 112,-84','#D8D4C8',40,.7))
def _guong(t,u): return D.guong(960,500,1.55,_xam_trong())
def _khan_tay(t,u):
    v=em((u-.3)/1.4)
    return (D.mat_xam(960,420,1.6,mo=.08)+G(960,420-300*(1-v),1.6,D.khan_qua())+H.ban_om(930,740,1.5,'#A2A89A',lat=True,xoay=-26,tu=(-200,1300),khuyu=(300,1000))+H.ban_om(990,760,1.5,'#A2A89A',xoay=26,tu=(2100,1300),khuyu=(1650,1000)))
def _di_cho(t,u):
    x=520+620*em(u/3.0)
    ro=D.thung(x+150,830+10*math.sin(t*5),.75)+H._n(f'M{x+60},{770} q90,-190 180,0','#7E5E2E',14)
    return D.ba_dung(x,1010,1.0,khan=True,cong=.2,mo=min(1,.2+1.3*am('XAC',t)),P=(150,-240))+ro
def _chan_cua(t,u,x=1330):
    return ng('khang',x,1010,1.7,'lua',bieu='so',nghieng=1,tt=(84,6),tp=(-84,-6),liec=-9)(t,u)
def _ngui(t,u):
    k=max(0,math.sin(t*5.6))*14
    return mt('khang',1240,520,3.0,'so',liec=-10,run=2)(t,u)+D.mat_xam(600+k*2,500,1.6,mo=.12,liec=9,xoay=11,fx=20)+D.suong_tho(t,720,660,4)
def _then_suon(t,u):
    v=em((u-.3)/2.0)
    return (p('M300,560 H1620 V640 H300Z','#6E4A28',11)+''.join(p(f'M{a},540 h80 v120 h-80Z','#2A2626',9) for a in (420,1400))
            +p(f'M{660+420*v:.0f},566 h{460} v66 h-460Z','#8E6438',9)+H.ban_om(1050+420*v,600,2.4,'#A2A89A',xoay=-6,tu=(2200,1300),khuyu=(1900,900),ao='#CBC7BA'))
C3[28]=[
 (164,B('buong_mo',L(D.guong,520,520,.9,''),_chai,den(1700,1030,.9),z=(1.02,1.14),at=(940,600))),
 (165,B('buong_mo',_guong,L(D.phu_,'#04080C',.14),z=(1.0,1.2),at=(960,500))),
 (166,B('buong_mo',_khan_tay,z=(1.02,1.12),at=(960,540))),
 (167,B('buong_mo',mt('khang',960,500,3.3,'sung',liec=-6),z=(1.02,1.18),at=(960,480))),
 (168,B('buong',_di_cho,z=(1.02,1.12),at=(960,640))),
 (169,B('buong',xac(560,1010,1.0,khan=True,liec=9),L(lambda:p('M1130,200 H1540 V900 H1130Z','#3E2614',11)+p('M1110,180 H1560 V210 H1110Z','#2A1A0E',9)),_chan_cua,z=(1.04,1.14),at=(1100,640))),
 (170,B('buong_mo',_ngui,L(D.phu_,'#06101A',.14),z=(1.02,1.18),at=(900,520))),
 (171,B('cua',_then_suon,z=(1.04,1.16),at=(960,580))),
]
# ---------- đoạn 29 ----------
def _loc_bo(t,u):
    x=1600-460*em(u/2.6)
    return (xac(420,1010,1.0,khan=True,liec=9)(t,u)+ng('loc',x,1010,1.55,bieu='sung',dang='quy',nghieng=-14,liec=-10,voi_trai=(x-200,900),voi_phai=(x-60,800))(t,u)+D.cuoc(x-150,720,1.0,r=68))
def _lac(t,u):
    return (ng('khang',960,1040,2.1,'lua',bieu='so',nghieng=14*math.sin(u*9),tt=(16,-10),tp=(-110,-60))(t,u)+H.ban_om(1190,520+10*math.sin(t*11),1.7,'#D9A67E',xoay=70))
def _loc_quy(t,u,x=1260,mo_=True):
    return (xac(640,1010,1.05,liec=9,khan=True,vai='XAC' if mo_ else None)(t,u)+ng('loc',x,1010,1.55,'lua',vai='LOC',bieu='cuoi',dang='quy',nghieng=-10,liec=-10,voi_trai=(x-90,770),voi_phai=(x-60,775))(t,u)+D.cuoc(x+240,700,1.0,r=-16))
def _cuoi_rong(t,u):
    v=em((u-.6)/1.0); w=100+112*v; yc=578-108*v; L,R=960-w,960+w
    s=D.mat_xam(960,420,1.9,mo=.15+.6*v,xoa=True)
    s+=H.p(f'M{L:.0f},{yc:.0f} C{L+60:.0f},575 890,548 960,548 C1030,548 {R-60:.0f},575 {R:.0f},{yc:.0f} C{R-20:.0f},655 1055,704 960,704 C865,704 {L+20:.0f},655 {L:.0f},{yc:.0f}Z','#14040A',11)
    for k in range(-6,7):
        x=960+k*31
        if abs(k*31)>w-30: continue
        q=(abs(k*31)/w)**2; tren=550+(yc-550)*q; duoi=702+(yc-702)*q; h=min(34,(duoi-tren)*.4)
        for y0 in (tren+4,duoi-h-4): s+=f'<rect x="{x-12}" y="{y0:.0f}" width="24" height="{h:.0f}" rx="8" fill="#0A0506" stroke="#8A7479" stroke-width="3"/>'
    return s+H._n(f'M{L:.0f},{yc:.0f} q-14,-16 -30,-18 M{R:.0f},{yc:.0f} q14,-16 30,-18','#1A0E10',9)
def _chi(t,u):
    return (D.mat_xam(620,300,1.0,mo=min(1,.15+1.4*am('XAC',t)),xoay=14)+D.tay_xam((500,520),(820,560),(1060,660),'#A2A89A','#CBC7BA',5)
            +G(1190,780,1.0,ron.union_(['M-150,-90 C-90,-130 -10,-120 10,-70 C10,-20 -60,0 -110,-20Z','M-20,-80 C40,-50 110,20 150,80 C160,110 130,122 110,102 C70,50 10,0 -30,-30Z'],'#A2A89A',9)))
def _hit_loc(t,u):
    return (ng('loc',1260,1040,1.7,'lua',bieu='sung' if u>.8 else 'cuoi',dang='quy',nghieng=22*(1-em((u-.8)/.3)))(t,u)+D.hoi_trang(t,(1240,660),(560,330),em((u-.7)/.5))+D.mat_xam(430,300,1.1,mo=em((u-.5)/.6),liec=8,xoay=12))
def _xe(t,u):
    k=math.sin(t*2.6)*8
    s=G(960,500,3.3,ron.mat_nguoi('loc',bieu='sung',mo_mieng=.2,liec=3,chop=0,lech=16*em(u/1.6)),r=k*.4)
    return f'<g filter="url(#f_lua)">'+vai_ao('loc',960,500,3.3)+s+'</g>'+D.cuoc(420,520,1.8,r=-10)+H.ban_om(520,760,2.4,'#C28C66',lat=True)
def _thang_lung(t,u):
    c=1-em((u-.3)/1.8)
    return D.ba_dung(960,1060,1.35,cong=c,khan=True,mo=.15,liec=0)
C3[29]=[
 (172,B('buong',_loc_bo,z=(1.02,1.12),at=(960,700))),
 (173,B('buong_mo',_lac,z=(1.02,1.12),at=(960,600))),
 (174,B('buong_mo',_loc_quy,den(1720,1040,.8),z=(1.04,1.14),at=(960,660))),
 (175,B('buong_mo',_cuoi_rong,z=(1.0,1.18),at=(960,520))),
 (176,B('buong',_chi,den(820,1030,.6),z=(1.02,1.14),at=(980,620))),
 (177,B('buong_mo',_hit_loc,z=(1.02,1.12),at=(900,560))),
 (178,B('buong_mo',_xe,L(D.phu_,'#04060E',.14),z=(1.02,1.16),at=(960,520))),
 (179,B('buong_mo',_thang_lung,z=(1.12,1.0),at=(960,500),to=(960,560))),
]
# ---------- đoạn 30 ----------
def _tay_ao(t,u):
    s=H.ban_om(1390,610,2.4,'#C28C66',lat=True,tu=(-200,500),khuyu=(600,560),ao='#3E4A48')
    R=random.Random(4)
    for i in range(34):
        x=R.randint(420,1080); y=620+R.randint(-110,110); s+=H._n(f'M{x},{y} q{R.randint(-20,30)},{R.randint(-30,10)} {R.randint(20,52)},{R.randint(-26,18)}','#040406',R.randint(3,6))
    if u>1.3: s+=D.bao_tai(t,1560,1060,1.2,xep=True)
    return s
def _chu_buoc(t,u):
    j=6*math.sin(t*9)
    return ky_uc(lambda t,u:D.bao_tai(t,800,990,1.7,dong=.6),lambda t,u:ng('loc',1320,1010,1.6,'am',bieu='gian',dang='quy',liec=-10,voi_trai=(860+j,590),voi_phai=(930-j,600))(t,u))(t,u)
def _tum(t,u):
    j=10*math.sin(t*23)
    return (mt('khang',600+j,520,2.6,'gian','KHANG',liec=11,rot=6)(t,u)+mt('loc',1420+j,500,2.4,'so',liec=-10,rot=-8)(t,u)+H.ban_om(960+j,900,2.6,'#D9A67E',lat=True,xoay=-18,tu=(-200,1300),khuyu=(300,1100),ao='#4C3B2C'))
def _meo_mat(t,u): return mt('loc',960,500,3.3,'buon','LOC',liec=-5,lech=18)(t,u)
def _gio_cuoc(t,u):
    v=em((u-.2)/.7)
    return (mt('loc',900,600,2.5,'gian','LOC',liec=4,run=3,lech=14)(t,u)+D.cuoc(1500,640-300*v,1.6,r=-150*v+30)+H.ban_om(1560,720-300*v,2.2,'#C28C66',xoay=30))
def _nghieng_nghe(t,u):
    return (D.mat_xam(1360,430,1.3,mo=.08,xoay=-24*em(u/1.0),liec=-9)+mt('khang',330,640,2.0,'sung',liec=11)(t,u)+mt('loc',760,620,2.0,'so',liec=11,lech=14)(t,u))
def _liem(t,u):
    s=f'<g filter="url(#f_lua)">'+G(960,330,6.4,ron.mat_nguoi('loc',bieu='thuong',mo_mieng=.3,liec=7*math.sin(t*2.6),lech=10))+'</g>'
    k=math.sin(min(max(u-.5,0),1.6)*2.0)
    if k>0: s+=p(f'M{900+120*k:.0f},700 q40,{46*k:.0f} {96},{6}Z','#C0605A',7)
    return s
C3[30]=[
 (180,B('buong_mo',_tay_ao,z=(1.02,1.16),at=(860,620),to=(1100,700))),
 (181,B('buong',_chu_buoc,z=(1.02,1.16),at=(960,720))),
 (182,B('buong_mo',_tum,z=(1.02,1.12),at=(960,600),rung=.1)),
 (183,B('buong_mo',_meo_mat,z=(1.02,1.16),at=(960,500))),
 (184,B('buong_mo',_gio_cuoc,z=(1.02,1.12),at=(960,540),rung=.5)),
 (185,B('buong_mo',_nghieng_nghe,z=(1.02,1.12),at=(960,520))),
 (186,B('buong_mo',lambda t,u:D.mat_xam(960,450,1.7,mo=min(1,.3+1.3*am('XAC',t)),xoay=-9*em(u/1.0),liec=-6),Q(960,700,500,300,.18,'#C83A2A'),z=(1.02,1.16),at=(960,490))),
 (187,B('buong_mo',_liem,z=(1.0,1.16),at=(960,640))),
]
