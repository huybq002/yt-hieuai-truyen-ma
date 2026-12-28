"""Nền riêng của tập: nhà ba gian Bắc Bộ, buồng ngủ, gầm giường, cửa cài then, làng mưa phùn, hiên nhà. Chạy: tm.py nen <đoạn>."""
from nen import *
import math,random
import ron

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def mua_nen(x0,y0,x1,y1,n=90,o=.35,seed=2):
    R=random.Random(seed); d=''.join(f'M{R.randint(x0,x1)},{R.randint(y0,y1-30)} l-4,{R.randint(18,30)} ' for _ in range(n))
    return f'<path d="{d}" stroke="#AFC4CE" stroke-width="2" opacity="{o}" fill="none" stroke-linecap="round"/>'
def tuong_voi(mau='#4E4234',seed=3,y1=880):
    R=random.Random(seed); s=rect(0,0,W,y1,mau)
    s+=''.join(el(R.randint(0,1920),R.randint(0,y1),R.randint(30,160),R.randint(20,90),R.choice(('#5C4E3D','#40352A','#362C22')),0,'opacity=".45" filter="url(#r_mo30)"') for _ in range(46))
    s+=''.join(ln(f'M{(a:=R.randint(60,1860))},{(b:=R.randint(100,y1-240))} l{R.randint(-14,14)},38 l{R.randint(-12,12)},30 l{R.randint(-16,16)},42',c='#2A2018',w=3) for _ in range(9))
    return s
def cot(x,w=76,y1=900):
    return p(f'M{x-w/2},-10 H{x+w/2} V{y1} H{x-w/2}Z','#332014',9)+ln(f'M{x-w/4},40 V{y1-60}',c='#4A3020',w=7)+ln(f'M{x+w/5},200 q6,120 -2,330',c='#1E120A',w=4)+p(f'M{x-w*.75},{y1-26} H{x+w*.75} L{x+w*.62},{y1+20} H{x-w*.62}Z','#5A544C',8)
def xa_ngang(y=70): return p(f'M-10,{y} H1930 V{y+52} H-10Z','#2A1A10',9)+ln(f'M0,{y+14} H1920',c='#44291A',w=6)
def nen_gach(y=880,seed=5,mau=('#3A2420','#33201C','#422A24')):
    R=random.Random(seed); s=rect(0,y,W,H-y,'#241614')
    for k,h in enumerate((52,64,84)):
        y0=y+(0 if k==0 else (52 if k==1 else 116)); x=-R.randint(0,120)
        while x<1920:
            w=150+k*40; s+=p(f'M{x},{y0} h{w} v{h} h{-w}Z',R.choice(mau),5); x+=w+4
    return s
def giuong(x0=300,x1=1270,y=770):
    """giường gỗ có đầu giường bên trái, chiếu cói"""
    s=p(f'M{x0-60},{y-330} Q{x0-20},{y-372} {x0+20},{y-330} V{y+190} H{x0-60}Z','#3A2416',9)+''.join(ln(f'M{x0-44+i*24},{y-300} V{y-30}',c='#241309',w=7) for i in range(3))
    s+=p(f'M{x0},{y} L{x1},{y} L{x1+20},{y+34} L{x0},{y+34}Z','#8A7040',8)+''.join(ln(f'M{a},{y+4} l6,28',c='#5E4A26',w=3) for a in range(x0+20,x1,34))
    s+=p(f'M{x0},{y+34} H{x1+20} V{y+92} H{x0}Z','#452A18',9)+ln(f'M{x0+10},{y+62} H{x1+10}',c='#2A170C',w=6)
    for a in (x0+20,x1-50): s+=p(f'M{a},{y+92} h56 l-8,110 h-40Z','#35200F',8)
    s+=p(f'M{x1},{y-120} h44 v320 h-44Z','#3A2416',9)
    return s
def song_cua(x,y,w,h):
    s=rect(x,y,w,h,'#0B1220')+el(x+w*.7,y+h*.28,60,60,'#3A5068',0,'opacity=".35" filter="url(#r_mo30)"')+mua_nen(x,y,x+w,y+h,70,.55)
    s+=''.join(p(f'M{x+w*i/5-9},{y} h18 v{h} h-18Z','#2E1D11',6) for i in range(1,5))
    return s+p(f'M{x-28},{y-28} H{x+w+28} V{y+h+28} H{x-28}Z M{x},{y} V{y+h} H{x+w} V{y}Z','#3A2416',9,'fill-rule="evenodd"')
def ban_den(x=1560,y=770):
    """cái bàn thấp để đèn (ngọn đèn vẽ động trong cảnh)"""
    return p(f'M{x-130},{y} H{x+130} V{y+30} H{x-130}Z','#4A2C18',8)+''.join(p(f'M{a},{y+30} h30 l-6,200 h-20Z','#35200F',7) for a in (x-112,x+82))
def buong():
    s=tuong_voi('#4A3E31')+xa_ngang(58)+song_cua(1370,230,300,310)+cot(150)+cot(1300)+nen_gach()+giuong()+ban_den()
    s+=lop('lb1',1560,650,900,'#C8701E',.34)+rect(0,0,W,H,'#05040A','opacity=".22"')
    return xong(s,.16,.7)
def buong_mo(): d,s=buong(); return blur(d,s,10,'translate(960,540) scale(1.6) translate(-840,-560)')
def gam():
    """gầm giường: ván giường phía trên, chân giường hai bên, nền gạch"""
    s=tuong_voi('#1E1812',8,700)+nen_gach(690,9,('#2A1A18','#22150F','#32201C'))
    s+=p('M-20,-20 H1940 V250 L-20,268Z','#25150B',10)+''.join(ln(f'M-20,{y} L1940,{y-14}',c='#150B05',w=8) for y in (70,150,220))
    for a in (90,1660): s+=p(f'M{a},240 h170 l-26,640 h-118Z','#2E1B0E',10)+ln(f'M{a+60},300 V820',c='#46291A',w=9)
    R=random.Random(3); s+=''.join(el(R.randint(260,1660),R.randint(760,1050),R.randint(4,15),R.randint(2,7),'#4A3A30',0) for _ in range(60))
    s+=rect(0,0,W,H,'#020203','opacity=".2"')+lop('lg1',1850,900,900,'#A85A18',.55)+lop('lg2',960,900,700,'#5A78A0',.28)
    return xong(s,.2,.85)
def cua():
    """cửa gỗ hai cánh, giữa hở một khe thấy mưa đêm (then cài vẽ động trong cảnh)"""
    s=tuong_voi('#41352A',11,1000)+rect(440,60,1040,930,'#0B1220')+mua_nen(900,60,1020,990,60,.7,7)
    R=random.Random(4)
    for x0,x1 in ((440,946),(974,1480)):
        x=x0
        while x<x1-4:
            w=min(R.randint(110,135),x1-x); w=x1-x if x1-x-w<60 else w; s+=p(f'M{x},60 h{w} v930 h{-w}Z',R.choice(('#4A2E1A','#54341E','#402816')),7)
            s+=ln(f'M{x+w*.4},{R.randint(90,300)} c{R.randint(-10,10)},90 {R.randint(-10,10)},170 {R.randint(-6,6)},{R.randint(230,360)}',c='#26160B',w=3); x+=w
    s+=''.join(el(a,560,26,26,'#1E1A18',8)+el(a,560,9,9,'#8A7A60',0) for a in (900,1020))
    s+=p('M396,20 H1524 V76 H396Z','#2A1A0E',9)+p('M396,20 h56 v975 h-56Z','#2A1A0E',9)+p('M1468,20 h56 v975 h-56Z','#2A1A0E',9)+p('M396,968 H1524 V1010 H396Z','#5A544C',8)+nen_gach(1005,6)
    s+=lop('lcu',120,760,1100,'#C8701E',.34)+rect(0,0,W,H,'#05040A','opacity=".2"')
    return xong(s,.16,.72)
def cau(x,y,h=520,seed=1):
    """cây cau thân thẳng, gốc ở (x,y)"""
    R=random.Random(seed); g=p(f'M{x-11},{y} L{x-7},{y-h} H{x+7} L{x+11},{y}Z','#3C4238',5)+''.join(ln(f'M{x-10},{k} h20',c='#252A22',w=4) for k in range(y-30,y-h,-34))
    g+=p(f'M{x-9},{y-h} L{x-7},{y-h-60} H{x+7} L{x+9},{y-h}Z','#4A6238',5)
    for a in (-160,-125,-90,-55,-20,25,200):
        r=math.radians(a); ex,ey=x+math.cos(r)*170,y-h-60+math.sin(r)*90+70
        g+=p(f'M{x},{y-h-58} Q{(x+ex)/2:.0f},{min(y-h-58,ey)-84:.0f} {ex:.0f},{ey:.0f} Q{(x+ex)/2:.0f},{min(y-h-58,ey)-30:.0f} {x},{y-h-44}Z','#2F4A30',5)
    return g
def nha_ngoi(x=420,y=760,w=1060):
    """nhà ba gian mái ngói, cửa giữa mở, cửa sổ gian trái có đèn"""
    s=p(f'M{x-70},{y-260} L{x+40},{y-420} H{x+w-40} L{x+w+70},{y-260}Z','#6E3A2C',9)
    for k,yy in enumerate(range(y-398,y-262,30)):
        lech=(y-260-yy)*.66; s+=ln(f'M{x-66+lech},{yy+8} '+' '.join(f'q15,14 30,0' for _ in range(int((w+132-2*lech)//30))),c='#45221A',w=4)
    s+=p(f'M{x+34},{y-430} H{x+w-34} V{y-414} H{x+34}Z','#4A2A20',7)
    s+=p(f'M{x},{y-260} H{x+w} V{y} H{x}Z','#8E7E66',9)
    for a in (x+10,x+w*.33,x+w*.66,x+w-34): s+=p(f'M{a},{y-258} h26 v258 h-26Z','#4A2E1A',6)
    cx=x+w/2
    s+=p(f'M{cx-100},{y-200} h200 v200 h-200Z','#2A1A10',8)+rect(cx-86,y-188,172,188,'#140C08')+''.join(ln(f'M{a},{y-188} V{y}',c='#4A2E1A',w=10) for a in (cx-86,cx+86))
    for a,sang in ((x+120,True),(x+w-280,False)):
        s+=p(f'M{a},{y-190} h160 v110 h-160Z','#E8A24A' if sang else '#1E1A18',8)+''.join(ln(f'M{a+i*40},{y-190} v110',c='#3A2416',w=9) for i in (1,2,3))
    s+=p(f'M{x-40},{y} H{x+w+40} V{y+34} H{x-40}Z','#6A6258',8)
    return s
def lang():
    s=f'<linearGradient id="g_l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E3A4A"/><stop offset="1" stop-color="#7C8890"/></linearGradient>'+rect(0,0,W,H,'url(#g_l)')
    R=random.Random(6)
    s+=''.join(el(x,590+R.randint(-30,30),R.randint(90,170),R.randint(80,150),'#3C4A48',0,'opacity=".85" filter="url(#r_mo9)"') for x in range(-50,2000,130))
    s+=cau(230,790,520,1)+cau(330,800,430,2)+cau(1660,795,500,3)+nha_ngoi()+cau(1760,810,400,4)
    s+=rect(0,792,W,H-792,'#4A3C34')+''.join(ln(f'M{-40+k*240},{H} L{560+k*88},796',c='#362A24',w=5) for k in range(10))+''.join(ln(f'M0,{y} H1920',c='#362A24',w=4) for y in (840,910,1000))
    s+=''.join(el(R.randint(100,1820),R.randint(830,1050),R.randint(50,140),R.randint(8,20),'#8FA0AC',0,'opacity=".3"') for _ in range(9))
    s+=lop('ll1',580,640,300,'#E8952E',.4)+rect(0,0,W,H,'#0A1020','opacity=".2"')
    return xong(s,.16,.66)
def hien():
    """hiên nhà: tường vôi, cửa gỗ mở vào trong tối, bậu cửa, chum nước"""
    s=tuong_voi('#8A7A62',21,780)+xa_ngang(40)
    s+=rect(640,150,640,640,'#150D09')+p('M618,128 H1302 V150 H618Z','#4A2E1A',8)
    for a,b in ((640,790),(1130,1280)): s+=p(f'M{a},150 H{b} V790 H{a}Z','#5A3A22',8)+''.join(ln(f'M{a+50*i},160 V780',c='#3A2414',w=6) for i in (1,2))+''.join(ln(f'M{a+10},{y} h130',c='#3A2414',w=10) for y in (240,680))
    s+=cot(420,70,900)+cot(1500,70,900)
    s+=p('M600,776 H1320 V846 H600Z','#4A2E1A',9)+ln('M616,796 H1304',c='#6A4428',w=7)+nen_gach(846,13,('#6E4434','#5E3A2C','#7A4C3A'))
    s+=p('M1660,640 C1560,700 1560,860 1660,900 H1800 C1900,860 1900,700 1800,640Z','#6A3E28',10)+el(1730,640,86,22,'#2A1A12',9)+ln('M1630,740 q100,30 200,0',c='#4A2A1C',w=8)
    s+=rect(0,0,W,H,'#0C1220','opacity=".26"')+lop('lh1',960,430,560,'#C8701E',.2)+mua_nen(0,0,190,1080,50,.4)+mua_nen(1800,0,1920,620,30,.4,9)
    return xong(s,.16,.66)
def hien_mo(): d,s=hien(); return blur(d,s,11,'translate(960,540) scale(1.7) translate(-960,-520)')
def toi(): return xong(rect(0,0,W,H,'#030203'),.12,.2)
N=dict(buong=buong,buong_mo=buong_mo,gam=gam,cua=cua,lang=lang,hien=hien,hien_mo=hien_mo,toi=toi)
