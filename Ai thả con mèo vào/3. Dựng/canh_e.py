"""Góc máy đoạn 45–61 và phần còn lại của đoạn 2."""
import random
from khung_canh import *
from canh_c import khang_quy,_cuaso
from canh_d import _toc,_tay_diem,_nen,_me_nam,_xanh
C3={}
# ================= ĐOẠN 2 (tiếp): tai trái điếc, gọi bên phải, đắp chăn =================
def _goi_trai(t,u):
    k=math.sin(t*6)
    return (D.ba_ngoi(1080,930,1.3,xac=False,miem=True,mat_mo=True,T=(-30,-120),P=(46+8*k,-200+34*k),xoay=4)+D.ong_trau(1040,780,1.0)+D.chia(1140,690+34*k,1.0,r=-20)
            +ng('khang_be',1520,950,1.35,'lua',vai=None,bieu='sung' if (t%.5)<.3 else 'thuong',liec=-9,nghieng=-18,voi_trai=(1360,640),flip=False)(t,u)
            +''.join(el(1370-i*44,560-i*8,8+i*7,18+i*12,'none',0,f'stroke="#E8DCC0" stroke-width="7" opacity="{.75-i*.2:.2f}"') for i in range(3) if (t*3)%3>i))
def _goi_phai(t,u):
    v=em((u-.4)/.3)
    s=D.ba_ngoi(820,930,1.3,xac=False,miem=False,mat_mo=True,xoay=-12*v,quay=-.8*v,liec=-9*v)
    s+=ng('khang_be',330,950,1.35,'lua',bieu='cuoi',liec=9,nghieng=14)(t,u)
    if u>1.3: 
        k=abs(math.sin(u*7))*(u<2.1)
        s+=H.ban_om(440,470-30*k,1.2,'#C99470',lat=True,xoay=40,tu=(880,600),khuyu=(720,560),ao='#5B3A28')
    return s
def _ngu_chan(t,u,x=900):
    """cháu ngủ, chăn đắp đến vai"""
    v=em((u-.3)/1.1)
    s=D.chieu(960,880,1500,120)+G(520,760,2.7,ron.mat_nguoi('khang_be',bieu='nham',mo_mieng=0,liec=0,chop=0),r=-76)
    xc=1500-700*v
    s+=p(f'M{xc:.0f},900 C{xc-20:.0f},700 {xc+150:.0f},640 {xc+420:.0f},660 C1700,680 1800,760 1800,900Z','#5A3A52',10)+H._n(f'M{xc+60:.0f},740 q260,-50 560,20','#3A2438',9)
    return s,xc
def _dap_chan(t,u):
    s,xc=_ngu_chan(t,u)
    k=abs(math.sin((u-1.6)*6.5)) if 1.6<u<2.6 else 0
    return s+D.mong_tay(xc+40+200*em((u-1.4)/.4),720-50*(1-k)*(1.6<u<2.6),1.8,-10,'#C99470',tu=(1900,100),khuyu=(1500,200),ao='#5B3A28')
def _vo_can(t,u):
    k=max(0,math.sin(u*6.0))
    s=p('M-10,640 C300,520 900,470 1400,560 C1700,610 1930,700 1930,800 V1090 H-10Z','#5A3A52',11)+''.join(H._n(f'M{a},{700+b} q180,-60 420,10','#3A2438',10) for a,b in ((200,60),(800,0),(1200,150),(500,250)))
    return s+D.mong_tay(1000,540-110*(1-k),3.0,-14,'#C99470',tu=(2100,-200),khuyu=(1600,100),ao='#5B3A28')
C2=[(10,B('buong',_goi_trai,den(300,1020,1.0),z=(1.02,1.14),at=(1150,640))),
    (11,B('buong',_goi_phai,den(1650,1020,1.0),z=(1.02,1.14),at=(620,600))),
    (12,B('buong_mo',_dap_chan,den(1760,520,.7),z=(1.02,1.14),at=(860,700))),
    (13,B('buong_mo',_vo_can,z=(1.04,1.16),at=(1000,580))),
]
# ---------- 44 tiếp ----------
def _xa(x0=-10,x1=1930,y=760,h=90):
    return p(f'M{x0},{y} H{x1} V{y+h} H{x0}Z','#4A2E1A',12)+H._n(f'M{x0},{y+h*.35:.0f} H{x1} M{x0},{y+h*.7:.0f} H{x1}','#2E1D11',7)
def _gay(t,u):
    k=abs(math.sin(t*4))
    s=_cuaso(t,u,False,True)
    s+=p(f'M620,1090 C610,900 660,760 700,{600-80*em(u/1.2):.0f} L840,{590-80*em(u/1.2):.0f} C860,760 900,900 900,1090Z','#CBC7BA',11)
    return s+D.mat_xam(780,400-80*em(u/1.2),1.35,mo=.4+.6*k,liec=10,xoay=-34)
def _lao(t,u):
    v=em((u)/.5)
    s=p('M-10,-10 H1930 V1090 H-10Z','#3E2614',12)+''.join(H._n(f'M{x},0 V1090','#24150A',8) for x in range(120,1920,170))
    if u<.6:
        s+=p('M620,80 H1300 V1090 H620Z','#010102',12)+D.mat_xam(960,520,.9+1.3*v,mo=.9,xoay=8)+mt('khang',320,640,2.3,'so',liec=11,run=4,ls='dem')(t,u)
    else:
        j=max(0,1-(u-.6)/.5)*30*math.sin(t*60)
        s+=p(f'M{620+j:.0f},80 H{1300+j:.0f} V1090 H{620+j:.0f}Z','#4A2E1A',12)+p('M560,560 H1360 V624 H560Z','#8E6438',10)
        s+=''.join(H._n(f'M{960+a},{300+b} l{a*.4:.0f},{b*.4:.0f}','#E8DCC0',8,max(0,1-(u-.6)/.9)) for a,b in ((-300,-80),(-330,60),(320,-90),(340,50)))+mt('khang',320,640,2.3,'khoc',liec=0,run=3,ls='dem')(t,u)
    return s
# ---------- 45 ----------
def _treo(t,u):
    v=em((u)/2.6)
    s=p('M1180,80 h150 v1010 h-150Z','#4A2E1A',12)+_xa(y=130,h=90)+D.chum_(1000,1120,1.1,nap=True)
    return s+ng('khang',1090,980-420*v,1.35,'lua',bieu='so',nghieng=10*math.sin(t*5),voi_phai=(1210,590-420*v),voi_trai=(1200,670-420*v),tt=(60,30+30*math.sin(t*5)),tp=(20,40-30*math.sin(t*5)))(t,u)
def _ngoi(x,y,sc,a): return G(x,y,sc,p('M-110,0 C-110,-60 -40,-90 0,-60 C40,-90 110,-60 110,0 L90,26 C40,4 -40,4 -90,26Z','#8A3E2A',8)+H._n('M-70,-10 q70,-34 140,0','#5A2616',6),r=a)
def _mai_nen(t,u):
    s=p('M-10,-10 H1930 V1090 H-10Z','#2A1208',0)+''.join(_ngoi(x+(y%220)//2,y,1.0,0) for y in range(60,1200,110) for x in range(0,2100,230))
    return s
def _ngoi_truot(t,u):
    v=em((u-.5)/1.0)
    s=_mai_nen(t,u)+p('M760,330 L1180,330 1240,720 700,720Z','#101A2C',14)+f'<clipPath id="c_lo"><path d="M760,330 L1180,330 1240,720 700,720Z"/></clipPath><g clip-path="url(#c_lo)">{mua(t,.5,160)}</g>'
    s+=_ngoi(970,520+700*v*v,2.0,70*v)
    if u<.9: s+=H.ban_om(940,620+500*em((u-.5)/.4),2.0,'#D9A67E',lat=True,xoay=-60,tu=(500,1300),khuyu=(640,1000),ao='#4C3B2C')
    if u>1.2: s+=mt('khang',960,900,2.2,'nham',ls='dem',run=3)(t,u)+''.join(D.giot(800+i*60,450+((t*600+i*170)%420),.8) for i in range(6))
    return s
def _troi_lo(t,u,*them):
    lo='M620,140 L1330,170 1270,880 660,840Z'
    s=_mai_nen(t,u)+p(lo,'#5E6772',14)+f'<clipPath id="c_lo2"><path d="{lo}"/></clipPath><g clip-path="url(#c_lo2)">'
    s+=''.join(el(x+((t*18)%90),y,230,70,c,0,'filter="url(#r_mo30)"') for x,y,c in ((700,300,'#3E444E'),(1100,420,'#4A515C'),(850,620,'#373D46'),(1180,760,'#454C56')))
    return s+''.join(x(t,u) if callable(x) else x for x in them)+'</g>'
def _ga_xa(t,u):
    k=abs(math.sin(t*7))*(.4<u<1.8)
    ga=G(1060,780,1.0,p('M-60,0 C-70,-70 -20,-90 20,-70 C30,-110 40,-140 60,-150 C90,-150 96,-120 80,-100 C90,-60 70,-10 20,0Z','#1A1612',7)+p(f'M80,-132 l{44},{-10-20*k:.0f} -26,30Z','#8A6A2A',5)+p('M44,-150 q10,-34 30,-4','#7A2416',7)+H._n('M-58,-40 q-60,-10 -40,-60 M-60,-20 q-70,10 -74,-30','#1A1612',14))
    return _troi_lo(t,u,p('M560,790 H1400 V900 H560Z','#3A2016',10),ga)
def _may(t,u): return _troi_lo(t,u,mua_(.55,240))
def _xac_ngua(t,u,x=960):
    s=D.chieu(960,900,1600,220)+D.mat_xam(x,520,2.0,mo=.05,liec=0,xoay=0,than_=True)
    for i in range(14):
        R=random.Random(i); px=R.randint(x-260,x+260); v=((t*1.4+R.random())%1)
        s+=D.giot(px,-60+v*640,.7)
    for dx in (-90,90):
        v=((t*.9+(dx>0)*.4)%1); s+=el(x+dx,455,14+50*v,8+22*v,'none',0,f'stroke="#D8ECF4" stroke-width="5" opacity="{1-v:.2f}"')
    return s+mua(t,.25,120)
C3[45]=[
 (283,B('buong_mo',_treo,z=(1.02,1.12),at=(1100,520),to=(1100,420))),
 (284,B('gam',_ngoi_truot,z=(1.02,1.14),at=(960,520))),
 (285,B('gam',_ga_xa,z=(1.02,1.2),at=(1040,700))),
 (286,B('gam',_may,z=(1.0,1.16),at=(960,480))),
 (287,B('buong_mo',_xac_ngua,z=(1.02,1.16),at=(960,480))),
 (288,B('buong_mo',lambda t,u:D.mat_xam(960,500,2.0,mo=min(1,.3+1.4*am('XAC',t)),liec=0),mua_(.4,180),z=(1.02,1.2),at=(960,540))),
]
# ---------- 46 ----------
def _nhin_xuong(t,u):
    """từ trên xà nhìn xuống nền nhà"""
    s=p('M-10,-10 H1930 V1090 H-10Z','#1C120A',0)+p('M260,200 H1660 L1800,1090 H120Z','#3A2A1A',0)+''.join(H._n(f'M{a},{b} h{120}','#4C3820',8) for a,b in ((500,360),(1100,300),(800,800),(1300,900),(420,900)))
    for x,n in ((520,'me'),(1400,'loc_tran')):
        s+=D.chieu(x,640,560,90)+G(x,640,1.0,D.nam(n,0,0,.72,bieu='hon'),r=90 if x<960 else -90)
    s+=G(960,640,.85,H.ba(0,0,1,mo=min(1,.1+1.4*am('XAC',t)),than_=True))
    s+=_xa(y=930,h=110)+H.ban_om(760,940,1.8,'#D9A67E',lat=True,xoay=-70)+H.ban_om(1160,940,1.8,'#D9A67E',xoay=70)
    return s
def _ru(t,u):
    k=math.sin(t*1.8)
    s=D.ba_dung(960+14*k,1060,1.2,mo=min(1,.12+1.3*am('XAC',t)),xoay=8*k,P=(170+30*k,-430),T=(-170+30*k,-430),liec=0)
    for i in range(5):
        v=(t*.35+i/5)%1
        s+=chu_(1300+200*math.sin(v*6+i),700-560*v,'♪','#C8D8E0',70+i*6,math.sin(v*math.pi)*.55)
    return s
def _diu_mat(t,u):
    v=em(u/2.4)
    s=D.phu_('#000',0)+mt('khang',960,480,3.4,'nham' if (u>1.6 or (u*1.7)%1>.55) else 'buon',ls='dem',rot=14*v)(t,u)+_xa(y=800,h=110)
    return s+H.ban_om(600,810+170*v,2.6,'#D9A67E',lat=True,xoay=-70)+H.ban_om(1320,810+40*v,2.6,'#D9A67E',xoay=70)+D.phu_('#000',.5*v)
def _tinh(t,u):
    v=em((u)/.25)
    return (mt('khang',960,430,3.0,'so' if u>.05 else 'nham',ls='dem',run=4,rot=14*(1-v))(t,u)+_xa(y=700,h=130)
            +H.ban_om(620,730,2.8,'#D9A67E',lat=True,xoay=-80)+H.ban_om(1300,730,2.8,'#D9A67E',xoay=80))
C3[46]=[
 (289,B('buong_mo',_nhin_xuong,z=(1.02,1.14),at=(960,620))),
 (290,B('buong_mo',_ru,den(1760,1040,.7),z=(1.02,1.16),at=(960,480))),
 (291,B('gam',_diu_mat,z=(1.02,1.14),at=(960,560))),
 (292,B('gam',_tinh,z=(1.14,1.04),at=(960,520))),
]
# ---------- 47 ----------
def _cot_go(x=900,w=190): return p(f'M{x-w//2},-10 h{w} v1110 h-{w}Z','#4A2E1A',12)+H._n(f'M{x-w//4},0 V1090 M{x+w//5},0 V1090','#2E1D11',7)
def _treo_cot(t,u):
    n=int(u*3.2); y=1120-n*70-70*em((u*3.2)%1/.35)
    s=_cot_go()+_xa(y=90,h=90)
    s+=D.ba_dung(1010,y+260,1.05,mo=.15,T=(-200,-500),P=(-60,-560),liec=-6,xoay=-16+32*(n%2))
    return s
def _mong_cot(t,u):
    n=int(u*2.0); v=em((u*2.0)%1/.6)
    y=260+n*110+110*v
    s=_cot_go(960,900)
    for i in range(4):
        x=760+i*110+(i%2)*14
        s+=H._n(f'M{x},{y-250} q{14},{130} {-6},{250}','#C8A878',12,.9)+H._n(f'M{x},{y-250} q{14},{130} {-6},{250}','#1A0F08',5)
    return s+D.mong_tay(1060,y+30,3.4,-60,tu=(2100,y+500),khuyu=(1600,y+200),ao='#CBC7BA')
def _lui_xa(t,u):
    v=em(u/1.8)
    x=900+620*v
    return (p('M1680,-10 H1930 V1090 H1680Z','#3E3428',12)+_xa(y=760,h=120)+ng('khang',x,800,1.5,'lua',bieu='sung',dang='quy',nghieng=-14,liec=-11,voi_trai=(x-150,790),voi_phai=(x+120,790),run=2)(t,u)
            +D.ba_bo(t,200+240*em(u/3),780,.6,mo=.2,bo=1.0))
def _bo_den(t,u):
    v=em(u/2.6)
    return (_xa(y=820,h=130)+D.ba_bo(t,960,840,.75+.85*v,mo=min(1,.12+am('XAC',t)),bo=1.0)+''.join(D.giot(700+i*130,300+((t*500+i*211)%600),.8) for i in range(5)))
def _nam_chan(t,u):
    v=em((u-.3)/.5)
    return (_xa(y=600,h=150)+G(1120,600,1.0,p('M-90,-260 C-60,-270 40,-270 70,-260 L60,0 C90,10 160,14 190,40 C200,76 150,90 90,80 C40,90 -50,80 -60,40 C-72,-60 -84,-180 -90,-260Z','#D9A67E',10)+p('M-100,-420 H90 L78,-240 H-96Z','#2A2630',10))
            +(H.ban_om(1000,590+10*math.sin(t*13),3.4,'#A2A89A',lat=True,xoay=12,tu=(-200,200),khuyu=(200,420)) if u>.8 else D.mong_tay(600+420*v,600,3.0,-80,tu=(-200,200),khuyu=(150,420))))
def _moi_run(t,u):
    k=abs(math.sin(t*13))*em(u/1.0)
    s=f'<g filter="url(#f_dem)">'+G(960,200,7.4,ron.mat_nguoi('khang',bieu='khoc',mo_mieng=.08+.3*em((u-.8)/1.2)+.1*k,liec=0,chop=0))+'</g>'
    return s+D.giot(640,420+320*em(u/2.2),1.6)
C3[47]=[
 (293,B('buong_mo',_treo_cot,den(1700,1040,.7),z=(1.02,1.1),at=(960,560),rung=.0)),
 (294,B('gam',_mong_cot,z=(1.02,1.14),at=(1000,560))),
 (295,B('buong_mo',_lui_xa,z=(1.02,1.12),at=(1200,640))),
 (296,B('buong_mo',_bo_den,z=(1.02,1.1),at=(960,560))),
 (297,B('buong_mo',_nam_chan,z=(1.02,1.14),at=(1020,600))),
 (298,B('gam',_moi_run,z=(1.02,1.16),at=(960,720))),
]
# ---------- 48 ----------
def _mat_khang(t,u):
    v=em(u/2.4)
    s=f'<g filter="url(#f_dem)">'+G(960,520,8.4,ron.mat_nguoi('khang',bieu='khoc',mo_mieng=0,liec=1.5*math.sin(t*1.4),chop=0))+'</g>'
    for x in (650,1270):
        s+=el(x,560+10*v,110,16+22*v,'#CFE8F6',0,'opacity=".7"')+el(x-30,552,18,9,'#FFFFFF',0,'opacity=".9"')
    return s
def _ba_sat(t,u): return D.mat_xam(1180,470,2.3,mo=.1,liec=-9,xoay=-9)+mt('khang',320,700,2.3,'khoc',liec=11,ls='dem')(t,u)
def _va_ao(t,u):
    k=math.sin(t*3.0)
    s='<g filter="url(#f_am)">'+D.ba_ngoi(860,940,1.3,xac=False,miem=True,mat_mo=u>1.5,xoay=(0 if u>1.5 else 12),T=(-70,-130),P=(70+22*k,-160-20*k))
    s+=p('M720,700 C800,660 900,720 1000,690 C1040,760 980,830 900,810 C830,840 730,800 720,700Z','#4C3B2C',9)+H._n(f'M{930+22*k:.0f},{730-20*k:.0f} l60,-40','#D8D8D0',6)+H._n(f'M{990+22*k:.0f},{690-20*k:.0f} q60,-60 120,-10','#B02A20',4)+'</g>'
    s+=D.khoai(1340,900,1.0,khoi=t)+den(1560,900,1.2)(t,u)+D.phu_('#6A4410',.12)
    return s
def _me_dan(t,u):
    v=em((u-1.0)/.5)
    return ('<g filter="url(#f_am)">'+mt('me',820,520,3.0,'khoc','ME',liec=9,ls='am')(t,u)+H.ban_om(1500-520*v*(1-em((u-2.0)/.5)),470,2.2,'#DDB394',xoay=-60)
            +mt('khang_be',1560,760,1.9,'buon',liec=-9,ls='am')(t,u)+'</g>'+D.phu_('#6A4410',.14))
def _roi(t,u):
    v=em((u-.6)/1.6)
    y=470+560*v*v
    return (mt('khang',960,200,3.2,'khoc',ls='dem')(t,u)+D.giot(1010,y if u>.6 else 470,2.2)+D.phu_('#000',.0))
def _cham_ma(t,u):
    hit=.6
    y=-100+620*em(u/hit)
    s=D.mat_xam(820,620,3.2,mo=.05,liec=6,xoay=-6)
    if u<hit: s+=D.giot(1040,y,2.6)
    else:
        k=em((u-hit)/1.2)
        s+=''.join(el(1040,540,30+i*90*k,16+i*44*k,'none',0,f'stroke="#E8F6FF" stroke-width="{10-2*i}" opacity="{max(0,1-k)*.95:.2f}"') for i in range(1,4))+quang(1040,540,160+260*k,120+200*k,'#FFF4D0',.7*(1-k*.6))
    return s
def _cung(t,u):
    v=em((u-.6)/.6)
    s=_xa(y=800,h=130)
    j=26*math.sin(t*55)*(u<.6)
    s+=D.ba_bo(0 if u>.6 else t,960+j,830,1.25,mo=.3,bo=0.0)
    return s+H.ban_om(1190+160*v,900+100*v,2.2,'#A2A89A',xoay=40+40*v,tu=(1500,300),khuyu=(1600,700),ao='#CBC7BA')
def _chop(t,u):
    cl=.55<u<.95
    s=D.mat_xam(960,470,2.7,mo=.1,liec=0,mat_mo=not cl,xoa=True)
    return s
C3[48]=[
 (299,B('gam',_mat_khang,z=(1.02,1.14),at=(960,540))),
 (300,B('gam',_ba_sat,L(D.phu_,'#04061A',.3),z=(1.02,1.16),at=(1100,520))),
 (301,B('tranh',_va_ao,z=(1.02,1.14),at=(920,620))),
 (302,B('gam',_roi,z=(1.02,1.12),at=(1000,620))),
 (303,B('gam',_cham_ma,z=(1.02,1.18),at=(1000,520))),
 (304,B('buong_mo',_cung,z=(1.02,1.14),at=(1040,660),rung=.0)),
 (305,B('gam',_chop,z=(1.04,1.18),at=(960,460))),
]
# ---------- 49 ----------
def _nua_nua(t,u):
    return D.mat_hai_nua(960,450,1.9+.05*math.sin(t*9),t)
def _thi_tham(ben,vai=None,xoay=0,quay_=0.0,mo_=.1,liec=0,mat_mo=True,bieu='khoc',cuoi=False):
    """Khang ghé vào tai bà (ben=-1: tai trái của bà, nằm bên phải màn hình)"""
    def f(t,u):
        bx=760 if ben<0 else 1160; kx=1480 if ben<0 else 440
        xo=xoay(u) if callable(xoay) else xoay
        s=D.mat_xam(bx,470,1.6,mo=min(1,mo_+1.2*am('BA',t)),xac=False,xoa=True,xoay=xo,liec=liec,mat_mo=mat_mo,miem=not cuoi)
        s+=mt('khang',kx+(-90 if ben<0 else 90)*em(u/.8),640,2.3,bieu,vai,liec=-10*(1 if ben<0 else -1),rot=-9*(1 if ben<0 else -1),ls='am')(t,u)
        return s
    return f
def _nghieng_ve(u): return -24*em((u-.4)/1.6)
def _liem_nho(t,u): return D.mat_xam(960,450,2.2,mo=.35,liec=-3,xoay=-6)+G(960,450,2.2,p('M-10,66 C-4,110 36,110 40,68Z','#8A5A64',6),r=-6)
def _nho_luoi(t,u):
    v=em((u-1.0)/.5)
    return mt('khang',960,480,3.4,'so',liec=9 if u<1.2 else 0)(t,u)+f'<g opacity="{.65*v*(1-em((u-2.4)/.5)):.2f}">'+_liem_nho(t,u)+'</g>'
def _an_vo(t,u):
    return ('<g filter="url(#f_am)">'+D.mat_xam(760,450,1.5,mo=.08+.16*abs(math.sin(t*5.2)),xac=False,xoa=False,miem=True)+D.khoai(900,700+8*math.sin(t*5.2),1.4,vo=True)+H.ban_om(1040,720,1.6,'#C99470',xoay=20)
            +mt('khang_be',1500,680,2.2,'buon',liec=-10,ls='am')(t,u)+D.khoai(1360,940,1.0,be=True,khoi=t)+'</g>'+D.phu_('#6A4410',.13))
def _om_khoc(t,u):
    j=7*math.sin(t*14)
    return (_xa(y=860,h=130)+D.ba_ngoi(820,880,1.45,xac=False,miem=False,xoay=-10,liec=6,mat_mo=False)+mt('khang',1150+j,560+j,2.4,'khoc','KHANG',rot=-28,ls='am')(t,u)
            +D.giot(1100,640+200*((u*.9)%1),1.2)+H.ban_om(1260,680+10*math.sin(t*4),1.6,'#C99470',xoay=-34,tu=(900,700),khuyu=(1300,880),ao='#5B3A28'))
C3[49]=[
 (306,B('buong_mo',_nua_nua,z=(1.02,1.18),at=(960,480),rung=.25)),
 (307,B('buong_mo',_thi_tham(-1,'KHANG',mat_mo=False),z=(1.02,1.14),at=(1100,520))),
 (308,B('buong_mo',_thi_tham(-1,mat_mo=True),z=(1.14,1.24),at=(820,480))),
 (309,B('buong_mo',_thi_tham(1,xoay=_nghieng_ve),z=(1.02,1.14),at=(980,500))),
 (310,B('buong_mo',mx(960,440,1.8,'BA',.1,xac_=False,xoa=True,miem=True,mat_mo=True,xoay=-14),Q(960,460,620,500,.3,'#F0B060'),z=(1.0,1.18),at=(960,470))),
 (311,B('buong_mo',_nho_luoi,z=(1.02,1.16),at=(960,480))),
 (312,B('buong_mo',_thi_tham(1,'KHANG',xoay=-22,mat_mo=True,bieu='buon'),z=(1.02,1.16),at=(860,520))),
 (313,B('buong_mo',mx(960,440,1.9,'BA',.05,xac_=False,xoa=False,miem=False,xoay=-10),Q(960,460,620,500,.34,'#F0B060'),z=(1.0,1.2),at=(960,500))),
 (314,B('bep',_an_vo,z=(1.02,1.14),at=(1000,600))),
 (315,B('buong_mo',_om_khoc,Q(960,560,700,520,.26,'#F0B060'),z=(1.02,1.14),at=(1040,600))),
]
# ---------- 50 ----------
def _nhin_duoi(t,u):
    s=_xa(y=560,h=100)+D.ba_ngoi(560,580,.95,xac=False,miem=True,mat_mo=True,xoay=10,liec=9,mo=.1+1.2*am('BA',t))
    return s+D.chieu(1300,960,900,90)+D.nam('loc_tran',1300,960,1.3,bieu='hon')+D.giot(1010+40*em(u/3),900,1.0)
def _nuoc_mat_chu(t,u):
    v=em((u-.4)/1.6)
    return D.chieu(960,960,1900,160)+D.co_nam('loc',760,600,4.2)+G(760,600,4.2,ron.mat_nguoi('loc',bieu='hon',mo_mieng=0,liec=0,chop=0,lech=18),r=-76)+D.giot(611-175*v,512+228*v,1.4)+H._n(f'M611,512 q{-87*v:.0f},{105*v:.0f} {-175*v:.0f},{228*v:.0f}','#CFE8F6',7,.6)
C3[50]=[
 (316,B('buong_mo',_nhin_duoi,den(200,1040,.8),z=(1.02,1.12),at=(960,660))),
 (317,B('buong_mo',_nuoc_mat_chu,z=(1.02,1.18),at=(820,620))),
 (318,B('buong_mo',mx(960,440,1.8,'BA',.05,xac_=False,xoa=False,miem=True,mat_mo=False,xoay=6),Q(960,460,560,460,.2,'#F0B060'),z=(1.0,1.14),at=(960,460))),
]
# ---------- 51 ----------
def _bung_dap(t,u,x=960,y=1500,sc=2.4):
    s=D.ba_dung(x,y,sc,xac=False,miem=True,mat_mo=True,mo=.1+1.0*am('BA',t),T=(-110,-280),P=(110,-280),dau_=True)
    for i,(a,f) in enumerate(((-90,7.0),(70,9.3),(0,5.1))):
        k=max(0,math.sin(t*f+i*2))**3
        s+=el(x+a,y-240*sc+i*60,40+46*k,32+36*k,'#4A2E20',0,f'opacity="{.35+.4*k:.2f}" filter="url(#r_mo9)"')+el(x+a-10,y-240*sc+i*60-10,16+20*k,10+14*k,'#9A7258',0,f'opacity="{.6*k:.2f}" filter="url(#r_mo9)"')
    return s
def _om_nguc(t,u):
    j=9*math.sin(t*31)*(.5+.5*math.sin(t*2))
    return (D.mat_xam(960+j,380,1.55,mo=.5+.4*am('BA',t),xac=False,xoa=True,miem=False,mat_mo=False,xoay=4*math.sin(t*5))
            +H.ban_om(1130+j,800,2.2,'#C99470',xoay=20,tu=(1720,1500),khuyu=(1620,1060))+H.ban_om(790+j,880,2.2,'#C99470',lat=True,xoay=-20,tu=(200,1500),khuyu=(300,1100)))
def _di_got(t,u):
    x=420+620*em(u/3.0)
    return D.chum_(1780,1100,.9)+D.ba_dung(x,1010,1.15,xac=False,miem=True,mat_mo=True,cong=.3,mo=.1,liec=8)+''.join(el(x-150-i*130,1012,44,12,'#1A100A',0,f'opacity="{.6-i*.14:.2f}"') for i in range(4))
def _chi_qt(t,u):
    s=p('M620,110 H1700 V900 H620Z','#0E1726',0)+D.quan_tai(1180,760,.8)+mua(t,.45,160)+p('M580,80 H1740 V120 H580Z M580,80 h50 v830 h-50Z M1700,80 h50 v830 h-50Z','#3A2416',9)
    return s+D.ba_dung(400,1070,1.2,xac=False,miem=True,mat_mo=True,mo=.1+1.0*am('BA',t),P=(330,-420),liec=9)
def _niu(t,u):
    j=30*math.sin(t*7)
    return (D.ba_ngoi(640,940,1.3,xac=False,miem=True,mat_mo=True,xoay=8,liec=8)+mt('khang',1350+j,560,2.6,'khoc','KHANG',liec=-10,rot=4*math.sin(t*7))(t,u)
            +H.ban_om(760+j,770,1.7,'#D9A67E',lat=True,xoay=10,tu=(1300,900),khuyu=(1040,900),ao='#4C3B2C'))
def _coc(t,u):
    k=max(0,1-abs(u-.5)/.16)+max(0,1-abs(u-.95)/.16)*0
    return (mt('khang',1300,620,2.8,'khoc',liec=-10,rot=8*k)(t,u)+D.mat_xam(520,400,1.2,mo=.1+1.2*am('BA',t),xac=False,xoa=False,miem=True,liec=9)
            +H.ban_om(1230,330+90*k+5*math.sin(t*23),1.7,'#C99470',xoay=20,tu=(420,900),khuyu=(760,760),ao='#5B3A28'))
C3[51]=[
 (319,B('buong_mo',_me_nam(520,980,1.0),lambda t,u:D.chieu(1400,980,800,80)+D.nam('loc_tran',1400,980,1.0,bieu='hon'),mx(960,330,1.1,'BA',.1,xac_=False,miem=True,mat_mo=True,xoay=0),z=(1.02,1.12),at=(960,600))),
 (320,B('buong_mo',_bung_dap,z=(1.04,1.18),at=(960,760),rung=.3)),
 (321,B('buong_mo',_om_nguc,z=(1.02,1.14),at=(960,600),rung=.5)),
 (322,B('buong',_di_got,den(200,1030,.9),z=(1.02,1.12),at=(860,740))),
 (323,B('buong_mo',_chi_qt,z=(1.02,1.14),at=(1100,580))),
 (324,B('buong_mo',_niu,z=(1.02,1.14),at=(960,640))),
 (325,B('buong_mo',_coc,z=(1.02,1.14),at=(1000,500))),
]
# ---------- 52 ----------
def _ngoi_mep(x=900,y=900,sc=1.3,**k):
    k.setdefault('xac',False); k.setdefault('miem',True); k.setdefault('mat_mo',False)
    return lambda t,u:D.ba_ngoi(x,y,sc,**k)
def _dua_luoc(t,u):
    v=em((u-.3)/.9)
    return (D.ba_ngoi(660,930,1.35,xac=False,miem=True,mat_mo=True,xoay=8,liec=8,mo=.1+1.2*am('BA',t),P=(260,-230))+D.luoc(660+350*1,930-230*1.35+0,1.6,r=12-20*v)+_toc(560,12,240,420,t)
            +mt('khang',1520,660,2.2,'khoc',liec=-10)(t,u)+H.ban_om(1250-220*v,620,1.7,'#D9A67E',lat=True,xoay=-4,tu=(1900,1200),khuyu=(1500,900),ao='#4C3B2C'))
def _chai_toc(t,u):
    k=(u*.62)%1
    s=D.ba_ngoi(820,940,1.35,xac=False,miem=True,mat_mo=False,quay=-.6,xoay=6)
    s+=_toc(975,18,240,520,t*.4)+ng('khang',1360,960,1.5,'lua',bieu='khoc',dang='quy',liec=-10,voi_trai=(1080,330+260*k),nghieng=-8)(t,u)
    return s+D.luoc(1040,320+260*k,1.3,r=78)+H.ban_om(1100,330+260*k,1.4,'#D9A67E',xoay=70)+''.join(D.giot(960+i*50,700+((t*260+i*90)%200),.7) for i in range(3))
def _quay_co(t,u):
    v=em((u-.3)/1.2)
    return (D.mat_xam(820,470,1.7,mo=.12,xac=True,xoay=64*v,fx=-80*v,liec=-12*v)+mt('khang',1520,560,2.4,'sung',liec=-11,run=4)(t,u)+H.ban_om(1150,420,1.6,'#D9A67E',xoay=60)+D.luoc(1100,430,1.0,r=70))
def _giu_dau(t,u):
    j=11*math.sin(t*37)
    v=em(u/1.6)
    return (D.mat_xam(960+j,440,1.75,mo=.4+.5*am('BA',t),xac=v<.5,xoa=True,mat_mo=v>.5,xoay=40*(1-v),fx=-60*(1-v))
            +H.ban_om(700+j,370,2.4,'#C99470',lat=True,xoay=-55,tu=(100,1400),khuyu=(180,760))+H.ban_om(1220+j,370,2.4,'#C99470',xoay=55,tu=(1820,1400),khuyu=(1740,760)))
def _dan(t,u): return (D.ba_ngoi(760,930,1.35,xac=False,miem=True,mat_mo=False,mo=.1+1.2*am('BA',t),xoay=3*math.sin(t*1.1))
    +''.join(f'<g opacity="{em((u-a)/.5):.2f}">{b}</g>' for a,b in ((.6,D.chum_(1280,880,.6,nap=True)),(2.4,D.bat_com(1580,760,.8)),(4.2,D.thung(1500,1000,.7))))+den(1800,1020,.9)(t,u))
def _gat(t,u):
    k=abs(math.sin(t*3.4))
    return (D.ba_ngoi(520,940,1.3,xac=False,miem=True,mat_mo=False,mo=.1+1.2*am('BA',t))+mt('khang',1330,520+46*k,3.0,'khoc',liec=-6,ls='lua')(t,u)
            +D.giot(1220,660+260*((u*.8)%1),1.1)+D.giot(1450,640+260*((u*.8+.5)%1),1.1)+D.luoc(1000,800+80*((u*.62)%1),1.4,r=76)+H.ban_om(1080,820+80*((u*.62)%1),1.6,'#D9A67E',xoay=70))
def _chit_khan(t,u):
    v=em((u-.3)/2.0)
    s=D.mat_xam(960,420,1.65,mo=.08,xac=False,xoa=True,miem=True)+G(960,420,1.65,D.khan_qua())
    k=26*math.sin(t*7)*(1-v)
    for dau,lat in ((-1,True),(1,False)):
        s+=H.ban_om(960+dau*70+dau*k,760,1.8,'#D9A67E',lat=lat,xoay=-dau*40,tu=(960+dau*1100,1300),khuyu=(960+dau*620,1060),ao='#4C3B2C')
    return s+el(960,748,30,26,'#1A1210',7)
def _so_nut(t,u):
    v=em((u-.2)/.8)
    s=D.mat_xam(900,440,1.65,mo=.1+1.1*am('BA',t),xac=False,xoa=True,miem=False,xoay=-16*em((u-1.4)/.8))+G(900,440,1.65,D.khan_qua(),r=-16*em((u-1.4)/.8))
    return s+H.ban_om(1000-90*v,750+10*math.sin(t*3),1.6,'#C99470',xoay=-44,tu=(1500,1300),khuyu=(1420,1000),ao='#5B3A28')
def _ghe_phai(t,u):
    v=em(u/1.6)
    return (D.mat_xam(1180,450,1.65,mo=.04,xac=False,xoa=True,miem=False,xoay=-14)+G(1180,450,1.65,D.khan_qua(),r=-14)+mt('khang',330+240*v,600,2.6,'khoc','KHANG',liec=10,rot=10)(t,u)+D.giot(500+240*v,690+200*((u*.7)%1),1.0))
C3[52]=[
 (326,B('buong_mo',_dua_luoc,den(200,1030,.8),z=(1.02,1.12),at=(960,600))),
 (327,B('buong_mo',_chai_toc,den(220,1030,.9),z=(1.02,1.14),at=(1000,560))),
 (328,B('buong_mo',_quay_co,z=(1.02,1.14),at=(940,500),rung=.0)),
 (329,B('buong_mo',_liem_nho,L(D.phu_,'#10060A',.14),z=(1.0,1.2),at=(960,600))),
 (330,B('buong_mo',_giu_dau,z=(1.02,1.14),at=(960,460),rung=.5)),
 (331,B('buong',_dan,z=(1.02,1.12),at=(1100,640))),
 (332,B('buong_mo',_gat,z=(1.02,1.14),at=(1000,620))),
 (333,B('buong_mo',_chit_khan,z=(1.02,1.14),at=(960,620))),
 (334,B('buong_mo',_so_nut,Q(960,500,600,480,.22,'#F0B060'),z=(1.02,1.16),at=(920,560))),
 (335,B('buong_mo',_ghe_phai,Q(1100,500,600,480,.22,'#F0B060'),z=(1.02,1.14),at=(880,520))),
]
# ---------- 53 ----------
def _khieng_vao(t,u):
    x=1000+0*u
    v=em(u/3.0)
    s=p('M360,40 H1600 V900 H360Z','#1A2436',0)+mua(t,.45,200)+p('M320,0 H1640 V44 H320Z M320,0 h50 v900 h-50Z M1590,0 h50 v900 h-50Z','#3A2416',9)
    s+=cu(620,930,1.2)(t,u)+D.non(620,930-1.2*440-14,.6)
    for i,(nn,bx) in enumerate((('dan1',-330),('dan2',-110),('loc',110),('dan1',330))):
        bxx=1180+bx*(0.7+.3*v); yy=900+80*v-abs(math.sin(t*5+i))*10
        s+=ng(nn,bxx,yy,.9+.35*v,'dem',bieu='buon')(t,u)
    return s+D.quan_tai(1180,800+90*v,.55+.3*v)
def _buoc_vao(t,u):
    v=em((u-.3)/2.0)
    s=D.quan_tai(960,1000,1.6,mo_nap=True)
    if u<1.7: s+=D.ba_dung(960,900-60*(1-v),1.05,xac=False,miem=True,mat_mo=True,khan=True,cong=.15,mo=.1)
    else: s+=D.ba_nam(1060,830,.9,xac=False,mat_mo=False)
    return s+p('M420,880 H1500 V1040 H420Z','#5A3A20',11)+H._n('M440,920 H1480','#3E2614',8)
def _trong_quan(t,u,mat_,mo_,xac_=True,noi='XAC',mat_mo=True,bau=True,xoay=0,cuoi=False):
    s=p('M300,-10 H1620 V1090 H300Z','#5A3A20',14)+p('M420,-10 H1500 V1090 H420Z','#1A0E06',10)
    s+=D.mat_xam(960,500,1.75,mo=min(1,mo_+1.4*am(noi,t)) if noi else mo_,xac=xac_,xoa=True,mat_mo=mat_mo,miem=(not xac_) and not cuoi,xoay=xoay)
    if bau:
        k=12*math.sin(t*9)
        for dau,lat in ((-1,True),(1,False)): s+=H.ban_om(960+dau*560,900+k*dau,2.6,'#A2A89A' if xac_ else '#C99470',lat=lat,xoay=-dau*30)
    return s
def _quan_gao(t,u):
    j=12*math.sin(t*33)
    return _trong_quan(t,u,0,.5,bau=True,xoay=9*math.sin(t*11))+D.phu_('#000',.08)
def _giu_nap(t,u):
    j=12*math.sin(t*27)
    s=D.quan_tai(960,930+j*.4,1.25,rung=1.0)
    for i,(nn,x) in enumerate((('dan1',360),('dan2',700),('loc',1220),('dan1',1560))):
        s+=ng(nn,x+(j if i%2 else -j),1060,1.35,'lua',bieu='so',dang='quy',nghieng=(14 if x<960 else -14),voi_trai=((x-60 if x<960 else x-150),760+j),voi_phai=((x+150 if x<960 else x+60),760+j))(t,u)
    return s
def _qua_khe(t,u):
    s=_trong_quan(t,u,0,.08,xac_=False,noi='BA',bau=False)
    return s+p('M-10,-10 H1930 V360 H-10Z','#4A2E18',12)+p('M-10,640 H1930 V1090 H-10Z','#4A2E18',12)+''.join(H._n(f'M-10,{b} H1930','#2E1D11',9) for b in (80,200,300,720,860,1000))
def _day_nap(t,u):
    v=em((u-.2)/.5)
    s=D.quan_tai(960,900,1.35,rung=1.0 if .7<u<1.1 else 0)
    if v<1: s+=D.phu_('#000',0)+p(f'M360,{300+360*v:.0f} H1560 L1600,{390+360*v:.0f} H320Z','#6E4828',11)
    j=max(0,1-(u-.7)/.6)*(u>.7)
    return s+mt('khang',300,420,2.0,'khoc',liec=9)(t,u)+H.ban_om(520,430+360*v,2.0,'#D9A67E',lat=True,xoay=-40)+H.ban_om(1400,430+360*v,2.0,'#D9A67E',xoay=40)+''.join(H._n(f'M{960+a},{700+b} l{a*.3:.0f},{b*.3:.0f}','#E8DCC0',9,j) for a,b in ((-520,-60),(-500,80),(520,-60),(500,80)))
def _quan_rung(t,u):
    k=max(0,math.sin(t*9))**.5
    j=26*math.sin(t*41)*k
    s=D.quan_tai(960+j,930-26*k,1.4,rung=1.6,dung=True)
    return s+''.join(el(400+i*220+j,960+40*(i%2),30+30*k,12,'#8A7A62',0,f'opacity="{k*.6:.2f}" filter="url(#r_mo3)"') for i in range(6))
C3[53]=[
 (336,B('cua',_khieng_vao,z=(1.02,1.12),at=(1100,640))),
 (337,B('buong_mo',_buoc_vao,den(1780,1040,.8),z=(1.02,1.12),at=(960,700))),
 (338,B('gam',_quan_gao,z=(1.02,1.16),at=(960,500),rung=.8)),
 (339,B('buong_mo',_giu_nap,den(180,1040,.7),z=(1.02,1.12),at=(960,700),rung=.3)),
 (340,B('gam',_qua_khe,z=(1.02,1.16),at=(960,500))),
 (341,B('buong_mo',_day_nap,z=(1.02,1.12),at=(960,620))),
 (342,B('buong_mo',_quan_rung,den(1760,1040,.9),z=(1.02,1.16),at=(960,720),rung=.6)),
]
# ---------- 54 ----------
def _quanh_qt(t,u):
    s=D.quan_tai(960,800,1.1)+H.den(t,960,800-1.1*230,1.1)
    for nn,x,y,sc,l in (('me',330,1050,1.35,9),('cu',1590,1040,1.35,-9),('loc',640,1110,1.15,6),('khang',1300,1110,1.15,-6)):
        s+=ng(nn,x,y,sc,'lua',bieu='buon',dang='quy',liec=l)(t,u)
    return s
def _go_qt(t,u):
    c=u%2.2
    k=max(0,1-abs(c-.3)/.14)+max(0,1-abs(c-.75)/.14)
    s=D.quan_tai(960,900+12*k,1.55,rung=k)
    if k>0: s+=''.join(el(960,640,90+i*130,50+i*60,'none',0,f'stroke="#E8DCC0" stroke-width="{9-2*i}" opacity="{k*(.8-.2*i):.2f}"') for i in range(3))
    return s
def _ap_tay(t,u):
    v=em(u/1.0)
    return (D.quan_tai(960,1000,1.55)+mt('cu',420,420,2.4,'thuong','CU',liec=9)(t,u)+H.ban_om(1130,580+110*v,2.4,'#D2A880',xoay=62,tu=(500,800),khuyu=(720,520),ao='#46403A'))
def _giong_go(t,u):
    return D.quan_tai(960,930,1.5)+D.hoi_trang(t,(900,640),(400,300),em(u/.8))+D.hoi_trang(t,(1040,640),(1500,280),em((u-.6)/.8))+f'<g opacity="{.14+.1*math.sin(t*2.3):.2f}">'+D.mat_xam(960,620,1.0,mo=.3+1.2*am('XAC',t),than_=False)+'</g>'
def _om_goi(t,u):
    return D.quan_tai(1360,880,1.0)+ng('khang',520,1020,1.7,'lua',bieu='so',dang='quy',nghieng=4*math.sin(t*1.6),liec=9 if (u%2)<1.4 else 0,voi_trai=(640,760),voi_phai=(400,770),run=1.5)(t,u)+H.den(t,1800,1030,1.0)+mua(t,.3*(1-em((u-1)/2)),90)
C3[54]=[
 (343,B('buong',_quanh_qt,z=(1.02,1.12),at=(960,680))),
 (344,B('buong_mo',_go_qt,z=(1.02,1.14),at=(960,680))),
 (345,B('buong_mo',_ap_tay,z=(1.02,1.14),at=(940,600))),
 (346,B('buong_mo',_giong_go,L(D.phu_,'#040A10',.2),z=(1.02,1.16),at=(960,620))),
 (347,B('buong',_om_goi,z=(1.02,1.14),at=(720,720))),
]
# ---------- 55 ----------
def _nap_noi(t,u,vai='XAC_BA'):
    s=D.quan_tai(960,940,1.55)+f'<g opacity="{.2+.3*em(u/2):.2f}">'+D.mat_xam(960,600,1.15,mo=.15+1.3*am(vai,t),xac=False,xoa=True,miem=True,than_=False)+'</g>'
    return s+''.join(el(960,640,120+((u*1.3+i/3)%1)*420,70+((u*1.3+i/3)%1)*190,'none',0,f'stroke="#D8C8A8" stroke-width="5" opacity="{.5*(1-((u*1.3+i/3)%1))*min(1,am(vai,t)*4):.2f}"') for i in range(3))
def _dat_chot(t,u):
    v=em((u-.3)/1.0)
    s=D.quan_tai(1180,900,1.35)
    s+=ng('khang',520,1010,1.7,'lua',bieu='khoc',nghieng=14*v,voi_phai=(560+300*v,800-60*(1-v)),liec=9)(t,u)
    return s+p('M820,720 h200 v54 h-200Z','#2A1A0E',9)+H.ban_om(880,720-90*(1-v),1.5,'#D9A67E',lat=True,xoay=-10+4*math.sin(t*17))
def _cao_trong(t,u):
    s=p('M-10,-10 H1930 V1090 H-10Z','#160C06',0)+''.join(H._n(f'M{x},0 V1090','#2A180C',11) for x in range(150,1920,200))
    for i in range(4):
        x=560+i*200; v=(u*.6+i*.13)%1
        s+=H._n(f'M{x},260 q20,200 -10,{100+420*v:.0f}','#8A6A48',10,.9)
    return s+D.mong_tay(1000,420+360*((u*.6)%1),3.2,-70,tu=(2100,1200),khuyu=(1600,1000),ao='#CBC7BA')
def _lac_dau(t,u):
    k=math.sin(t*5.5)
    return (mt('cu',1340,480,2.5,'thuong',liec=4*k,rot=9*k)(t,u)+D.quan_tai(360,1060,1.0)+mt('khang',520,520,2.3,'khoc',liec=10)(t,u)
            +H.ban_om(720,850,2.0,'#D2A880',lat=True,xoay=24,tu=(1500,1100),khuyu=(1200,960),ao='#46403A'))
def _bep_tro(t,u):
    v=em((u-.3)/1.4)
    return (el(700,940,420,100,'#4A4238',9)+el(700,920,340,70,'#8A8074',0)+''.join(el(560+i*80,915+(i%2)*14,14,8,'#FF7A2A',0,f'opacity="{.6+.4*math.sin(t*5+i):.2f}"') for i in range(5))
            +D.khoai(700+500*v,900-330*v,1.6,khoi=t)+H.ban_om(690+500*v,930-330*v,2.0,'#D9A67E',lat=True,xoay=-16,tu=(-200,1300),khuyu=(200,1000),ao='#4C3B2C'))
def _thom(t,u):
    s=D.quan_tai(960,940,1.55)+D.khoai(960,610,1.5,khoi=t)
    k=max(0,math.sin(t*5.0))
    s+=''.join(H._n(f'M{960+a},{560-i*60:.0f} q{-a*.3:.0f},{40} {-a*.8:.0f},{90+40*k:.0f}','#D8E4E8',7,.5*k) for i,a in enumerate((-180,160,-90)))
    return s+D.hoi_trang(t,(960,520),(960,700),em((u-.2)/.6))
def _rut_tay(t,u):
    v=em((u-.2)/.5)
    return mt('khang',1060,480,3.0,'so' if u<1.0 else 'gian',liec=-8,ls='lua')(t,u)+D.quan_tai(300,1080,1.1)+p('M520,800 h200 v54 h-200Z','#2A1A0E',9)+H.ban_om(620+420*v,780+40*v,2.0,'#D9A67E',xoay=-6-20*v)
def _coi(t,u):
    hit=1.1
    v=em(u/hit)
    y=150+360*v*v if u<hit else 510
    j=26*math.sin(t*47)*max(0,1-(u-hit)/.4) if u>hit else 0
    s=D.quan_tai(960+j,940,1.55,rung=1.2 if u>hit else 0)+D.coi_da(960+j,y+100,1.4)
    if u<hit+.1: s+=ng('khang',300,1040,1.7,'lua',bieu='gian',nghieng=20*v,voi_phai=(820,y),voi_trai=(760,y+90))(t,u)
    else: s+=ng('khang',300,1040,1.7,'lua',bieu='so',nghieng=-12,run=3)(t,u)+''.join(el(960+a,660+b,40,16,'#B8A888',0,f'opacity="{max(0,1-(u-hit)*1.3):.2f}"') for a,b in ((-420,0),(-300,60),(300,60),(420,0)))
    return s
C3[55]=[
 (348,B('buong_mo',_nap_noi,z=(1.02,1.16),at=(960,640))),
 (349,B('buong_mo',_dat_chot,den(1780,1040,.8),z=(1.02,1.16),at=(860,720))),
 (350,B('gam',_cao_trong,z=(1.02,1.14),at=(1000,560))),
 (351,B('buong_mo',_lac_dau,z=(1.02,1.12),at=(920,640))),
 (352,B('bep',_bep_tro,z=(1.02,1.14),at=(960,700))),
 (353,B('buong_mo',_thom,z=(1.02,1.16),at=(960,600))),
 (354,B('buong_mo',_rut_tay,z=(1.02,1.14),at=(940,580))),
 (355,B('buong_mo',_coi,den(1780,1040,.8),z=(1.02,1.12),at=(860,640),rung=.0)),
]
# ---------- 56 ----------
def _nang(o=.7,w=210): return lambda t,u:D.vet_nang(1240,-40,960,720,70,w,o*min(1,u/1.2)*(.9+.1*math.sin(t*1.7)))+''.join(el(960+int(220*math.sin(i*2.3+t*.4)),(i*97+int(t*30))%700,4,4,'#FFF2C0',0,f'opacity="{.6*min(1,u/1.2):.2f}"') for i in range(16))
def _mo_ngoi(t,u): return p('M1160,-10 L1330,-10 1300,110 1180,120Z','#F4E8C0',10)+quang(1240,60,260,180,'#FFF0B0',.6)
def _qt_coi(t,u): return D.quan_tai(960,940,1.45)+D.coi_da(960,640,1.2)
def _phut_hoi(t,u): return _qt_coi(t,u)+D.hoi_trang(t,(960,690),(200,980),em(u/.8))+D.hoi_trang(t,(960,690),(1720,960),em((u-.25)/.8))
def _ho_sac(t,u):
    k=max(0,math.sin(t*9))
    s=D.chieu(520,940,900,90)+D.chieu(1400,940,900,90)
    for nn,x,pha in (('me',520,0),('loc_tran',1400,1.4)):
        kk=max(0,math.sin(t*9+pha))
        vao=em((u-.2)/.5)
        s+=D.hoi_trang(t,(x+(760 if x<960 else -700),300),(x,640),vao*(1-em((u-1.2)/.6)))
        s+=ng(nn,x,960,1.5,'som',bieu='hon' if u<.9 else 'nham',dang='quy',nghieng=(8+14*kk if x<960 else -8-14*kk)*(u>.9),run=2*(u>.9))(t,u) if u>.9 else D.nam(nn,x,930,1.1,bieu='hon')
        if u>1.0: s+=''.join(el(x+(150 if x<960 else -150)+(1 if x<960 else -1)*i*44,500+i*12,8+i*5,6+i*4,'#E8F0F0',0,f'opacity="{kk*(.8-i*.2):.2f}"') for i in range(4))
    return s
def _vai_non(t,u):
    v=em((u-.3)/1.0)
    return (D.quan_tai(1400,900,1.0)+ng('cu',620,1030,1.8,'som',vai='CU',bieu='buon',nghieng=24*max(0,math.sin(max(0,u-1.4)*2.6)),voi_trai=(690,700),voi_phai=(720,710))(t,u)+D.non(560+160*v,1030-1.8*440-20+400*v,.9,r=20*v))
def _meo_tuong(t,u):
    v=em((u-2.2)/.7)
    s=p('M-10,760 H1930 V1090 H-10Z','#8A7A62',11)+p('M-10,740 H1930 V800 H-10Z','#6E5E48',10)+''.join(H._n(f'M{x},810 v270','#6A5A44',6) for x in range(100,1900,190))
    if u<2.2: s+=D.meo_ngoi(t,960,760,1.7,liem=True)
    else: s+=D.meo_nhay(960+900*v,620-200*math.sin(v*math.pi)+500*v*v,1.3,r=20*v)
    return s
C3[56]=[
 (356,B('buong',_qt_coi,_mo_ngoi,_nang(.75),z=(1.02,1.14),at=(1040,480),to=(960,600))),
 (357,B('buong',_qt_coi,_nang(.8,300),L(D.phu_,'#201400',.06),z=(1.0,1.12),at=(960,700))),
 (358,B('buong',_phut_hoi,_nang(.55,260),z=(1.02,1.12),at=(960,720))),
 (359,B('buong',_ho_sac,z=(1.02,1.12),at=(960,640),rung=.0)),
 (360,B('san_ngay',_vai_non,z=(1.02,1.12),at=(860,620))),
 (361,B('san_ngay',_meo_tuong,z=(1.02,1.14),at=(1000,640))),
]
# ---------- 57 ----------
def _doan_khieng(t,u,dung=0.0,mat_=False,quay=False):
    k=lambda i:abs(math.sin(t*4.2+i*1.6))*10*(u<99 and not dung)
    x=900+(0 if dung else 160*em(u/6))
    s=''
    s+=ng('cu',x+620,940-k(0),1.3,'som',bieu='thuong')(t,u)+D.non(x+620,940-1.3*440-14,.65)
    for i,(nn,dx) in enumerate((('dan2',260),('dan1',120),('loc',-260),('dan2',-400))):
        s+=ng(nn,x+dx,960-k(i)+(14 if i%2 else 0),1.2,'som',bieu=('so' if (mat_ and i==3) else 'buon'),nghieng=8,run=(3 if (mat_ and i==3) else 0))(t,u)
    s+=p(f'M{x-480},{560} H{x+320} v34 H{x-480}Z','#8A5A2A',9)+D.quan_tai(x-70,610+6*math.sin(t*4.2),.62)
    return s
def _nguoi_lang(t,u): return ''.join(ng(n,x,y,.75,'som',bieu='buon')(t,u) for n,x,y in (('vo_bat',120,760),('me',260,780),('dan1',1700,760),('khang_be',1830,790)))
def _rac(t,u):
    s=D.vang_ma(t,200,1200,26)
    x=700+260*em(u/4)
    return s+ng('cu',x,1040,1.85,'som',vai='CU',bieu='thuong',di=(700,960),dur=4.0,voi_phai=(x+210,640+60*math.sin(t*5)))(t,u)+D.non(x,1040-1.85*440-20,.95)+D.gay(x-190,1050,1.4,r=-6)+D.vang_ma(t,int(x-60),int(x+420),10)
def _cuoi_hang(t,u):
    s=p('M700,330 H1930 v60 H700Z','#8A5A2A',10)+D.quan_tai(1500,420,.9)
    return s+mt('dan2',600,560,3.0,'so',vai='KHIENG',liec=10 if u>1.6 else 0,run=3,ls='som')(t,u)
def _go_dat(t,u):
    k=max(0,1-abs(u-.5)/.15)+max(0,1-abs(u-1.0)/.15)
    return (mt('cu',760,430,2.5,'gian','CU',liec=8,ls='som')(t,u)+D.gay(1250,1040-60*(1-k),2.0,r=6)+H.ban_om(1210,660-60*(1-k),2.0,'#D2A880',lat=True)
            +''.join(el(1250+a,1030,30+40*k,14,'#C8B48A',0,f'opacity="{k*.7:.2f}"') for a in (-110,-50,60,120)))
C3[57]=[
 (362,B('dong',_nguoi_lang,_doan_khieng,z=(1.02,1.12),at=(960,640))),
 (363,B('dong',_rac,z=(1.02,1.12),at=(960,560))),
 (364,B('dong_mo',_cuoi_hang,z=(1.02,1.16),at=(700,540))),
 (365,B('dong_mo',_go_dat,z=(1.02,1.12),at=(960,600))),
]
# ---------- 58 ----------
def _boi_hu(t,u):
    v=em((u-.6)/1.6)
    return (D.ho(960,990,340)+D.hu(960,1090-280*v,1.2,niem=True)+mt('loc',520,560,2.4,'buon','LOC',liec=7,lech=20,ls='som')(t,u)
            +H.ban_om(920,930-260*v,2.0,'#C28C66',lat=True,tu=(500,900),khuyu=(640,1050),ao='#3E4A48')+p('M-10,-10 H1930 V200 H-10Z','#4A2E1A',11))
def _dap_niem(t,u):
    hit=.6
    s=D.chieu(960,860,1500,220)
    if u<hit: s+=D.hu(960,860,1.6,niem=True)+D.cuoc(1100,300+260*em(u/hit),1.2,r=-30)
    else:
        k=em((u-hit)/.6)
        s+=D.hu(960-60*k,840,1.6,niem=False,r=110*k)
        s+=''.join(el(900+a*k*2.6,520+b*k+360*k*k,18,12,'#B02A20',5) for a,b in ((-90,-60),(-30,-110),(60,-90),(100,-20),(-60,20)))
    return s
def _ky_vat(t,u,x=960):
    return D.chieu(960,820,1900,420)+''.join(f'<g opacity="{em((u-a)/.4):.2f}">{b}</g>' for a,b in ((.2,D.lon_toc(560,700,2.4)),(1.8,D.goi_giay(1040,760,2.2)),(9,D.khuyen(1500,720,2.2))))
def _khuyen_tay(t,u):
    return (H.ban_om(900,620,4.2,'#DDB394',lat=True,xoay=-4,tu=(-200,500),khuyu=(300,760),ao='#5E4A56')+D.khuyen(1100,600,2.4)
            +''.join(el(1100+90*math.cos(t*2+i*2),560+60*math.sin(t*2+i*2),6,6,'#FFF6D0',0,f'opacity="{abs(math.sin(t*3+i)):.2f}"') for i in range(3)))
def _vai_rung(t,u):
    j=13*math.sin(t*11)
    return (D.chieu(960,980,1500,160)+D.lon_toc(700,930,1.3)+D.goi_giay(960,960,1.1)+D.khuyen(1220,930,1.2)+mt('loc',960+j*.4,440+abs(j),3.0,'khoc','LOC',liec=0,lech=20,ls='som')(t,u)+D.giot(820,560+200*((u*.8)%1),1.2))
def _goi_lai(t,u):
    v=em(u/1.8)
    return (D.chieu(960,900,1500,160)+D.goi_giay(960,860,1.8)+H.ban_om(720+90*v,840,2.4,'#D9A67E',lat=True,xoay=14)+H.ban_om(1200-90*v,840,2.4,'#D9A67E',xoay=-14)
            +mt('khang',420,420,2.0,'buon',liec=9,ls='som')(t,u)+mt('loc',1560,430,2.0,'buon',liec=-9,lech=20,ls='som')(t,u))
C3[58]=[
 (366,B('buong',_boi_hu,z=(1.02,1.12),at=(860,700))),
 (367,B('buong',_dap_niem,z=(1.02,1.14),at=(960,660),rung=.0)),
 (368,B('buong',_ky_vat,z=(1.04,1.18),at=(800,720),to=(1100,740))),
 (369,B('buong',_khuyen_tay,z=(1.02,1.16),at=(1060,600))),
 (370,B('buong',_vai_rung,z=(1.02,1.14),at=(960,560))),
 (371,B('buong',_goi_lai,z=(1.02,1.12),at=(960,660))),
]
# ---------- 59 ----------
def _mo(x=960,y=900,sc=1.3): return lambda t,u:D.mo_dat(x,y,sc,huong=t)
def _meo_nghe(t,u):
    v=em((u-.3)/1.0)
    s=D.mo_dat(960,1200,3.0)
    return s+D.meo_cong(t,960,760+30*v,1.7)+(''.join(el(960,900,60+((u*1.4+i/3)%1)*330,20+((u*1.4+i/3)%1)*100,'none',0,f'stroke="#E8DCC0" stroke-width="6" opacity="{.8*(1-((u*1.4+i/3)%1)):.2f}"') for i in range(3)) if u>1.0 else '')
def _ganh_de(t,u):
    x=260+1200*em(u/6)
    s=p('M-10,850 C400,810 1400,810 1930,860 V1090 H-10Z','#6E6236',11)
    lac=22*math.sin(t*4.4)
    s+=ng('loc',x,850-abs(math.sin(t*4.4))*14,1.45,'som',bieu='buon',lech=20,nghieng=6,voi_phai=(x+120,500),run=0)(t,u)
    s+=H._n(f'M{x-240},{500+lac*.3} L{x+300},{470-lac*.3}','#8A5A2A',18)+H._n(f'M{x+270},{475} L{x+270+lac},{680}','#5A4426',6)+D.thung(x+270+lac,760,.85)
    if .5<u: s+=el(x+270+lac,706,20,8,'#E8D27A',0,f'opacity="{abs(math.sin(t*1.7)):.2f}"')
    return s
def _meo_noc(t,u,uot=True):
    s=p('M260,1090 V760 L960,330 1660,760 V1090Z','#3A2A20',11)+p('M180,800 L960,300 1740,800 1700,850 960,380 220,850Z','#6E3A28',12)
    s+=D.meo_ngoi(t,960,330,1.25,liem=True,uot=uot)
    return s
def _nha_ngu(t,u):
    return _meo_noc(t,u,False)+p('M820,760 H1100 V1090 H820Z','#24140A',10)+H._n('M960,765 V1090','#0E0804',9)+quang(960,900,200,240,'#FF9A32',.35*(1-em((u-.8)/.8)))
C3[59]=[
 (372,B('mo',_mo(960,940,1.6),lambda t,u:D.meo_ngoi(t,960,940-1.6*120,1.3),z=(1.02,1.14),at=(960,640))),
 (373,B('mo',_meo_nghe,z=(1.02,1.16),at=(960,800))),
 (374,B('de',_ganh_de,z=(1.02,1.12),at=(960,620))),
 (375,B('san',_meo_noc,z=(1.02,1.18),at=(960,420),to=(960,340))),
 (376,B('san',_nha_ngu,z=(1.14,1.0),at=(960,520))),
]
# ---------- 60 ----------
def _nho_co(t,u):
    k=abs(math.sin(u*2.6))
    return (D.mo_dat(1160,940,1.5)+ng('loc_gia',600,1020,1.6,'som',bieu='buon',dang='quy',lech=20,nghieng=16+8*k,voi_phai=(880,900-90*(1-k)))(t,u)
            +''.join(H._n(f'M{880+a},{900-90*(1-k)} q{a},{-40} {a*2},{-60}','#4E7A32',9) for a in (-14,4,22)))
def _dat_cau(t,u):
    v=em((u-.3)/1.2)
    return (D.mo_dat(960,960,2.0)+D.qua_cau(1100,720+20*(1-v)*-1,1.6,bo=True)+mt('loc_gia',380,480,2.3,'buon',liec=9,lech=20,ls='som')(t,u)
            +D.tay_xam((560,800),(760,900),(760+240*v,640+80*v),'#C28C66','#4A4440',5)+(H.ban_om(880+180*v,640+80*v,1.6,'#C28C66',lat=True) if u<1.8 else '')+D.phu_('#201000',.4*em(u/4)))
def _chao(t,u):
    x=1900-900*em(u/1.6)
    return (ng('loc_gia',620,1020,1.7,'som',vai=None,bieu='thuong' if u<2.2 else 'buon',dang='quy',lech=20,liec=10 if u>1.8 else 0,nghieng=10*max(0,math.sin(max(0,u-2.2)*3)))(t,u)
            +ng('dan1',x,1000,1.45,'som',bieu='cuoi',di=(1900,1000),dur=1.6,voi_trai=((x-180),600) if u>1.3 else None)(t,u))
C3[60]=[
 (377,B('mo',_nho_co,z=(1.02,1.12),at=(860,720))),
 (378,B('mo',_dat_cau,z=(1.02,1.16),at=(960,700))),
 (379,B('de',_chao,z=(1.02,1.12),at=(860,680))),
]
# ---------- 61 ----------
def _ong_gia(x=960,y=1020,s=1.75,**k):
    k.setdefault('bieu','buon'); return ng('khang_gia',x,y,s,dang='quy',**k)
def _bau_cua(t,u):
    return (p('M560,80 H1360 V900 H560Z','#22160C',11)+mua(t,.3,100)+_ong_gia(960,1000,1.75,voi_trai=(1000,700),voi_phai=(920,710))(t,u)+D.ong_trau(960,720,1.5,mop=1.0))
def _ban_cuoi(t,u): return D.ban_tho(t,960,960,1.55,anh=True,ong=True)
def _than_nam():   # cổ và thân người nằm, liền từ cằm xuống chiếu
    c=NV['khang_gia']
    return (p('M600,630 C700,610 800,640 880,690 L880,850 C780,856 680,830 600,780Z',c['da'],10)
            +p('M780,860 C760,700 900,610 1100,622 C1420,640 1700,720 1830,860Z',c['ao'],11)+H._n('M790,700 q50,60 30,150','#1A1210',9,.6))
def _cua_mua(t):
    s=p('M1180,150 H1640 V470 H1180Z','#1B2A44',16)
    s+=''.join(H._n(f'M{1200+i*97%425},{160+(t*640+i*131)%270:.0f} l-4,34','#A9BCD6',3,.7) for i in range(34))
    return s+''.join(H._n(f'M{a},150 V470','#2A1A10',18) for a in (1295,1410,1525))+H._n('M1180,310 H1640','#2A1A10',14)
def _nam_nghe(t,u,sang=False,mo_=True):
    s=_cua_mua(t)+D.chieu(960,860,1800,200)+_than_nam()+G(520,700,3.6,ron.mat_nguoi('khang_gia',bieu='so' if mo_ else 'nham',mo_mieng=0,liec=10*math.sin(t*.9) if mo_ else 0,chop=chop(t,7) if mo_ else 0),r=-76)
    return s+p('M760,860 C770,640 1000,580 1300,600 C1600,620 1800,720 1820,860Z','#5A3A52',11)+H._n('M900,690 q300,-60 660,20','#3A2438',10)
def _cach_cach(t,u):
    k=abs(math.sin(t*5))
    return _nam_nghe(t,u)+''.join(chu_(1300+i*190,260-i*60+14*math.sin(t*5+i),'cạch','#C8D8E0',60+i*10,(k if i%2 else 1-k)*.6) for i in range(3))
def _keo_chan(t,u):
    v=em((u-.3)/1.4)
    k=max(0,1-abs(u-2.2)/.15)+max(0,1-abs(u-2.7)/.15)
    s=D.chieu(960,860,1800,200)+_than_nam()+G(520,700,3.6,ron.mat_nguoi('khang_gia',bieu='nham',mo_mieng=0,liec=0,chop=0),r=-76)
    x=1500-640*v
    s+=p(f'M{x:.0f},860 C{x+10:.0f},640 {x+240:.0f},580 {x+540:.0f},600 C{x+840:.0f},620 1900,720 1900,860Z','#5A3A52',11)
    return s+f'<g opacity=".94">'+D.mong_tay(x+90,680-40*(1-k)*(u>2.0),2.4,-12,'#C99470',tu=(2100,100),khuyu=(1700,150),ao='#5B3A28')+'</g>'
def _ngu_cuoi(t,u):
    v=em((u-.5)/1.6)
    s=f'<g filter="url(#f_am)">'+G(960,520,6.6,ron.mat_nguoi('khang_gia',bieu='nham' if u<1.6 else 'cuoi',mo_mieng=0,liec=0,chop=0),r=-10)+'</g>'
    return s+D.giot(720-10*v,520+300*v,1.5)+p('M-10,980 C400,840 1500,840 1930,990 V1090 H-10Z','#5A3A52',11)+quang(1500,300,700,560,'#F0B060',.2)
C3[61]=[
 (380,B('hien',_bau_cua,z=(1.02,1.16),at=(960,640))),
 (381,B('buong',_ban_cuoi,z=(1.02,1.18),at=(960,600))),
 (382,B('buong_mo',_nam_nghe,z=(1.02,1.14),at=(720,640))),
 (383,B('buong_mo',_cach_cach,z=(1.1,1.2),at=(760,600))),
 (384,B('buong_mo',_keo_chan,Q(1500,300,600,480,.14,'#F0B060'),z=(1.02,1.12),at=(940,640))),
 (385,B('buong_mo',_ngu_cuoi,z=(1.0,1.18),at=(960,520))),
]
# hai cảnh cuối đoạn 44
C3_44=[
 (281,B('cua',_gay,z=(1.02,1.14),at=(820,480))),
 (282,B('cua',_lao,z=(1.02,1.12),at=(960,560),rung=.0)),
]
