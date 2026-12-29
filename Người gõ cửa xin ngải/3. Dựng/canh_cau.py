"""Góc máy theo TỪNG CỤM CHỮ của lời kể: CAU[đoạn] = [(cụm chữ, góc máy), …]. Hình phải cho thấy đúng điều cụm chữ đang nói."""
import math,random
from dao_dien import *
from dao_dien import _ve
import hinh as H,ron
CAU={}; TIENG={}
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
def quang_(t,x,y,rx,ry,o=.3,c='#E8742A'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def toi_(o,c='#020103'): return f'<rect x="-200" y="-200" width="2320" height="1480" fill="{c}" opacity="{o:.3f}"/>'
def S(bg,than,c0,c1,**k): return goc(bg,than,c0,c1,**k)
def den_(t,x,y,sc,tat=1.0):
    f=1+.18*nhieu(t,7,2); lc=7*nhieu(t,3,9)
    s=f'<ellipse cx="0" cy="-200" rx="{300*f:.0f}" ry="{260*f:.0f}" fill="#FF9A32" opacity="{.3*tat}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    s+=el(0,0,62,16,'#7A5A28',7)+p('M-12,-4 C-6,-50 -18,-80 -10,-110 H10 C18,-80 6,-50 12,-4Z','#9A742E',7)+el(0,-118,62,16,'#A8842E',7)
    s+=f'<path d="M-15,-124 C-26,-150 {lc-12:.0f},-166 {lc:.0f},{-124-92*f*tat:.0f} C{lc+14:.0f},-166 26,-150 15,-124 Q0,-114 -15,-124Z" fill="#FF9A32"/>'
    s+=f'<path d="M-7,-126 C-12,-142 {lc*.6-5:.0f},-152 {lc*.6:.0f},{-126-46*f*tat:.0f} C{lc*.6+7:.0f},-152 12,-142 7,-126Z" fill="#FFF0B0"/>'
    return f'<g transform="translate({x},{y}) scale({sc})">{s}</g>'

# ================= ĐOẠN 1 =================
def _go(u,moc): return max([0]+[math.exp(-(u-m)*7) for m in moc if u>=m])
def _cua_dau(t,a,b):          # khung đầu: bóng bờm xờm sau liếp, móng thò qua kéo xuống
    u=t-a; k=_go(u,(.05,.55,1.6,2.0))
    return H.cua_lip(t,rung=k,vuot=em((u-.25)/2.4),lo=True)
def _mat(t,a,b): return H.mat_khe(t,t-a)

def _vai(n,x,y,sx=1.0):
    c=NV[n]
    return p(f'M{x-200*sx},{y+420} C{x-190*sx},{y+200} {x-120*sx},{y+120} {x},{y+110} C{x+120*sx},{y+120} {x+190*sx},{y+200} {x+200*sx},{y+420}Z',c['ao'],9)
def _dau(n,x,y,s,bieu='nham',rot=0,mo=0,liec=0.0,t=0):
    return (p(f'M{x-34*s:.0f},{y+60*s:.0f} h{68*s:.0f} v{70*s:.0f} h{-68*s:.0f}Z',NV[n]['da'],6)
            +f'<g transform="translate({x},{y}) scale({s},{s*1.08:.3f}) rotate({rot})">{ron.mat_nguoi(n,bieu=bieu,mo_mieng=mo,liec=liec,chop=chop(t,int(x)%13+3) if bieu!="nham" else 0)}</g>')
def _chan(y0,len_,mau='#4A3A4E'):
    """cái chăn đắp ngang vai hai người, phập phồng theo nhịp thở"""
    return (p(f'M180,{y0-len_} C420,{y0-70-len_} 560,{y0+10} 760,{y0-30-len_*.5} C900,{y0+20} 1010,{y0+20} 1160,{y0-30+len_*.5} C1360,{y0+10} 1520,{y0-66+len_} 1760,{y0+len_} L1840,1180 L120,1180Z',mau,10)
            +ln(f'M300,{y0+50} q120,120 90,380 M760,{y0+40} q-30,180 40,400 M1180,{y0+40} q60,170 -10,400 M1600,{y0+50} q-90,140 -60,380',c='#2E2232',w=12)
            +ln(f'M230,{y0+4} C480,{y0-30} 640,{y0+30} 800,{y0+6} M1100,{y0+8} C1300,{y0+40} 1480,{y0-30} 1700,{y0+14}',c='#6E5A74',w=14))
def _goi(x,y,rot): return f'<g transform="rotate({rot} {x} {y})">'+p(f'M{x-290},{y-170} C{x-120},{y-230} {x+120},{y-230} {x+290},{y-170} C{x+340},{y-40} {x+340},{y+80} {x+290},{y+170} C{x+100},{y+210} {x-100},{y+210} {x-290},{y+170} C{x-340},{y+80} {x-340},{y-40} {x-290},{y-170}Z','#9A8E7A',10)+ln(f'M{x-240},{y-130} q60,40 40,110 M{x+250},{y-120} q-70,30 -50,120',c='#6E6454',w=8)+'</g>'
def _ngu(n,x,y,sc,rot,t):     # một người nằm ngủ: gối, vai, cổ, đầu nghiêng liền khối
    return _goi(x,y+10,rot*.4)+f'<g transform="rotate({rot} {x} {y+200})">'+_vai(n,x,y,1.0)+_dau(n,x,y,sc,'nham',t=t)+'</g>'
def _doi(t,a,b):              # qua vách: Đắc nằm ngủ cạnh vợ
    u=t-a; th=9*math.sin(t*1.7)
    g=mau('lua',_ngu('man',640,400,1.6,11,t)+_ngu('dac',1270,380,1.75,-10,t)+f'<g transform="translate(0,{th:.0f})">'+_chan(680,th)+'</g>')
    return g+den_(t,1780,330,1.0)+toi_(.3*(1-em(u/.35)))
def _moi(t,a,b):              # cận: vợ gác tay lên ngực, môi Đắc mím chặt rò đốm xanh
    u=t-a; k=em((u-.25)/.45); nh=.6+.4*abs(math.sin(t*5))
    g=_ngu('man',560,470,2.4,16,t)+_ngu('dac',1330,430,3.0,-7,t)
    g+=f'<g transform="translate(0,{7*math.sin(t*1.7):.0f})">'+_chan(930,0)+'</g>'
    tay=H.ban_om(1190,900,1.5,NV['man']['da'],lat=True,xoay=8,ao=NV['man']['ao'],tu=(460,860),khuyu=(720,1010))
    my=430+54*3.0*1.08
    s=mau('lua',g+tay)
    s+=f'<ellipse cx="1330" cy="{my:.0f}" rx="{130*k:.0f}" ry="{52*k:.0f}" fill="#7CFFB0" opacity="{.7*k*nh:.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    s+=f'<ellipse cx="1330" cy="{my:.0f}" rx="{42*k:.0f}" ry="{5*k:.0f}" fill="#D9FFE4" opacity="{k*nh:.2f}" filter="url(#r_mo3)" style="mix-blend-mode:screen"/>'
    return s+quang_(t,1800,160,600,420,.18)
def _ngoai_san(t,a,b):        # thứ ngoài cửa: bốn chân, ngoảnh lại
    u=t-a
    return H.thu_bon_chan(t,900+40*em(u/2),606,1.3,quay=em((u-.55)/.8))+troisuong(t,900,.1)
def _chan_luon(t,a,b):        # bàn chân lông đen luồn dưới cửa, cào về phía giường
    u=t-a; v=em((u-.05)/1.9)
    cua=p('M-60,-60 H1980 V236 L-60,250Z','#2A1A0E',12)+''.join(ln(f'M{x},-40 V220',c='#160D07',w=8) for x in range(40,1960,96))+p('M-60,188 H1980 V236 H-60Z','#3A2816',8)
    san=''.join(ln(f'M{x},260 L{x-(960-x)*1.1:.0f},1100',c='#2E2016',w=4,e='opacity=".7"') for x in range(160,1900,240))
    anh='<path d="M300,246 H1640 L1900,1080 H40Z" fill="#8FB4D0" opacity=".16" style="mix-blend-mode:screen"/>'
    giuong_=p('M1500,640 h70 l24,520 h-118Z','#5A3A1E',10)+p('M1420,560 H1980 V650 H1420Z','#4A2E18',10)+ln('M1440,600 H1960',c='#7A5230',w=8)
    return san+anh+H.vet_cao(v)+H.chan_thu(t,v)+cua+'<rect x="0" y="236" width="1920" height="22" fill="#BFD6E6" opacity=".8"/>'+giuong_
def _sang_hu(t,a,b):          # Sang co chân ôm hũ, mồ hôi ròng ròng
    u=t-a; z=am('THU',t); run=3.5*math.sin(t*39)
    goi=''.join(p(f'M{x-150},1140 C{x-160},880 {x-105},700 {x},694 C{x+105},700 {x+160},880 {x+150},1140Z','#4A3E30',11)+ln(f'M{x-56},744 q56,-30 112,0 M{x+d*60},800 q{d*30},120 {d*10},280',c='#6E5E48',w=11) for x,d in ((500,1),(1420,-1)))
    g=vai_ao('sang',960+run,350,3.0)+f'<g transform="translate({960+run:.1f},{320+3*tho(t):.1f}) scale(2.9,3.1) rotate({-3+1.2*nhieu(t,.6,4):.2f})">{ron.mat_nguoi("sang",bieu="sung",liec=6*math.sin(t*3.1)-4*z,mo_mieng=.3+.3*z)}</g>'
    mh=''.join(f'<path d="M{x},{y-60+((t*k)%70):.0f} q-11,18 0,26 q11,-8 0,-26Z" fill="#D8ECF4" opacity=".85"/>' for x,y,k in((790,210,46),(1140,250,31),(820,420,57),(1100,470,39)))
    tay=H.ban_om(770,770,1.45,'#D9A67E',lat=True,xoay=-8,ao='#5A4632',tu=(380,1400),khuyu=(440,940))+H.ban_om(1150,774,1.45,'#D9A67E',xoay=8,ao='#5A4632',tu=(1540,1400),khuyu=(1480,940))
    return mau('lua',g+goi)+mh+H.hu_ngai(t,960,770,1.15,sang=.7,rung=1)+mau('lua',tay)+quang_(t,1780,900,500,420,.2)
def _banh(t,a,b):             # trả đi: liếp bị banh ra, móng thọc vào
    u=t-a; k=_go(u,(0,.35,.7))
    return H.cua_lip(t,rung=k,vuot=.3+.7*em(u/.9),thung=em(u/.25),lo=True)
def _gia(t,a,b):              # ông Sang già nằm mở mắt, mặt quay về phía cửa
    u=t-a; z=am('KE',t)
    goi=p('M560,170 C760,110 1160,110 1360,170 C1420,300 1420,470 1360,560 C1100,610 820,610 560,560 C500,470 500,300 560,170Z','#8A8070',10)
    g=goi+_vai('sang_gia',960,380,1.9)+_dau('sang_gia',960,380,2.5,'sung',rot=4,liec=-7*em((u-.5)/.6),t=t)+_chan(700,8*math.sin(t*1.7),'#3A3A46')
    return mau('lua',g)+den_(t,1750,420,1.1)
def _quay_lung(t,a,b):        # ông nằm quay mặt ra cửa: sau gáy bạc ở tiền cảnh, cửa khẽ rung
    u=t-a; k=_go(u,(.5,1.15))
    g=H.cua_lip(t,rung=k*.7,bong=True,thap=.45*(1-em((u-.5)/.6)),lo=u>.75)
    y=8*math.sin(t*1.7)
    lung=p(f'M-80,1140 L-80,{930+y:.0f} C120,{800+y:.0f} 300,{760+y:.0f} 470,{800+y:.0f} C700,{850+y:.0f} 820,{960+y:.0f} 900,1140Z','#3A3A46',11)+ln(f'M160,{900+y:.0f} q120,60 130,240 M560,{900+y:.0f} q-10,100 60,240',c='#56566A',w=13)
    gay=p(f'M330,{690+y:.0f} h150 v{150} h-150Z','#8E6446',9)
    toc=p(H.xu([(262,540+y),(286,420+y),(352,362+y),(432,352+y),(520,384+y),(566,470+y),(570,580+y),(540,672+y),(470,716+y),(380,720+y),(300,682+y),(262,612+y)],11,17,8),'#57524C',7)
    R=random.Random(31)
    for i in range(110):   # tóc bạc toả từ xoáy đỉnh đầu
        a=R.uniform(0,2*math.pi); r0=R.uniform(10,120); x0=430+math.cos(a)*r0*.9; y0=470+y+math.sin(a)*r0; L=R.uniform(36,80)
        toc+=ln(f'M{x0:.0f},{y0:.0f} q{math.cos(a)*L*.5-10:.0f},{math.sin(a)*L*.5:.0f} {math.cos(a)*L*.8:.0f},{math.sin(a)*L*.8+18:.0f}',c=R.choice(('#8A847A','#A8A298','#6E6860')),w=R.choice((3,4)))
    tai=el(576,590+y,28,44,'#8E6446',9)
    vien=ln(f'M410,{352+y:.0f} C520,{350+y:.0f} 588,{440+y:.0f} 572,{590+y:.0f} C562,{680+y:.0f} 520,{726+y:.0f} 440,{737+y:.0f}',c='#BFD6E6',w=8,e='opacity=".75"')
    return g+gay+tai+toc+vien+mau('dem',lung)+toi_(.12)
def _ten(t,a,b):              # tên truyện + câu rào
    u=t-a; k=em((u-.2)/.7); k2=em((u-1.0)/.6)
    s=quang_(t,960,420,900,520,.34,'#7A1E14')+den_(t,960,330,1.1,tat=1)+troisuong(t,900,.06)
    chu=lambda y,x_,co,c,o,sp=2: f'<text x="960" y="{y}" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="{co}" font-weight="800" letter-spacing="{sp}" fill="{c}" stroke="#1A0C08" stroke-width="{co*.1:.0f}" paint-order="stroke" opacity="{o:.2f}">{x_}</text>'
    s+=chu(560,'NGƯỜI GÕ CỬA XIN NGẢI',104,'#E8DCC0',k,5)
    s+=chu(720,'Truyện hư cấu, lấy cảm hứng từ truyền thuyết “ngậm ngải tìm trầm”.',40,'#C9C2B4',k2,0)+chu(780,'Không dành cho trẻ em.',40,'#C9C2B4',k2,0)
    return s

CAU[1]=[
 ('Sang ơi',S('cua_lip',_cua_dau,(1.06,960,560),(1.3,900,640),amb='dem_lang')),
 ('Đó là',S('toi',_mat,(1.0,960,540),(1.14,960,545))),
 ('Nhưng thằng Đắc',S('giuong',_doi,(1.0,960,540),(1.12,1100,500))),
 ('cạnh vợ nó',S('giuong',_moi,(1.0,960,560),(1.16,960,660))),
 ('Còn cái ở',S('san_dem',_ngoai_san,(1.0,960,560),(1.2,800,620))),
 ('không đứng',S('toi',_chan_luon,(1.0,960,560),(1.12,1040,660))),
 ('Mày lấy',S('cua_lip',_sang_hu,(1.0,960,540),(1.12,960,520))),
 ('Trả đi',S('cua_lip',_banh,(1.25,900,640),(1.5,880,700))),
 ('Bốn mươi năm',S('giuong',_gia,(1.0,960,520),(1.16,960,460))),
 ('tôi vẫn không',S('cua_lip',_quay_lung,(1.0,960,540),(1.1,960,620))),
 ('quay lưng ra cửa+0.45',S('toi',_ten,(1.0,960,540),(1.05,960,540))),
]
TIENG[1]=[
 ('Sang ơi',-.45,'mong',.15,0),('Sang ơi',2.55,'mong',.11,0),
 ('Đó là',-.05,'tim',.16,0),('Đó là',.8,'tim',.14,0),
 ('cạnh vợ nó',.25,'tho_so',.07,.2),
 ('Còn cái ở',-.1,'go_khe',.1,.3),
 ('không đứng',0,'mong',.14,-.1),('không đứng',.8,'sot',.12,.2),
 ('Mày lấy',-.5,'tim',.17,0),('Mày lấy',.2,'tim',.19,0),
 ('Trả đi',-.3,'tre_ket',.1,0),('Trả đi',.55,'mong',.13,0),('Trả đi',.7,'giat',.13,0),
 ('quay lưng ra cửa',1.6,'go_khe',.12,0),('quay lưng ra cửa',2.1,'go_khe',.14,0),
]

# ================= ĐOẠN 2–84: khai theo số cảnh trong canh_a…f =================
import importlib,os as _os
from dao_dien import doc_doan
_K={}
for _m in ('canh_a','canh_b','canh_c','canh_d','canh_e','canh_g'):
    if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),_m+'.py')): _K.update(importlib.import_module(_m).K)
THIEU=[]
for _so in range(2,85):
    _ds=[]
    for _n in dict.fromkeys(doc_doan(_so)[1]):
        _g=_K.get(_n)
        if not _g: THIEU.append(_n); continue
        _ds.append((_n,_g[0])); _ds+=_g[1:]
    if _ds: CAU[_so]=_ds

# tiếng riêng gắn theo cụm chữ (con thú, ông trên rừng)
TIENG.update({
    13:[('đi ngang lán',-.2,'gam_gu',.08,-.3)],
    41:[('mượn giọng bạn',.2,'gam_gu',.06,.2),('một tiếng đau đớn',.1,'thu_ren',.11,.2)],
    65:[('gầy trơ xương',.3,'thu_ren',.07,-.2)],
    66:[('quên tiếng người',.2,'thu_ren',.07,.1)],
    76:[('nhe răng gừ',-.3,'gam_gu',.12,0)],
})
