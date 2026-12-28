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
def troi(a,b,i='g_t'): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'+rect(0,0,W,H,f'url(#{i})')
def bui_tre(seed,y=640,mau='#26342C',n=17): 
    R=random.Random(seed); return ''.join(el(x,y+R.randint(-40,40),R.randint(90,180),R.randint(90,170),mau,0,'opacity=".92" filter="url(#r_mo9)"') for x in range(-60,2000,int(2040/n)))
def dat_(y,mau='#3A2C24',seed=4):
    R=random.Random(seed); return rect(0,y,W,H-y,mau)+''.join(el(R.randint(0,1920),R.randint(y+10,1070),R.randint(10,80),R.randint(3,14),R.choice(('#4A3A2E','#2A201A','#54422F')),0,'opacity=".7"') for _ in range(90))
def san():
    """sân đêm: hiên nhà bên trái, gốc cau, hàng rào"""
    s=troi('#0A101E','#22304A')+bui_tre(3,600,'#101C1C')+cau(760,800,520,7)+cau(1700,800,560,8)+nha_ngoi(-500,780,900)+dat_(780,'#2A201C',5)
    s+=el(1620,170,56,56,'#C8D4E8',0,'opacity=".7"')+lop('ls1',1620,170,700,'#4A6A9A',.35)
    return xong(s,.2,.8)
def san_ngay():
    s=troi('#8FB6CC','#E8DCC0')+bui_tre(3,600,'#4A6A40')+cau(300,800,500,1)+nha_ngoi()+cau(1700,805,460,4)+dat_(792,'#8A6E54',6)
    s+=lop('lsn',1500,160,900,'#FFD890',.4)
    return xong(s,.12,.35)
def ngo():
    """ngõ làng đêm mưa: rào tre, cổng, đèn leo lét"""
    s=troi('#0C1424','#2A3A50')+bui_tre(9,560,'#122020')+dat_(800,'#2A241F',7)
    R=random.Random(12)
    for x in range(-20,1960,46): s+=p(f'M{x},{600+R.randint(-20,20)} h22 v230 h-22Z','#3A2E20',5)
    s+=p('M-10,660 H1940 V686 H-10Z M-10,760 H1940 V782 H-10Z','#4A3A26',5)
    for x in (300,1500): s+=p(f'M{x-150},520 h36 v320 h-36Z M{x+114},520 h36 v320 h-36Z','#2E2014',8)+p(f'M{x-190},520 L{x},440 L{x+190},520Z','#3E3226',8)+rect(x-114,540,228,292,'#0A0806')
    s+=el(900,900,500,40,'#6A8AA0',0,'opacity=".22"')+mua_nen(0,0,1920,1080,260,.3,5)
    return xong(s,.22,.82)
def ban():
    """gian thờ: vách gỗ, hoành phi, ban thờ vẽ động trong cảnh"""
    s=tuong_voi('#3E3226',31,880)+xa_ngang(50)+cot(260)+cot(1660)
    s+=p('M560,130 H1360 V250 H560Z','#4A1E14',10)+''.join(el(x,190,44,34,'#B08A34',0,'opacity=".8"') for x in (760,960,1160))
    s+=p('M440,200 H510 V760 H440Z M1410,200 H1480 V760 H1410Z','#4A1E14',8)+''.join(el(x,y,18,22,'#B08A34',0,'opacity=".7"') for x in (475,1445) for y in range(270,720,90))
    s+=nen_gach(880,17)+lop('lbn',960,600,800,'#C8701E',.3)+rect(0,0,W,H,'#05040A','opacity=".2"')
    return xong(s,.18,.72)
def xa():
    """dưới mái: rui mè, ngói, một cây xà to ngang giữa khung"""
    s=rect(0,0,W,H,'#140E0C')
    for r in range(8):
        y=r*56-10; s+=''.join(p(f'M{x+(r%2)*44},{y} h84 v46 q-42,26 -84,0Z','#3A1E18',4) for x in range(-60,1960,88))
    s+=''.join(p(f'M{x},-20 h40 L{x+120},520 h-40Z','#2A180E',7) for x in range(-100,2000,330))
    s+=rect(0,470,W,610,'#1A1410')
    s+=p('M-10,760 H1930 V900 H-10Z','#3A2416',11)+ln('M0,792 q500,26 960,-4 t960,6',c='#54341E',w=10)+ln('M200,850 h500 M1100,838 h600',c='#22140A',w=6)
    s+=cot(150,90,760)+cot(1780,90,760)+lop('lx',960,1080,900,'#A85A18',.4)+rect(0,0,W,H,'#04040A','opacity=".18"')
    return xong(s,.2,.85)
def mai():
    """nhìn lên mái ngói thủng một lỗ thấy trời chì"""
    s=rect(0,0,W,H,'#140E0C')
    for r in range(19):
        y=r*60-20; s+=''.join(p(f'M{x+(r%2)*48},{y} h92 v48 q-46,30 -92,0Z','#4A261C',4) for x in range(-70,1960,96))
    s+=p('M720,300 L900,260 L960,300 L1140,270 L1220,420 L1180,620 L1050,700 L820,660 L690,540 L760,440Z','#8E98A4',12)+el(900,400,200,70,'#A8B2BC',0,'opacity=".7" filter="url(#r_mo30)"')+el(1060,560,180,60,'#6E7884',0,'opacity=".7" filter="url(#r_mo30)"')
    s+=''.join(p(f'M{x},-20 h54 v1120 h-54Z','#2E1B0E',8) for x in (420,1420))+rect(0,0,W,H,'#04040A','opacity=".14"')
    return xong(s,.18,.75)
def leu():
    """lều bạc: phên tối, đèn treo"""
    s=tuong_voi('#241C14',51,1080)+''.join(ln(f'M{x},0 V760',c='#120C08',w=9) for x in range(40,1920,120))+''.join(ln(f'M0,{y} H1920',c='#3A2C1C',w=12) for y in (120,420,700))
    s+=cot(160,60,800)+cot(1760,60,800)+dat_(780,'#1E1610',8)+lop('lle',960,240,900,'#E8952E',.35)
    return xong(s,.22,.85)
def dong():
    """đường làng qua đồng, sau mưa có nắng"""
    s=troi('#9AB8C8','#E8E0C8')+bui_tre(13,520,'#4A6A48',23)+rect(0,600,W,480,'#5E7A3A')+''.join(ln(f'M{-200+k*130},1080 L{700+k*30},600',c='#4A6230',w=5) for k in range(18))
    s+=p('M780,600 H1140 L1720,1090 H200Z','#8A6E50',8)+el(900,900,160,20,'#A8C0CC',0,'opacity=".6"')+el(1200,1010,200,24,'#A8C0CC',0,'opacity=".6"')+cau(260,620,260,3)+cau(1660,615,240,4)
    s+=lop('ldg',400,150,900,'#FFD890',.4)
    return xong(s,.12,.35)
def dong_mo():
    d,s=dong(); return blur(d,s,9,'translate(960,540) scale(1.5) translate(-960,-520)')
def mo():
    """nghĩa địa đồng làng buổi chiều"""
    s=troi('#4A4660','#C8906A')+bui_tre(19,620,'#2A3A30',21)+rect(0,680,W,400,'#3E4A2A')
    R=random.Random(23)
    s+=''.join(p(f'M{(x:=R.randint(60,1860))-90},{(y:=R.randint(700,800))} Q{x},{y-80} {x+90},{y}Z','#4E4A30',6) for _ in range(9))
    s+=''.join(ln(f'M{(x:=R.randint(0,1920))},{(y:=R.randint(720,1070))} q{R.randint(-10,10)},-20 {R.randint(-22,22)},-38',c='#6A7A40',w=5) for _ in range(160))
    s+=lop('lmo',1500,560,900,'#E8833A',.35)
    return xong(s,.2,.6)
def de():
    s=troi('#7A8E9E','#D8D0BC')+rect(0,640,W,440,'#7E96A0')+''.join(ln(f'M{x},{y} h90',c='#C0D4D8',w=4) for y in (680,720,770) for x in range(-40,1960,240))
    s+=bui_tre(27,600,'#3E5A44',25)+p('M-20,830 Q960,760 1940,830 V1090 H-20Z','#6A7A3A',9)+p('M-20,880 Q960,815 1940,880 V960 Q960,895 -20,960Z','#8A6E50',7)
    return xong(s,.14,.45)
def chuong():
    """chuồng lợn: rào gỗ, máng cám"""
    s=troi('#0E1220','#26303C')+bui_tre(33,520,'#142020')+dat_(780,'#241A14',9)
    s+=p('M300,300 L960,150 L1620,300Z','#4A3E28',9)+''.join(ln(f'M{x},295 l40,-60',c='#2E2416',w=5) for x in range(340,1600,60))+p('M340,290 h50 v560 h-50Z M1530,290 h50 v560 h-50Z','#2E2014',8)
    for x in range(380,1540,120): s+=p(f'M{x},620 h40 v230 h-40Z','#4A3420',7)
    s+=p('M360,660 H1560 V700 H360Z','#5A4028',7)+lop('lch',1700,300,800,'#4A6A9A',.3)
    return xong(s,.22,.82)
def tranh():
    """nhà tranh trong chuyện cũ: vách đất, xà tre"""
    s=tuong_voi('#6A5436',61,860)+''.join(ln(f'M0,{y} H1920',c='#4A3820',w=14) for y in (70,120))+''.join(ln(f'M{x},0 V860',c='#4A3820',w=20) for x in (230,960,1690))
    s+=dat_(860,'#4A3622',10)+lop('ltr',960,500,800,'#E8A83A',.25)+rect(0,0,W,H,'#3A2A10','opacity=".22"')
    return xong(s,.34,.85)
def bep():
    s=tuong_voi('#2E241C',71,880)+xa_ngang(60)+dat_(880,'#241A14',11)+p('M380,900 C380,760 520,720 620,760 L640,900Z','#4A2E1E',9)+p('M760,900 C760,760 900,720 1000,760 L1020,900Z','#4A2E1E',9)
    s+=el(700,880,150,30,'#E86A1E',0,'opacity=".8" filter="url(#r_mo9)"')+el(700,892,170,30,'#8A8078',6)+lop('lbe',700,850,800,'#E86A1E',.4)+rect(0,0,W,H,'#05040A','opacity=".22"')
    return xong(s,.2,.8)
def ngoai_cua():
    """ngoài cửa nhìn vào: cánh cửa đóng, hiên, mưa đêm"""
    s=tuong_voi('#2E2A26',81,900)+p('M640,160 H1280 V900 H640Z','#3E2816',11)+''.join(ln(f'M{x},170 V890',c='#26160B',w=7) for x in range(720,1280,80))+ln('M960,168 V896',c='#120A05',w=12)
    s+=cot(420,70,930)+cot(1500,70,930)+xa_ngang(60)+nen_gach(900,19)+mua_nen(0,0,1920,1080,240,.35,15)+rect(0,0,W,H,'#0A1224','opacity=".3"')
    return xong(s,.2,.78)
def nong(): return xong(rect(0,0,W,H,'#1A0C08')+lop('ln0',960,620,900,'#C86A1E',.45),.3,.8)
N=dict(san=san,san_ngay=san_ngay,ngo=ngo,ban=ban,xa=xa,mai=mai,leu=leu,dong=dong,dong_mo=dong_mo,mo=mo,de=de,chuong=chuong,tranh=tranh,bep=bep,ngoai_cua=ngoai_cua,nong=nong,buong=buong,buong_mo=buong_mo,gam=gam,cua=cua,lang=lang,hien=hien,hien_mo=hien_mo,toi=toi)
