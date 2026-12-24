"""Nền riêng của tập (kiểu rợn). Chạy: tm.py nen <đoạn>"""
from nen import *
import ron,random

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
# ---------- trời, đất, cây ----------
TROI=dict(ngay=('#5C6F74','#9A9C88','#C7AF82'),som=('#3C505C','#728690','#AEB6AC'),chieu=('#2E2436','#7E3C30','#C67A42'),rang=('#242A48','#7A4A62','#E09270'),xam=('#454E52','#6E7470','#98968A'))
def troi(k,xm=1560,ym=240,r=74):
    a,b,c=TROI[k]
    return (f'<linearGradient id="t_{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".45" stop-color="{b}"/><stop offset=".72" stop-color="{c}"/></linearGradient>'
        f'<rect width="1920" height="1080" fill="url(#t_{k})"/>'+''.join(f'<circle cx="{xm}" cy="{ym}" r="{q}" fill="#FFF3D0" opacity="{o}"/>' for q,o in((r*3,.07),(r*1.8,.12),(r,.8))))
def dat_do(y=700,mau='#5A2E1E',mon='#7A4630',duong=True):
    s=f'<path d="M0,{y} Q480,{y-36} 960,{y+4} Q1440,{y+40} 1920,{y-14} L1920,1080 L0,1080Z" fill="{mau}"/>'
    if duong: s+=ron._mo(f'M760,{y+20} Q960,{y+80} 800,1080 L1240,1080 Q1100,{y+100} 1010,{y+18}Z',mon,.6,9)
    return s
def rung(y,n,l,mau,day=10,seed=3,cap=4):
    R=random.Random(seed)
    return ''.join(ron.cay(R.randint(0,W),y+R.randint(-14,14),l*R.uniform(.7,1.2),-90+R.uniform(-9,9),day*R.uniform(.7,1.2),seed*31+i,mau,cap) for i in range(n))
def doi(y,mau,seed):
    R=random.Random(seed); pts=f'M0,{y}'
    for x in range(160,2100,160): pts+=f' L{x},{y+R.randint(-60,30)}'
    return f'<path d="{pts} L1920,1080 L0,1080Z" fill="{mau}"/>'
def nha(x,y,s,toi=0):
    """nhà sàn dài đặt chân nhà tại (x,y)"""
    g=f'<g transform="translate({x},{y}) scale({s}) translate(-545,-840)">'+'<rect x="-20" y="520" width="1120" height="320" fill="#140C09"/>'+ron.nha_san()+'</g>'
    return g
def phu_mau(c,o): return rect(0,0,W,H,c,f'opacity="{o}"')

# ---------- ĐÊM ----------
def thang(): return xong(ron.canh_cau_thang(),.16)
def thang_toi():
    """chính cái sân chân thang, nhoè và tối: nền cho cận tượng, cận mặt ma"""
    s=f'<g filter="url(#r_mo9)"><g transform="translate(960,540) scale(2.1) translate(-1240,-760)">{ron.canh_cau_thang()}</g></g>'
    return xong(s+rect(0,0,W,H,'#03060A','opacity=".55"'),.16)
def vach_nua(mau,khe,seed=3):
    R=random.Random(seed); s=rect(0,0,W,H,'#07060A'); x=0
    while x<W:
        w=R.randint(54,82); s+=p(f'M{x},-10 L{x+w},-10 L{x+w},860 L{x},860Z',R.choice(mau),6)+ln(f'M{x+w*.4:.0f},{R.randint(40,300)} l{R.randint(-6,6)},{R.randint(120,420)}',c='#0B0807',w=4)
        if R.random()<.22: s+=rect(x+w-3,R.randint(80,300),7,R.randint(180,480),khe,'opacity=".85"')
        x+=w+3
    s+=p('M-10,300 H1930 V340 H-10Z','#1B120C',7)+p('M-10,850 H1930 V1090 H-10Z','#1A120E',8)
    return s+''.join(ln(f'M-10,{y} H1930',c='#0A0705',w=5) for y in(930,1010))
def vach(): return xong(vach_nua(('#221A17','#1C1614','#261C18'),'#6E93A8')+rect(0,0,W,H,'#0A1428','opacity=".28"'),.16)
def than_bep(x=1380,y=930,lua_=True):
    s=el(x,y,170,40,'#120C0A',7)+''.join(ln(f'M{x+a},{y+b} l{c},{d}',c='#3A2416',w=22) for a,b,c,d in((-130,6,150,-22),(120,10,-140,-26),(-20,26,40,-52)))
    if lua_: s+=''.join(el(x+a,y-2+b,9,6,'#FF9A3C',0) for a,b in((-30,0),(12,8),(44,-6),(-4,-12)))
    return s
def bepron():
    s=vach_nua(('#241A15','#1E1613','#2A1E17'),'#4F6E80',8)+lop('lb',1380,900,760,'#C85A1E',.55)+than_bep()
    return xong(s,.16)
def nha_toi():
    s=vach_nua(('#1C1715','#171412','#201A17'),'#5E86A0',21)+rect(0,0,W,H,'#081020','opacity=".3"')+than_bep(lua_=False)
    s+=lop('lt',260,300,900,'#7FA8C0',.16)
    return xong(s,.18,.7)
def che(x,y,s=1.0):
    """ché rượu cần"""
    return (f'<g transform="translate({x},{y}) scale({s})">'+el(0,4,86,16,'#000',0,'opacity=".4"')+p('M-46,-196 C-112,-150 -112,-60 -64,0 L64,0 C112,-60 112,-150 46,-196 L52,-220 L-52,-220Z','#3E2618',8)
            +el(0,-220,52,12,'#1C100A',6)+ln('M-86,-120 Q0,-96 86,-120 M-92,-84 Q0,-58 92,-84',c='#6E4428',w=8)+ln('M8,-220 Q40,-330 96,-352 M-6,-220 Q-22,-300 -70,-322',c='#B89A5A',w=7)+'</g>')
def bep_ong():
    s=vach_nua(('#2A1F18','#221914','#30231A'),'#4F6E80',33)+lop('lo',520,880,720,'#D0641E',.55)+than_bep(520,930)+che(1560,900,1.25)+che(1740,880,.9)
    return xong(s,.15)
def cua():
    """trong nhà nhìn ra cửa liếp đóng, có then gỗ; trăng lọt qua khe"""
    s=vach_nua(('#1E1815','#191412','#231B17'),'#86B0C8',55)+rect(0,0,W,H,'#081022','opacity=".22"')
    s+=p('M560,120 H1360 V850 H560Z','#2E2118',14)+''.join(rect(600+i*84,128,9,716,'#9CC4DA','opacity=".5"') for i in range(9))
    s+=''.join(ln(f'M572,{y} H1348',c='#140C08',w=20) for y in(240,520,760))
    return xong(s+lop('lc',960,480,760,'#6E96B4',.18),.18,.7)
def mo_trong():
    s=ron.canh_nha_mo()
    s+=ln('M1090,990 Q900,1030 640,1085 M1170,1000 Q990,1052 790,1095',c='#0C0706',w=26)+ln('M1090,990 Q900,1030 640,1085',c='#4A3326',w=8)
    s+=el(1150,1000,150,26,'#000',0,'opacity=".5"')+p('M1036,820 L1042,996 Q1150,1022 1258,996 L1264,820Z','#4C4034',8)+el(1150,820,114,24,'#6B5A46',8)+el(1150,820,70,13,'none',3)+ln('M1086,850 l-4,120 M1200,848 l6,118',c='#2A201A',w=5)
    return xong(s,.16)
def mo_dem(): return xong(ron.canh_nha_mo(),.16)
def mo_gan():
    """sát trước nhà mồ ban đêm, đất trống để đặt cơm"""
    s=ron._troi(330,190,70)+rung(690,9,100,'#0D1822',10,5)+ron.suong(670,.3,4)+dat_do(690,'#1E1614','#4A3328',False)
    s+=ron.nha_mo(1330,780,1.35)+ron._la_kho(760,300,15)+ron.suong(800,.2,8)+ron.cay(40,1100,300,-76,66,77,'#030406',5)
    return xong(s,.17)
def le_hoi():
    s=ron._troi(330,170,100)+rung(690,10,110,'#0D1420',11,9)+dat_do(720,'#3A1E14','#6A3A24',False)
    s+=ron.nha_mo(1480,770,1.0)+ron.nha_mo(300,740,.55)+lop('lh',960,860,820,'#FF7A1E',.6)+che(150,1000,1.0)+che(300,1030,.8)+che(1780,1010,1.0)
    return xong(s,.13,.5)
def nga_ba():
    s=ron._troi(1500,170,66)+rung(640,14,130,'#0A141E',12,12)+ron.suong(640,.26,5)+dat_do(650,'#1A1614','#2E241E',False)
    # suối cạn và hai lối mòn chập làm một
    s+=ron._mo('M-20,800 Q500,760 900,840 Q1400,930 1940,860 L1940,960 Q1400,1030 880,930 Q500,850 -20,900Z','#33424A',.9,3)
    s+=ron._mo('M860,660 Q900,760 700,1080 L1180,1080 Q1000,780 930,660Z','#3E2E24',.75,9)+ron._mo('M930,670 Q1200,720 1940,740 L1940,790 Q1220,770 930,700Z','#3E2E24',.6,9)
    R=random.Random(4)
    s+=''.join(el(R.randint(0,1900),R.randint(800,940),R.randint(16,52),R.randint(9,22),R.choice(('#39444A','#2A3238','#46504F')),4) for _ in range(60))+ron._la_kho(960,120,4)
    return xong(s,.17)
def rung_dem():
    s=ron._troi(1340,200,80)+rung(700,16,150,'#0E1A26',13,23)+ron.suong(690,.3,6)+rung(800,7,230,'#070C13',26,29)+dat_do(800,'#160F0D','#35251B')+ron._la_kho(820,420,6)
    s+=ron.cay(60,1120,360,-80,96,81,'#020305',5)+ron.cay(1880,1120,340,-101,88,83,'#020305',5)
    return xong(s,.18,.7)
def gam():
    """gầm sàn tối: cột, ván sàn phía trên, đất xám"""
    s=rect(0,0,W,H,'#08070A')+dat_do(760,'#201815','#33261E',False)
    s+=''.join(p(f'M{x},150 L{x+52},150 L{x+46},{880+(i%2)*40} L{x+6},{880+(i%2)*40}Z','#1E1510',7) for i,x in enumerate((110,460,820,1180,1560,1830)))
    s+=p('M-20,-20 H1940 V170 H-20Z','#2A1D15',9)+''.join(ln(f'M-20,{y} H1940',c='#0C0705',w=6) for y in(40,104))+''.join(rect(x,44,180,6,'#C8702A','opacity=".35"') for x in(240,900,1500))
    s+=lop('lg',1750,760,700,'#6E96B4',.3)+lop('lg2',880,620,820,'#8A7460',.3)+ron._la_kho(820,90,31)
    return xong(s,.2,.8)
def toi(): return xong(rect(0,0,W,H,'#020203'),.12,.2)

# ---------- NGÀY ----------
def lang():
    s=troi('ngay')+doi(560,'#4E5240',3)+doi(610,'#3E4130',8)+rung(640,26,70,'#2E2A20',6,41)+dat_do(650,'#6E3824','#93583A')
    s+=nha(420,760,.62)+nha(1480,724,.45)+nha(1050,690,.26)
    s+=''.join(khoi(x,y,k,.3) for x,y,k in((430,420,.8),(1500,500,.6),(1052,590,.35)))+ron.cay(1810,920,190,-97,30,55,'#241812',5)+ron.cay(90,1000,230,-82,38,57,'#241812',5)
    return xong(s+phu_mau('#3A2414',.12),.14,.6)
def san(k='ngay',phu_=('#3A2414',.14)):
    s=troi(k,1600,220,64)+doi(600,'#46452F',5)+rung(680,16,80,'#33271C',8,61)+dat_do(690,'#6A3522','#8E5236',False)
    s+='<rect x="-20" y="520" width="1120" height="330" fill="#1A100C"/>'+ron.nha_san()+ron.thang_go()+ron._la_kho(800,160,13)+ron.cay(1850,1000,200,-104,40,63,'#22160F',5)
    return xong(s+phu_mau(*phu_),.14,.6)
def san_som(): return san('som',('#20303A',.2))
def san_chieu(): return san('chieu',('#2A1018',.18))
def rang():
    s=troi('rang',1380,560,110)+doi(640,'#2E2438',7)+rung(700,14,90,'#171020',9,71)+dat_do(720,'#3A1E20','#5A3030',False)+nha(360,780,.6)
    s+=''.join(p(f'M{x},{840} L{x},{700} L{x+22},{674} L{x+44},{700} L{x+44},840Z','#24140F',6) for x in range(900,1960,96))+ln('M880,740 H1920 M880,800 H1920',c='#24140F',w=18)
    return xong(s,.14,.6)
def trong_ngay(mau=('#5A3E2A','#4C3424','#64462F'),khe='#F0D8A0',seed=12,anh=.34,do_toi=.12):
    s=vach_nua(mau,khe,seed)+lop('ln'+str(seed),1500,200,1200,'#FFD590',anh)
    return xong(s+phu_mau('#1A0E08',do_toi),.14,.6)
def nha_ngay(): return trong_ngay()
def bepam():
    s=vach_nua(('#8A5A34','#7A4E2E','#96663C'),'#FFD590',12)+lop('l',1340,800,1100,'#FFB24A',.6)+lua(1420,930,1.3)
    return xong(s,.13,.5)
def suoi():
    s=troi('ngay',1500,200,60)+doi(520,'#44502F',9)+rung(600,18,90,'#2C2A1C',9,91)+dat_do(600,'#5E3A26','#7A4E32',False)
    s+='<path d="M0,740 Q500,690 960,760 Q1440,830 1920,760 L1920,960 Q1440,1030 960,950 Q500,880 0,940Z" fill="#4E7480"/>'
    R=random.Random(8)
    s+=''.join(ln(f'M{R.randint(0,1800)},{R.randint(770,930)} q30,-6 70,0',c='#C8E0DA',w=4) for _ in range(46))
    s+=''.join(el(R.randint(0,1920),R.choice((R.randint(690,730),R.randint(960,1040))),R.randint(26,90),R.randint(16,40),R.choice(('#6E6A60','#57544C','#827C70')),6) for _ in range(34))
    s+=ron.cay(120,720,200,-78,36,93,'#20160F',5)
    return xong(s+phu_mau('#22301C',.14),.14,.6)
def duong(k='chieu',mau='#5A2A1A',phu_=('#2A1018',.14)):
    s=troi(k,960,520,90)+doi(580,'#3A2A26',11)+rung(660,22,110,'#2A1812',9,101)+dat_do(670,mau,'#9A5A38')+rung(760,6,230,'#160C08',28,103)
    s+=ron._la_kho(720,300,19)
    return xong(s+phu_mau(*phu_),.15,.65)
def duong_chieu(): return duong()
def duong_ngay(): return duong('ngay','#6E3824',('#3A2414',.12))
def goc_cay():
    s=troi('xam',300,200,50)+rung(620,20,90,'#3A342A',8,111)+dat_do(660,'#5A3624','#70462E',False)
    s+=p('M1180,-20 C1220,300 1200,620 1080,830 C1150,826 1200,800 1240,770 C1236,840 1200,890 1140,930 C1300,914 1340,870 1390,820 C1420,890 1480,920 1600,940 C1520,860 1500,760 1500,600 C1490,380 1520,160 1560,-20Z','#2C1E14',10)
    s+=ln('M1300,40 q-30,300 -10,620 M1420,0 q30,260 -10,700',c='#140C08',w=9)+ron.cay(1490,300,240,-30,60,113,'#2C1E14',5)+ron.cay(1200,220,220,-156,52,115,'#2C1E14',5)+ron._la_kho(720,360,23)
    return xong(s+phu_mau('#1C160C',.18),.15,.65)
def mo_cu():
    s=troi('xam',400,190,44)+rung(600,24,120,'#2E2C24',8,121)+dat_do(640,'#3E2C1E','#52402C',False)
    s+=f'<g opacity=".9">{ron.nha_mo(430,700,.55)}{ron.nha_mo(1620,690,.4)}</g>'
    s+=''.join(ron.tuong(x,y,k,tay=t,flip=f) for x,y,k,t,f in((110,760,.42,'che',False),(330,720,.3,'bat',True),(700,700,.26,'che',False),(1280,712,.3,'ha',True),(1540,780,.46,'che',True),(1830,740,.36,'bat',False)))
    R=random.Random(5)
    s+=''.join(ln(f'M{(x:=R.randint(0,1920))},{(y:=R.randint(700,1070))} q{R.randint(-18,18)},-30 {R.randint(-24,24)},-{R.randint(34,66)}',c=R.choice(('#8A7A44','#6E6238','#A08C50')),w=4) for _ in range(420))
    return xong(s+ron.suong(700,.2,31,'#C8C8B4')+phu_mau('#161C14',.16),.17,.68)
def mo_ngay():
    s=troi('ngay',1650,200,50)+rung(640,18,110,'#2C2820',9,131)+dat_do(660,'#6A3824','#8A5034',False)+ron.nha_mo(960,800,1.3)
    s+=''.join(ron.tuong(x,y,k,flip=f,tay=t,moi=True) for x,y,k,f,t in((420,860,.4,False,'che'),(1500,860,.4,True,'bat'),(1700,800,.3,True,'che')))+che(560,900,.7)+che(1370,900,.7)+ron._la_kho(800,200,37)
    return xong(s+phu_mau('#2A1C10',.14),.14,.6)
def le_sang():
    s=troi('som',1500,330,60)+doi(600,'#3C4438',13)+rung(660,16,90,'#242018',8,141)+dat_do(670,'#4E2C1E','#6E4430')
    s+=ron.nha_mo(1500,760,.95)+che(1180,880,.8)+che(1290,910,.65)+than_bep(820,900,False)+ron._la_kho(800,240,41)
    return xong(s+ron.suong(720,.34,43,'#C8D0CC')+phu_mau('#18242C',.16),.15,.65)
def rao():
    """hàng rào đầu làng, sáng sớm"""
    s=troi('som',300,300,52)+doi(600,'#34402E',15)+rung(660,14,100,'#22180F',9,151)+dat_do(680,'#5A2E20','#7A4632')+nha(1500,740,.5)
    s+=''.join(p(f'M{x},880 L{x},700 L{x+18},672 L{x+36},700 L{x+36},880Z','#2A180F',6) for x in range(-10,620,84))+ln('M-20,742 H640 M-20,824 H640',c='#2A180F',w=16)
    return xong(s+ron.suong(760,.26,47,'#C8D0CC')+phu_mau('#1C2430',.18),.15,.65)
def choi_nha(x,y,s=1.0):
    g=el(0,0,330,40,'#000',0,'opacity=".35"')+''.join(p(f'M{a},-160 L{a+34},-160 L{a+40},0 L{a+4},0Z','#241610',6) for a in(-230,-20,200))
    g+=p('M-270,-170 H270 V-140 H-270Z','#3A281A',7)+p('M-240,-360 L250,-340 L236,-170 L-232,-170Z','#33261C',8)+''.join(ln(f'M{a},-354 L{a+6},-174',c='#140C08',w=5) for a in range(-216,240,34))
    g+=p('M-60,-316 L80,-312 L80,-172 L-60,-172Z','#060404',7)+p('M-330,-330 L-40,-500 L340,-300 L290,-308 L262,-274 L206,-312 L-20,-420 L-220,-318 L-270,-300Z','#4A3A22',9)+''.join(ln(f'M{a},{-340-int((300-abs(a+40))*.45)} l{-14},56',c='#2A200F',w=5) for a in range(-260,280,32))
    return f'<g transform="translate({x},{y}) rotate(-3) scale({s})">{g}</g>'
def choi():
    s=troi('som',1600,240,50)+doi(560,'#404A44',17)+rung(620,20,80,'#2A2A24',7,161)+dat_do(630,'#4E3A28','#66503A',False)
    R=random.Random(6)
    s+=''.join(ln(f'M{(x:=R.randint(0,1920))},{(y:=R.randint(690,1070))} l{R.randint(-10,10)},-{int(18+(y-690)*.08)}',c=R.choice(('#B09A5A','#8E7C46','#C2AE6E')),w=5) for _ in range(520))
    s+=choi_nha(1150,800,1.15)
    return xong(s+ron.suong(700,.4,51,'#C8D4D2')+phu_mau('#142430',.2),.17,.65)
def choi_trong():
    s=vach_nua(('#3A342C','#302B25','#443C32'),'#C8DCE0',61)+lop('lct',300,200,1100,'#A8C4D0',.3)+than_bep(1420,940,False)
    s+=ln('M1330,930 q40,-6 70,8 M1440,948 q30,-10 60,-2',c='#B8B8B0',w=9)
    return xong(s+phu_mau('#0C1820',.22),.18,.7)
NEN_NGAY_TAP=('lang','san','san_som','san_chieu','nha_ngay','suoi','duong_chieu','duong_ngay','goc_cay','mo_cu','mo_ngay','le_sang','rao','choi','rang')
N={f.__name__:f for f in(thang,thang_toi,vach,bepron,nha_toi,bep_ong,cua,mo_trong,mo_dem,mo_gan,le_hoi,nga_ba,rung_dem,gam,toi,
   lang,san,san_som,san_chieu,rang,nha_ngay,bepam,suoi,duong_chieu,duong_ngay,goc_cay,mo_cu,mo_ngay,le_sang,rao,choi,choi_trong)}
