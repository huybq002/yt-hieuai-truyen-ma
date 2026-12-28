"""Hình vẽ riêng của tập: đầu bà (sống / xác), tấm vải liệm, mắt mèo, then cửa, đèn dầu, tay ngoáy trầu."""
import math,random
import ron
from nhanvat import K,p,ln,el
from dien import nhieu,em,kep

def _r(i,cx,cy,r,st): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a,c,o in st)+'</radialGradient>'
def _l(i,st,d='x1="0" y1="0" x2="0" y2="1"'): return f'<linearGradient id="{i}" {d}>'+''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a,c,o in st)+'</linearGradient>'
HD='<defs>'+_r('h_song','.5','.4','.7',((0,'#E6B994',1),(.65,'#D09C74',1),(1,'#8E6248',1)))+_r('h_xac','.5','.4','.7',((0,'#C3C8BA',1),(.62,'#A2A89A',1),(1,'#5E665E',1)))+\
   _r('h_tham','.5','.5','.5',((0,'#1A0E14',.9),(.55,'#2A1A22',.55),(1,'#2A1A22',0)))+_l('h_toc',((0,'#DAD6CC',1),(1,'#98948A',1)))+_l('h_vai',((0,'#8E8A7E',1),(.45,'#CFCBBE',1),(1,'#E8E2D0',1)))+\
   _l('h_duoi',((0,'#05040A',.75),(.45,'#05040A',.1),(1,'#FF9A38',.55)))+'</defs>'
def _m(d,f,o=1,e=''): return f'<path d="{d}" fill="{f}" opacity="{o}" {e}/>'
def _n(d,c,w,o=1): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def _bong(x,y,rx,ry,o=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#h_tham)" opacity="{o}"/>'

# ---------- ĐẦU BÀ (gốc ở sống mũi, mặt cao chừng 320) ----------
def toc_sau():
    s=p('M-132,-40 C-146,-170 -76,-206 0,-206 C76,-206 146,-170 132,-40 C146,30 136,92 104,128 L-104,128 C-136,92 -146,30 -132,-40Z','url(#h_toc)',8)
    s+=el(118,82,50,46,'url(#h_toc)',8)+_n('M96,62 C132,54 156,86 134,108 C118,120 100,104 108,90 C116,80 132,88 126,98','#6E6A62',5)
    s+=''.join(_n(f'M{x},-182 C{x*1.5:.0f},-120 {x*1.6:.0f},-30 {x*1.35:.0f},80','#7E7A70',3,.7) for x in (-70,-44,48,74))
    return s
def dau(xac=True,mo=.2,fx=0.0,liec=0.0,xoa=True):
    """mo: độ há miệng 0…1; fx: lệch nét mặt (quay đầu); liec: lệch con ngươi; xoa: vài lọn tóc rũ trước mặt (xác)"""
    da='url(#h_xac)' if xac else 'url(#h_song)'; toi='#4A524C' if xac else '#8A5A40'; cam=150+(mo*44 if xac else mo*14)
    s=toc_sau()
    for sx in(-1,1): s+=el(sx*104,-6,17,30,da,7)+_n(f'M{sx*104},-20 q{sx*8},14 {-sx*2},30',toi,4,.8)
    s+=p(f'M-102,-80 C-100,-150 -52,-172 0,-172 C52,-172 100,-150 102,-80 C108,-34 98,-6 90,26 C96,66 70,{cam-28} 40,{cam-6} C18,{cam+10} -18,{cam+10} -40,{cam-6} C-70,{cam-28} -96,66 -90,26 C-98,-6 -108,-34 -102,-80Z',da,8)
    for sx in(-1,1):   # thái dương lõm, má hóp, nếp mũi miệng
        s+=_m(f'M{sx*96},-70 C{sx*70},-50 {sx*74},-14 {sx*96},0Z',toi,.4)
        s+=_m(f'M{sx*86},24 C{sx*56},34 {sx*46},60 {sx*48},96 C{sx*66},92 {sx*86},62 {sx*86},24Z',toi,.55 if xac else .3)
        s+=_n(f'M{sx*24+fx},36 C{sx*46+fx},56 {sx*56+fx},76 {sx*56+fx},100',toi,4,.8)
    s+=_n(f'M{-62+fx},-104 Q{fx},-116 {60+fx},-104 M{-50+fx},-84 Q{fx},-94 {46+fx},-86',toi,3.5,.6)
    for sx in(-1,1):
        x=sx*44+fx; y=-28
        if xac:
            s+=_bong(x,y+4,52,46,.95)
            s+=f'<path d="M{x-30},{y} Q{x},{y-31} {x+30},{y} Q{x},{y+27} {x-30},{y}Z" fill="#DCE0D2" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
            s+=_n(f'M{x-28},{y+2} q10,12 24,14','#8A4A4A',2,.7)+_n(f'M{x+28},{y-2} q-8,-10 -18,-14','#8A4A4A',2,.6)
            s+=f'<circle cx="{x+liec-sx*2}" cy="{y-1}" r="9.5" fill="#6E7A70"/><circle cx="{x+liec-sx*2}" cy="{y-1}" r="4.6" fill="#0A0606"/><circle cx="{x+liec-sx*2-3}" cy="{y-5}" r="2.2" fill="#fff"/>'
            s+=_n(f'M{x-32},{y-28} Q{x},{y-46} {x+32},{y-30}',toi,5,.8)+_n(f'M{x-22},{y+34} Q{x},{y+44} {x+24},{y+32}',toi,4,.75)
            s+=_n(f'M{x-sx*22},{-72} Q{x},{-82} {x+sx*30},{-66}','#B9B6AC',7)
        else:
            s+=_n(f'M{x-26},{y+2} Q{x},{y-20} {x+26},{y+2}',K,7)+_n(f'M{x-20},{y+16} Q{x},{y+22} {x+20},{y+14}',toi,3.5,.7)
            s+=_n(f'M{x+sx*34},{y-6} l{sx*18},-8 M{x+sx*35},{y+5} l{sx*20},2 M{x+sx*32},{y+15} l{sx*16},10',toi,3.5,.85)
            s+=_n(f'M{x-28},{-64} Q{x},{-80} {x+28},{-64}','#C8C4BA',7)
    s+=_n(f'M{-6+fx},-20 C{-10+fx},10 {-18+fx},26 {-10+fx},34 Q{fx},44 {12+fx},34',K,5.5)+_m(f'M{6+fx},-16 C{14+fx},8 {24+fx},28 {14+fx},36 L{6+fx},32Z',toi,.55)
    m=fx
    if xac:   # miệng há, răng nhuộm đen bóng
        h=14+mo*66; y0=64
        s+=f'<path d="M{-44+m},{y0+4} C{-26+m},{y0-14} {26+m},{y0-14} {44+m},{y0+4} C{40+m},{y0+h*.8} {20+m},{y0+h} {m},{y0+h} C{-20+m},{y0+h} {-40+m},{y0+h*.8} {-44+m},{y0+4}Z" fill="#12040A" stroke="#5E4A52" stroke-width="7" stroke-linejoin="round"/>'
        s+=_n(f'M{-34+m},{y0+2} Q{m},{y0-8} {34+m},{y0+2}','#6A2A30',11)
        s+=''.join(f'<rect x="{x-6.5+m}" y="{y0-3+abs(x)*.12}" width="13" height="{19-abs(x)*.12}" rx="4" fill="#0E0A0A" stroke="#6E6068" stroke-width="1.6"/><path d="M{x-3+m},{y0+1+abs(x)*.12} v7" stroke="#D8D4E0" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>' for x in (-28,-14,0,14,28))
        if h>30:
            s+=_n(f'M{-26+m},{y0+h-7} Q{m},{y0+h+1} {26+m},{y0+h-7}','#6A2A30',9)
            s+=''.join(f'<rect x="{x-5.5+m}" y="{y0+h-20-(abs(x)*.22)}" width="11" height="15" rx="4" fill="#0E0A0A" stroke="#6E6068" stroke-width="1.6"/>' for x in (-18,-6,6,18))
        s+=_n(f'M{-20+m},{y0+h+16} Q{m},{y0+h+22} {20+m},{y0+h+16}',toi,3,.7)
    else:     # cười móm, răng đen bóng
        h=30+mo*30; y0=62
        s+=f'<path d="M{-52+m},{y0} Q{m},{y0+12} {52+m},{y0} C{42+m},{y0+h*.9} {20+m},{y0+h+8} {m},{y0+h+8} C{-20+m},{y0+h+8} {-42+m},{y0+h*.9} {-52+m},{y0}Z" fill="#1A070A" stroke="#7A3A34" stroke-width="7" stroke-linejoin="round"/>'
        s+=_n(f'M{-40+m},{y0+9} Q{m},{y0+20} {40+m},{y0+9}','#94433E',9)
        s+=''.join(f'<rect x="{x-7+m}" y="{y0+10-abs(x)*.14:.0f}" width="14" height="{18-abs(x)*.1:.0f}" rx="5" fill="#0C0808" stroke="#57484E" stroke-width="1.6"/><path d="M{x-3+m},{y0+14-abs(x)*.14:.0f} v7" stroke="#E6E2EC" stroke-width="2.6" stroke-linecap="round" opacity=".9"/>' for x in (-37,-23,-9,5,32))
        s+=''.join(f'<rect x="{x-5.5+m}" y="{y0+h-14}" width="11" height="13" rx="4" fill="#0C0808" stroke="#57484E" stroke-width="1.4"/>' for x in (-20,-6,16))
        s+=_n(f'M{-62+m},{y0-8} q6,8 12,9 M{62+m},{y0-8} q-6,8 -12,9',toi,4.5)
    # tóc rẽ ngôi trước trán
    s+=p('M-104,-66 C-112,-158 -50,-190 0,-160 C50,-190 112,-158 104,-66 C92,-118 52,-146 2,-146 C-48,-146 -92,-118 -104,-66Z','url(#h_toc)',7)
    s+=_n('M-92,-104 C-70,-146 -36,-162 -6,-154 M92,-104 C70,-146 36,-162 6,-154 M-78,-106 C-60,-134 -40,-146 -18,-148 M78,-106 C60,-134 40,-146 18,-148','#77736A',3,.9)
    if xac and xoa:
        for d in ('M-58,-140 C-96,-90 -70,-20 -100,60 C-108,96 -96,130 -106,168','M-36,-148 C-60,-110 -58,-78 -76,-40','M64,-138 C96,-80 74,-10 100,54 C110,88 96,120 110,160','M20,-148 C40,-122 36,-100 48,-82'):
            s+=_n(d,'#B7B3A8',4.5,.95)
    return s
def than(xac=True):
    """cổ, vai, ngực (cùng gốc với dau)"""
    da='url(#h_xac)' if xac else 'url(#h_song)'; toi='#4A524C' if xac else '#8A5A40'
    s=p('M-48,96 C-52,160 -56,200 -66,236 Q0,268 66,236 C56,200 52,160 48,96Z',da,8)+_m('M-46,110 Q0,190 46,110 L46,150 Q0,214 -46,150Z','#140A10',.38)
    s+=_n('M-24,150 C-20,180 -18,200 -22,228 M24,150 C20,180 18,200 22,228',toi,4,.7)
    if xac:
        s+=p('M-70,222 C-150,234 -214,286 -236,380 L-262,660 L262,660 L236,380 C214,286 150,234 70,222 Q0,290 -70,222Z','url(#h_vai)',9)
        s+=_n('M-66,234 C-40,300 -20,420 -40,640 M66,234 C30,320 40,480 90,650 M-130,280 C-170,380 -160,500 -190,640 M150,292 C180,380 160,520 200,640 M0,290 C10,380 -4,500 10,640','#8A8678',6,.85)
    else:
        s+=p('M-68,222 C-148,234 -212,286 -232,380 L-258,660 L258,660 L232,380 C212,286 148,234 68,222 Q0,286 -68,222Z','#5B3A28',9)
        s+=_n('M-68,222 Q0,300 68,222','#3A2519',16)+_n('M0,268 V660','#3A2519',9)+''.join(el(14,y,10,9,'#C9B48A',4) for y in (316,396,476))+_n('M-190,330 q40,80 20,220 M190,330 q-40,80 -20,220','#3A2519',8)
    return s
def ba(x,y,sc,xac=True,mo=.2,fx=0.0,liec=0.0,xoay=0.0,xoa=True,than_=True):
    """(x,y) = sống mũi"""
    return HD+f'<g transform="translate({x:.1f},{y:.1f}) scale({sc:.3f})">'+(than(xac) if than_ else '')+f'<g transform="rotate({xoay:.2f} 0 150)">{dau(xac,mo,fx,liec,xoa)}</g></g>'

# ---------- TẤM VẢI LIỆM ----------
VAI_D='M0,-222 C92,-224 134,-150 132,-62 C130,0 118,50 138,116 C236,150 330,236 366,372 L450,700 L-450,700 L-366,372 C-330,236 -236,150 -138,116 C-118,50 -130,0 -132,-62 C-134,-150 -92,-224 0,-222Z'
def vai(x,y,sc,mo=.3,sang=1.0):
    """tấm vải trùm người đang ngồi, hằn hình mặt, miệng há; đèn hắt từ dưới"""
    s=HD+p(VAI_D,'#CDC9BB',10)
    for sx in(-1,1):
        s+=_bong(sx*48,-42,56,44,1)+_m(f'M{sx*18},-50 Q{sx*46},-74 {sx*82},-52 Q{sx*48},-60 {sx*18},-50Z','#EDE9DA',.95)+_m(f'M{sx*26},-40 Q{sx*48},-56 {sx*72},-40 Q{sx*50},-20 {sx*26},-40Z','#2A2430',.7,'filter="url(#r_mo3)"')
        s+=_n(f'M{sx*92},4 C{sx*66},30 {sx*56},66 {sx*62},104','#77736A',8,.75)
    s+=_n('M0,-66 C-2,-30 -8,0 -18,16 Q0,30 18,16','#EDE9DA',10,.95)+_n('M10,-56 C14,-24 18,0 24,14','#7E7A70',6,.8)
    h=24+mo*70
    s+=f'<path d="M-40,58 C-22,40 22,40 40,58 C36,{58+h*.8:.0f} 18,{60+h:.0f} 0,{60+h:.0f} C-18,{60+h:.0f} -36,{58+h*.8:.0f} -40,58Z" fill="#17101A" opacity=".93"/>'
    s+=_n(f'M-48,56 C-24,32 24,32 48,56 M-44,{64+h:.0f} Q0,{86+h:.0f} 44,{64+h:.0f}','#8A8678',7,.9)
    for d,o in (('M-30,176 C-60,300 -120,420 -150,690',.9),('M30,180 C70,300 90,460 80,690',.9),('M-96,-150 C-118,-80 -96,20 -120,110 C-190,190 -250,300 -262,420',.6),('M100,-140 C118,-70 98,30 124,116 C200,190 250,300 286,460',.6),('M-4,190 C10,330 -20,470 4,690',.75),('M-190,250 C-250,380 -300,520 -330,680',.7),('M210,270 C250,400 300,540 320,690',.7)):
        s+=_n(d,'#8A8678',8,o)+_n(d,'#EDE9DA',3,o*.6)
    s+=f'<path d="{VAI_D}" fill="url(#h_duoi)" opacity="{sang}" style="mix-blend-mode:multiply"/>'
    s+=f'<path d="{VAI_D}" fill="url(#h_duoi)" opacity="{.35*sang}" style="mix-blend-mode:screen"/>'
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({sc:.3f})">{s}</g>'

# ---------- ĐÈN DẦU ----------
def den(t,x,y,sc=1.0,tat=1.0,mau='#FF9A32'):
    """đĩa đèn dầu, gốc ở đáy chân đèn"""
    f=1+.16*nhieu(t,7,2)+.08*nhieu(t,13,5); lc=7*nhieu(t,3,9)
    s=f'<ellipse cx="0" cy="-200" rx="{300*f:.0f}" ry="{260*f:.0f}" fill="{mau}" opacity="{.3*tat}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    s+=p('M-56,0 Q0,-26 56,0 Q0,14 -56,0Z','#7A5A28',7)+p('M-12,-6 C-6,-50 -18,-80 -10,-110 H10 C18,-80 6,-50 12,-6Z','#9A742E',7)+p('M-66,-128 Q0,-96 66,-128 Q52,-104 0,-102 Q-52,-104 -66,-128Z','#A8842E',7)+el(0,-128,66,12,'#3A2408',6)
    s+=f'<path d="M-15,-134 C-26,-160 {lc-12:.0f},-176 {lc:.0f},{-134-92*f*tat:.0f} C{lc+14:.0f},-176 26,-160 15,-134 Q0,-124 -15,-134Z" fill="{mau}" opacity="{kep(tat*1.4)}"/>'
    s+=f'<path d="M-7,-136 C-12,-152 {lc*.6-5:.0f},-162 {lc*.6:.0f},{-136-48*f*tat:.0f} C{lc*.6+7:.0f},-162 12,-152 7,-136Z" fill="#FFF0B0" opacity="{kep(tat*1.4)}"/>'
    return f'<g transform="translate({x},{y}) scale({sc})">{s}</g>'

# ---------- MÈO ----------
def meo(t,x,y,sc=1.0,mo=1.0,than_=True):
    """mèo đen nằm rình, chỉ rõ hai mắt xanh; gốc ở giữa hai mắt"""
    s=''
    if than_:
        s+=p('M-170,170 C-190,90 -140,40 -96,30 C-104,-10 -110,-66 -92,-104 C-66,-90 -48,-66 -40,-50 C-14,-60 14,-60 40,-50 C48,-66 66,-90 92,-104 C110,-66 104,-10 96,30 C140,40 210,80 236,120 C300,110 330,70 322,30 C356,60 356,140 270,170Z','#030405',5)
        s+=_n('M-168,120 C-150,70 -116,48 -96,36 M96,34 C140,46 190,74 228,112 M-90,-92 C-70,-78 -54,-60 -44,-46 M90,-92 C70,-78 54,-60 44,-46','#31504A',4,.8)
        s+=_n('M-24,44 l-110,-8 M-24,56 l-104,16 M24,44 l110,-8 M24,56 l104,16','#7A8A84',2,.7)+_m('M-10,34 h20 l-10,12Z','#2A2022')
    nh=mo*(0 if 2.9<(t%3.7)<3.05 else 1)
    for sx in(-1,1):
        ex=sx*42
        s+=f'<ellipse cx="{ex}" cy="0" rx="46" ry="34" fill="#9CFF6A" opacity="{.4*nh:.2f}" filter="url(#r_mo9)"/>'
        s+=f'<path d="M{ex-30},{sx*-5} Q{ex},{-30*nh-1} {ex+30},{sx*5} Q{ex},{24*nh+1} {ex-30},{sx*-5}Z" fill="#C8F55A" stroke="#1A2408" stroke-width="3"/>'
        s+=f'<ellipse cx="{ex}" cy="0" rx="{5+2*nhieu(t,1.4,3):.1f}" ry="{20*nh:.1f}" fill="#050604"/><circle cx="{ex-9}" cy="{-7*nh:.1f}" r="{4*nh:.1f}" fill="#fff"/>'
    return f'<g transform="translate({x},{y}) scale({sc})">{s}</g>'

# ---------- BÀN TAY ----------
def canh_tay(S,E,W_,da='#D9A67E',ao='#4C3B2C',k=1.0,dau_=19.0,co=13.0):
    """một cánh tay liền khối (tay_mem) vẽ ở cỡ lớn k lần; S,E,W_ theo toạ độ khung"""
    q=lambda v:(v[0]/k,v[1]/k)
    return f'<g transform="scale({k})">'+ron.tay_mem(q(S),q(E),q(W_),da,ao,dau_,co)+'</g>'
def then_cua(t,u):
    """then ngang cài cửa; bàn tay người cháu đặt lên then rồi rụt lại"""
    s=p('M560,520 H1360 Q1384,548 1360,576 H560 Q536,548 560,520Z','#6E4A28',10)+_n('M590,534 H1330','#94683C',7)+_n('M640,556 q200,10 380,-2 M1090,562 h180','#3A2414',4,.9)
    for x in (640,1240): s+=p(f'M{x},500 h64 v96 h-64Z','#2A2626',8)+el(x+32,516,7,7,'#8A8078',0)+el(x+32,580,7,7,'#8A8078',0)
    v=em(u/.8)-em((u-1.5)/.45)*.8; run=4*math.sin(t*37)*em((u-.8)/.3)
    wx,wy=1500-440*v+run,900-330*v
    s+=canh_tay((2050,1250),(wx+330,wy+250),(wx,wy),k=5.2)
    return s
def tay_ngoay(t,danh=()):
    """cận hai tay già giữ ống đồng và cái chìa ngoáy trầu; danh = các giây chìa gõ xuống (theo t)"""
    nhac=max([0]+[1-abs(t-d)/.2 for d in danh]) if danh else max(0,math.sin(t*9))
    day=110*(1-nhac) if danh and any(-.2<t-d<0 for d in danh) else 0
    if not danh: day=70*(.5+.5*math.sin(t*7))
    elif not any(abs(t-d)<.2 for d in danh): day=80
    else: day=80*min(abs(t-d) for d in danh)/.2
    da='#C99470'; ao='#5B3A28'
    s=el(940,1010,330,46,'#000',0,'opacity=".4"')
    s+=canh_tay((120,1280),(360,930),(760,760),da,ao,6.4)          # tay trái ôm ống
    # ống đồng
    s+=p('M830,600 C826,720 836,880 856,930 Q950,968 1044,930 C1064,880 1074,720 1070,600Z','#A87E34',11)+el(950,600,120,34,'#3A2408',11)+el(950,600,82,20,'#6E2A20',0)
    s+=_n('M862,650 C864,760 872,860 884,912','#E8C46A',16,.85)+_n('M1036,660 C1036,760 1030,850 1022,904','#6E4E1A',20,.8)+_n('M838,690 Q950,730 1062,690 M852,868 Q950,904 1048,868','#5E4214',8)
    s+=ban_om(862,772,1.25,da,lat=True,xoay=8)
    y=360+day*1.6
    s+=p(f'M934,{y} H970 L962,{y+250} Q952,{y+266} 942,{y+250}Z','#7A6A58',8)+el(952,y,30,18,'#9A8A72',7)
    s+=canh_tay((1960,1200),(1500,820),(1112,y+70),da,ao,6.0)        # tay phải cầm chìa
    s+=p(f'M{1090},{y+44} C{1040},{y+30} {970},{y+44} {930},{y+62} C{916},{y+84} {934},{y+100} {956},{y+94} C{1000},{y+80} {1050},{y+84} {1096},{y+92}Z',da,7)+el(946,y+80,12,9,'#E6C0A0',3)
    return s
def cot_truoc(x=1190,w=150):
    s=p(f'M{x-w/2},-20 H{x+w/2} V1100 H{x-w/2}Z','#3A2416',11)+_n(f'M{x-w/4},40 C{x-w/4-8},400 {x-w/4+10},760 {x-w/4},1060','#54341E',10)+_n(f'M{x+w/5},120 q10,240 -4,520','#22140A',6)
    return s
def ban_om(x,y,sc=1.0,da='#D9A67E',lat=False,xoay=0):
    """một bàn tay liền khối ôm vòng: gốc ở cổ tay, ngón hướng sang trái (lat=True: sang phải); chỉ có khe ngắn ở đầu ngón"""
    s=p('M76,-66 C40,-92 -40,-100 -92,-80 C-116,-68 -108,-46 -84,-44 C-122,-40 -126,-8 -96,-2 C-124,4 -120,34 -90,36 C-110,46 -100,70 -72,68 C-20,74 40,84 82,60Z',da,7)
    s+=_n('M-84,-44 q24,-3 40,4 M-96,-2 q26,-1 42,6 M-90,36 q22,0 36,7','#8A5A40',5,.9)
    return f'<g transform="translate({x},{y}) rotate({xoay}) scale({-sc if lat else sc},{sc})">{s}</g>'
def chop_trang(u,moc=(.25,.45),o=.55):
    a=max([0]+[1-abs(u-m)/.09 for m in moc])
    return f'<rect width="1920" height="1080" fill="#C8D8F0" opacity="{o*a:.3f}" style="mix-blend-mode:screen"/>' if a>0 else ''
