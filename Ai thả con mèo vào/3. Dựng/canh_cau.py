"""Góc máy theo TỪNG CỤM CHỮ của lời kể: CAU[đoạn] = [(cụm chữ, góc máy), …]. Hình phải cho thấy đúng điều cụm chữ đang nói."""
import math
from dao_dien import *
from dao_dien import _ve
import hinh as H,ron
CAU={}; TIENG={}
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
def quang_(t,x,y,rx,ry,o=.3,c='#E8742A'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def toi_(o,c='#020103'): return f'<rect x="-200" y="-200" width="2320" height="1480" fill="{c}" opacity="{o:.3f}"/>'
def S(bg,than,c0,c1,**k): return goc(bg,than,c0,c1,**k)

# ================= ĐOẠN 1 =================
def _vai_day(t,a,b):          # khung đầu: tấm vải đang nhổm, miệng há theo tiếng hỏi
    u=t-a; z=am('XAC',t); len_=1-em(u/1.1)
    return quang_(t,960,1080,700,420,.34)+H.vai(960+3*z*math.sin(t*71),430+70*len_+4*math.sin(t*1.4),1.12,mo=min(1,.1+1.5*z))
def _vai_truot(t,a,b):        # vải tuột xuống: mặt bà xám, mắt trừng, răng đen
    u=t-a; v=em((u-.15)/.75)
    g=quang_(t,960,1000,700,420,.3)+H.ba(960,440+3*math.sin(t*1.2),1.62,mo=.22+.1*v,liec=0)
    if v<1: g+=H.vai(960-30*v,440+1150*v*v,1.62,mo=.2,sang=1)
    else:
        g+=f'<g transform="translate(0,1150)">'+H.vai(930,440,1.62,mo=.1)+'</g>'
    return g+toi_(.0)
def _gam(t,a,b):              # dưới gầm giường: hai mắt mèo
    u=t-a
    return quang_(t,960,780,620,300,.22,'#6A8AB0')+H.meo(t,960,640,1.35+.1*em(u/1.6),mo=em((u-.12)/.14))+toi_(.25*(1-em(u/.3)))
def _ngoi(t,x=740,y=520,sc=.62,fx=0.0,mo=.2,xoay=0.0,liec=0.0):   # cái xác ngồi trên giường, vải dồn ngang lưng
    chan=p('M700,780 C720,712 800,704 870,722 C940,736 1010,720 1060,704 C1096,696 1112,720 1104,744 C1090,770 1060,782 1000,784Z','#C2BEB0',9)+ln('M830,736 q90,24 200,-6 M900,760 q70,8 150,-10',c='#8A8678',w=6)
    return (el(x+140,778,400,24,'#000',0,'opacity=".4"')+chan+'<clipPath id="c_giuong"><rect x="0" y="0" width="1920" height="764"/></clipPath><g clip-path="url(#c_giuong)">'+H.ba(x,y,sc,mo=mo,fx=fx,xoay=xoay,liec=liec)+'</g>'
            +p(f'M{x-230},786 C{x-200},690 {x-120},672 {x-90},706 C{x-20},676 {x+60},694 {x+110},702 C{x+200},690 {x+260},730 {x+270},786 C{x+120},810 {x-100},812 {x-230},786Z','#C9C5B7',9)
            +ln(f'M{x-150},730 q40,30 30,62 M{x+60},718 q10,40 -10,78 M{x+170},726 q30,20 34,60',c='#8A8678',w=6))
def _toan_buong(t,a,b):       # cả buồng: xác ngồi dậy, cháu ôm cột, đèn dầu
    u=t-a; len_=em(u/.5)
    s=H.den(t,1560,772,.8)+quang_(t,1560,640,620,420,.2)
    s+=_ngoi(t,740,470+110*(1-len_),.74,mo=.12,fx=-30)
    s+=H.cot_truoc(1300,74)
    s+=mau('lua',ron.nguoi('khang',1420,985,1.22,bieu='so',voi_trai=(1268,640),voi_phai=(1270,742),chop=chop(t,31),liec=-8,nghieng=-6))
    return s
def _quay(t,a,b):             # cổ quay từng nấc về phía người xem
    u=t-a; k=0 if u<.55 else (1 if u<1.05 else 2)
    fx=(-34,-17,0)[k]; xoay=(-13,-5,4)[k]; z=am('XAC',t)
    r=7*math.exp(-9*min(abs(u-.55),abs(u-1.05)))
    return (quang_(t,1500,900,560,420,.26)+H.ba(960+r*math.sin(t*90),440,1.5+.14*em(u/(b-a)),mo=min(1,.12+1.3*z),fx=fx,xoay=xoay,liec=(-6,-3,0)[k])
            +toi_(.35*(1-em(u/.35))))
def _om_cot(t,a,b):           # người cháu ôm cột, mặt cắt không còn giọt máu
    return C('khang',bieu='so',bg='buong_mo',s=3.1,x=1010,y=500,rot=-5,run=3.5)
_khang_mat=C('khang',bieu='so',bg='buong_mo',s=3.1,x=1010,y=490,rot=-5,run=3.5,
             sau=lambda t,a,b:f'<rect width="1920" height="1080" fill="#7E96AA" opacity=".14"/>'+H.cot_truoc(560,250)+p('M690,800 C820,840 940,960 1010,1120 L800,1120 C770,1010 700,930 640,880Z','#4C3B2C',10)+H.ban_om(640,830,1.8,xoay=12),
             c0=(1.0,960,540),c1=(1.16,960,520))
def _then(t,a,b):             # cửa cài then, tay đặt lên rồi rụt lại
    return H.then_cua(t,t-a)
def _ngoai(t,a,b):            # trời còn lâu mới sáng: nhà ngói trong mưa đêm, chớp
    u=t-a
    return toi_(.6,'#040816')+f'<path d="M540,570 h160 v110 h-160Z" fill="#E8A24A" opacity="{.85+.15*nhieu(t,6,1):.2f}" style="mix-blend-mode:screen"/>'+mua(t,.42,150)+H.chop_trang(u,(.35,.55),.6)
def _den_cu(t,a,b):           # màn tối, ngọn đèn dầu run
    u=t-a
    return H.den(t,960,860,1.7+.12*em(u/(b-a)),tat=em(u/.3))
def _ten(t,a,b):              # tên truyện, mắt mèo mở ra phía sau
    u=t-a
    s=quang_(t,960,520,760,420,.2,'#7A1E14')+H.den(t,960,990,.9,tat=1-.55*em((u-1.6)/.6))+H.meo(t,960,330,1.15,mo=em((u-.9)/.2),than_=False)
    k=em((u-.15)/.6)
    return s+f'<text x="960" y="640" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="112" font-weight="800" letter-spacing="6" fill="#E8DCC0" stroke="#1A0C08" stroke-width="12" paint-order="stroke" opacity="{k:.2f}">AI THẢ CON MÈO VÀO</text>'

CAU[1]=[
 ('Đứa nào',S('buong_mo',_vai_day,(1.0,960,540),(1.14,960,480),amb='buong_mua')),
 ('Bà tôi tắt thở',S('buong_mo',_vai_truot,(1.02,960,540),(1.16,960,500))),
 ('chập tối+0.35',S('gam',_gam,(1.0,960,560),(1.18,960,640))),
 ('bà ngồi dậy',S('buong',_toan_buong,(1.04,960,580),(1.2,960,600),rungm=.0)),
 ('hỏi câu ấy+0.05',S('buong_mo',_quay,(1.0,960,540),(1.08,960,480))),
 ('Khang',_khang_mat),
 ('Cửa nhà đã cài',S('cua',_then,(1.04,960,540),(1.18,1000,540))),
 ('Trời còn lâu',S('lang',_ngoai,(1.05,960,540),(1.2,880,560),amb='mua_ngoai')),
 ('Đến bây giờ',S('toi',_den_cu,(1.0,960,560),(1.12,960,620))),
 ('đêm tôi tưởng',S('toi',_ten,(1.0,960,540),(1.08,960,520))),
]
TIENG[1]=[
 ('Đứa nào',-.4,'sam',.1,0),('Đứa nào',-.35,'vai',.12,0),
 ('Bà tôi',-.25,'vai',.18,0),('Bà tôi',.45,'giat',.14,0),
 ('Nửa đêm',-1.45,'meo_gao',.15,-.2),
 ('bà ngồi dậy',-.05,'ket',.12,-.2),('bà ngồi dậy',.25,'tho_so',.07,.4),
 ('câu ấy',1.0,'nut_co',.13,0),('câu ấy',1.5,'nut_co',.13,0),
 ('Khang',0,'tim',.15,0),('Khang',.7,'tim',.17,0),
 ('Cửa nhà',-.15,'tre_ket',.15,-.1),('Cửa nhà',.75,'go_khe',.12,.1),
 ('Trời còn lâu',.2,'sam',.16,.2),('Trời còn lâu',0,'mua_hien',.07,0),
 ('đêm tôi tưởng',1.1,'meo_gu',.1,0),
]

# ================= ĐOẠN 2 =================
def _lang(t,a,b): return mua(t,.3,130)+H.chop_trang(0,(9,),0)
def _cua_so(t,a,b): return quang_(t,620,625,190,150,.34,'#FFB24A')+mua(t,.28,110)
def _ngoay_toan(t,a,b):       # bà ngồi bậu cửa ngoáy trầu
    u=t-a; k=math.sin(t*7)
    ong=p('M828,742 h70 l-6,108 h-58Z','#A87E34',8)+el(863,742,36,10,'#3A2408',7)
    chia=ln(f'M{900-10*k:.0f},{660+22*k:.0f} L866,{752+14*k:.0f}',c='#17100F',w=20)+ln(f'M{900-10*k:.0f},{660+22*k:.0f} L866,{752+14*k:.0f}',c='#9A8A72',w=11)
    g=ron.nguoi('ba',890,990,1.42,dang='quy',voi_trai=(838,815),voi_phai=(905+(-10*k),668+22*k),bieu='thuong',nghieng=5+1.5*k,liec=0,chop=chop(t,19))
    return mau('som',g+ong+chia)+mua(t,.12,50)+f'<path d="M0,0 H180 V1080 H0Z" fill="#1A2030" opacity=".2"/>'
def _tay(t,a,b):              # cận tay: cạch, cạch
    d=(a+.14,a+.62,a+1.55,a+2.05)
    return quang_(t,300,300,500,400,.18)+H.tay_ngoay(t,d)
def _ba_cuoi(t,a,b):          # bà cười, răng đen
    u=t-a
    return H.ba(960,430+3*math.sin(t*1.3),1.6,xac=False,mo=.2+.8*em(u/1.2),xoay=4*math.sin(t*.8),xoa=False)
def _mieng(t,a,b):            # cười là tối cả miệng
    u=t-a
    return H.ba(960,540-84*6.2+110,6.2,xac=False,mo=.6+.4*em(u/1.0),xoa=False)+toi_(.45*em((u-.9)/.7))
_be=C('khang_be',bieu='sung',bg='hien_mo',s=3.0,x=960,y=560,rot=4,c0=(1.0,960,540),c1=(1.14,960,520))
CAU[2]=[
 ('Năm ấy tôi',S('lang',_lang,(1.0,960,540),(1.14,940,580))),
 ('Làng chưa có',S('lang',_cua_so,(1.9,700,620),(2.35,640,625))),
 ('Cả đời tôi',S('hien',_ngoay_toan,(1.5,920,660),(1.8,890,670))),
 ('Cạch',S('hien_mo',_tay,(1.0,960,540),(1.1,960,640))),
 ('Bà tôi răng đen',S('hien_mo',_ba_cuoi,(1.0,960,540),(1.1,960,500))),
 ('Bà cười là',S('hien_mo',_mieng,(1.0,960,540),(1.12,960,570))),
 ('hồi bé',_be),
]
TIENG[2]=[
 ('Năm ấy',-.45,'mua_hien',.06,0),
 ('Cả đời',-1.3,'ngoay_trau',.13,.1),('Cạch',.02,'ngoay_trau',.18,0),('Cạch',.95,'ngoay_trau',.15,0),
 ('hồi bé',.6,'go_khe',.05,0),
]

# ================= CÁC ĐOẠN SAU (canh_b … canh_e) =================
import importlib,os
for _m in ('canh_b','canh_c','canh_d','canh_e'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),_m+'.py')): CAU.update(importlib.import_module(_m).C3)
import canh_e
CAU[2]=CAU[2]+canh_e.C2
CAU[44]=CAU[44]+canh_e.C3_44
