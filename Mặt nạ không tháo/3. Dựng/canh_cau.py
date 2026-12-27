"""Góc máy theo TỪNG CỤM CHỮ của lời kể: CAU[đoạn] = [(cụm chữ, góc máy), …]. Hình phải cho thấy đúng điều cụm chữ đang nói."""
from dao_dien import *
from dao_dien import _ve
import hinh as H,ron,math
CAU={}; TIENG={}
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
def quang_(t,x,y,rx,ry,o=.3,c='#E8742A'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def VR(bg,ve,**k): k.setdefault('x',0); k.setdefault('y',0); return V(bg,ve,**k)
# ---------- cảnh gian nhà: mẹ quỳ đút cơm cho cái mặt trên vách, con trai ngồi ngay bên ----------
MX,MY,MS=1420,445,.56          # chỗ treo mặt
def gian(con=True,me_liec=7,con_liec=7,mat_=0.0,lc=0.0,bieu_me='cuoi'):
    def f(t,a,b):
        u=t-a; dua_=.5+.5*math.sin(t*1.5)
        s=quang_(t,310,900,520,300,.36)+mau('lua',luadong(t,300,952,1.5))+tan(t,300,880,7)
        s+=mau('lua',H.mat_o(t,MX,MY,MS,mat=mat_,liec=lc,mo=.12+.1*dua_,com=4))
        if con:
            c_=mau('lua',ron.nguoi('phu',720,1000,1.5,dang='quy',tt=(-22,-52),tp=(22,52),nghieng=4+1.2*math.sin(t*1.1),bieu='buon',liec=con_liec,chop=chop(t,23)))
            s+=el(720,1003,130,22,'#000',0,'opacity=".4"')+c_
        s+=el(1130,983,140,22,'#000',0,'opacity=".4"')
        thx,thy=MX-30+10*dua_, MY+66+5*dua_          # lòng thìa dưới miệng gỗ
        tx,ty=thx-58,thy+112                         # chỗ tay mẹ cầm cán (thấp hơn đầu để thấy cả cánh tay)
        s+=mau('lua',ron.nguoi('me',1130,980,1.55,dang='quy',tt=(24,-64),nghieng=6,bieu=bieu_me,liec=me_liec,chop=chop(t,11),voi_phai=(tx,ty),voi_trai=(1118,842)))
        s+=mau('lua',H.thia_nho(t,tx,ty,thx,thy)+H.bat_com(t,1112,826,.42,khoi=True,dua_=False))
        return s+suong_(t,1040,.08)
    return f
# ---------- cận cái mặt ----------
def mat_can(x=960,y=520,s=1.45,thia=None,mo=0.0,mat_=0.0,liec=0.0,cuoi=0.0,com=0,nhai=False,sau=None,day=True):
    def f(t,u):
        v=lambda q:q(u) if callable(q) else q
        m=v(mo); 
        if nhai: m=.16+.2*abs(math.sin(u*5.2))
        g=quang_(t,x-520,y+300,520,420,.2)+H.mat_o(t,x,y+(5*math.sin(u*10.4) if nhai else 0),s,mo=m,mat=v(mat_),liec=v(liec),cuoi=v(cuoi),com=com,day=day)
        if thia: g+=thia(t,u)
        if sau: g+=sau(t,u)
        return g
    return f
def _thia_vao(t,u):      # thìa cơm đưa tới rồi dừng ngay trước miệng
    v=em(u/1.9); return H.thia_tay(t,520+300*v,960-240*v,1.45,-8)
def _thia_dut(t,u):      # đút vào miệng, rút thìa không
    v=em(u/.7); r=em((u-1.15)/.6); return H.thia_tay(t,820+150*v-250*r,720-25*v+130*r,1.45,-8,com=u<1.05,khoi=u<1.05)
def _thia_nang(t,u):     # múc cơm, nâng lên, thổi
    v=em(u/1.3); return quang_(t,300,900,600,420,.22)+H.thia_tay(t,1080,760-190*v+5*math.sin(t*2.2),2.25,-6)
def _mam(t,u): return H.mam(t)
def _hoc(t,u):           # hai hốc mắt mở ra rồi liếc sang bên đứa con
    mo_=em((u-.05)/.22); l=-em((u-.42)/.2)
    return quang_(t,200,800,520,420,.2)+H.mat_o(t,960,760,4.0,mat=mo_,liec=l,cuoi=.2*em((u-.8)/.4),day=False)
def _duoicam(t,u):       # dưới cằm không có cổ: cơm rơi ra
    s=quang_(t,300,860,520,380,.24)+el(960,1012,380,46,'#000',0,'opacity=".45"')+p('M-20,986 H1940 V1100 H-20Z','#241811',8)
    s+=H.mat_o(t,960,378,1.12,mo=.2+.2*abs(math.sin(u*5.2)),mat=1,liec=-.9,com=5)
    s+=''.join(f'<path d="M{x},642 q{4*math.sin(u*2+x):.0f},{l*.6:.0f} 0,{l+22*math.sin(u*1.7+x)**2:.0f}" fill="none" stroke="#D9D4BC" stroke-width="{w}" stroke-linecap="round" opacity=".7"/>' for x,l,w in((936,60,5),(968,96,7),(992,44,4)))
    return s+H.com_nam(int(2+u*2.2),960,1006,210)+H.com_roi(u,960,668,1000,3,1.4,1.25)
def _nen_roi(t,u):       # cận nền: cơm rơi bẹp xuống
    return H.com_nam(int(4+u*3),960,760,420,5)+H.com_roi(u,940,-120,700,3,1.25,2.1)
def _nhat(t,u):          # tay mẹ cúi nhặt
    v=em(u/.8); w=em((u-1.15)/.7)
    nhat_=u>1.05
    s=H.com_nam(9,900,800,430,5)+(''if nhat_ else H.cuc_com(1010,720,2.0,seed=4,bep=.6))
    return s+H.nhat(t,1010+420*(1-v)+240*w,715-460*(1-v)-260*w,1.55,kep_com=nhat_)
def _ket(t,a,b):         # màn tối: đốm than, hai hốc mắt gỗ, tên truyện
    u=t-a; q=1+.12*nhieu(t,5,3); o=em(u/.6)
    s='<radialGradient id="q_than"><stop offset="0" stop-color="#D2541A" stop-opacity=".6"/><stop offset=".35" stop-color="#8A3210" stop-opacity=".3"/><stop offset="1" stop-color="#3A1206" stop-opacity="0"/></radialGradient><rect width="1920" height="1080" fill="#050203" opacity=".5"/>'
    s+=quang_(t,960,430,520,460,.34,'#B0401A')
    s+=f'<ellipse cx="960" cy="900" rx="{880*q:.0f}" ry="{420*q:.0f}" fill="url(#q_than)"/>'
    s+=f'<g opacity="{.85*em(u/.8):.2f}" filter="url(#f_lua)">{H.mat_o(t,960,430,1.1,mat=em((u-.9)/.3),liec=0,cuoi=.6,day=False)}</g>'
    s+=el(960,905,64,20,'#4A1C10',5)+el(960,900,40,11,'#FF7A2C',0)+el(968,897,16,5,'#FFD48A',0)
    k=em((u-2.4)/.7)
    return s+f'<text x="960" y="800" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="104" font-weight="800" letter-spacing="7" fill="#E8DCC0" stroke="#1A0C08" stroke-width="12" paint-order="stroke" opacity="{k:.2f}">MẶT NẠ KHÔNG THÁO</text>'

def M_(ve,c0,c1,**k): return VR('vach',ve,c0=c0,c1=c1,**k)
# ---------- móc mở đầu: cái mặt mở mắt gọi mẹ, thìa cơm, rồi lộ ra đứa con thật ----------
from ma_so import giat
_mo_mat=mat_can(960,560,1.75,mat_=lambda u:em((u-.16)/.12),mo=lambda u:.85*em((u-.3)/.3),cuoi=lambda u:em((u-.2)/.3),day=False)
def _toi_roi_sang(t,u):   # khung đầu còn thấy mặt nhắm mắt trong tối, rồi bừng lên
    return _mo_mat(t,u)+quang_(t,960,620,560,520,.34,'#FF7A28')+f'<rect x="-200" y="-200" width="2320" height="1480" fill="#020103" opacity="{.3*(1-em((u-.14)/.1)):.3f}"/>'
_dut_cuoi=mat_can(1030,520,1.75,thia=_thia_dut,mat_=1,liec=0,cuoi=1,mo=lambda u:.95-.55*em((u-.95)/.25),com=7)
_lao=mat_can(960,560,1.75,mat_=1,liec=0,cuoi=1,mo=1.0,day=False)
_con_that=C('phu',bieu='khoc',bg='nha_dao_mo',s=3.3,x=960,y=540,liec=8,c0=(1.0,960,540),c1=(1.14,960,520))
def _khong_phai(t,a,b):   # mặt con thật; cuối nhịp: cái mặt chồm thẳng vào ống kính rồi tắt đèn
    lao=b-1.15
    if t<lao: return _con_that(t,a,lao)
    u=t-lao
    bg,cam,d,than,o=_lao_goc(t,lao,b)
    z=1.0+1.1*em(u/.28); r=34*math.exp(-u*4)
    o=dict(o); o['tren']=o.get('tren','')+f'<rect width="1920" height="1080" fill="#6E0A06" opacity="{.6*math.exp(-u*9):.3f}"/>'+(f'<rect width="1920" height="1080" fill="#020103" opacity="{em((u-.8)/.12):.3f}"/>')
    return bg,giu(z,960+r*math.sin(t*83),560+r*math.cos(t*67)),d,than,o
_lao_goc=M_(_lao,(1.0,960,540),(1.0,960,540))
_khong_phai.bg=_con_that.bg; _khong_phai.amb=_con_that.amb
CAU[1]=[
 ('Mẹ ơi',giat(M_(_toi_roi_sang,(1.0,960,540),(1.16,960,580),amb='nha_dem'),tre=.16,k=.14)),
 ('Ăn đi con',M_(_dut_cuoi,(1.08,990,600),(1.24,1000,640))),
 ('Người đang đút cơm',goc('nha_dao',gian(con=True,bieu_me='cuoi'),(1.34,1090,680),(1.16,1050,650),amb='nha_dem')),
 ('Nhưng đứa vừa gọi mẹ',giat(M_(mat_can(960,560,2.0,mat_=1,liec=lambda u:-em((u-.3)/.3),cuoi=1,mo=.35,day=False),(1.0,960,540),(1.2,960,580),rungm=.35),tre=.02,k=.1)),
 ('không phải tôi',_khong_phai),
 ('Mâm cơm có',VR('nen_chieu',_mam,loc='am',c0=(1.0,960,540),c1=(1.14,960,560),x=960,y=540,amb='nha_dem')),
 ('Đôi của tôi',VR('nen_chieu',_mam,loc='am',c0=(1.75,1225,680),c1=(2.05,1260,690),x=960,y=540,amb='nha_dem')),
 ('Sao hôm nay',C('me',bieu='cuoi',bg='nha_dao_mo',vai='ME',s=2.5,x=960,y=655,liec=7,c0=(1.02,960,540),c1=(1.12,960,520))),
 ('Tôi ngồi ngay',goc('nha_dao',gian(con=True),(1.34,1090,680),(1.22,1070,660),amb='nha_dem')),
 ('Đói cồn cào',C('phu',bieu='buon',bg='nha_dao_mo',s=3.0,x=960,y=520,liec=8,c0=(1.0,960,540),c1=(1.12,960,520))),
 ('Mẹ không nhìn tôi',goc('nha_dao',gian(con=True,me_liec=9,con_liec=8),(1.75,930,720),(1.9,960,700),amb='nha_dem')),
 ('Cái mặt trên vách',M_(mat_can(960,520,1.42),(1.0,960,540),(1.2,960,520))),
 ('Nó liếc sang tôi',M_(_hoc,(1.0,960,540),(1.08,930,540),rungm=.45)),
 ('Nó vừa nhai',M_(mat_can(960,250,2.7,nhai=True,com=12,mat_=0,day=False),(1.0,960,540),(1.12,960,560))),
 ('vừa nhìn tôi mà',M_(mat_can(960,520,1.55,mat_=1,liec=-1,cuoi=lambda u:em(u/.9),mo=lambda u:.3*em(u/.9),com=5),(1.04,960,540),(1.22,960,560))),
 ('Nó không có cổ họng',M_(_duoicam,(1.0,960,540),(1.12,960,640))),
 ('Cơm nhai xong',VR('nen_chieu',_nen_roi,loc='am',c0=(1.3,960,690),c1=(1.6,960,740))),
 ('dưới cằm',VR('nen_chieu',_nhat,loc='am',c0=(1.25,1060,640),c1=(1.45,1080,680))),
 ('khen con ngoan',C('me',bieu='cuoi',bg='nha_dao_mo',s=2.5,x=960,y=655,liec=8,rot=8,c0=(1.06,960,540),c1=(1.16,940,520))),
 ('Chuyện bắt đầu',goc('vach',_ket,(1.0,960,540),(1.14,960,500),amb='nha_dem')),
]
TIENG[1]=[
 ('Mẹ ơi',-.78,'giat',.2,0),('Mẹ ơi',-.7,'nut',.16,.1),('Mẹ ơi',.9,'cuoi_go',.1,.2),
 ('Ăn đi con',.15,'thia',.11,-.2),('Ăn đi con',.65,'nhai',.14,0),
 ('Nhưng đứa vừa gọi mẹ',-.05,'tram',.14,0),('Nhưng đứa vừa gọi mẹ',.6,'ket',.1,.15),
 ('không phải tôi',.9,'rit_go',.2,0),('không phải tôi',.95,'giat',.2,0),
 ('Mâm cơm có',.1,'bat_dua',.06,-.1),
 ('Sao hôm nay',.5,'thia',.08,0),('Sao hôm nay',1.0,'nhai',.07,0),
 ('Cái mặt trên vách',-.2,'tram',.12,0),
 ('Nó liếc sang',.35,'ket',.11,.1),
 ('Nó vừa nhai',-.05,'nhai',.14,0),
 ('vừa nhìn tôi',.1,'van_san',.07,.2),
 ('Nó không có cổ',.55,'com_roi',.16,0),('Nó không có cổ',1.35,'com_roi',.13,.15),
 ('Cơm nhai xong',.35,'com_roi',.16,-.15),('Cơm nhai xong',1.0,'com_roi',.14,.2),('Cơm nhai xong',1.55,'com_roi',.12,0),
 ('Mẹ cúi nhặt',.1,'van_san',.04,0),
 ('Chuyện bắt đầu',.1,'tram',.11,0),
]

# ---- các đoạn sau ----
import importlib
for _m in('canh_a','canh_b','canh_c','canh_d','tieng_tap','canh_hu'):
    try: _x=importlib.import_module(_m)
    except ModuleNotFoundError as e:
        if e.name!=_m: raise
        continue
    CAU.update(_x.CAU)
    for _n,_ds in getattr(_x,'CHEN',{}).items(): _x.chen(CAU,_n,_ds)
    for _n,_v in getattr(_x,'TIENG',{}).items(): TIENG[_n]=(TIENG.get(_n,[]) if _m=='canh_hu' else [])+_v
