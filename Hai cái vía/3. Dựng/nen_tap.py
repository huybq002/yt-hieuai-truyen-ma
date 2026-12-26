"""Nền riêng của tập. Chạy: tm.py nen <đoạn>. Nhà sàn người Thái vẽ theo mô tả chung (sàn gỗ, vách nan, bếp giữa nhà, giàn gác bếp); chi tiết còn cần đối chiếu ảnh thật."""
from nen import *
import ron,random

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def vach_nua(mau,khe,seed=3):
    R=random.Random(seed); s=rect(0,0,W,H,'#07060A'); x=0
    while x<W:
        w=R.randint(54,82); s+=p(f'M{x},-10 L{x+w},-10 L{x+w},860 L{x},860Z',R.choice(mau),6)+ln(f'M{x+w*.4:.0f},{R.randint(40,300)} l{R.randint(-6,6)},{R.randint(120,420)}',c='#0B0807',w=4)
        if R.random()<.22: s+=rect(x+w-3,R.randint(80,300),7,R.randint(180,480),khe,'opacity=".85"')
        x+=w+3
    s+=p('M-10,300 H1930 V340 H-10Z','#1B120C',7)+p('M-10,850 H1930 V1090 H-10Z','#1A120E',8)
    return s+''.join(ln(f'M-10,{y} H1930',c='#0A0705',w=5) for y in(930,1010))
def than_bep(x=1380,y=930,lua_=True):
    s=el(x,y,170,40,'#120C0A',7)+''.join(ln(f'M{x+a},{y+b} l{c},{d}',c='#3A2416',w=22) for a,b,c,d in((-130,6,150,-22),(120,10,-140,-26),(-20,26,40,-52)))
    if lua_: s+=''.join(el(x+a,y-2+b,9,6,'#FF9A3C',0) for a,b in((-30,0),(12,8),(44,-6),(-4,-12)))
    return s
def cua():
    """trong nhà nhìn ra cửa liếp đóng, có then gỗ; trăng lọt qua khe"""
    s=vach_nua(('#1E1815','#191412','#231B17'),'#86B0C8',55)+rect(0,0,W,H,'#081022','opacity=".22"')
    s+=p('M560,120 H1360 V850 H560Z','#2E2118',14)+''.join(rect(600+i*84,128,9,716,'#9CC4DA','opacity=".5"') for i in range(9))
    s+=''.join(ln(f'M572,{y} H1348',c='#140C08',w=20) for y in(240,520,760))
    return xong(s+lop('lc',960,480,760,'#6E96B4',.18),.18,.7)
def toi(): return xong(rect(0,0,W,H,'#020203'),.12,.2)
def san_go(y=800,mau=('#33241A','#2B1E16','#3A2A1E')):
    """sàn gỗ ván, chụm về xa"""
    R=random.Random(4); s=rect(0,y,W,H-y,'#1C130E'); x=-900
    while x<2900:
        w=R.randint(150,210); a,b=960+(x-960)*.55,960+(x+w-960)*.55
        s+=p(f'M{a:.0f},{y} L{b:.0f},{y} L{x+w},1090 L{x},1090Z',R.choice(mau),5); x+=w
    return s+''.join(ln(f'M{(q:=R.randint(0,1900))},{(z:=R.randint(y+30,1060))} l{R.randint(40,120)},{R.randint(-3,3)}',c='#160E0A',w=4) for _ in range(26))
def bep_vuong(x,y,s=1.0):
    """khuôn bếp vuông đắp đất giữa sàn, ba hòn đá đầu rau, than hồng"""
    g=p('M-250,-20 L250,-20 L300,70 L-300,70Z','#2A1C14',9)+p('M-206,-4 L206,-4 L240,50 L-240,50Z','#4A4038',6)
    g+=''.join(ln(f'M{a},{b} l{c},{d}',c='#1C120C',w=24) for a,b,c,d in((-150,36,140,-20),(140,38,-130,-24),(-10,44,14,-44)))
    g+=''.join(el(a,b,r,r*.6,'#FF8A34',0)+el(a,b-1,r*.5,r*.3,'#FFD27A',0) for a,b,r in((-44,8,15),(-8,0,18),(30,10,16),(58,4,10),(6,20,13),(-70,18,9)))
    g+=''.join(p(f'M{a-34},{b} C{a-38},{b-46} {a-10},{b-62} {a+6},{b-58} C{a+34},{b-52} {a+38},{b-10} {a+32},{b}Z','#3E3A38',8) for a,b in((-120,14),(118,12)))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def gac_bep(x,y,s=1.0):
    """giàn gác bếp treo bằng dây, ám khói"""
    g=ln('M-230,-400 L-210,0 M230,-400 L210,0',c='#0E0907',w=9)+p('M-270,-8 H270 V20 H-270Z','#1C120C',7)+''.join(p(f'M{a},-8 q{w//2},-{h} {w},0Z',c,6) for a,w,h,c in((-220,90,70,'#2A1C12'),(-100,120,96,'#33241A'),(50,80,64,'#241812'),(150,80,84,'#2E2016')))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def cua_nho(x,y,s=1.0):
    """cửa liếp đóng, trăng lọt khe; cao 620"""
    g=p('M-190,-630 H190 V0 H-190Z','#1A110C',12)+p('M-160,-600 H160 V0 H-160Z','#30231A',8)+''.join(rect(-132+i*52,-590,8,584,'#A8CCDC','opacity=".62"') for i in range(6))+''.join(ln(f'M-156,{q} H156',c='#140C08',w=15) for q in(-500,-300,-90))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def nhabep():
    """trong nhà sàn, bếp than bên trái giữa sàn: chỗ người đàn bà ngồi chải tóc"""
    s=vach_nua(('#2A1E17','#221813','#30231A'),'#5E86A0',8)+san_go(800)+gac_bep(520,330,1.05)+lop('lb1',560,880,900,'#D8641E',.62)+bep_vuong(560,900,.95)
    return xong(s,.15,.6)
def haiben():
    """cửa liếp bên trái, bếp than bên phải"""
    s=vach_nua(('#241A15','#1E1613','#2A1E17'),'#4F6E80',31)+san_go(790)+cua_nho(360,800,1.0)+gac_bep(1500,300,.8)+lop('lc1',360,480,560,'#7FA8C4',.3)+lop('lb2',1660,900,760,'#D8641E',.55)+bep_vuong(1690,905,.6)
    s+='<path d="M210,800 L510,800 L760,1080 L60,1080Z" fill="#8FB8D0" opacity=".10" filter="url(#r_mo9)"/>'
    return xong(s,.16,.6)
def ngoai():
    """đứng dưới sân nhìn lên cửa nhà sàn đóng kín: chòi thang gỗ, sương, trăng"""
    s=ron._troi(1630,190,74)+ron.suong(620,.3,9)
    s+=p('M-20,190 L1500,190 L1500,650 L-20,650Z','#241C17',9)+''.join(ln(f'M{a},196 V646',c='#0F0B09',w=6) for a in range(20,1490,46))
    s+=p('M-40,-20 L1360,-20 L1660,230 L1600,214 L1560,250 L1500,206 L1430,240 L1360,200 L-40,214Z','#17110F',10)+''.join(ln(f'M{a},-10 L{a*1.1:.0f},206',c='#332A1C',w=5) for a in range(20,1300,40))
    s+=p('M-20,646 H1540 V706 H-20Z','#3A2A1E',9)+rect(-20,706,1540,400,'#06060A')+''.join(p(f'M{x},700 h58 l-4,400 h-50Z','#1B130F',7) for x in(60,520,1420))
    s+=p('M760,246 H1160 V648 H760Z','#0E0806',10)+p('M786,268 H1134 V648 H786Z','#30231A',8)+''.join(rect(812+i*54,276,7,366,'#E07A2E','opacity=".6"') for i in range(6))+''.join(ln(f'M790,{q} H1130',c='#120A07',w=14) for q in(340,470,590))
    s+=lop('lng',960,460,460,'#D8641E',.28)
    s+=p('M790,690 L850,690 L720,1090 L640,1090Z','#4A3526',9)+p('M1070,690 L1130,690 L1280,1090 L1200,1090Z','#4A3526',9)
    for i in range(6):
        y=712+i*66; k=i*.0; a=842-i*24; b=1078+i*24; s+=p(f'M{a},{y} H{b} V{y+26+i*3} H{a}Z','#6A5038',8)+ln(f'M{a+20},{y+7} H{b-20}',c='#8A6C4C',w=4)
    return xong(s+ron.suong(1000,.3,14),.16,.7)
TROI=dict(ngay=('#5C6F74','#9A9C88','#C7AF82'),som=('#3C505C','#728690','#AEB6AC'),chieu=('#2E2436','#7E3C30','#C67A42'),rang=('#242A48','#7A4A62','#E09270'),xam=('#454E52','#6E7470','#98968A'))
def troi(k,xm=1560,ym=240,r=74):
    a,b,c=TROI[k]
    return (f'<linearGradient id="t_{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".45" stop-color="{b}"/><stop offset=".72" stop-color="{c}"/></linearGradient>'
        f'<rect width="1920" height="1080" fill="url(#t_{k})"/>'+''.join(f'<circle cx="{xm}" cy="{ym}" r="{q}" fill="#FFF3D0" opacity="{o}"/>' for q,o in((r*3,.07),(r*1.8,.12),(r,.8))))
def doi(y,mau,seed):
    R=random.Random(seed); pts=f'M0,{y}'
    for x in range(160,2100,160): pts+=f' L{x},{y+R.randint(-60,30)}'
    return f'<path d="{pts} L1920,1080 L0,1080Z" fill="{mau}"/>'
def phu_mau(c,o): return rect(0,0,W,H,c,f'opacity="{o}"')
# ---------- NGOÀI TRỜI (nhà Thái Đen: nóc mai rùa, hai đầu đốc có khau cút, hai gian hồi có lan can) ----------
def tre(x,y,l,w=22,mau='#4A5A34',vien='#1C2414',seed=1,la=True,ng=0):
    """một cây tre: gốc (x,y), cao l, có đốt và lá"""
    R=random.Random(seed); X=x+ng*l; s=ln(f'M{x},{y} Q{x+ng*l*.3:.0f},{y-l*.5:.0f} {X:.0f},{y-l}',c=vien,w=w+9)+ln(f'M{x},{y} Q{x+ng*l*.3:.0f},{y-l*.5:.0f} {X:.0f},{y-l}',c=mau,w=w)
    d=int(l/95)
    for i in range(1,d):
        u=i/d; px=x+2*u*(1-u)*ng*l*.3+u*u*ng*l; py=y-l*u; s+=ln(f'M{px-w*.62:.0f},{py:.0f} q{w*.62:.0f},7 {w*1.24:.0f},0',c=vien,w=5)
        if la and u>.35 and R.random()<.6:
            k=R.choice((-1,1)); s+=''.join(f'<path d="M0,0 Q{26*k},-9 {58*k},2 Q{26*k},9 0,0Z" fill="{mau}" stroke="{vien}" stroke-width="3" transform="translate({px:.0f},{py:.0f}) rotate({R.randint(-34,40)}) scale({R.uniform(.8,1.3):.2f})"/>' for _ in range(4))
    return s
def rang_tre(n,y,l,w,mau,vien,seed,x0=-40,x1=1960,ne=None):
    R=random.Random(seed); s=''
    for i in range(n):
        x=R.uniform(x0,x1)
        if ne and ne[0]<x<ne[1]: continue
        s+=tre(round(x),y+R.randint(-14,26),l*R.uniform(.85,1.15),w*R.uniform(.7,1.2),mau,vien,seed*50+i,ng=R.uniform(-.07,.07))
    return s
BONG_M=el(0,2,64,12,'#000',0,'opacity=".4"')
def mang(x,y,s=1.0,seed=1):
    """mầm măng to, bẹ xếp lớp"""
    g=p('M-46,0 C-52,-90 -26,-190 0,-250 C26,-190 52,-90 46,0Z','#7A5E3A',8)
    for i in range(5): g+=p(f'M{-46+i*7},{-i*44} Q{-10+i*4},{-60-i*44} {(-1)**i*6},{-112-i*32} Q{24-i*2},{-60-i*40} {46-i*7},{-i*44} Q0,{-26-i*44} {-46+i*7},{-i*44}Z',('#8A6A42','#6E5232')[i%2],6)
    return f'<g transform="translate({x},{y}) scale({s})">{BONG_M}{g}</g>'
def nha_thai(x,y,s,sang=0,thang=True):
    """nhà sàn Thái nhìn mặt dài, chân nhà (x,y), rộng 1000: cầu thang nam (trái, 7 bậc), nữ (phải, 9 bậc)"""
    g=rect(-430,-250,860,250,'#07060A','opacity=".85"')+''.join(p(f'M{a},-262 h30 l-3,262 h-24Z','#2A1C13',6) for a in(-420,-220,-15,190,392))
    g+=p('M-560,-290 H560 V-254 H-560Z','#4A3422',7)
    g+=p('M-400,-520 H400 V-290 H-400Z','#3A2A1E',7)+''.join(ln(f'M{a},-516 V-292',c='#1C120C',w=4) for a in range(-380,400,28))
    for a in(-300,-60,180): g+=rect(a,-470,110,120,'#E8923A' if sang else '#120B08',f'stroke="{K}" stroke-width="6"')+ln(f'M{a+36},-470 v120 M{a+74},-470 v120',c='#2A1A10',w=6)
    for sx in(-1,1):
        g+=ln(f'M{sx*400},-372 H{sx*556} M{sx*400},-330 H{sx*556}',c='#5A4028',w=8)+''.join(ln(f'M{sx*q},-372 V-292',c='#5A4028',w=7) for q in(430,462,494,526,554))
    g+=p('M-590,-470 C-560,-640 -430,-745 -250,-765 H250 C430,-745 560,-640 590,-470 C470,-520 380,-530 330,-530 H-330 C-380,-530 -470,-520 -590,-470Z','#3E3222',9)
    g+=''.join(ln(f'M{a},-760 L{a*1.22:.0f},-532',c='#241C12',w=5) for a in range(-240,260,36))+''.join(ln(f'M{sx*(290+i*44)},{-752+i*i*9} L{sx*(350+i*56)},{-528+i*9}',c='#241C12',w=5) for sx in(-1,1) for i in range(5))
    for sx in(-1,1): g+=ln(f'M{sx*250-34},-748 L{sx*250+40},-872 M{sx*250+34},-748 L{sx*250-40},-872',c=K,w=19)+ln(f'M{sx*250-34},-748 L{sx*250+40},-872 M{sx*250+34},-748 L{sx*250-40},-872',c='#6A4C30',w=9)+ln(f'M{sx*250+40},-872 q18,-8 12,-28 M{sx*250-40},-872 q-18,-8 -12,-28',c='#6A4C30',w=9)
    if thang:
        for sx,n in((-1,7),(1,9)):
            a=sx*476; g+=p(f'M{a-52},-290 h12 L{a-70},0 h-14Z','#5A4028',5)+p(f'M{a+40},-290 h12 L{a+84},0 h-14Z','#5A4028',5)+''.join(p(f'M{a-54-24*(i+.6)/n:.0f},{-276+276*(i+.5)/n:.0f} H{a+54+24*(i+.6)/n:.0f} v9 H{a-54-24*(i+.6)/n:.0f}Z','#80603E',4) for i in range(n))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def dat(y,a='#3A3422',b='#4C452C'): return f'<path d="M0,{y} Q480,{y-30} 960,{y+4} Q1440,{y+34} 1920,{y-10} L1920,1080 L0,1080Z" fill="{a}"/>'+ron._mo(f'M740,{y+20} Q960,{y+80} 760,1080 L1260,1080 Q1120,{y+100} 1030,{y+18}Z',b,.8,9)
def nui(y,a,b,c):
    return p(f'M-20,{y} L160,{y-190} L330,{y-120} L560,{y-330} L760,{y-170} L930,{y-250} L1180,{y-120} L1420,{y-300} L1660,{y-140} L1940,{y-240} V1100 H-20Z',a,0)+doi(y+10,b,3)+doi(y+60,c,8)
def ban():
    s=troi('som',1500,230,64)+nui(560,'#5C7078','#42544E','#35443A')+ron.suong(520,.5,3)+dat(690,'#3E3E28','#5A5636')
    s+=nha_thai(300,760,.36)+nha_thai(1620,744,.34)+nha_thai(960,700,.24,thang=False)+ron.suong(610,.6,5)+nha_thai(860,960,.5)+ron.suong(700,.42,9)
    s+=rang_tre(4,1060,720,22,'#3E4C2C','#161C10',3,-40,120)+rang_tre(4,1060,700,22,'#3E4C2C','#161C10',5,1800,1960)
    return xong(s+phu_mau('#22343C',.14),.14,.55)
def _san(k,mt,sang): return troi(k,1660,190,56)+nui(560,*mt)+dat(800)+nha_thai(960,900,1.12,sang)
def san2(): return xong(_san('ngay',('#6E7A70','#4A5640','#3A4430'),0)+phu_mau('#2A2A18',.12),.14,.55)
def san2_chieu(): return xong(_san('chieu',('#4A3440','#33283A','#241C24'),1)+phu_mau('#2A1018',.14),.14,.6)
def san2_dem():
    s=ron._troi(1660,170,64)+nui(560,'#1C2A38','#121C24','#0C141A')+dat(800,'#161812','#242618')+nha_thai(960,900,1.12,1)+phu_mau('#081426',.42)+lop('sd',960,520,620,'#D8742A',.2)+ron.suong(900,.4,6)+ron.suong(1010,.4,16)
    return xong(s,.17,.7)
def san2_rang(): return xong(_san('rang',('#3A3450','#28263C','#1A1826'),1)+phu_mau('#101A34',.3)+ron.suong(930,.4,6),.16,.65)
def ruong_dem(trang=True):
    s=(ron._troi(1500,180,60) if trang else rect(0,0,W,H,'#080D18')+''.join(el(random.Random(i).randint(0,1920),random.Random(i+99).randint(10,480),2,2,'#B8C8D8',0) for i in range(90)))
    s+=nui(520,'#142230','#0E1820','#0A1218')+rect(0,600,W,480,'#101A1C')
    R=random.Random(7)
    s+=''.join(ron._mo(f'M-20,{y} Q960,{y-24} 1940,{y+10} V{y+h} H-20Z','#2A4450',.5,3) for y,h in((640,34),(720,46),(1000,80)))
    s+=p('M-20,850 Q700,800 1940,842 V910 Q900,880 -20,940Z','#26241A',7)
    s+=''.join(ln(f'M{(x:=R.randint(0,1920))},{(y:=R.choice((R.randint(690,800),R.randint(960,1070))))} q{R.randint(-10,10)},-24 {R.randint(-16,16)},-{R.randint(34,60)}',c=R.choice(('#26382A','#1C2C22')),w=5) for _ in range(300))
    return xong(s,.17,.7)
def ruong_toi(): return ruong_dem(False)
def suoi_lu():
    s=troi('xam',400,180,40)+doi(480,'#46523A',9)+rang_tre(14,620,420,16,'#4E5C36','#1E2614',31)+dat(600,'#4A4028','#5E5234')
    s+='<path d="M0,700 Q500,660 960,700 Q1440,740 1920,690 L1920,960 Q1440,1010 960,960 Q500,920 0,970Z" fill="#7A5C3A"/>'
    R=random.Random(8); s+=''.join(ln(f'M{R.randint(-40,1800)},{R.randint(712,940)} q50,-16 120,2',c=R.choice(('#A88A5E','#C8B088','#5E4428')),w=R.choice((4,7))) for _ in range(90))
    s+=''.join(el(R.randint(0,1920),R.choice((R.randint(650,690),R.randint(985,1050))),R.randint(30,90),R.randint(18,40),R.choice(('#6E6A60','#57544C','#827C70')),6) for _ in range(28))
    return xong(s+phu_mau('#1E2A28',.16),.14,.6)
def bai():
    s=troi('ngay',1500,200,60)+nui(520,'#7A8A78','#56684A','#46563A')+dat(640,'#6A6A3A','#8A7E4C')+nha_thai(260,690,.3,thang=False)+nha_thai(1700,680,.26,thang=False)
    s+=ln('M1400,660 V200',c='#5E4A2C',w=12)+ln('M1400,200 q60,-20 90,30',c='#5E4A2C',w=8)+el(1490,240,22,30,'#C84A34',6)
    return xong(s+phu_mau('#3A2C10',.1),.13,.5)
def rung_tre():
    s='<linearGradient id="t_rt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E7470"/><stop offset=".6" stop-color="#A8B8AC"/><stop offset="1" stop-color="#7A8A74"/></linearGradient>'+rect(0,0,W,H,'url(#t_rt)')
    s+=rang_tre(26,700,900,12,'#8A9C86','#5E7060',41)+ron.suong(620,.5,3,'#D8E4DC')+rang_tre(15,780,1000,20,'#5E7448','#2A3820',43,ne=(700,1200))+dat(770,'#3E3E26','#5C5434')+ron.suong(790,.6,8,'#D8E4DC')
    s+=rang_tre(9,1080,1300,34,'#3E5230','#141C0E',47,ne=(420,1500))+ron._la_kho(820,200,6)+ron.suong(960,.5,12,'#D8E4DC')
    return xong(s+phu_mau('#1A2C2A',.18),.15,.6)
def rung_tre_dem():
    s=ron._troi(1300,150,60)+rang_tre(24,700,900,12,'#1C2E34','#101C22',41)+ron.suong(620,.32,3)+rang_tre(14,790,1000,20,'#16242A','#080E12',43,ne=(700,1200))+dat(780,'#10140F','#22261A')+ron.suong(800,.4,8)
    s+=rang_tre(9,1080,1300,36,'#0C1418','#030506',47,ne=(420,1500))+ron._la_kho(840,160,6)+ron.suong(980,.4,12)
    return xong(s,.18,.75)
def _hoc(dem):
    da=('#1E2A2E','#28363A','#141C20') if dem else ('#5A6458','#6E7A68','#444C42')
    s=(ron._troi(300,140,50) if dem else troi('xam',300,140,40))+rang_tre(12,640,800,14,'#16242A' if dem else '#5E7050','#080E12' if dem else '#2A3420',51)+ron.suong(500,.4,3)
    s+=p('M180,820 C160,560 300,330 520,250 C680,120 980,90 1180,180 C1460,210 1700,420 1760,820Z',da[0],10)
    R=random.Random(3)
    for _ in range(26):
        x=R.randint(260,1660); y=R.randint(230,780); w=R.randint(60,150); s+=p(f'M{x-w},{y} q{w*.4:.0f},{-w*.6:.0f} {w},{-w*.5:.0f} q{w*.7:.0f},{w*.2:.0f} {w*.8:.0f},{w*.6:.0f} q{-w:.0f},{w*.3:.0f} {-w*1.8:.0f},{-w*.1:.0f}Z',R.choice(da),5)
    s+=''.join(ron._mo(f'M{x},{y} q60,-30 130,-6 q-10,60 -40,40 q-40,40 -90,-34Z','#3E5A34' if not dem else '#16281E',.8,3) for x,y in((300,520),(420,330),(700,190),(1180,220),(1420,360),(1580,560),(1500,700),(250,700)))
    s+=p('M640,850 C600,620 700,420 940,400 C1190,400 1310,600 1280,850Z','#050607',12)+ron._mo('M700,850 C690,660 760,490 950,470 C1120,480 1220,640 1220,850Z','#000',.9,9)
    s+=''.join(ln(f'M{x},{y} q{q},40 {q//2},{h}',c='#2E4226' if not dem else '#101C16',w=7) for x,y,q,h in((760,430,-14,110),(840,408,10,80),(1010,402,-8,120),(1110,430,14,90),(1200,520,-10,100)))
    s+=dat(810,'#3A3A26' if not dem else '#0E120E','#565236' if not dem else '#1E2218')
    return s
def _vong(ds): return ''.join(mang(x,y,k) for x,y,k in ds)
VONG=((470,880,.8),(560,925,.95),(690,965,1.1),(1230,965,1.1),(1370,925,.95),(1470,880,.82))
def hoc():
    s=_hoc(False)+_vong(VONG)+ron.suong(980,.4,12,'#D8E4DC'); return xong(s+phu_mau('#141E20',.24),.16,.65)
def hoc_dem():
    s=_hoc(True)+''.join(tre(x,y,560*k,30*k,'#24341E','#0A100A',i+70,la=False) for i,(x,y,k) in enumerate(((420,900,.9),(530,945,1.1),(660,990,1.25),(1270,990,1.25),(1410,945,1.1),(1520,900,.9))))+ron.suong(960,.4,12); return xong(s+phu_mau('#081426',.2),.18,.7)
def hoc_trong():
    """từ trong hốc nhìn ra: miệng hốc sáng nhỏ"""
    s=rect(0,0,W,H,'#040507')+'<radialGradient id="g_ht" gradientUnits="userSpaceOnUse" cx="1180" cy="460" r="620"><stop offset="0" stop-color="#8FA8A0"/><stop offset=".35" stop-color="#3E5250"/><stop offset="1" stop-color="#0A0E10"/></radialGradient>'
    s+=p('M900,760 C860,560 940,300 1160,270 C1390,270 1480,520 1440,760Z','#A8BCB0',0)+''.join(tre(x,770,460,12,'#6E8474','#4A5E52',i+90,la=False) for i,x in enumerate((960,1040,1130,1240,1330,1400)))
    s+=f'<path fill-rule="evenodd" d="M0,0 H1920 V1080 H0Z M900,760 C860,560 940,300 1160,270 C1390,270 1480,520 1440,760 Q1170,800 900,760Z" fill="url(#g_ht)"/>'
    s+=''.join(p(f'M{x},{y} q{w//2},{-h} {w},0 q{-w//2},30 {-w},0Z','#141A1C',6) for x,y,w,h in((60,900,300,110),(380,960,260,80),(1500,930,330,120),(1300,1000,260,70),(100,300,260,90),(1560,360,280,110),(700,1020,300,60)))
    return xong(s+lop('ht2',1170,520,760,'#A8C4B8',.25),.18,.75)
def luy_tre():
    s=_hoc(False)+rang_tre(26,960,900,30,'#5E7A42','#22301A',61,330,1600)+ron.suong(990,.3,12,'#D8E4DC'); return xong(s+phu_mau('#2A3018',.14),.14,.55)
def dau_ban():
    """đầu bản đêm: hàng rào tre, cổng, đường ra rừng, sương"""
    s=ron._troi(1560,170,60)+nui(520,'#16242F','#0F1A22','#0B1319')+rang_tre(16,690,520,14,'#14222A','#080E12',71,ne=(700,1220))+ron.suong(620,.45,3)+dat(700,'#141510','#2C2A1E')
    s+=''.join(ln(f'M{x},{900} V{760+(i%3)*10}',c='#1C1610',w=16) for i,x in enumerate(list(range(20,560,60))+list(range(1370,1920,60))))+ln('M0,800 H560 M0,860 H560 M1370,800 H1920 M1370,860 H1920',c='#241C14',w=11)
    s+=ln('M600,930 V330 M1310,930 V330 M560,350 H1350',c='#06070A',w=34)+ln('M600,930 V330 M1310,930 V330 M560,350 H1350',c='#2E2418',w=20)+ron.suong(880,.4,8)
    return xong(s,.18,.7)
def ben_nuoc():
    s=troi('som',1500,180,50)+nui(500,'#6A7E80','#4C6050','#3A4C3A')+rang_tre(12,620,560,15,'#4E6040','#202A18',81,ne=(500,1400))+dat(610,'#454528','#5E5838')
    s+='<linearGradient id="g_bn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7E9A98"/><stop offset="1" stop-color="#2E4648"/></linearGradient><path d="M0,740 Q900,690 1920,744 V1080 H0Z" fill="url(#g_bn)"/>'
    s+=''.join(ln(f'M{x},{y} h{w}',c='#B8CCC8',w=4) for x,y,w in((120,800,200),(520,860,260),(1100,820,180),(1500,900,240),(820,980,300),(200,1010,220)))+p('M300,742 H1620 V772 H300Z','#5E4630',8)
    return xong(s+ron.suong(700,.35,9)+phu_mau('#1C3034',.14),.14,.55)
def nha_ngay():
    s=vach_nua(('#5A4430','#4C3828','#64503A'),'#F0DCA8',18)+san_go(800,('#6A4E34','#5C422C','#755A3E'))+gac_bep(520,330,1.05)+lop('ln',1500,260,1000,'#F0D8A0',.34)+bep_vuong(560,900,.95)
    return xong(s+phu_mau('#2A1C0C',.1),.13,.5)
def bep_am():
    s=vach_nua(('#3E2C1E','#34241A','#483424'),'#4F6E80',8)+san_go(800,('#4A3422','#3E2B1C','#543C28'))+gac_bep(520,330,1.05)+lop('la1',560,860,1300,'#F0883A',.7)+bep_vuong(560,900,.95)
    return xong(s,.13,.5)
def gam():
    """gầm sàn đêm: cột, đáy sàn, chấm than lọt qua khe"""
    s=rect(0,0,W,H,'#07080B')+dat(780,'#1A1812','#28251A')+''.join(p(f'M{x},150 L{x+56},150 L{x+50},{890+(i%2)*40} L{x+6},{890+(i%2)*40}Z','#1E1610',7) for i,x in enumerate((90,480,1380,1780)))
    s+=p('M-20,-20 H1940 V170 H-20Z','#2A1D15',9)+''.join(ln(f'M{x},-20 L{960+(x-960)*.8:.0f},168',c='#0C0705',w=7) for x in range(-200,2200,110))+''.join(ln(f'M{x},30 L{960+(x-960)*.86:.0f},150',c='#E0782E',w=5,e='opacity=".55"') for x in(735,845,955,1065))
    return xong(s+lop('lg',1750,760,800,'#6E96B4',.3)+lop('lg2',920,200,560,'#D8742A',.24)+ron.suong(900,.3,31),.2,.75)
def san_tre():
    """nhìn thẳng xuống mặt sàn tre: thanh tre dọc, khe tối"""
    s=rect(0,0,W,H,'#040506'); x=-20; R=random.Random(5)
    while x<1940:
        w=R.randint(92,112); s+=p(f'M{x},-20 h{w} v1130 h-{w}Z',R.choice(('#4A3A24','#54422A','#40321E')),7)+ln(f'M{x+w*.3:.0f},-20 v1130',c='#6E5836',w=6,e='opacity=".6"')+''.join(ln(f'M{x+3},{y} q{w/2:.0f},12 {w-6},0',c='#1E150C',w=7) for y in(R.randint(60,300),R.randint(480,640),R.randint(800,1000))); x+=w+15
    return xong(s+phu_mau('#0A1628',.4)+lop('st',300,200,900,'#7FA8C4',.2),.17,.7)
def trang_():
    s='<radialGradient id="g_tr" gradientUnits="userSpaceOnUse" cx="960" cy="500" r="1100"><stop offset="0" stop-color="#C8D4CE"/><stop offset=".6" stop-color="#94A6A2"/><stop offset="1" stop-color="#5A6C6C"/></radialGradient>'+rect(0,0,W,H,'url(#g_tr)')+rang_tre(7,1100,1300,20,'#94A6A0','#84968F',95)
    return xong(s+ron.suong(300,.5,3,'#E4ECE8')+ron.suong(760,.6,8,'#E4ECE8'),.15,.6)
def _bac(ng):
    """cầu thang nữ nhìn thẳng, chín bậc"""
    s=(troi('som') if ng else rect(0,0,W,H,'#080C14'))+rect(0,0,W,H,'#0C0E12','opacity=".55"')+p('M540,-20 L610,-20 L440,1100 L330,1100Z','#5A4028' if ng else '#2E2218',9)+p('M1310,-20 L1380,-20 L1590,1100 L1480,1100Z','#5A4028' if ng else '#2E2218',9)
    for i in range(9):
        u=i/8.6; y=30+990*u**1.12; h=34+26*u; a=596-150*u*1.05; b=1324+150*u*1.05
        s+=p(f'M{a:.0f},{y:.0f} H{b:.0f} l12,{h:.0f} H{a-12:.0f}Z','#8A6A46' if ng else '#4A3826',7)+ln(f'M{a+20:.0f},{y+9:.0f} H{b-20:.0f}',c='#B08C60' if ng else '#6E5A40',w=5)
    return s
def bac_nu(): return xong(_bac(False)+phu_mau('#0A1830',.25)+ron.suong(1000,.4,4),.17,.65)
def bac_ngay(): return xong(_bac(True)+phu_mau('#20303A',.12),.14,.5)
NEN_NGAY_TAP=('ban','san2','suoi_lu','bai','rung_tre','hoc','luy_tre','ben_nuoc','nha_ngay','trang_','bac_ngay')
N={f.__name__:f for f in(nhabep,haiben,ngoai,cua,toi,ban,san2,san2_chieu,san2_dem,san2_rang,ruong_dem,ruong_toi,suoi_lu,bai,rung_tre,rung_tre_dem,hoc,hoc_dem,hoc_trong,luy_tre,dau_ban,ben_nuoc,nha_ngay,bep_am,gam,san_tre,trang_,bac_nu,bac_ngay)}
