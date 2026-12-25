"""Đạo cụ và hình cận của tập. Mọi hàm vẽ quanh gốc (0,0) trừ khi có x,y."""
import math,random
from nhanvat import K,p,ln,el,C as NV
import ron

def g(x,y,s=1.0,r=0,than=''): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s})">{than}</g>'
def com_hat(x,y,rx,ry,n=40,seed=2):
    R=random.Random(seed)
    return ''.join(f'<ellipse cx="{x+R.uniform(-rx,rx)*(1-.3*abs(u:=R.uniform(-1,1))):.0f}" cy="{y+u*ry:.0f}" rx="7" ry="4" fill="#F4F1E0" stroke="#9A957C" stroke-width="1.4" transform="rotate({R.randint(-70,70)} {x} {y})"/>' for _ in range(n))
def bong(x=0,y=0,rx=160,o=.4): return el(x,y,rx,rx*.16,'#000',0,f'opacity="{o}"')

# ---------- đồ ăn, đồ đựng ----------
def noi(x=0,y=0,s=1.0,day=True):
    """nồi đất; day: còn cơm"""
    t=p('M-92,-30 C-118,40 -74,86 0,86 C74,86 118,40 92,-30Z','#2A2624',8)+el(0,-30,94,24,'#3B3532',8)+el(0,-32,74,15,'#120E0C',0)
    if day: t+=p('M-70,-32 C-44,-62 40,-62 70,-32 Q0,-18 -70,-32Z','#D9D4BE',5)+com_hat(0,-40,52,12,26,7)
    return g(x,y,s,0,t+ln('M-60,20 q10,30 30,38',c='#6A6058',w=7))
def bat(x=0,y=0,s=1.0,day=1,go=False,ca=False):
    """bát cơm; day 0..1; go: bát gỗ; ca: cá nướng + muối ớt nằm trên"""
    than,vanh,trong=('#6E4A2C','#8A5E38','#2A180E') if go else ('#C9B99A','#EDE6D2','#8C8270')
    t=p('M-110,-40 Q-96,52 0,60 Q96,52 110,-40Z',than,8)+el(0,-40,112,26,vanh,7)+el(0,-41,90,17,trong,0)
    if go: t+=ln('M-70,6 q70,22 140,0 M-52,30 q52,14 104,0',c='#4A2E1A',w=4)
    if day>0:
        h=20+74*day; t+=p(f'M-86,-42 C-66,{-42-h:.0f} 66,{-42-h:.0f} 86,-42 Q0,-22 -86,-42Z','#E4E0CA',5)+com_hat(0,-42-h*.45,64,h*.36,int(20+40*day),11)
    if ca: t+=p('M-92,-112 Q-20,-152 52,-118 L92,-138 L84,-100 L96,-84 L52,-92 Q-20,-70 -92,-112Z','#7A5030',6)+el(-64,-113,6,6,'#1A0C06',0)+ln('M-40,-128 l16,32 M-4,-134 l16,36 M30,-128 l12,28',c='#3A2010',w=6)+''.join(el(a,b,7,7,'#C8382A',2) for a,b in((-118,-44),(-104,-34),(-126,-30)))+el(-114,-30,34,9,'#E8E4D8',3)
    return g(x,y,s,0,t)
def ong_nuoc(x=0,y=0,s=1.0):
    t=''.join(p(f'M{a},-150 L{a+44},-150 L{a+44},80 L{a},80Z','#8A8A4A',7)+el(a+22,-150,22,8,'#2A2A14',5)+ln(f'M{a},-60 H{a+44} M{a},20 H{a+44}',c='#55552A',w=7) for a in(-52,8))
    return g(x,y,s,0,t)
def ong_ruou(x=0,y=0,s=1.0): return ong_nuoc(x,y,s)
def la(x=0,y=0,s=1.0,hat=0):
    """tàu lá chuối mở phanh"""
    t=p('M-190,0 Q-90,-62 10,-58 Q130,-52 200,-6 Q110,56 -6,52 Q-120,48 -190,0Z','#3E5A32',7)+ln('M-184,0 Q0,-14 192,-8',c='#233419',w=6)
    t+=''.join(ln(f'M{a},-5 l34,-36 M{a+20},-4 l30,34',c='#2C4222',w=3) for a in(-140,-70,0,70))
    if hat: t+=com_hat(0,-4,110,26,hat,5)
    return g(x,y,s,0,t)
def com_la(x=0,y=0,s=1.0): return g(x,y,s,0,ron.com(0,0,1.0))
def kien(t,x,y,rx,ry,n=70,bam=False,seed=8):
    """đàn kiến: đi vòng quanh mép (bam=False) hoặc bu đen giữa (bam=True)"""
    R=random.Random(seed); s=''
    for i in range(n):
        if bam:
            a=R.uniform(0,6.28); q=R.uniform(0,1)**.6; px=x+math.cos(a)*rx*q+6*math.sin(t*5+i); py=y+math.sin(a)*ry*q+4*math.cos(t*4+i*1.7); huong=a*57+t*20*R.choice((-1,1))
        else:
            a=i/n*6.283+t*.16+R.uniform(-.03,.03); q=R.uniform(1.04,1.14); px=x+math.cos(a)*rx*q; py=y+math.sin(a)*ry*q; huong=math.degrees(math.atan2(math.cos(a)*ry,-math.sin(a)*rx))
        s+=g(px,py,1,huong,el(-7,0,6,4,'#0B0706')+el(1,0,3.4,2.6,'#0B0706')+el(8,0,4.4,3.6,'#0B0706')+ln('M-2,-1 l-5,-7 M2,-1 l0,-8 M5,-1 l5,-7 M-2,1 l-5,7 M2,1 l0,8 M5,1 l5,7',c='#0B0706',w=1.6))
    return s
def che(x=0,y=0,s=1.0):
    from nen_tap import che as c_
    return c_(x,y,s)
def hu_muoi(x=0,y=0,s=1.0):
    return g(x,y,s,0,bong(0,66,110)+p('M-66,-60 C-104,-20 -96,56 -52,66 L52,66 C96,56 104,-20 66,-60Z','#5A4032',8)+el(0,-62,68,16,'#2A1A12',7)+el(0,-62,50,10,'#E8E4DA',0)+ln('M-60,0 Q0,18 60,0',c='#7A5A44',w=6))
def bo_gao(x=0,y=0,s=1.0,mo=False):
    t=bong(0,100,170)+p('M-130,-60 C-170,0 -160,90 -90,98 L90,98 C160,90 170,0 130,-60 Q60,-96 0,-90 Q-60,-96 -130,-60Z','#8C7A56',9)+ln('M-110,-20 Q0,6 110,-20 M-120,40 Q0,70 120,40',c='#5E5038',w=7)
    if mo: t+=el(0,-70,80,22,'#E4E0CA',6)+com_hat(0,-76,56,12,30,9)
    else: t+=p('M-40,-86 Q0,-150 40,-86 Q0,-70 -40,-86Z','#8C7A56',8)+ln('M-38,-92 Q0,-78 38,-92 M-20,-90 l-30,42 M20,-90 l34,36',c='#3A2416',w=9)
    return g(x,y,s,0,t)
def sang(t,x=0,y=0,s=1.0):
    """nia sàng gạo đang lắc"""
    d=math.sin(t*6.3)
    t_=el(0,0,180,58,'#9A7A44',9)+el(0,-4,150,44,'#B8945A',5)+com_hat(10*d,-6,112,28,90,13)+''.join(f'<circle cx="{(i*37)%220-110+14*d:.0f}" cy="{-44-abs(math.sin(t*6.3+i))*34:.0f}" r="4" fill="#F4F1E0"/>' for i in range(14))
    return g(x+14*d,y+4*abs(d),s,4*d,t_)
def coi(t,x=0,y=0,s=1.0):
    """cối gỗ, chày lên xuống theo nhịp .95 s"""
    u=(t%.95)/.95; h=170*math.sin(math.pi*min(1,u*1.35))**.8 if u<.74 else 0
    t_=bong(0,190,150)+p('M-110,-10 C-116,60 -54,70 -50,110 L-88,186 L88,186 L50,110 C54,70 116,60 110,-10Z','#5A3A22',9)+el(0,-10,112,28,'#3A2414',8)+com_hat(0,-10,74,14,24,15)
    t_+=g(12,-h-40,1,4,p('M-17,-210 L17,-210 L17,30 Q0,48 -17,30Z','#8A6038',8)+p('M-11,-120 L11,-120 L11,-60 L-11,-60Z','#6E4A2A',5))
    return g(x,y,s,0,t_)

# ---------- đồ nghề, gỗ ----------
def riu(x=0,y=0,s=1.0,r=0):
    """rìu nhỏ: cán gỗ, lưỡi thép; gốc ở giữa cán"""
    t=p('M-14,-170 Q4,-20 -10,180 L16,184 Q30,-10 14,-172Z','#7A5030',7)+p('M-20,-168 L-96,-206 Q-132,-150 -104,-96 L-18,-122Z','#8E969C',8)+ln('M-100,-198 Q-122,-150 -102,-104',c='#E6ECF0',w=6)+p('M-20,-174 L24,-174 L22,-118 L-18,-118Z','#4A3018',6)+ln('M-10,130 l24,6 M-11,148 l24,6 M-12,166 l24,6',c='#3A2010',w=7)
    return g(x,y,s,r,t)
def da_mai(x=0,y=0,s=1.0): return g(x,y,s,0,bong(0,56,230)+p('M-220,-20 L170,-46 L230,20 L-180,54Z','#7E8078',9)+p('M-180,54 L230,20 L226,58 L-176,92Z','#5A5C56',9)+ln('M-150,0 q120,-20 280,-18',c='#A6A8A0',w=8))
def dam(n=60,rx=260,ry=50,seed=3):
    R=random.Random(seed)
    return ''.join(g(R.uniform(-rx,rx),R.uniform(-ry,ry),1,R.randint(0,180),p(f'M0,0 q{R.randint(16,30)},{R.randint(-14,-4)} {R.randint(34,56)},0 q-20,{R.randint(5,12)} -{R.randint(34,56)},0Z',R.choice(('#B98A52','#9A6E3C','#CFA46A')),3)) for _ in range(n))
def dam_bay(t,x,y,n=14,nhip=1.15):
    """dăm gỗ bắn ra mỗi nhát rìu"""
    u=(t%nhip)/nhip; R=random.Random(int(t/nhip)*7+1); s=''
    if u<.55:
        for _ in range(n):
            a=R.uniform(-2.8,-.3); v=R.uniform(180,520); px=x+math.cos(a)*v*u; py=y+math.sin(a)*v*u+700*u*u
            s+=g(px,py,1,R.randint(0,360)+u*500,p('M0,0 q14,-10 30,0 q-14,8 -30,0Z','#C89A60',2.5))
    return s
def khuc(x=0,y=0,h=520,w=190,vet=0):
    """khúc gỗ tươi dựng đứng, chân ở (x,y)"""
    R=random.Random(int(w)+vet)
    s=bong(0,0,w*.8)+p(f'M{-w/2},0 L{-w*.44},{-h} L{w*.44},{-h} L{w/2},0Z','#5A4028',9)+el(0,-h,w*.44,w*.12,'#B98A52',8)+el(0,-h,w*.24,w*.06,'none',4)
    s+=''.join(ln(f'M{R.uniform(-w*.4,w*.4):.0f},{-R.uniform(h*.2,h*.9):.0f} l{R.randint(-6,6)},{R.randint(60,170)}',c='#2E2014',w=5) for _ in range(9))
    for _ in range(vet): a,b=R.uniform(-w*.3,w*.3),-R.uniform(h*.2,h*.85); s+=p(f'M{a:.0f},{b:.0f} l26,-34 l10,44Z','#C89A60',4)
    return g(x,y,1,0,s)
def tay_go(x=0,y=0,s=1.0,r=0,moi=True):
    """bàn tay gỗ gãy lìa"""
    c,v=('#A87A48','#6E4A2A') if moi else ('#5E4C3A','#3A2E22')
    t=p('M-60,70 L-52,-10 C-60,-40 -52,-60 -30,-62 L-34,-150 Q-22,-168 -10,-150 L-6,-64 L2,-182 Q16,-200 28,-180 L26,-62 L44,-166 Q58,-180 66,-160 L54,-52 L84,-120 Q100,-128 100,-108 L70,-14 C72,20 60,48 50,70 L30,54 L14,86 L-6,58 L-28,90Z',c,8)
    t+=ln('M-22,-20 q28,14 58,0 M-10,20 q22,10 42,0',c=v,w=6)
    return g(x,y,s,r,t)
def vach_dat(x=0,y=0,s=1.0,n=7,xoa=0,u=1.0):
    """bảy vạch trên đất; xoa: số vạch bị xóa; u 0..1 tiến độ vẽ"""
    t=''
    for i in range(n):
        if i>=n*u: break
        a=-270+i*90
        t+=ln(f'M{a},-70 q10,70 -6,140',c='#20100A',w=18)+ln(f'M{a+9},-64 q10,66 -6,130',c='#B4835A',w=5)
        if i<xoa: t+=el(a,0,36,88,'#7A4630',0,'opacity=".9"')+ln(f'M{a-30},-50 q40,30 50,90 M{a-20},-70 q34,44 46,120',c='#5A2E1E',w=12)
    return g(x,y,s,0,t)
def que(x=0,y=0,s=1.0,r=0): return g(x,y,s,r,ln('M0,0 Q60,-120 180,-330',c='#3A2414',w=22)+ln('M2,-4 Q62,-122 178,-326',c='#8A6840',w=8))
def gay_chong(x=0,y=0,s=1.0): return g(x,y,s,0,ln('M0,0 L14,-300 q4,-30 30,-26',c='#2E1C10',w=22)+ln('M2,-4 L15,-298',c='#8A6840',w=7))
def then(x=0,y=0,s=1.0,mo=0.0):
    """then cửa gỗ; mo: then rút ra"""
    t=p('M-330,-40 H330 V60 H-330Z','#3A2618',10)+''.join(p(f'M{a},-70 H{a+70} V90 H{a}Z','#2A1A10',9)+el(a+35,-56,9,9,'#14100E',0) for a in(-240,170))
    t+=g(mo*190,0,1,0,p('M-260,-12 H230 Q262,8 230,30 H-260Z','#8A6038',9)+p('M-30,-44 H20 V-10 H-30Z','#6E4A2A',7)+ln('M-220,8 H190',c='#A87A48',w=6))
    return g(x,y,s,0,t)

# ---------- tay chân cận ----------
def tay(x,y,s=1.0,r=0,da='#F2CDAA',ao='#4E5C54',nam=0.0,flip=False,dai=1.0):
    """bàn tay người nhìn từ mu; cổ tay ở (0,0), ngón hướng lên; nam 0..1 co ngón lại"""
    l=1-.6*nam
    q=max(1500,300*dai)   # tay áo dài ra khỏi khung: không để bàn tay cụt ở cổ tay
    t=p(f'M-62,6 L-92,300 L-120,{q:.0f} L124,{q:.0f} L96,300 L62,6Z',ao,9)+ln('M-70,42 Q0,60 70,42',c='#14100E',w=9)
    for i,(a,h,goc_) in enumerate(((-46,128,-7),(-14,150,-2),(18,146,3),(50,112,9))):
        t+=g(a,-112,1,goc_,p(f'M-15,20 L-14,{-h*l:.0f} Q0,{-h*l-24:.0f} 14,{-h*l:.0f} L15,20Z',da,7)+ln(f'M-9,{-h*l*.52:.0f} q9,5 18,0',c='#B07A5A',w=3)+el(0,-h*l-4,8,10,'#F6E0CA',2))
    t+=p('M-62,10 C-74,-40 -70,-100 -56,-126 Q0,-142 62,-122 C74,-86 72,-30 62,10Z',da,8)
    t+=g(-60,-26,1,-44+40*nam,p('M-18,30 L-16,-72 Q0,-98 16,-72 L18,30Z',da,7))
    return g(x,y,s,r,f'<g transform="scale(-1,1)">{t}</g>' if flip else t)
def tay_da_mat(x,y,s=1.0,r=0,o=.92,dai=1.0):
    """dấu bàn tay đất xám, ngón dài"""
    t=el(0,0,46,56,'#8A8C86',0)+''.join(ln(f'M{a},{-34} Q{a*1.35:.0f},{-90*dai:.0f} {a*1.7:.0f},{-b*dai:.0f}',c='#8A8C86',w=19) for a,b in((-30,150),(-10,180),(12,176),(32,140)))+ln('M-36,12 Q-78,0 -96,-52',c='#8A8C86',w=22)
    return g(x,y,s,r,f'<g filter="url(#r_go)" opacity="{o}">{t}</g>')
def chan(x=0,y=0,s=1.0,xuoc=False,bun=0.0,da='#E8BE96',quan='#2A2E36'):
    """hai cẳng chân trần, bàn chân đặt ở y=0"""
    t=''
    for sx in(-1,1):
        t+=g(sx*78,0,1,0,bong(sx*14,6,92)+p('M-52,-1500 L52,-1500 L40,-470 L34,-280 L-34,-280 L-40,-470Z',quan,8)+p('M-30,-286 C-38,-190 -20,-96 -20,-44 L-24,-14 Q%d,16 %d,0 Q%d,-30 %d,-40 C%d,-100 34,-190 30,-286Z'%(sx*20,sx*62,sx*60,sx*22,22),da,8)+''.join(ln(f'M{sx*(30+i*9)},-2 q{sx*3},8 0,12',w=4) for i in range(3)))
        if bun: t+=g(sx*78,0,1,0,f'<path d="M-27,-{170*bun:.0f} Q0,-{146*bun:.0f} 27,-{176*bun:.0f} L22,-44 Q{sx*56},-22 {sx*56},0 L-20,0Z" fill="#8A3A20" opacity=".86"/>')
        if xuoc:
            R=random.Random(sx+9); t+=g(sx*78,0,1,0,''.join(ln(f'M{R.randint(-22,8)},{(q:=-R.randint(60,260))} l{R.randint(14,30)},{R.randint(10,34)}',c='#8E6248',w=4) for _ in range(7)))
    return g(x,y,s,0,t)
def nam_dam(x,y,s=1.0,r=0,da='#E8BE96',ao='#5E6B4A'):
    """nắm tay gõ, khuỷu tay ở phía phải"""
    t=p('M40,-34 L360,-70 L360,70 L40,40Z',ao,9)+p('M-60,-52 C-20,-76 40,-60 56,-30 L56,34 C34,60 -30,66 -62,44 C-90,20 -88,-28 -60,-52Z',da,9)+''.join(ln(f'M-78,{a} q30,-4 52,4',w=6) for a in(-26,-2,22))+p('M-20,-56 q34,-6 40,22 q-22,14 -46,0Z',da,7)
    return g(x,y,s,r,t)
def tay_ma(x,y,s=1.0,r=90,dai=5.0):
    """bàn tay ma; dai: cẳng tay nối về phía sau (0 = phần tay khuất sau vật khác)"""
    a=math.radians(r); L=150*dai*s; x0,y0=x-math.cos(a)*L,y-math.sin(a)*L
    canh=ron._khuc(x0,y0,x,y,34*s,15*s) if dai else ''
    return f'<g filter="url(#r_vien)"><g filter="url(#r_ban)">{canh}{ron.ban_tay(x,y,r,s)}</g></g>'
def ga(t,x=0,y=0,s=1.0,keu=None,flip=False):
    """gà trống; keu: giây bắt đầu vươn cổ há mỏ (im hay gáy)"""
    u=0 if keu is None else max(0,math.sin(math.pi*min(1,max(0,(t-keu)/1.1))))
    t_=ln('M-14,0 l-4,-52 M24,0 l2,-52 M-14,0 l-18,8 M-14,0 l8,9 M24,0 l-16,9 M24,0 l18,7',c='#B8862A',w=9)
    t_+=''.join(ln(f'M-50,-96 Q{-150-i*14},{-190+i*26} {-124-i*22},{-44+i*14}',c=('#14302A','#1E4038','#0E2420')[i%3],w=17) for i in range(4))
    t_+=el(0,-92,72,50,'#7A2E1A',8)+p('M-40,-104 Q0,-60 50,-96 Q20,-44 -30,-62Z','#5A1E10',6)
    co=g(46,-118,1,-30*u,p(f'M-22,8 Q0,{-60-30*u:.0f} {10+10*u:.0f},{-86-26*u:.0f} L{42+10*u:.0f},{-80-26*u:.0f} Q34,-20 26,14Z','#A85A20',7)
        +g(24+10*u,-92-28*u,1,-24*u,el(0,0,28,24,'#A85A20',7)+p('M-18,-16 q4,-28 14,-10 q8,-24 14,-4 q14,-14 12,12 q-16,-8 -40,2Z','#C8241A',5)+el(8,-4,5,5,'#14100E',0)+p(f'M22,-8 L{54:.0f},{-4-12*u:.0f} L24,2Z','#D8A62A',5)+p(f'M22,2 L{50:.0f},{6+12*u:.0f} L18,12Z','#B8861A',4)+el(14,20,9,14,'#C8241A',4)))
    return g(x,y,s,0,f'<g transform="scale({-1 if flip else 1},1)">{bong(0,10,100)}{t_}{co}</g>')
def bo_con(t,x=0,y=0,s=1.0):
    """bò vàng: u vai, sừng cong, yếm cổ, đuôi có chùm"""
    d=math.sin(t*1.9)*3; A,B='#A86C38','#8A5028'
    t_=bong(0,6,190)+''.join(p(f'M{a},-84 L{a+34},-84 L{a+27},-4 L{a+7},-4Z',m,7)+p(f'M{a+6},-10 h22 l4,12 h-30Z','#241810',5) for a,m in((-126,B),(70,B),(-86,A),(108,A)))
    t_+=p(f'M-150,{-128+d:.0f} C-154,{-182+d:.0f} -40,{-176+d:.0f} 40,{-180+d:.0f} C70,{-220+d:.0f} 118,{-206+d:.0f} 132,{-170+d:.0f} C160,-130 148,-74 104,-66 L-108,-66 C-146,-74 -152,-98 -150,{-128+d:.0f}Z',A,9)
    t_+=ln(f'M-146,{-150+d:.0f} q-40,22 -30,96',c=B,w=10)+el(-175,-44,13,26,'#3A2414',5)
    t_+=p('M112,-160 Q176,-216 198,-168 L170,-96 Q148,-62 118,-84Z',A,8)+p('M128,-92 q14,52 44,6',B,6)
    dau=p('M-30,-34 C-34,-58 34,-60 40,-30 C58,-4 62,26 46,38 C30,50 2,44 -6,24 C-26,10 -32,-12 -30,-34Z',A,8)+p('M10,14 C40,0 66,14 58,30 C50,46 18,48 10,32Z','#D8B08A',6)+el(34,24,4,6,'#1A0E08',0)+el(50,22,4,6,'#1A0E08',0)
    dau+=el(10,-18,7,8,'#14100E',0)+el(12,-20,2.5,2.5,'#F0E8D8',0)+p('M-22,-30 Q-64,-40 -66,-20 Q-44,-6 -22,-16Z',B,6)
    dau+=p('M-12,-46 Q-34,-92 -4,-104 Q-10,-78 8,-50Z','#E8DCC0',6)+p('M16,-50 Q30,-92 62,-92 Q36,-76 34,-42Z','#E8DCC0',6)
    return g(x,y,s,0,t_+g(188,-168+d,1.12,4*math.sin(t*1.3),dau))
def heo(t,x=0,y=0,s=1.0):
    d=math.sin(t*2.3)*4
    t_=bong(0,4,150)+''.join(p(f'M{a},-50 L{a+30},-50 L{a+24},0 L{a+4},0Z','#1E1A1C',6) for a in(-90,-40,40,80))+el(0,-86+d*.4,140,74,'#2A2528',8)+g(128,-96+d,1,12,el(0,0,56,48,'#2A2528',8)+el(44,12,26,24,'#3E3438',7)+el(38,8,4,6,'#0A0808',0)+el(52,8,4,6,'#0A0808',0)+el(8,-12,5,5,'#C8C0B0',0)+p('M-26,-30 L-38,-78 L2,-44Z','#2A2528',7))+ln('M-138,-96 q-30,-10 -26,20 q10,16 -6,24',c='#2A2528',w=9)
    return g(x,y,s,0,t_)
def chieng(t,x,y,s=1.0,pha=0):
    d=math.sin(t*4.17*3.14+pha)
    return g(x,y,s,6*d,el(0,0,70,70,'#8A6A26',9)+el(0,0,52,52,'#B08C3A',5)+el(0,0,18,18,'#E0C070',5)+ln('M-30,-34 q30,-18 58,2',c='#F0D890',w=5))
def mua(t,cx,cy,rx,ry,ds,s=.62,v=.3):
    """vòng người nắm tay múa quanh lửa; trả về (phía sau lửa, phía trước lửa)"""
    sau=[]; truoc=[]
    for i,n in enumerate(ds):
        a=i/len(ds)*6.283+t*v; px=cx+rx*math.cos(a); py=cy+ry*math.sin(a); k=s*(.86+.2*(math.sin(a)+1)/2)
        nhun=abs(math.sin(t*4.17+i*.4))*12
        m=ron.nguoi(n,px,py-nhun,k,tt=(52+10*math.sin(t*4.17+i),-24),tp=(-52-10*math.sin(t*4.17+i),24),nghieng=5*math.sin(t*2.1+i),bieu='thuong' if i%3 else 'cuoi')
        (sau if math.sin(a)<0 else truoc).append((py,bong(px,py+4,66*k,.35)+m))
    lop=lambda l:''.join(m for _,m in sorted(l,key=lambda q:q[0]))
    return lop(sau),lop(truoc)
def don_khieng(x,y,s=1.0): return g(x,y,s,0,ln('M-460,0 L460,0',c='#2E1C10',w=30)+ln('M-455,-5 L455,-5',c='#8A6840',w=8)+ln('M-60,0 q-6,60 0,120 M60,0 q6,60 0,120',c='#6A5030',w=16))
def chan_dap(x,y,s=1.0,lop=1):
    """chăn đắp trùm người nằm; gốc giữa mép trên"""
    t=''
    for i in range(lop):
        t+=p(f'M{-560+i*26},{60+i*40} C{-340},{-70+i*46} {-60},{20+i*30} {120},{-4+i*38} C{330},{-40+i*40} {520},{20+i*40} {600},{120+i*34} L{620},420 L{-600},420Z',('#1D2733','#35262A','#2C3A30')[i%3],10)
    t+=ln('M-200,60 q150,90 90,260 M240,40 q40,120 -40,300',c='#0E141C',w=9)
    return g(x,y,s,0,t)
