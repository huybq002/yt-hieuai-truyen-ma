"""Nền riêng của tập. Chạy: tm.py nen <đoạn>. Nhà đất người Dao vẽ theo mô tả chung (vách đất, vách ván ngăn buồng, bếp giữa nhà, ngô treo gác, bàn thờ); chi tiết trong nhà chưa đối chiếu ảnh thật."""
from nen import *
import math
import ron,random

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def van(x0,x1,y0,y1,seed=3,mau=('#2E1F16','#35241A','#271A12')):
    """vách ván đứng, vân gỗ và mắt gỗ"""
    R=random.Random(seed); s=rect(x0,y0,x1-x0,y1-y0,'#0C0806'); x=x0
    while x<x1:
        w=R.randint(96,140); s+=p(f'M{x},{y0-10} H{x+w} V{y1} H{x}Z',R.choice(mau),7)
        for k in range(3):
            a=x+R.randint(16,w-16); b=R.randint(y0,y1-260); s+=ln(f'M{a},{b} c{R.randint(-10,10)},80 {R.randint(-12,12)},160 {R.randint(-6,6)},{R.randint(200,340)}',c='#170E09',w=3)
        if R.random()<.5:
            a=x+w//2; b=R.randint(y0+80,y1-120); s+=el(a,b,13,26,'#160D08',0)+f'<ellipse cx="{a}" cy="{b}" rx="24" ry="44" fill="none" stroke="#170E09" stroke-width="3"/>'
        x+=w+5
    return s
def dat_vach(x0,x1,y1,seed=4):
    """vách đất trình tường: lớp nện ngang, vết nứt"""
    R=random.Random(seed); s=rect(x0,0,x1-x0,y1,'#4A3324')
    for y in range(120,y1,118): s+=ln(f'M{x0},{y} q{(x1-x0)//4},{R.randint(-8,8)} {(x1-x0)//2},0 t{(x1-x0)//2},0',c='#2E1E14',w=6)
    s+=''.join(el(R.randint(x0,x1),R.randint(30,y1-20),R.randint(3,9),R.randint(2,6),R.choice(('#6A4C34','#2A1A10')),0) for _ in range(150))
    s+=''.join(ln(f'M{(a:=R.randint(x0+40,x1-60))},{(b:=R.randint(60,y1-200))} l{R.randint(-18,18)},40 l{R.randint(-14,14)},34 l{R.randint(-20,20)},46',c='#1E120B',w=3) for _ in range(6))
    return s
def ngo(x,y,s=1.0,seed=1):
    """chùm ngô treo gác"""
    R=random.Random(seed); g=ln('M0,-90 L0,0',c='#0E0907',w=7)
    for i in range(9):
        a=R.randint(-70,70); b=R.randint(0,70); g+=f'<g transform="translate({a},{b}) rotate({-a*.45:.0f})">'+p('M-17,0 C-20,54 -9,96 0,104 C9,96 20,54 17,0 Q0,-12 -17,0Z',R.choice(('#A8781E','#8E641A','#B8862A')),5)+ln('M-7,14 V86 M6,14 V86',c='#5E4010',w=3)+p('M-17,0 q-24,-28 -14,-46 q18,10 22,38Z','#8A7A4A',4)+'</g>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def ban_tho(x,y,s=1.0):
    g=p('M-190,0 H190 V26 H-190Z','#2A1A10',8)+p('M-96,-190 H96 V-8 H-96Z','#7E1C1C',7)+''.join(ln(f'M{a},-170 v140',c='#C9A24A',w=6) for a in(-58,-20,20,58))
    g+=p('M-44,-6 Q-40,-44 0,-44 Q40,-44 44,-6Z','#4A4038',6)+''.join(ln(f'M{a},-44 l{a//3},-76',c='#8A6A3A',w=4)+el(a+a//3,-120,4,4,'#FF9A3C',0) for a in(-18,0,18))
    g+=''.join(p(f'M{a-20},-6 Q{a-18},14 {a},14 Q{a+18},14 {a+20},-6Z','#B8AE96',4) for a in(-130,130))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def san_dat(y=820,seed=9):
    R=random.Random(seed); s=rect(0,y,W,H-y,'#241811')+ln(f'M0,{y} H1920',c='#120B07',w=9)
    s+=''.join(el(R.randint(0,1920),R.randint(y+16,1070),R.randint(4,22),R.randint(2,7),R.choice(('#35241A','#1A100B')),0) for _ in range(170))
    return s
def bep_da(x,y,s=1.0):
    """bếp giữa nhà: ba hòn đá, củi, than (ngọn lửa vẽ động trong cảnh)"""
    g=el(0,10,250,60,'#140D09',0)+''.join(ln(f'M{a},{b} l{c},{d}',c='#2E1C10',w=26) for a,b,c,d in((-190,30,170,-26),(180,34,-160,-30),(-20,50,26,-52)))
    g+=''.join(el(a,b,r,r*.6,'#FF8A34',0)+el(a,b-2,r*.5,r*.3,'#FFD27A',0) for a,b,r in((-44,14,16),(-6,6,19),(32,16,17),(60,6,11)))
    g+=''.join(p(f'M{a-52},{b} C{a-56},{b-66} {a-18},{b-90} {a+10},{b-84} C{a+52},{b-74} {a+58},{b-14} {a+50},{b}Z','#3E3A38',9) for a,b in((-170,40),(168,42),(10,-6)))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def nha_dao():
    """trong nhà đất: bên trái vách đất và bàn thờ, bên phải vách ván ngăn buồng"""
    s=dat_vach(0,1190,830)+van(1190,1920,0,830,21)+p('M-10,-10 H1930 V70 H-10Z','#140D09',8)+''.join(p(f'M{a},60 h34 v80 h-34Z','#1A110B',6) for a in(90,560,1040,1560))
    s+=p('M-10,120 H1930 V150 H-10Z','#1E130C',7)+''.join(ngo(x,200,k,x) for x,k in((180,1.0),(380,.86),(960,.92),(1110,.8),(1760,.9)))+ban_tho(660,430,1.0)+p('M1170,0 H1212 V830 H1170Z','#1A110B',8)
    s+=san_dat(820)+lop('ld1',330,930,1000,'#D8641E',.5)+bep_da(300,930,.92)+rect(0,0,W,H,'#05030A','opacity=".16"')
    return xong(s,.15,.62)
def nha_dao_mo(): d,s=nha_dao(); return blur(d,s,9,'translate(960,540) scale(1.45) translate(-1000,-540)')
def vach():
    """vách ván sát ống kính, ánh bếp hắt từ bên trái"""
    s=van(0,1920,0,1090,55)+lop('lv1',120,900,1400,'#D8641E',.46)+rect(0,0,W,H,'#04030A','opacity=".22"')
    return xong(s,.18,.72)
def nen_chieu():
    """nền đất và chiếu, nhìn từ trên xuống"""
    R=random.Random(31); s=rect(0,0,W,H,'#20150F')+''.join(el(R.randint(0,1920),R.randint(0,1080),R.randint(4,20),R.randint(3,10),R.choice(('#33231A','#160E09')),0) for _ in range(230))
    s+=p('M150,230 L1760,180 L1880,1000 L60,1040Z','#5A4426',9)+''.join(ln(f'M{150-k*3},{230+k*27} L{1760+k*4},{180+k*27}',c='#3E2E18',w=5) for k in range(1,30))+''.join(ln(f'M{a},215 L{a-40},1030',c='#4A381F',w=4) for a in range(260,1760,90))
    s+=lop('lc1',300,200,1200,'#D8641E',.4)
    return xong(s,.16,.72)
def toi(): return xong(rect(0,0,W,H,'#020203'),.12,.2)

# ================= NGOÀI TRỜI =================
TROI=dict(ngay=('#9FB4BC','#D9D3C0'),som=('#6E7E92','#D8B89A'),chieu=('#5A4660','#D08A5A'),dem=('#070B16','#1A2638'),rang=('#2A2C48','#9A6E78'))
def troi(k,xm=1560,ym=200,r=62,trang=True):
    a,b=TROI[k]; s=f'<linearGradient id="g_tr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'+rect(0,0,W,H,'url(#g_tr)')
    if k=='dem':
        R=random.Random(5); s+=''.join(el(R.randint(0,1920),R.randint(10,460),2,2,'#B8C8D8',0) for _ in range(80))
        if trang: s+=el(xm,ym,r*2.2,r*2.2,'#8FA8C8',0,'opacity=".14" filter="url(#r_mo30)"')+el(xm,ym,r,r,'#E8EAD6',0)+el(xm-18,ym-10,14,12,'#CDD2BC',0)+el(xm+20,ym+16,9,8,'#CDD2BC',0)
    elif k!='ngay': s+=el(xm,640,330,150,'#FFD8A0',0,'opacity=".35" filter="url(#r_mo30)"')
    return s
def nui(y,mau,seed=3,cao=260):
    R=random.Random(seed); d=f'M-40,{y}'; x=-40
    while x<1960:
        w=R.randint(220,420); h=R.randint(cao//2,cao); d+=f' Q{x+w*.3:.0f},{y-h*.55:.0f} {x+w*.5:.0f},{y-h} Q{x+w*.7:.0f},{y-h*.55:.0f} {x+w:.0f},{y-R.randint(0,70)}'; x+=w
    return f'<path d="{d} L1980,1100 L-40,1100Z" fill="{mau}"/>'
def may_bien(y,c='#E8E4DA',o=.55,seed=4,n=26):
    R=random.Random(seed); return ''.join(el(R.randint(-100,2020),y+R.randint(-30,50),R.randint(150,340),R.randint(24,52),c,0,f'opacity="{o*R.uniform(.5,1):.2f}" filter="url(#r_mo9)"') for _ in range(n))
def man(x,y,s=1.0,seed=1,dem=0):
    """cây mận hoa trắng, gốc ở (x,y)"""
    R=random.Random(seed); g=''; hoa='#AEB8C6' if dem else '#F4F1EA'
    def nhanh(x0,y0,goc_,l,w,cap):
        a=math.radians(goc_); x1=x0+l*math.sin(a); y1=y0-l*math.cos(a)
        out=ln(f'M{x0:.0f},{y0:.0f} Q{(x0+x1)/2+R.randint(-18,18):.0f},{(y0+y1)/2:.0f} {x1:.0f},{y1:.0f}',c='#1C120E',w=w)
        if cap>0:
            for d in(-34,30,R.randint(-10,10)): out+=nhanh(x1,y1,goc_+d+R.randint(-14,14),l*.72,max(4,w*.58),cap-1)
        if cap<2: out+=''.join(el(x1+R.randint(-30,30),y1+R.randint(-26,20),R.randint(5,11),R.randint(4,9),hoa,0) for _ in range(9))
        return out
    g=nhanh(0,0,R.randint(-6,6),150,38,3)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def nha_dat_(x,y,s=1.0,sang=0,dem=0,seed=2):
    """nhà đất người vùng cao: tường trình thấp, mái tranh rộng, cửa gỗ; chân nhà ở (x,y)"""
    R=random.Random(seed); tuong,mai,m2=('#3A2C22','#1C1612','#2A221A') if dem else ('#A67C52','#5A4632','#6E5840')
    g=el(0,6,420,30,'#000',0,'opacity=".3"')+p('M-330,0 L-322,-230 H322 L330,0Z',tuong,8)+''.join(ln(f'M-322,{-a} q320,{R.randint(-6,6)} 640,0',c='#2A1C12',w=4,e='opacity=".5"') for a in(55,120,180))
    g+=p('M-52,0 V-160 H52 V0Z','#231610' if not sang else '#D8963C',7)+ln('M0,-160 V0',c='#120A06',w=5)
    for a in(-200,170): g+=p(f'M{a},-160 h56 v48 h-56Z','#1A100A' if not sang else '#E8A848',5)+ln(f'M{a+28},-160 v48',c='#120A06',w=4)
    g+=p('M-420,-200 L-250,-390 Q0,-430 250,-390 L420,-200 Q0,-250 -420,-200Z',mai,9)+''.join(ln(f'M{a},{-214-(1-abs(a)/420)*20:.0f} L{a*.62:.0f},{-388:.0f}',c=m2,w=5) for a in range(-380,400,44))+ln('M-260,-386 Q0,-428 260,-386',c=m2,w=16)
    if sang: g+=el(0,-70,150,110,'#E89A3C',0,'opacity=".2" filter="url(#r_mo30)"')
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def nen_dat_(y,a,b,seed=7):
    R=random.Random(seed); return f'<path d="M0,{y} Q480,{y-26} 960,{y+4} Q1440,{y+30} 1920,{y-10} L1920,1080 L0,1080Z" fill="{a}"/>'+''.join(el(R.randint(0,1920),R.randint(y+24,1070),R.randint(5,24),R.randint(3,8),b,0) for _ in range(130))
def _ban(k,dem=0):
    mau=('#16222E','#101A24','#0A121A') if dem else ('#8094A0','#5C7466','#3E5640')
    s=troi('dem' if dem else k,1500,190,60)+nui(520,mau[0],11,300)+may_bien(520,'#5A6A84' if dem else '#EFEAE0',.45 if dem else .65,4)+nui(690,mau[1],5,200)+may_bien(690,'#48587A' if dem else '#E8E4DA',.35 if dem else .5,9,16)
    s+=nui(830,mau[2],8,130)+nen_dat_(800,'#161812' if dem else '#6E5A3A','#22261A' if dem else '#8A744C')
    s+=nha_dat_(420,860,.62,dem,dem,3)+nha_dat_(1420,840,.54,0,dem,5)+nha_dat_(960,760,.3,dem,dem,8)+man(150,900,1.15,2,dem)+man(1780,880,1.0,6,dem)+man(1180,790,.5,4,dem)
    return s
def ban_ngay(): return xong(_ban('som')+lop('lb1',1500,500,900,'#FFD8A0',.18),.13,.5)
def ban_dem(): return xong(_ban('dem',1)+may_bien(930,'#7A8AA8',.3,21,20),.16,.68)
def _san(k,dem=0):
    s=troi('dem' if dem else k,300,180,56)+nui(520,'#101A24' if dem else '#6C8288',4,240)+may_bien(540,'#4A5A78' if dem else '#EDE8DC',.4,6,14)
    s+=nen_dat_(830,'#1C1912' if dem else '#7A603E','#2A2618' if dem else '#94784E')
    s+=nha_dat_(760,900,1.55,0,dem,2)+man(1640,930,1.7,9,dem)
    R=random.Random(3); s+=''.join(ln(f'M{a},{905+R.randint(-8,8)} h{R.randint(90,130)}',c='#2A1A10' if dem else '#5A3C22',w=24)+el(a,905,13,13,'#8A6A44' if not dem else '#4A3A28',5) for a in(1330,1350,1300) )
    return s
def san_ngay(): return xong(_san('som'),.13,.5)
def san_dem(): return xong(_san('dem',1)+rect(0,0,W,H,'#060C18','opacity=".22"'),.17,.7)
def cua_dem():
    """vách đất và cửa liếp tre đan, sát ống kính; khe cửa hắt sáng"""
    s=dat_vach(0,1920,1080,8)+rect(560,60,800,1020,'#0A0604')
    for i,x in enumerate(range(572,1340,58)): s+=p(f'M{x},66 h46 v1020 h-46Z','#4A3826' if i%2 else '#3E2E1E',6)+''.join(ln(f'M{x+4},{y} h38',c='#2A1E12',w=4) for y in range(150,1060,170))
    s+=''.join(p(f'M560,{y} h800 v34 h-800Z','#2E2014',6) for y in(240,620,960))+p('M938,66 h30 v1020 h-30Z','#F0B050',0)+ln('M938,66 v1020 M968,66 v1020',c='#1A0C06',w=8)
    s+=rect(0,0,W,H,'#060A18','opacity=".36"')+lop('lcu',953,560,420,'#E8A040',.5)
    return xong(s,.18,.7)
def _sau(k,dem=0):
    """sau nhà thầy: máng tre dẫn nước vào chậu gỗ, bụi nứa"""
    s=troi('dem' if dem else k,1500,170,56)+nui(560,'#101A22' if dem else '#5E6A66',7,220)+may_bien(580,'#48587A' if dem else '#E8DCC8',.4,12,12)
    s+=nen_dat_(760,'#181A14' if dem else '#5E4E34','#262818' if dem else '#76603E')+dat_vach(0,420,860,12)
    R=random.Random(14)
    for i in range(15):
        x=R.randint(1380,1960); c='#1C2A20' if dem else R.choice(('#4E6238','#5E7240'))
        s+=ln(f'M{x},900 Q{x-R.randint(10,60)},420 {x-R.randint(40,170)},{R.randint(20,200)}',c=c,w=R.randint(12,20))+''.join(p(f'M{(a:=x-R.randint(0,190))},{(b:=R.randint(40,600))} q-50,8 -84,42 q48,4 84,-42Z',c,3) for _ in range(5))
    s+=ln('M380,560 L880,724',c='#1A120A',w=50)+ln('M380,560 L880,724',c='#3A4A28' if dem else '#8A9A50',w=34)+ln('M560,620 V900 M780,690 V900',c='#2A1C10',w=20)
    return s
def sau_chieu(): return xong(_sau('chieu')+rect(0,0,W,H,'#2A1018','opacity=".14"'),.15,.6)
def sau_dem(): return xong(_sau('dem',1)+rect(0,0,W,H,'#060C1A','opacity=".25"'),.18,.72)
def sau_ngay(): return xong(_sau('som'),.13,.5)
def duong_ngay():
    s=troi('som')+nui(500,'#7A909A',17,280)+may_bien(520,'#EFEAE0',.6,15)+nui(680,'#54705A',18,170)+nen_dat_(720,'#6E5434','#8A6E48')
    s+=p('M860,724 Q990,860 620,1080 H1420 Q1090,850 920,724Z','#A88458',0)+nha_dat_(300,820,.66,seed=4)+nha_dat_(1660,800,.56,seed=6)+man(620,780,.6,3)+man(1350,770,.5,7)
    for x0,x1 in((0,560),(1400,1920)):
        s+=''.join(ln(f'M{a},{990} l{(a%7)-3},-110',c='#3A2414',w=18) for a in range(x0+20,x1,66))+ln(f'M{x0},920 h{x1-x0}',c='#4A3018',w=14)
    return xong(s,.13,.5)
def _rung(dem=0):
    R=random.Random(33); s=rect(0,0,W,H,'#0A1018' if dem else '#8C9A96')
    for lop_,(n,c,w0,o) in enumerate(((12,'#1A242C' if dem else '#6C7C76',26,.9),(9,'#121A1E' if dem else '#48585A',44,1),(6,'#070B0D' if dem else '#24302C',84,1))):
        for i in range(n):
            x=int((i+R.uniform(.1,.9))*1920/n); w=R.randint(w0//2,w0)
            s+=p(f'M{x-w},1100 Q{x-w*.6:.0f},500 {x-w*.5:.0f},-20 H{x+w*.5:.0f} Q{x+w*.7:.0f},500 {x+w},1100Z',c,0)+''.join(ln(f'M{x},{(b:=R.randint(60,500))} q{R.choice((-1,1))*90},-30 {R.choice((-1,1))*170},-110',c=c,w=max(6,w//4)) for _ in range(2))
        s+=may_bien(700+lop_*120,'#6A7C96' if dem else '#E4E8E2',.4,40+lop_,14)
    s+=nen_dat_(930,'#0A0E0A' if dem else '#2E3A28','#141A12' if dem else '#465636')
    return s
def rung_suong(): return xong(_rung(),.16,.62)
def rung_dem(): return xong(_rung(1),.2,.74)

# ================= NHÀ THẦY, LỄ =================
def _ruong(x,y,s=1.0):
    g=el(0,6,230,22,'#000',0,'opacity=".4"')+p('M-200,0 V-110 H200 V0Z','#3E2616',9)+p('M-212,-110 L-190,-150 H190 L212,-110Z','#5A3A20',9)+ln('M-200,-58 H200',c='#1C0E06',w=6)+''.join(p(f'M{a-14},-110 h28 v110 h-28Z','#2A1A0E',5) for a in(-150,150))+el(0,-92,16,18,'#8A7A50',6)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def dinh(x,y): return el(x,y,13,13,'#6A625A',5)+el(x-4,y-4,4,4,'#C9C0B0',0)
def _nha_thay(ngay=0):
    s=van(0,1920,0,850,71,('#3A281C','#422E20','#322217') if ngay else ('#2A1C14','#302118','#24180F'))
    s+=p('M-10,-10 H1930 V70 H-10Z','#140D09',8)+p('M-10,110 H1930 V140 H-10Z','#1E130C',7)+''.join(ngo(x,188,k,x) for x,k in((140,.8),(700,.72),(1790,.85)))
    s+=ban_tho(430,470,1.2)+san_dat(840,19)+_ruong(430,892,.82)+dinh(1140,250)+dinh(1500,250)
    if ngay: s+=p('M1700,240 H1930 V850 H1700Z','#D8C49A',10)+lop('lnt',1760,520,1000,'#E8D0A0',.3)
    else: s+=lop('lnt',1000,980,1000,'#D8641E',.44)+rect(0,0,W,H,'#05030A','opacity=".14"')
    return s
def nha_thay(): return xong(_nha_thay(),.16,.64)
def nha_thay_ngay(): return xong(_nha_thay(1),.13,.5)
def nha_thay_mo(): d,s=nha_thay(); return blur(d,s,9,'translate(960,540) scale(1.5) translate(-860,-520)')
def _tranh(x,y,s,mau,seed):
    """tranh thờ: hình người ngồi giản lược, không chép tranh thật"""
    R=random.Random(seed); g=p('M-130,-10 H130 V14 H-130Z','#2A1A0E',6)+p('M-118,14 H118 V470 H-118Z',mau,8)+p('M-98,34 H98 V450 H-98Z','#E4D2A8',5)
    g+=el(0,150,58,58,'#B8862A',5)+el(0,160,30,36,'#E8C49A',5)+p('M-32,128 L0,96 L32,128Z','#7E1C1C',5)+p('M-84,370 Q-70,210 0,200 Q70,210 84,370Z',mau,6)+ln('M-40,240 L0,300 L40,240',c='#C9A24A',w=8)+ln('M-70,376 H70',c='#3A2414',w=10)
    g+=''.join(el(R.randint(-80,80),R.randint(400,436),10,14,'#3A5A4A' if i%2 else '#7E1C1C',3) for i in range(7))+p('M-118,470 H118 V494 H-118Z','#2A1A0E',6)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def le():
    """gian làm lễ: ba tranh thờ treo cao, hương, chiếu giữa nhà"""
    s=van(0,1920,0,850,81)+p('M-10,-10 H1930 V60 H-10Z','#140D09',8)+_tranh(660,80,.92,'#7E1C1C',1)+_tranh(960,60,1.02,'#8E2A18',2)+_tranh(1260,80,.92,'#7E1C1C',3)+ban_tho(960,724,1.15)
    s+=san_dat(820,29)+p('M430,880 L1490,880 L1640,1060 L280,1060Z','#5A4426',8)+''.join(ln(f'M{430-k*25},{880+k*30} H{1490+k*25}',c='#3E2E18',w=4) for k in range(1,6))
    s+=lop('lle1',960,600,900,'#E87828',.32)+lop('lle2',200,950,800,'#D8641E',.3)+rect(0,0,W,H,'#08030A','opacity=".1"')
    return xong(s,.16,.6)
def le_mo(): d,s=le(); return blur(d,s,8,'translate(960,540) scale(1.4) translate(-960,-480)')
def _duoc(x,y):
    return ln(f'M{x},{y} v-330',c='#2A1A0E',w=20)+el(x,y-376,70,100,'#FF8A2A',0,'opacity=".28" filter="url(#r_mo30)"')+p(f'M{x-22},{y-330} Q{x-34},{y-400} {x},{y-440} Q{x+6},{y-390} {x+26},{y-384} Q{x+32},{y-348} {x+20},{y-330}Z','#FF9A34',5)+el(x,y-352,11,20,'#FFE28A',0)
def san_le():
    s=_san('dem',1)+rect(0,0,W,H,'#060C18','opacity=".1"')+_duoc(110,1000)+_duoc(1500,960)+_duoc(1860,1010)+lop('lsl',760,800,1100,'#D8641E',.36)
    return xong(s,.17,.66)

N={f.__name__:f for f in(toi,nha_dao,nha_dao_mo,vach,nen_chieu,ban_ngay,ban_dem,san_ngay,san_dem,cua_dem,sau_chieu,sau_dem,sau_ngay,duong_ngay,rung_suong,rung_dem,nha_thay,nha_thay_ngay,nha_thay_mo,le,le_mo,san_le)}
