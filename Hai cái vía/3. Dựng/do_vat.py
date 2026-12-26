"""Đồ vật và dáng riêng của tập: hai bàn tay nắm, cổ tay năm dấu, áo gọi vía, dáng Sương, tay tre, nằm nhìn từ trên, mặt mất từng phần…"""
import math,random,re
from dien import *
import ron,hinh_tap as H,hinh_via as VI
from hinh_via import g,kep,bong_vach
from nhanvat import K,p,ln,el,C as NV
def _ong(d,mau,w): return ln(d,c=K,w=w+14)+ln(d,c=mau,w=w)
def xung(t,cac,rong=.16):
    """nhịp bấm: 1 đúng lúc bấm; cac = danh sách giây"""
    return max([0]+[math.exp(-((t-c)/rong)**2) for c in cac])
# ---------- HAI BÀN TAY ----------
def nam_tay(t,x,y,s=1.0,bam=0.0,da2='#EBCDB2',ao2='#2B3350',ao1='#2A3448',mo=0.0,uot=False,bun=False,tre_=0.0,op2=1.0):
    """tay anh (trái) nắm tay cô (phải), ngón cái cô bấm. mo 0..1: ngón tay anh mở ra; tre_: tay cô hoá đốt tre"""
    da1='#E2B48E'; s_=''
    s_+=p('M-1500,-70 L-300,-86 L-290,96 L-1500,130Z',ao1,11)+ln('M-318,-84 Q-296,4 -308,96',c='#0E1420',w=11)
    em_=p('M1500,-90 L320,-84 L310,86 L1500,110Z',ao2,11)+ln('M338,-82 Q318,2 328,86',c='#0E1420',w=11)+p('M322,-58 L150,-66 L150,66 L322,60Z',da2,9)
    # bàn tay cô: mu tay, bốn ngón quặp xuống dưới bàn tay anh
    em_+=p('M170,-78 C90,-104 -10,-96 -40,-60 L-44,40 C0,74 100,84 170,72Z',da2,9)
    em_+=''.join(_ong(f'M{-20+i*34},{46-i*2} Q{-58+i*34},{92} {-40+i*34},{118-i*4}',da2,25) for i in range(4))
    if tre_>0:
        em_+=''.join(ln(f'M{a},{-70+abs(a-60)*.1:.0f} q10,60 -4,130',c='#5A6A44',w=9,e=f'opacity="{tre_:.2f}"') for a in(250,150,60,-10))+''.join(_ong(f'M{-20+i*30},{50} Q{-90+i*30},{120} {-120+i*42},{150+110*tre_:.0f}','#B8BE98',19)+''.join(ln(f'M{-52+i*32-14*q},{96+34*q*tre_:.0f} l22,6',c='#5A6A44',w=6) for q in range(3)) for i in range(4))
    if op2<1: em_=f'<g opacity="{op2:.2f}">{em_}</g>'
    # bàn tay anh: lòng tay ôm từ trái, bốn ngón vắt lên trên mu tay cô
    anh=p('M-306,-66 L-170,-84 C-110,-96 -60,-80 -40,-50 L-40,60 C-80,92 -200,84 -306,74Z',da1,9)
    ng=''
    for i in range(4):
        v=kep(mo*4-i*.9); X=-70+i*46; ng+=_ong(f'M{X-40},{-52+i*6} Q{X+20-30*v:.0f},{-104-60*v:.0f} {X+58-60*v:.0f},{-46-120*v:.0f}'+('' if v>.4 else f' L{X+50},{4}'),da1,27)
    cai=_ong(f'M120,-60 Q80,{-128+34*bam:.0f} 20,{-112+44*bam:.0f}',da2,30)+el(16,-114+44*bam,9,12,'#F6E4D2',3)
    s_+=em_+anh+ng+(f'<g opacity="{op2:.2f}">{cai}</g>' if op2<1 else cai)
    if bam>.3: s_+=''.join(ln(f'M{16+math.cos(q)*40:.0f},{-70+math.sin(q)*30:.0f} l{math.cos(q)*26:.0f},{math.sin(q)*20:.0f}',c='#F0E4C8',w=5,e=f'opacity="{bam:.2f}"') for q in(-2.6,-2,-1.2,-.6))
    if uot: s_+=''.join(VI.giot(t,a,b,b+260,1.7,ph,.9) for a,b,ph in((-60,110,0),(70,120,.8),(210,86,.4)))
    if bun: s_+=''.join(ron._mo(f'M{a},{b} q30,-18 60,4 q-14,34 -60,-4Z','#4A3420',.75,3) for a,b in((30,-20),(120,20),(200,-30),(90,60)))
    return g(x,y+(5*bam),s,0,s_)
def tay_tre(x,y,s=1.0,r=90,dai=1.0,nam=0.0,mau='#B9C3A4',cang=900):
    """bàn tay của nó: dài, nhẵn như măng lột, đốt ngón như đốt tre; ngón chĩa theo hướng r"""
    m=(p(f'M-34,20 L-46,{-cang} L46,{-cang} L34,20Z',mau,9) if cang else '')+''.join(ln(f'M-42,{q} q42,16 84,0',c='#5E6E4A',w=8) for q in(-170,-390,-620,-850) if -q<cang)
    m+=p('M-44,-6 C-60,40 -52,90 -36,110 L40,110 C56,80 58,30 40,-6Z',mau,9)
    for i,(a,b) in enumerate(((-34,-13),(-10,-4),(14,5),(36,14))):
        L=(250-abs(i-1.4)*26)*dai; m+=g(a,96,1,-b,_ong(f'M0,0 Q{nam*30:.0f},{L*.55:.0f} {-nam*20:.0f},{L*(1-.35*nam):.0f}',mau,17)+''.join(ln(f'M-12,{L*q*(1-.3*nam):.0f} q12,7 24,0',c='#5E6E4A',w=6) for q in(.28,.55,.8)))
    m+=g(-46,20,1,34,_ong(f'M0,0 L0,{150*dai:.0f}',mau,18)+ln(f'M-12,{70*dai:.0f} q12,7 24,0',c='#5E6E4A',w=6))
    return g(x,y,s,r-90,m)
def co_tay(t,x,y,s=1.0,keo=0.0,dau=5,rung=0.0,nuoc=False):
    """cẳng tay anh nằm ngang, bàn tay bên phải; keo 0: tay áo che, 1: xắn lên lộ dấu"""
    dx=rung*math.sin(t*43); da='#E2B48E'; e=-60-330*keo+230*(1-keo)
    m=p('M-560,-92 L330,-70 L330,74 L-560,104Z',da,10)+p('M320,-72 C380,-96 470,-90 520,-50 L520,52 C460,92 380,88 320,76Z',da,10)+''.join(_ong(f'M506,{-46+i*32} L{640-abs(i-1.5)*16:.0f},{-60+i*40}',da,27) for i in range(4))+_ong('M380,-76 Q440,-150 520,-160',da,30)
    vet=''.join(f'<g transform="translate({40+i*8},{-64+i*31}) rotate({-9+i*4})"><path d="M-6,-12 C40,-20 120,-16 150,-4 C156,8 120,14 40,14 C10,14 -10,4 -6,-12Z" fill="#54333A" opacity=".82"/><path d="M4,-5 C50,-11 110,-8 138,-1" fill="none" stroke="#2E1A22" stroke-width="5" opacity=".7"/></g>' for i in range(4) if i<dau-1 or dau>=5)
    if dau>=1: vet+='<g transform="translate(196,-34) rotate(64)"><path d="M-6,-14 C30,-20 74,-16 88,-2 C84,14 40,16 8,14Z" fill="#54333A" opacity=".82"/></g>'
    m+=f'<g filter="url(#r_mo3)">{vet}</g>'
    m+=p(f'M-1500,-150 L{e:.0f},-104 Q{e+22:.0f},0 {e:.0f},112 L-1500,170Z','#2A3448',11)+ln(f'M{e-22:.0f},-100 Q{e:.0f},0 {e-22:.0f},110',c='#141A28',w=12)+''.join(ln(f'M{e-90-i*60:.0f},{-70+i*20} q20,60 -6,120',c='#1A2234',w=7) for i in range(3))
    return g(x+dx,y,s,0,m)
# ---------- ÁO ----------
def ao(t,x,y,s=1.0,phong=0.0,mau='#2B3350',vien='#171C30',lech=False,uot=0.0,nu=True,rung=1.0):
    """áo treo ngang vai (đòn luồn qua hai tay). phong 0..1: ngực căng lên như có người thở"""
    w=70*phong; d=3*rung*math.sin(t*2.1+x*.01); l1,l2=(210,330) if lech else (270,270)
    m=p(f'M-110,-26 L{-110-l1},-44 L{-116-l1},56 L-128,66Z',mau,9)+p(f'M110,-26 L{110+l2},-44 L{116+l2},56 L128,66Z',mau,9)+ln(f'M{-96-l1},-42 l-4,96 M{96+l2},-42 l4,96',c=vien,w=10)
    m+=p(f'M-46,-34 C-90,-30 -124,-10 -132,30 C{-150-w:.0f},120 {-150-w*.8:.0f},240 {-140-w*.2+d:.0f},350 Q{d:.0f},{376+10*phong:.0f} {140+w*.2+d:.0f},350 C{150+w*.8:.0f},240 {150+w:.0f},120 132,30 C124,-10 90,-30 46,-34 Q0,-2 -46,-34Z',mau,10)
    m+=ln(f'M-46,-34 Q0,2 46,-34',c=vien,w=13)+ln(f'M0,-14 Q{w*.2:.0f},170 {d:.0f},360',c=vien,w=8)+ln(f'M{-134+d:.0f},334 Q{d:.0f},360 {134+d:.0f},334',c=vien,w=11)
    if nu: m+=''.join(el(w*.12*math.sin(i*.6),24+i*52,11,8,'#D8DCDC',4) for i in range(6))
    m+=(ln(f'M{-60-w*.5:.0f},90 Q{-90-w*.8:.0f},180 {-60-w*.4:.0f},270 M{60+w*.5:.0f},90 Q{90+w*.8:.0f},180 {60+w*.4:.0f},270',c='#5A6488',w=8,e=f'opacity="{.3+.6*phong:.2f}"') if phong>.02 else ln('M-60,60 L-66,300 M62,70 L70,300',c=vien,w=7))
    if lech: m+=ln('M-120,60 l14,22 l-16,20 l20,18 l-18,24 l16,20 M126,40 l-16,22 l18,18 l-20,22 l14,26 M-100,330 l24,-12 l16,14 l26,-14 l18,16 l26,-14',c='#A8B0C8',w=6)+ron._mo('M20,120 q40,-30 70,10 q-10,60 -60,40Z','#141A34',.8,3)
    if uot: m+=''.join(VI.giot(t,a,356,356+uot,1.5,ph,1.1) for a,ph in((-96,0),(20,.7),(104,1.1)))
    return g(x,y,s,0,m)
def don(x0,x1,y,cong=0.0): return ln(f'M{x0},{y} Q{(x0+x1)/2},{y+cong*2:.0f} {x1},{y}',c=K,w=30)+ln(f'M{x0},{y} Q{(x0+x1)/2},{y+cong*2:.0f} {x1},{y}',c='#7A7040',w=18)+''.join(ln(f'M{x0+(x1-x0)*q},{y+cong*4*q*(1-q)-9:.0f} v18',c='#3A3A1E',w=6) for q in(.12,.3,.5,.7,.88))
def ao_gap(x,y,s=1.0,mau='#2B3350'):
    return g(x,y,s,0,el(0,62,190,22,'#000',0,'opacity=".4"')+p('M-160,-30 L140,-46 L176,40 L-140,58Z',mau,9)+p('M-140,58 L176,40 L176,66 L-138,84Z','#171C30',8)+ln('M-150,-6 L150,-22',c='#171C30',w=7)+''.join(el(-60+i*40,-14-i*2,9,7,'#D8DCDC',4) for i in range(4)))
def duoc(t,x,y,s=1.0,r=0):
    f=''.join(p(f'M{-w},0 C{-w*1.3:.0f},{-h*.5:.0f} {(-1)**i*8+6*math.sin(t*9+i):.0f},{-h*.7:.0f} {8*math.sin(t*7+i*2):.0f},{-h*(1+.12*math.sin(t*11+i)):.0f} C{w*.6:.0f},{-h*.6:.0f} {w*1.3:.0f},{-h*.4:.0f} {w},0Z',c,0) for i,(w,h,c) in enumerate(((34,150,'#E8641E'),(24,106,'#FFA03C'),(13,62,'#FFE08A'))))
    return f'<ellipse cx="{x}" cy="{y-60*s}" rx="{260*s}" ry="{230*s}" fill="#F0822E" opacity="{.26+.06*nhieu(t,5,3):.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'+g(x,y,s,r,ln('M0,0 L0,300',c=K,w=30)+ln('M0,0 L0,300',c='#6A4C2C',w=17)+p('M-24,-6 H24 L18,46 H-18Z','#3A2614',7)+f)
def bat_nuoc(t,x,y,s=1.0,day=1.0,khoi=True):
    m=p('M-120,-40 Q-104,70 0,76 Q104,70 120,-40Z','#8A6A44',9)+el(0,-40,122,30,'#A8845A',8)+el(0,-38,98,21,'#2A1A10',0)
    if day>.03: m+=el(0,-36+44*(1-day),98*(.55+.45*day),20*(.5+.5*day),'#C89A3E',0)+ln('M-40,-40 l26,6 M16,-34 l22,-6',c='#E8D08A',w=5)
    if khoi: m+=f'<g filter="url(#r_mo9)" opacity=".6">'+''.join(ln(f'M{a},-60 q{18*math.sin(t*1.6+a)},-60 {6*math.sin(t+a)},-120 q-14,-40 8,-90',c='#E8ECE8',w=13) for a in(-40,10,50))+'</g>'
    return g(x,y,s,0,m)
def mam(x,y,s=1.0):
    return g(x,y,s,0,el(0,60,330,44,'#000',0,'opacity=".4"')+el(0,20,320,66,'#6A4A2A',9)+el(0,6,300,54,'#8A6438',6)+H.bat(-160,4,.62,1)+H.bat(150,8,.62,1)+H.bat(0,-22,.62,0,ca=True)+''.join(p(f'M{a},{b} q40,-34 86,-8 q-34,26 -86,8Z',c,5) for a,b,c in((-60,36,'#C8B878'),(10,40,'#9AAA58'),(70,30,'#C8B878'))))
def mang_tay(x,y,s=1.0,r=0,boc=False):
    from nen_tap import mang
    return g(x,y,s,r,mang(0,120,1.0)+''.join(ln(f'M{a},{b} l{6 if a>0 else -6},-9',c='#D8C09A',w=3) for a,b in((-40,60),(-30,20),(-24,-20),(38,50),(30,10),(22,-30),(-10,-60),(12,-70)))+(p('M-26,120 L-20,40 L20,40 L26,120Z','#E8DCA8',7) if boc else ''))
def nhen(t,x0,y0,x1,y1):
    s=ln(f'M{x0},{y0} Q{(x0+x1)/2},{(y0+y1)/2+26+5*math.sin(t*1.7):.0f} {x1},{y1}',c='#DDE6E8',w=4)+''.join(ln(f'M{x1-20-i*26},{y1+6+i*18} q-6,40 20,{70-i*10}',c='#C8D4D8',w=2.5) for i in range(4))
    u=(t*.22)%1; x=x0+(x1-x0)*u; y=y0+(y1-y0)*u+52*2*u*(1-u); k=6*math.sin(t*14)
    return s+g(x,y,1,0,''.join(ln(f'M0,0 q{sx*26},{-26+q*10} {sx*(44+k*(-1)**q):.0f},{4+q*12}',c='#0E0A0A',w=5) for sx in(-1,1) for q in range(4))+el(0,0,13,11,'#1A1414',3)+el(-13,3,17,14,'#1A1414',3))
def dau_chan(x,y,s=1.0,o=.8,gt=1): return g(x,y,s,0,f'<g transform="scale({gt},1)" opacity="{o:.2f}" fill="#BFE0EA"><ellipse cx="0" cy="-14" rx="21" ry="17"/><ellipse cx="2" cy="16" rx="14" ry="17"/>'+''.join(f'<circle cx="{-16+i*8.5}" cy="{-36+abs(i-1)*2}" r="{6-i*.7}"/>' for i in range(5))+'</g>')
def bac_y(i): return 30+990*(i/8.6)**1.12
# ---------- DÁNG THẬT CỦA NÓ ----------
def mat_nhan(t,mat=0.0,mieng=0.0,nghieng=0):
    """khuôn mặt nhẵn như măng lột, quanh gốc (0,0) cỡ như mặt người"""
    m=p('M-84,-40 C-92,-150 -44,-196 0,-196 C44,-196 92,-150 84,-40 C80,40 40,96 0,98 C-40,96 -80,40 -84,-40Z','#C3CBB0',9)+ln('M-70,-110 Q0,-136 70,-110 M-58,-154 Q0,-176 58,-154',c='#97A386',w=6)
    m+=ron._mo('M20,-180 C80,-150 84,-20 40,80 C70,30 84,-30 80,-60Z','#5E6A58',.55,9)+''.join(ron._mo(f'M{x-24},-26 Q{x},-4 {x+24},-26 Q{x},-40 {x-24},-26Z','#7E8A72',.5,3) for x in(-36,36))
    if mat>0: m+=f'<g opacity="{mat:.2f}">'+''.join(p(f'M{x-20},-20 Q{x},-36 {x+20},-20 Q{x},-6 {x-20},-20Z','#DDD8C4',4)+el(x,-20,7,7,'#1B0F0C',0) for x in(-36,36))+'</g>'
    if mieng>0: m+=ln(f'M{-24*mieng:.0f},46 Q0,{50+6*mieng:.0f} {24*mieng:.0f},46',c='#5A3A34',w=6)
    return g(0,0,1,nghieng,m)
def suong_ng(t,x,y,s=1.0,dang='dung',ao_=None,cao=1.0,mat=0.0,mieng=0.0,tay=0,nghieng=0,flip=False,dau_=None):
    """dáng cao gầy không mặt. (x,y) = chân. dang: dung | ngoi (ôm gối) | cui"""
    da='#A9B498'; k=1.5*math.sin(t*1.1); m=''
    if dang=='ngoi':
        m=el(0,4,190,22,'#000',0,'opacity=".4"')+p('M-96,-6 C-128,-150 -104,-330 -46,-384 L46,-384 C104,-330 128,-150 96,-6Z',ao_ or '#96A286',9)
        for sx in(-1,1): m+=p(f'M{sx*14},-226 C{sx*16},-268 {sx*92},-268 {sx*92},-222 L{sx*78},-14 L{sx*30},-14Z',da,8)+el(sx*58,-6,40,15,da,7)+ln(f'M{sx*30},-120 q{sx*24},10 {sx*50},0',c='#5E6E4A',w=6)
        m+=_ong('M-74,-344 C-170,-280 -150,-140 -20,-150',ao_ or da,26)+_ong('M74,-344 C170,-280 150,-120 10,-124',ao_ or da,26)+g(-14,-150,1,-90,tay_tre(0,0,.34,90,cang=0))+g(4,-122,1,90,tay_tre(0,0,.34,90,cang=0))
        co,dy=-380,-460
    else:
        H_=560*cao; m=el(0,4,120,16,'#000',0,'opacity=".4"')+_ong(f'M-26,{-H_*.5:.0f} L-34,-6',da,32)+_ong(f'M26,{-H_*.5:.0f} L34,-6',da,32)
        if not ao_: m+=p(f'M-46,{-H_:.0f} C-74,{-H_*.9:.0f} -60,{-H_*.6:.0f} -50,{-H_*.44:.0f} L50,{-H_*.44:.0f} C60,{-H_*.6:.0f} 74,{-H_*.9:.0f} 46,{-H_:.0f}Z','#96A286',9)
        else: m+=p(f'M-48,{-H_:.0f} C-92,{-H_*.92:.0f} -92,{-H_*.5:.0f} -88,{-H_*.24:.0f} Q0,{-H_*.2:.0f} 88,{-H_*.24:.0f} C92,{-H_*.5:.0f} 92,{-H_*.92:.0f} 48,{-H_:.0f}Z',ao_,9)+ln(f'M0,{-H_+8:.0f} V{-H_*.23:.0f}',c='#141A28',w=7)
        if tay==0: m+=_ong(f'M-56,{-H_*.93:.0f} Q-110,{-H_*.7:.0f} -92,{-H_*.4:.0f}',ao_ or da,26)+_ong(f'M56,{-H_*.93:.0f} Q110,{-H_*.7:.0f} 92,{-H_*.4:.0f}',ao_ or da,26)+tay_tre(-92,-H_*.42,.42,95+k,cang=0)+tay_tre(92,-H_*.42,.42,85+k,cang=0)
        co,dy=-H_,-H_-78
    m+=p(f'M-20,{co-40:.0f} h40 l6,56 h-52Z',da,8)
    d=dau_ if dau_ else mat_nhan(t,mat,mieng)
    return f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">{m}<g transform="translate({k:.1f},{dy:.0f}) rotate({nghieng}) scale(.62)">{d}</g></g>'
# ---------- MẶT NGƯỜI TỪNG PHẦN ----------
def mat_phan(n,mt=1.0,mp=1.0,mui=1.0,mieng=1.0,id_='mp',**k):
    """đầu người mà từng nét có độ rõ riêng: mắt trái (mt), mắt phải (mp), mũi, miệng"""
    d=ron._mat_goc(n,**k)
    m=f'<mask id="{id_}" maskUnits="userSpaceOnUse" x="-140" y="-140" width="280" height="300"><g filter="url(#r_mo3)">'+''.join(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" fill="#fff" opacity="{kep(o):.2f}"/>' for a,b,w,h,o in((-90,-66,76,96,mt),(14,-66,76,96,mp),(-16,-40,32,78,mui),(-70,40,140,90,mieng)))+'</g></mask>'
    return m+d.replace('<g id="net-mat">',f'<g id="net-mat" mask="url(#{id_})">')
def mat_lech(n,ct,cp,id_='ml',**k):
    """hai mắt chớp lệch nhau: ct, cp = độ nhắm mắt trái, mắt phải"""
    a=ron.mat_nguoi(n,chop=ct,**k); b=ron.mat_nguoi(n,chop=cp,**k)
    return f'<clipPath id="{id_}a"><rect x="-260" y="-320" width="262" height="700"/></clipPath><clipPath id="{id_}b"><rect x="0" y="-320" width="260" height="700"/></clipPath><g clip-path="url(#{id_}a)">{a}</g><g clip-path="url(#{id_}b)">{b}</g>'
def mat_chay(n,u,t,**k):
    """nét mặt chảy xuống như mực ướt; u 0..1"""
    d=ron.mat_nguoi(n,**k)
    f=f'<filter id="chay" x="-20%" y="-20%" width="140%" height="200%"><feTurbulence type="fractalNoise" baseFrequency=".06 .008" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{70*u:.0f}" yChannelSelector="G" xChannelSelector="A"/><feGaussianBlur stdDeviation=".3 {5*u:.1f}"/></filter>'
    vet=''.join(ln(f'M{x},{y} q{3*math.sin(t+i)},{40*u:.0f} 0,{(60+i*13%40)*u:.0f}',c='#2A1C1E',w=5,e=f'opacity="{.7*u:.2f}"') for i,(x,y) in enumerate(((-48,-4),(-30,2),(30,0),(48,-4),(-10,58),(12,58))))
    return f+d.replace('<g id="net-mat">',f'<g transform="translate(0,{16*u:.0f})"><g id="net-mat" filter="url(#chay)">',1).replace('<g id="toc-truoc"',f'{vet}</g><g id="toc-truoc"',1)
# ---------- NẰM (nhìn từ trên xuống) ----------
def nam_tren(t,ds,chan='#3A2A34',y=470,s=1.75):
    """nền san_tre: người nằm ngửa cạnh nhau, chăn đắp tới ngực. ds: (n,x,dict nét mặt[, svg đầu riêng])"""
    from dao_dien import vai_ao
    m=''
    for n,x,k,*d in ds:
        dau=d[0] if d else ron.mat_nguoi(n,**k); r=k.pop('rot',0) if False else 0
        m+=p(f'M{x-230},{y-230} h460 v190 h-460Z','#5A4A3A',9)+ln(f'M{x-214},{y-212} h428',c='#7A6850',w=6)
        if NV[n].get('toc_kieu')=='toc_dai': m+=p(f'M{x-150*s/1.75:.0f},{y-170} C{x-330},{y-120} {x-330},{y+120} {x-270},{y+220} L{x+270},{y+220} C{x+330},{y+120} {x+330},{y-120} {x+150},{y-170}Z',NV[n]['toc'],8)
        m+=vai_ao(n,x,y+20,s)+g(x,y+2*tho(t+x),s,0,dau)
    x0=min(q[1] for q in ds)-330; x1=max(q[1] for q in ds)+330; b=6*tho(t)
    m+=p(f'M{x0},{y+330+b:.0f} Q{(x0*3+x1)/4:.0f},{y+290+b:.0f} {(x0+x1)/2:.0f},{y+330+b:.0f} Q{(x0+3*x1)/4:.0f},{y+290-b:.0f} {x1},{y+330:.0f} L{x1+20},1200 L{x0-20},1200Z',chan,11)+ln(f'M{x0+6},{y+366+b:.0f} Q{(x0*3+x1)/4:.0f},{y+326+b:.0f} {(x0+x1)/2:.0f},{y+366+b:.0f} Q{(x0+3*x1)/4:.0f},{y+326-b:.0f} {x1-6},{y+366:.0f}',c='#7A3A44',w=13)
    return m
def bong_ma(t,x,y,s,kieu='bui',o=.62,nghieng=0,cao=1.0):
    """bóng người ngồi in trên vách: bui = có búi tóc, xoa = tóc xoã cao lêu nghêu, nam = đàn ông"""
    than='M-120,0 C-128,-120 -112,-230 -60,-262 L60,-262 C112,-230 128,-120 120,0Z'
    dau={'bui':'M-62,-300 C-70,-380 -36,-404 0,-404 C36,-404 70,-380 62,-300 C50,-262 -50,-262 -62,-300Z M-30,-396 C-40,-440 -14,-456 4,-456 C30,-456 44,-436 30,-396Z','nam':'M-60,-300 C-70,-380 -36,-404 0,-404 C36,-404 70,-380 60,-300 C50,-262 -50,-262 -60,-300Z',
         'xoa':'M-66,-300 C-80,-390 -40,-420 0,-420 C40,-420 80,-390 66,-300 C100,-180 104,-90 118,0 L-118,0 C-104,-90 -100,-180 -66,-300Z'}[kieu]
    return f'<g transform="translate({x+3*math.sin(t*2.1+x):.1f},{y}) rotate({nghieng}) scale({s},{s*cao:.3f})" opacity="{o+.05*nhieu(t,3,2):.2f}" filter="url(#r_mo3)"><path d="{than} {dau}" fill="#050304"/></g>'
def cho(t,x,y,s=1.0,nam_=0.0,vay=False,quay=False):
    """con chó vàng; nam_ 0..1 ép xuống đất"""
    h=84*(1-.62*nam_); d=16*math.sin(t*16) if vay else 0; A='#A8743E'
    m=el(0,4,130,16,'#000',0,'opacity=".4"')+(''.join(ln(f'M{a},{-h} L{a+4},-4',c=K,w=30)+ln(f'M{a},{-h} L{a+4},-4',c=A,w=17) for a in(-80,-54,58,84)) if nam_<.6 else ''.join(_ong(f'M{a},-14 l54,4',A,17) for a in(60,-90)))
    m+=ln(f'M-100,{-h-20} q-50,{-50+d if vay else 20} -66,{-80+d*2 if vay else 26}',c=K,w=26)+ln(f'M-100,{-h-20} q-50,{-50+d if vay else 20} -66,{-80+d*2 if vay else 26}',c=A,w=14)+p(f'M-116,{-h+16} C-124,{-h-50} 80,{-h-60} 110,{-h-30} L104,{-h+30} C40,{-h+48} -80,{-h+46} -116,{-h+16}Z',A,8)
    hx,hy=(140,-h-54+44*nam_); f=-1 if quay else 1
    m+=f'<g transform="translate({hx},{hy}) scale({f},1)">'+el(0,0,44,38,A,8)+p('M20,-6 L74,6 L70,26 L18,28Z','#C89A64',7)+el(72,10,9,7,'#141010',0)+p('M-30,-24 L-50,-70 L-4,-38Z' if not nam_ else 'M-30,-20 L-70,-6 L-26,8Z','#7A5028',7)+(el(12,-8,5,6,'#141010',0) if nam_<.5 else ln('M4,-6 q8,6 16,0',w=5))+'</g>'
    return g(x,y,s,0,m)
def soi_chi(d,w=7): return ln(d,c='#000',w=w+5,e='opacity=".5"')+ln(d,c='#1A1418',w=w)+ln(d,c='#5A5260',w=2.5)
def dom_dom(t,n=26,y0=380,y1=1000):
    r=random.Random(5); s=''
    for i in range(n):
        x=r.uniform(40,1880)+40*math.sin(t*.5+i); y=r.uniform(y0,y1)+22*math.sin(t*.8+i*2); o=max(0,math.sin(t*2.1+i*1.7)); s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#C8E86A" opacity="{.22*o:.2f}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="#EEFFA8" opacity="{o:.2f}"/>'
    return s
