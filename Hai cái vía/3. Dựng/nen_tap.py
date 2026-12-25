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
NEN_NGAY_TAP=()
N={f.__name__:f for f in(nhabep,haiben,ngoai,cua,toi)}
