"""Nền riêng của tập 8. Chạy: tm.py nen <đoạn>."""
from nen import *
import math,random
import ron

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def troi(a,b,i='tr',y1=1080): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'+rect(0,0,W,y1,f'url(#{i})')
def lom(x0,x1,y0,y1,n,mau,rx=(6,30),ry=(3,10),seed=1,o=1):
    R=random.Random(seed); return ''.join(el(R.randint(x0,x1),R.randint(y0,y1),R.randint(*rx),R.randint(*ry),R.choice(mau),0,f'opacity="{o}"') for _ in range(n))
def nui(y,mau,seed=2,cao=220,i=0):
    R=random.Random(seed); d=f'M-40,{y+200} L-40,{y}'; x=-40
    while x<1960:
        x+=R.randint(140,300); d+=f' L{x},{y-R.randint(20,cao)}'; x+=R.randint(120,260); d+=f' L{x},{y-R.randint(-40,60)}'
    return p(d+f' L1960,{y+200}Z',mau,0)
def suong_nen(y,o=.3,c='#C8D8E0',seed=3):
    R=random.Random(seed); return f'<g filter="url(#r_mo30)" opacity="{o}">'+''.join(el(R.randint(0,1920),y+R.randint(-40,40),R.randint(200,460),R.randint(26,70),c,0) for _ in range(9))+'</g>'
def tranh(x,y,w,h,seed=4):
    """một nếp nhà tranh: mái lá, vách nứa, cửa"""
    R=random.Random(seed)
    s=p(f'M{x},{y} H{x+w} V{y+h} H{x}Z','#2A2018',7)+''.join(ln(f'M{a},{y+4} V{y+h}',c='#1A120C',w=5) for a in range(x+18,x+w,30))
    s+=p(f'M{x+w*.4:.0f},{y+h*.25:.0f} h{w*.22:.0f} V{y+h} h{-w*.22:.0f}Z','#110B08',6)
    s+=p(f'M{x-w*.12:.0f},{y+14} L{x+w*.14:.0f},{y-h*.62:.0f} H{x+w*.86:.0f} L{x+w*1.12:.0f},{y+14}Z','#4A3A1E',8)
    s+=''.join(ln(f'M{(a:=R.randint(int(x),int(x+w)))},{R.randint(int(y-h*.5),int(y-20))} l{R.randint(-24,8)},{R.randint(24,52)}',c=R.choice(('#6A5428','#2E2410')),w=5) for _ in range(46))
    return s
def bui(x,y,h=700,seed=5,mau='#1E3424',n=9):
    R=random.Random(seed); s=''
    for k in range(n):
        a=x+R.randint(-90,90); b=a+R.randint(-190,190); c=R.choice((mau,'#2A4630','#16281C'))
        s+=ln(f'M{a},{y} Q{a},{y-h*.6:.0f} {b},{y-h:.0f}',c=c,w=R.randint(12,22))+''.join(ln(f'M{a},{y-j} h{R.randint(-9,9)}',c='#3E5A3A',w=24) for j in range(90,int(h*.55),150))
        for q in range(14):
            px=a+(b-a)*(q/14)**2+R.randint(-70,70); py=y-h*(.35+q*.048)+R.randint(-30,30)
            s+=p(f'M{px:.0f},{py:.0f} q34,-10 {R.randint(50,90)},22 q-44,4 {-R.randint(50,90)},-22Z',c,0)
    return s
def cay_rung(x,w,y=1100,mau='#14201A',seed=6,reu=True):
    R=random.Random(seed+x); s=p(f'M{x-w/2-30},{y} C{x-w/2},{y-200} {x-w/2+10},500 {x-w/2+6},-20 H{x+w/2-6} C{x+w/2-10},500 {x+w/2},{y-200} {x+w/2+40},{y}Z',mau,0)
    s+=''.join(ln(f'M{x+R.randint(-int(w/3),int(w/3))},{R.randint(0,800)} q{R.randint(-14,14)},60 {R.randint(-10,10)},{R.randint(100,200)}',c='#0A100C',w=R.randint(4,9)) for _ in range(9))
    if reu: s+=''.join(el(x+R.randint(-int(w/2),int(w/2)),R.randint(60,900),R.randint(10,30),R.randint(20,60),'#2E4A2E',0,'opacity=".5" filter="url(#r_mo9)"') for _ in range(9))
    return s
def day_leo(seed=8,n=8,mau='#1A2A1C'):
    R=random.Random(seed); s=''
    for _ in range(n):
        x=R.randint(0,1920); s+=ln(f'M{x},-20 q{R.randint(-160,160)},{R.randint(160,400)} {R.randint(-90,90)},{R.randint(300,620)}',c=mau,w=R.randint(6,13))
    return s

# ----- LÀNG, NHÀ -----
def lang():
    s=troi('#B8763A','#E8B86A','t1')+el(1480,230,120,120,'#F8E0A0',0)+el(1480,230,260,260,'#F0B860',0,'opacity=".4" filter="url(#r_mo30)"')
    s+=nui(470,'#3E4A3A',2,330)+nui(560,'#26342A',7,200)+suong_nen(540,.3,'#E8C890')
    s+=rect(0,620,W,460,'#8A6A3A')+lom(0,1920,640,1060,120,('#9A7A46','#76582E'),seed=3)
    R=random.Random(11); s+=''.join(ln(f'M{(x:=R.randint(0,1900))},{(y:=R.randint(760,1060))} l{R.randint(30,80)},{R.randint(-14,14)} l{R.randint(20,60)},{R.randint(-20,30)}',c='#4A3018',w=5) for _ in range(30))
    for x,y,w,h in((220,560,280,120),(640,540,230,100),(1150,570,320,130),(1620,545,240,105)): s+=tranh(x,y,w,h,x)
    s+=bui(80,700,520,9,'#3A4A24',6)+bui(1860,690,480,10,'#3A4A24',5)
    return xong(s,.14,.5)
def ruong():
    s=troi('#5A3A4A','#D8844A','t2')+el(330,420,90,90,'#FFD890',0)+nui(560,'#22282C',5,300)+nui(640,'#141A1A',9,160)
    s+=rect(0,660,W,420,'#5A4624')+lom(0,1920,670,1060,100,('#6E5830','#463418'),seed=4)
    s+=p('M-20,790 Q500,750 960,800 T1940,780 V870 Q1400,900 960,880 T-20,880Z','#3A2A14',8)
    return xong(s,.15,.6)
def bui_tre():
    s=troi('#7A8A5A','#C8C088','t3')+nui(600,'#4A5A3A',3,260)+rect(0,780,W,300,'#6A5A32')+lom(0,1920,790,1060,120,('#7A6A3A','#544420'),seed=5)
    s+=bui(260,860,900,3,'#2E4626',11)+bui(1700,860,900,4,'#2E4626',11)+bui(980,740,520,12,'#54703E',6)
    s+=rect(0,0,W,H,'#8A6410','opacity=".12"')
    return xong(s,.16,.65)
def vach(mau='#2A2018',seed=3,y1=930,nan=('#2E2218','#342618','#281C12')):
    R=random.Random(seed); s=rect(0,0,W,y1,mau); x=0
    while x<W:
        w=R.randint(46,70); s+=p(f'M{x},0 h{w-7} v{y1} h{-w+7}Z',R.choice(nan),3); x+=w
    for y in (190,520,790): s+=p(f'M-10,{y} H1930 V{y+26} H-10Z','#1C120A',6)
    return s
def dat(y=930,seed=5,mau=('#32241A','#271B13','#3C2C1F'),nen='#1E140E'):
    R=random.Random(seed); return rect(0,y,W,H-y,nen)+lom(0,1920,y+10,H-10,150,mau,seed=seed)
def bep():
    """bếp nhà tranh ban đêm: kiềng, nồi, củi, chum"""
    s=vach('#2A1E14',21,860)+dat(860,6)
    s+=p('M1380,700 C1330,740 1330,860 1390,900 H1560 C1620,860 1620,740 1570,700Z','#2E2018',9)+el(1475,700,100,24,'#140C08',8)
    for x in (300,560): s+=p(f'M{x},760 L{x-30},900 h26 L{x+24},776Z','#1A1210',7)
    s+=p('M280,700 C270,800 330,850 430,850 C530,850 590,800 580,700Z','#1C1614',10)+el(430,700,154,30,'#0C0806',8)
    s+=''.join(ln(f'M{a},{900+b} L{a+200},{860-b}',c='#4A3018',w=26) for a,b in((230,0),(330,14),(420,-6)))
    s+=el(430,880,150,40,'#FF8A2A',0,'opacity=".7" filter="url(#r_mo9)"')+lop('bp',430,820,900,'#D0701C',.55)+rect(0,0,W,H,'#050308','opacity=".18"')
    return xong(s,.18,.85)
def nha():
    """trong nhà tranh ban đêm: vách, chõng, mái tranh"""
    s=vach('#2C2016',31,900)+dat(900,8)
    s+=p('M-20,-20 H1940 V120 L1500,170 L1000,130 L500,180 L-20,130Z','#3A2C14',9)
    R=random.Random(9); s+=''.join(ln(f'M{(a:=R.randint(0,1920))},{R.randint(0,120)} l{R.randint(-20,20)},{R.randint(30,80)}',c=R.choice(('#6A5428','#2E2410')),w=5) for _ in range(90))
    s+=p('M120,760 H760 V800 H120Z','#6E5832',8)+''.join(p(f'M{a},800 h40 l-6,130 h-26Z','#35200F',7) for a in (150,690))
    s+=lop('nh',1650,620,900,'#C8701E',.38)+rect(0,0,W,H,'#05040A','opacity=".2"')
    return xong(s,.18,.85)
def nha_ngay():
    d,s=nha(); return d,s+rect(0,0,W,H,'#D8B878','opacity=".22" style="mix-blend-mode:screen"')
def cua_lip():
    s=vach()+dat()
    s+=p('M180,250 C130,330 100,520 110,660 Q200,690 300,660 C310,520 280,330 230,250Z','#4A3A20',8)+''.join(ln(f'M{205+i*4},270 L{130+i*30},660',c='#2E2412',w=5) for i in range(6))+ln('M205,200 V256',w=8)
    s+=p('M1560,720 C1500,760 1500,900 1560,940 H1720 C1780,900 1780,760 1720,720Z','#32241C',9)+el(1640,720,84,22,'#1A100A',8)
    s+=rect(0,0,W,H,'#05040A','opacity=".3"')+lop('c1',960,520,880,'#4A7090',.3)+lop('c2',1700,980,520,'#A85A18',.3)
    return xong(s,.18,.85)
def giuong():
    """nhìn từ trên xuống: chiếu cói trên chõng tre"""
    R=random.Random(9); s=rect(0,0,W,H,'#5E4A28')
    s+=''.join(ln(f'M0,{y} H1920',c=R.choice(('#6E5832','#52401F','#77603A')),w=R.choice((5,8))) for y in range(8,1080,17))
    for x in (70,1850): s+=p(f'M{x-26},-10 H{x+26} V1090 H{x-26}Z','#8A2A20',7)
    s+=rect(0,0,W,H,'#08060C','opacity=".45"')+lop('g1',1700,120,1200,'#D0701C',.45)+lop('g2',200,980,900,'#2A4A70',.35)
    return xong(s,.18,.9)
def san_dem():
    R=random.Random(12)
    s=troi('#0E1830','#2E4A64','sd_t')+el(330,170,210,210,'#6A8AA8',0,'opacity=".35" filter="url(#r_mo30)"')+el(330,170,74,74,'#EEF2DC',0)
    s+=p('M-20,520 L220,330 L470,450 L760,250 L1060,470 L1330,360 L1640,500 L1940,380 V760 H-20Z','#0C1620',0)
    s+=p('M860,330 L1180,150 H1940 V330Z','#2A2012',9)+''.join(ln(f'M{(x:=R.randint(930,1910))},{R.randint(230,300)} l{R.randint(-26,6)},{R.randint(30,70)}',c=R.choice(('#4A3A1E','#1C1408')),w=6) for _ in range(150))
    s+=p('M900,326 H1940 V830 H900Z','#1E1710',9)+''.join(ln(f'M{x},340 V820',c='#140E09',w=7) for x in range(940,1920,58))
    s+=p('M1080,430 H1340 V830 H1080Z','#3A2816',9)+''.join(ln(f'M{x},436 V826',c='#1C1208',w=6) for x in range(1106,1340,28))+''.join(ln(f'M1080,{y} H1340',c='#5A4024',w=10) for y in (500,640,770))
    s+=''.join(ln(f'M{x},900 C{x-20},600 {x+R.randint(-60,40)},300 {x+R.randint(-90,90)},-30',c='#0A140E',w=R.randint(14,24)) for x in (40,110,170,1800,1880))
    s+=rect(0,826,W,254,'#1A1E20')+lom(0,1920,850,1070,90,('#2E383C',),(10,60),(3,11))
    s+=lop('sd1',500,720,900,'#5A84A8',.35)
    return xong(s,.18,.8)
def san_toi():
    d,s=san_dem(); return d,s+rect(0,0,W,H,'#02030A','opacity=".42"')
def san_ram():
    """sân nhà Đắc đêm rằm: trăng tròn to"""
    d,s=san_dem(); return d,s+el(330,170,100,100,'#FFFBE4',0)+el(300,150,22,18,'#D8DCC4',0)+el(356,196,16,13,'#D8DCC4',0)+lop('sr',700,300,1500,'#7AA0C8',.3)
def san_ngay():
    s=troi('#8AA8B8','#E0D0A0','t5')+nui(520,'#4A5E4A',2,280)+nui(580,'#33463A',7,150)
    s+=rect(0,640,W,440,'#A0814E')+lom(0,1920,660,1060,130,('#B09058','#8A6C3C'),seed=14)
    s+=tranh(1100,430,620,300,61)+bui(140,720,620,19,'#3E5A2A',7)
    s+=''.join(p(f'M{x},560 h34 v190 h-34Z','#4A3418',6) for x in range(330,900,90))+ln('M310,610 H880 M310,690 H880',c='#5A4020',w=18)
    return xong(s,.12,.5)
def san_chieu():
    d,s=san_ngay(); return d,s+rect(0,0,W,H,'#C86A2A','opacity=".3" style="mix-blend-mode:multiply"')+rect(0,0,W,H,'#1A1030','opacity=".2"')
def lang_dem():
    s=troi('#101A34','#3A4A66','t6')+el(1560,190,70,70,'#E8ECD8',0)+nui(520,'#0C141E',2,340)+nui(600,'#0A1014',7,180)
    s+=rect(0,660,W,420,'#1A1C22')+lom(0,1920,680,1060,110,('#262A32','#12141A'),seed=15)
    for x,y,w,h in((150,580,320,140),(720,560,260,120),(1330,590,360,150)): s+=tranh(x,y,w,h,x)
    s+=bui(1840,740,640,20,'#0E1A12',6)+bui(60,760,600,21,'#0E1A12',6)
    return xong(s,.18,.75)
def cong_lang():
    s=troi('#3A3A5A','#C87850','t7')+nui(560,'#181E26',5,360)+rect(0,700,W,380,'#3A2E22')
    s+=p('M760,1080 L900,700 H1010 L1180,1080Z','#6A5438',6)+lom(0,1920,720,1060,100,('#4A3A28','#2A2016'),seed=16)
    s+=bui(330,840,820,22,'#16241A',8)+bui(1600,840,820,23,'#16241A',8)+suong_nen(700,.25)
    return xong(s,.18,.7)
def cho():
    s=troi('#A8C0C8','#E8D8A8','t8')+nui(470,'#5A6A5A',3,240)+rect(0,620,W,460,'#B0925E')+lom(0,1920,640,1060,130,('#C0A26C','#987A48'),seed=17)
    for x,m in((120,'#7A3A2A'),(1340,'#3A5A6A')):
        s+=p(f'M{x},330 h470 l-40,110 h-390Z',m,8)+''.join(p(f'M{a},440 h22 v300 h-22Z','#4A3418',6) for a in (x+50,x+400))+p(f'M{x+20},720 H{x+450} V790 H{x+20}Z','#6E5030',8)
        s+=''.join(p(f'M{x+40+i*80},720 h70 v-{40+(i*37)%50} h-70Z',c,6) for i,c in enumerate(('#A83A32','#3A6A8A','#C8A23A','#5A7A3A','#8A4A7A')))
    s+=tranh(700,470,420,190,71)
    return xong(s,.12,.45)
def gieng():
    s=troi('#5A7080','#B8C4BC','t9')+nui(520,'#3A4A44',4,240)+rect(0,660,W,420,'#4A4A3A')+lom(0,1920,680,1060,110,('#5A5A46','#35352A'),seed=18)
    s+=bui(200,820,760,24,'#24382A',8)+bui(1760,800,700,25,'#24382A',7)+suong_nen(560,.45)+suong_nen(720,.35,seed=8)
    return xong(s,.16,.65)
def nha_dac():
    """gian giữa nhà Đắc buổi tối: vách phên, chiếu trải, đèn"""
    s=vach('#3A2A1A',41,720,('#44301E','#4E3822','#3A2818'))+rect(0,720,W,360,'#5A4626')+''.join(ln(f'M0,{y} H1920',c='#6E5832',w=6) for y in range(730,1080,22))
    s+=p('M90,210 h230 v300 h-230Z','#0E1420',9)+''.join(ln(f'M{a},214 V508',c='#2E1D11',w=12) for a in (148,205,262))
    s+=lop('nd',960,420,1100,'#D8862A',.34)+rect(0,0,W,H,'#08040A','opacity=".14"')
    return xong(s,.16,.75)
def chum_gao():
    """góc bếp ban đêm có chum gạo"""
    s=vach('#20180F',51,840)+dat(840,7)+rect(0,0,W,H,'#030208','opacity=".3"')
    s+=p('M1180,460 C1040,520 1040,820 1180,900 H1500 C1640,820 1640,520 1500,460Z','#4A3428',11)+el(1340,460,180,46,'#140C08',10)+el(1340,468,130,26,'#D8D0B8',0)
    s+=lom(900,1320,870,960,140,('#E8E0C8','#C8C0A8'),(4,10),(2,5),seed=19)+lop('cg',300,500,900,'#4A70A0',.3)
    return xong(s,.2,.85)
def chuong():
    s=vach('#1C150E',61,800,('#22180E','#2A1E12','#1A1209'))+rect(0,800,W,280,'#4A3A18')
    R=random.Random(20)
    s+=''.join(ln(f'M{(x:=R.randint(-40,1940))},{(y:=R.randint(780,1070))} l{R.randint(-90,90)},{R.randint(-24,24)}',c=R.choice(('#8A6E30','#6A5424','#A88A40','#4A3A18')),w=R.choice((4,5,7))) for _ in range(520))
    for x in (110,1760): s+=p(f'M{x},-10 h60 v920 h-60Z','#2A1A0E',9)
    s+=p('M-20,330 H1940 V380 H-20Z','#2E1E10',9)+''.join(ln(f'M{a},30 V300',c='#7A90B0',w=8,e='opacity=".35"') for a in (640,700,760,1320,1380))
    s+=lop('ch',700,200,1000,'#4A6A98',.3)+rect(0,0,W,H,'#040308','opacity=".18"')
    return xong(s,.2,.85)
def hang_rao():
    d,s=san_dem()
    r=''.join(p(f'M{x},{640+(x*7)%40} l18,-26 l18,26 V1000 h-36Z','#2A2014',6) for x in range(20,1920,110))+ln('M0,740 H1920 M0,880 H1920',c='#33261A',w=22)
    return d,s+r+lom(0,1920,940,1070,160,('#14241A','#1E3224'),(10,30),(14,40),seed=21)
def hang_rao_ngay():
    d,s=san_ngay()
    r=''.join(p(f'M{x},{660+(x*7)%40} l18,-26 l18,26 V1000 h-36Z','#6A5030',6) for x in range(20,1920,110))+ln('M0,750 H1920 M0,880 H1920',c='#5A4224',w=22)
    return d,s+r

# ----- RỪNG -----
def rung_ngay():
    s=troi('#2E4A44','#8AA878','r1')+nui(560,'#26403A',11,260)
    for x,w in((420,70),(700,44),(1010,56),(1320,40),(1580,66)): s+=cay_rung(x,w,900,'#2A4038',reu=False)
    s+=suong_nen(520,.35,'#B8D8C0')+rect(0,820,W,260,'#1E2A18')+lom(0,1920,820,1060,160,('#2A3A20','#141E10','#36442A'),(14,60),(6,18),seed=22)
    for x,w in((90,190),(1830,210),(230,80),(1700,90)): s+=cay_rung(x,w)
    s+=day_leo(8)+''.join(f'<path d="M{x},-20 L{x+90},-20 L{x-160},900 L{x-330},900Z" fill="#D8F0B0" opacity=".10" style="mix-blend-mode:screen"/>' for x in (760,1260))
    return xong(s,.16,.7)
def rung_dem():
    s=troi('#0A1422','#1E3440','r2')+el(1380,160,54,54,'#C8D8CC',0,'opacity=".8"')
    for x,w in((360,60),(640,40),(900,30),(1180,52),(1480,44),(1650,64)): s+=cay_rung(x,w,920,'#101E26',reu=False)
    s+=suong_nen(620,.28,'#5A8AA0')+rect(0,840,W,240,'#080E0C')+lom(0,1920,840,1060,150,('#101A14','#050908','#18241C'),(14,60),(6,18),seed=23)
    for x,w in((80,210),(1840,230),(250,90),(1690,80)): s+=cay_rung(x,w,1100,'#050A08')
    s+=day_leo(9,9,'#060C08')
    return xong(s,.2,.85)
def suoi():
    d,s=rung_ngay()
    s+=p('M-20,700 C400,660 800,720 1200,680 S1700,660 1940,690 V960 C1500,1000 900,940 500,990 S100,960 -20,970Z','#5A6A52',8)
    R=random.Random(24); s+=''.join(ln(f'M{(x:=R.randint(0,1860))},{R.randint(710,950)} q40,-14 90,0',c=R.choice(('#C8D8C0','#8AA088')),w=R.choice((4,6))) for _ in range(90))
    for x,y,r in((160,940,120),(520,720,70),(1430,950,140),(1780,740,90)): s+=el(x,y,r,r*.55,'#3A423A',9)+el(x-r*.25,y-r*.2,r*.4,r*.16,'#6A746A',0)
    return d,s
def lan_():
    """lán lá giữa rừng đêm (mái lá trên, cọc hai bên, sàn lá)"""
    d,s=rung_dem()
    R=random.Random(25)
    s+=p('M180,250 L960,40 L1740,250 L1700,310 L960,130 L220,310Z','#26381C',9)
    s+=''.join(p(f'M{(x:=R.randint(200,1700))},{(y:=int(70+abs(x-960)*.26)+R.randint(0,40))} q30,20 {R.randint(-20,30)},{R.randint(70,120)} q-30,-30 {-R.randint(30,60)},{-R.randint(40,90)}Z',R.choice(('#2E4422','#1C2C14','#3A522A')),3) for _ in range(90))
    for x in (250,1670): s+=p(f'M{x-22},250 h44 v700 h-44Z','#33261A',8)
    s+=rect(0,880,W,200,'#1C2412')+lom(0,1920,880,1060,220,('#2A3A1C','#3A4A22','#14200E'),(14,46),(5,12),seed=26)
    return d,s
def lan_cu():
    d,s=rung_ngay()
    s+=p('M620,330 L1260,200 L1650,520 L1600,590 L1250,310 L640,420Z','#4A3E24',9)
    for x0,x1,y1 in((720,700,900),(1260,1290,900),(1560,1720,860)): s+=ln(f'M{x0},380 L{x1},{y1}',w=56)+ln(f'M{x0},380 L{x1},{y1}',c='#5A4830',w=40)
    s+=day_leo(27,14,'#24401E')+lom(560,1800,840,960,90,('#3A5226','#22361A'),(14,40),(8,20),seed=27)
    return d,s+rect(0,0,W,H,'#102018','opacity=".22"')
def khe_tram():
    s=troi('#4A6A72','#B8C8A8','k1')+nui(420,'#3A5A54',12,300)+nui(560,'#2A443C',13,220)+suong_nen(430,.6)+suong_nen(600,.5,seed=9)
    s+=rect(0,760,W,320,'#26301E')+lom(0,1920,770,1060,120,('#32402A','#1A2414'),(20,70),(8,22),seed=28)
    for x,w in((70,150),(1860,170),(230,60)): s+=cay_rung(x,w)
    return xong(s,.16,.65)
def cay_gio():
    """gốc cây gió còn đứng: nơi cúng tạ"""
    d,s=rung_ngay()
    s+=p('M780,900 C850,760 870,420 850,-20 H1110 C1090,420 1110,760 1190,900Z','#5A4A36',10)+''.join(ln(f'M{x},{y} q16,90 -6,180',c='#33261A',w=9) for x,y in((890,60),(1000,200),(940,430),(1060,520),(880,620)))
    return d,s
def nui_trang():
    s=troi('#0C1428','#33445C','n1')+el(960,300,330,330,'#7A9AC0',0,'opacity=".35" filter="url(#r_mo30)"')+el(960,300,170,170,'#F4F4DC',0)+el(905,260,36,30,'#D8DCC4',0)+el(1020,350,26,20,'#D8DCC4',0)
    s+=nui(760,'#0E1826',31,320)+nui(880,'#080E16',32,220)+suong_nen(800,.3,'#6A8AB0')+bui(120,1100,700,33,'#03060A',5)+bui(1820,1100,640,34,'#03060A',5)
    return xong(s,.16,.7)
def nui_ngay():
    s=troi('#8AA0B0','#D8D8C0','n2')+nui(520,'#4A6660',35,340)+nui(660,'#314C44',36,240)+suong_nen(500,.65)+suong_nen(700,.55,seed=11)
    s+=rect(0,820,W,260,'#3A3A28')+p('M760,1080 L920,740 H980 L1200,1080Z','#7A6644',6)+bui(150,1060,620,37,'#24381E',7)+bui(1790,1060,600,38,'#24381E',7)
    return xong(s,.14,.55)
# ----- ÔNG TƯ -----
def nha_tu():
    """nhà sàn ông Tư: tối, rễ khô, sừng thú"""
    s=vach('#17100A',71,840,('#1C140C','#22180E','#140E08'))+rect(0,840,W,240,'#2A1E12')+''.join(ln(f'M0,{y} H1920',c='#140D07',w=7) for y in range(880,1080,48))
    R=random.Random(39)
    for x in (170,300,430,1500,1640):
        s+=ln(f'M{x},0 V{(y:=R.randint(130,240))}',c='#6A5030',w=6)+''.join(ln(f'M{x},{y} q{R.randint(-50,50)},{R.randint(40,90)} {R.randint(-70,70)},{R.randint(120,220)}',c=R.choice(('#7A6444','#5A4830','#8A7250')),w=R.randint(5,11)) for _ in range(9))
    for x in (720,1200):
        s+=el(x,240,46,56,'#B8A888',8)+''.join(ln(f'M{x+sx*24},200 q{sx*120},-10 {sx*130},-120 M{x+sx*96},150 q{sx*50},0 {sx*60},-30',c='#A89878',w=14) for sx in(-1,1))+el(x-16,236,10,13,'#140C06',0)+el(x+16,236,10,13,'#140C06',0)
    s+=p('M1540,420 h240 v330 h-240Z','#101C20',10)+cay_rung(1610,26,748,'#04090A',reu=False)+cay_rung(1720,18,748,'#04090A',reu=False)
    s+=lop('tu',560,760,900,'#C0601A',.42)+rect(0,0,W,H,'#040206','opacity=".2"')
    return xong(s,.22,.9)
def nha_tu_sang():
    d,s=nha_tu(); return d,s+rect(0,0,W,H,'#A8B8B0','opacity=".18" style="mix-blend-mode:screen"')
def vach_toi():
    """vách tối trơn để hắt bóng"""
    s=vach('#3A2A18',81,940,('#4A361E','#523C22','#42301A'))+dat(940,9)+lop('vt',960,600,1000,'#E0801E',.45)+rect(0,0,W,H,'#08040A','opacity=".15"')
    return xong(s,.18,.85)
def trang_lo():
    """nhìn lên mái tranh thủng, thấy trời sao"""
    R=random.Random(41); s=rect(0,0,W,H,'#2A2010')
    s+=''.join(ln(f'M{(x:=R.randint(-60,1980))},{(y:=R.randint(-60,1100))} l{R.randint(-60,60)},{R.randint(70,160)}',c=R.choice(('#4A3A18','#6A5424','#1C1408','#33280F')),w=R.choice((6,9,12))) for _ in range(700))
    for y in (170,860): s+=ln(f'M-20,{y} L1940,{y+60}',c='#140C06',w=36)
    s+=p('M780,380 L900,330 L960,400 L1100,350 L1150,470 L1210,520 L1100,600 L1130,700 L990,660 L900,720 L860,620 L760,600 L830,500Z','#101C38',9)
    s+=''.join(el(R.randint(850,1100),R.randint(410,620),3,3,'#C8D8F0',0) for _ in range(12))+el(1010,480,9,9,'#FFFFFF',0)+el(1010,480,30,30,'#A8C8FF',0,'opacity=".5" filter="url(#r_mo9)"')
    s+=rect(0,0,W,H,'#040308','opacity=".25"')+lop('tl',200,1000,900,'#A85A18',.4)
    return xong(s,.2,.85)
def toi(): return xong(rect(0,0,W,H,'#030203'),.12,.2)
def toi_do(): return xong(rect(0,0,W,H,'#0C0402')+lop('td',960,600,900,'#8A2410',.45),.2,.8)
def mo_vang():   # trong đầu / trong mơ giàu sang
    s=troi('#7A4A14','#E8B848','mv')+el(960,420,700,500,'#FFE8A0',0,'opacity=".35" filter="url(#r_mo30)"')+rect(0,860,W,220,'#6A3A12')
    return xong(s,.14,.6)

N=dict(lang=lang,ruong=ruong,bui_tre=bui_tre,bep=bep,nha=nha,nha_ngay=nha_ngay,cua_lip=cua_lip,giuong=giuong,san_dem=san_dem,san_toi=san_toi,san_ram=san_ram,san_ngay=san_ngay,san_chieu=san_chieu,
       lang_dem=lang_dem,cong_lang=cong_lang,cho=cho,gieng=gieng,nha_dac=nha_dac,chum_gao=chum_gao,chuong=chuong,hang_rao=hang_rao,hang_rao_ngay=hang_rao_ngay,
       rung_ngay=rung_ngay,rung_dem=rung_dem,suoi=suoi,lan=lan_,lan_cu=lan_cu,khe_tram=khe_tram,cay_gio=cay_gio,nui_trang=nui_trang,nui_ngay=nui_ngay,
       nha_tu=nha_tu,nha_tu_sang=nha_tu_sang,vach_toi=vach_toi,trang_lo=trang_lo,toi=toi,toi_do=toi_do,mo_vang=mo_vang)
