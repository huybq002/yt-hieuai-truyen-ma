"""Đồ vật, bàn tay, kẻ trong rừng… của tập 8. Gốc (0,0) ở giữa vật."""
import math,random
import ron
from nhanvat import K,p,ln,el,C as NV
from dien import nhieu,em,kep
import hinh as H
from hinh import _m,_n,xu,mong

def g(x,y,s,m,r=0): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s})">{m}</g>'
def quang_(x,y,rx,ry,c,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o:.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'

# ---------- bàn tay xoè ----------
def ban_tay(da='#C28C66',ao='#3A5248',ut=True,cong=0.0,mong_=0.0,ba=False,tay=True):
    """bàn tay trái ngửa mu, ngón chỉ lên, gốc giữa lòng bàn tay (cỡ 1 ≈ 420 px). ut=False: ngón út cụt một đốt.
    cong 0…1: co ngón; mong_ >0: móng nhọn dài; ba=True: hai ngón (áp út, út) co quắp"""
    o=K; V=15
    def ong(d,w,c): return ron._ong(d,w,c)
    s=''
    if tay: s+=ong('M10,120 C20,260 60,380 120,560',190+V,o)+ong('M10,120 C20,260 60,380 120,560',190,da)+ong('M40,300 C60,380 90,460 130,580',230+V,o)+ong('M40,300 C60,380 90,460 130,580',230,ao)
    ngon=[((-84,-40),(-108,-190),58),((-28,-62),(-34,-236),62),((30,-60),(44,-222),60),((84,-34),(118,-150),52)]  # út, áp út, giữa, trỏ (từ trái)
    ngon=[((-84,-30),(-124,-170),52),((-32,-58),(-42,-226),60),((28,-62),(34,-248),62),((84,-42),(112,-206),58)]
    if not ut: ngon[0]=((-84,-30),(-106,-106),54)
    cai=((92,40),(200,-70),70)
    ds=ngon+[cai]
    for i,((a,b),(c,d),w) in enumerate(ds):
        k=cong
        if ba and i<2: k=.85
        cx,cy=a+(c-a)*(1-.55*k),b+(d-b)*(1-.7*k)
        mx,my=(a+cx)/2+(-24 if i<2 else (24 if i==4 else 0))*k,(b+cy)/2
        path=f'M{a},{b} Q{mx:.0f},{my:.0f} {cx:.0f},{cy:.0f}'
        s+=ong(path,w+V*1.6,o)+ong(path,w,da)+ong(path,w*.2,'#FFF').replace('opacity="1.0"','opacity=".16"')
        if mong_>0 and i<4:
            dx,dy=cx-mx,cy-my; L=math.hypot(dx,dy) or 1
            s+=mong(cx+dx/L*14,cy+dy/L*14,math.degrees(math.atan2(dy,dx)),30+80*mong_,w*.55,'#B8A070')
        if not ut and i==0:   # đầu ngón cụt: da liền nhẵn, hơi bóng
            s+=el(cx,cy+4,w*.34,w*.26,'#E0B090',0,'opacity=".9"')
    s+=f'<path d="M-118,-34 C-70,-92 66,-94 118,-30 C140,40 120,120 70,150 C10,176 -80,160 -108,112 C-130,70 -132,8 -118,-34Z" fill="{da}"/>'
    s+=ln('M-118,-30 C-132,20 -128,76 -108,112 C-80,160 10,176 70,150 C110,128 132,86 130,44',c=o,w=V*.8)
    return s
def tay_xoe(x,y,sc,**k): return g(x,y,sc,ban_tay(**k),k.pop('r',0) if 'r' in k else 0)

# ---------- ngải ----------
def ngai(t,sang=1.0,cua=0.0):
    """củ ngải đen bằng đầu ngón tay, lông tơ, đốm xanh đập (cỡ 1 ≈ 150 px)"""
    w=1+.07*cua*math.sin(t*5); k=.5+.5*abs(math.sin(t*3.1))
    s=quang_(0,0,190,150,'#7CFFB0',.45*sang*k)
    R=random.Random(5)
    s+=''.join(_n(f'M{math.cos(a)*62*w:.0f},{math.sin(a)*48/w:.0f} q{math.cos(a)*22+R.randint(-12,12):.0f},{math.sin(a)*22+R.randint(-12,12):.0f} {math.cos(a)*(30+R.randint(0,18))+4*cua*math.sin(t*7+a*3):.0f},{math.sin(a)*(30+R.randint(0,18)):.0f}','#8A7A66',3,.85) for a in [i*math.pi/26 for i in range(52)])
    s+=f'<g transform="scale({w:.3f},{1/w:.3f})">'+p('M-72,6 C-76,-44 -20,-60 18,-46 C58,-58 86,-10 66,26 C60,56 6,60 -28,44 C-60,48 -70,30 -72,6Z','#15100E',8)
    s+=_n('M-44,-12 q30,-22 60,-8 M-30,22 q34,14 66,-4','#4A3A30',7,.9)+f'<ellipse cx="14" cy="4" rx="16" ry="11" fill="#B8FFD0" opacity="{.85*sang*k:.2f}" filter="url(#r_mo3)"/></g>'
    return s
def la_chuoi(): return p('M-380,20 C-260,-90 180,-100 390,-10 C250,100 -220,120 -380,20Z','#2E4A22',9)+ln('M-370,20 C-100,10 160,0 384,-10',c='#6A8A42',w=9)+''.join(ln(f'M{x},12 q30,-30 70,-52 M{x},18 q30,26 64,44',c='#46622E',w=4) for x in range(-300,260,90))
def giay_do(mo=1.0): return p('M-150,-10 L-60,-80 L60,-66 L160,-20 L90,70 L-70,82Z','#8E2420' if mo else '#B87A70',9)+ln('M-60,-80 L-10,10 L90,70 M-150,-10 L-10,10 L160,-20',c='#5A1410',w=5)
def ong_nua(up=False):
    s=p('M-90,-260 H90 L80,230 H-80Z','#8A7A48',11)+''.join(p(f'M-96,{y} H96 V{y+22} H-96Z','#6A5A30',7) for y in (-180,30,150))+el(0,-260,90,26,'#2A2010',9)+el(0,-260,62,14,'#0C0804',0)
    return s+_n('M-56,-240 L-50,210','#B8A870',14,.7)
def muoi(mo=1.0):
    s=p('M-170,30 C-150,-30 -80,-50 0,-40 C90,-56 160,-20 180,40 C90,96 -90,96 -170,30Z','#3A5A26',9)
    s+=el(0,6,108*mo+40,42,'#E8EEF0',7)+lom_(-100,100,-20,30,60)
    return s
def lom_(x0,x1,y0,y1,n,seed=3):
    R=random.Random(seed); return ''.join(f'<rect x="{R.randint(x0,x1)}" y="{R.randint(y0,y1)}" width="{R.randint(6,13)}" height="{R.randint(6,13)}" fill="{R.choice(("#FFFFFF","#C8D4D8","#F0F4F4"))}" transform="rotate({R.randint(-6,6)})"/>' for _ in range(n))

# ---------- đồ ăn, đồ dùng ----------
def oi_nua(to=1.0):
    s=el(0,0,110*to,104*to,'#7A9A3A',10)+el(-4*to,4*to,88*to,84*to,'#E8928A',0)+el(-4*to,4*to,46*to,44*to,'#D86A6A',0)
    R=random.Random(8); s+=''.join(el(R.randint(-34,26)*to,R.randint(-30,34)*to,7,9,'#F4E2B8',3) for _ in range(16))
    return s+_n(f'M{86*to},{-70*to} q14,-26 40,-30','#4A3418',10)
def oi_qua(): return el(0,0,104,100,'#7A9A3A',10)+el(-30,-30,30,24,'#A8C060',0)+_n('M0,-100 q6,-30 30,-38','#4A3418',10)+p('M24,-132 q40,-18 60,8 q-34,22 -60,-8Z','#4A7A2A',6)
def khoai(nua=False,khoi_t=None,to=1.0):
    if nua: s=p(f'M{-130*to},-20 C{-110*to},-70 {20*to},-84 {60*to},-60 L{66*to},56 C{0},84 {-104*to},60 {-130*to},-20Z','#8A4A3A',10)+el(62*to,-2,36*to,60,'#F0C060',9)+el(62*to,-2,18*to,34,'#F8DC90',0)
    else: s=p('M-190,0 C-170,-70 -60,-84 40,-66 C130,-70 190,-20 186,10 C150,66 40,78 -60,66 C-140,62 -184,36 -190,0Z','#8A4A3A',10)+_n('M-120,-30 q60,-22 130,-10 M-60,34 q60,12 120,-6','#5A2A20',8)
    if khoi_t is not None: s+=khoi(khoi_t,40,-60,.5,'#E8E0D0')
    return s
def khoi(t,x,y,s=1.0,c='#C8C4BC',n=4,o=.5,nguoc=False):
    m=''
    for i in range(n):
        k=((t*.34+i/n)%1); dy=(380*k if nguoc else -380*k); dx=60*math.sin(k*6+i*2)
        m+=_n(f'M{dx:.0f},{dy:.0f} q40,{-40 if not nguoc else 40} 0,{-90 if not nguoc else 90} q-40,{-40 if not nguoc else 40} 10,{-90 if not nguoc else 90}',c,22+26*k,o*(1-k),'filter="url(#r_mo9)"')
    return g(x,y,s,m)
def thuoc(t,chay=True,dai=1.0):
    L=300*dai; s=p(f'M{-L/2},-22 L{L/2},-16 V18 L{-L/2},24Z','#D8C8A0',8)+_n(f'M{-L/2+60},-20 l18,42 M{L/2-90},-17 l18,36','#9A8A60',5)
    if chay: s+=el(L/2,1,12,18,'#FF7A20',5)+quang_(L/2,0,70,60,'#FF7A20',.6)+khoi(t,L/2+6,-10,.55,n=3)
    return s
def tram(t,sang=0.0,lua=0.0,dai=1.0):
    """khúc trầm: gỗ sẫm vân đen bóng (cỡ 1 ≈ 760×220)"""
    L=380*dai; s=''
    if sang: s+=quang_(0,-20,460*dai,240,'#E8B040',.35*sang*(.85+.15*math.sin(t*2)))
    s+=p(f'M{-L},-60 C{-L*.6},-130 {L*.3},-110 {L},-70 L{L+30},40 C{L*.5},100 {-L*.5},110 {-L},60 C{-L-40},20 {-L-30},-30 {-L},-60Z','#5A3A22',12)
    s+=''.join(_n(f'M{-L+40},{y} C{-L*.3:.0f},{y-30} {L*.2:.0f},{y+34} {L-30},{y-10}',c,w,.95) for y,c,w in((-52,'#1A0E08',18),(-12,'#8A6034',9),(22,'#100804',26),(58,'#7A5430',7)))
    s+=el(L+8,-14,34,62,'#3A2414',9)+el(L+8,-14,18,34,'#140A04',0)
    if lua:
        R=random.Random(4)
        for i in range(12):
            x=-L+30+i*(2*L-60)/11; h=(60+R.randint(0,90))*lua*(1+.3*math.sin(t*13+i*2))
            s+=f'<path d="M{x-30:.0f},70 C{x-44:.0f},20 {x-6:.0f},{40-h*.6:.0f} {x+6*math.sin(t*9+i):.0f},{40-h:.0f} C{x+12:.0f},{40-h*.5:.0f} {x+46:.0f},24 {x+28:.0f},70Z" fill="#FF8A24" opacity=".85"/><path d="M{x-14:.0f},72 C{x-20:.0f},44 {x:.0f},{62-h*.5:.0f} {x+2:.0f},{62-h*.6:.0f} C{x+8:.0f},{62-h*.3:.0f} {x+22:.0f},46 {x+14:.0f},72Z" fill="#FFE080"/>'
        s+=quang_(0,20,L*1.3,220,'#FF7A1A',.55*lua)
    return s
def bep_than(t,lua=1.0): return p('M-300,40 C-280,150 280,150 300,40Z','#2A1A14',11)+el(0,40,300,46,'#120804',9)+''.join(el(x,40+(x%3)*6,34,16,c,0) for x,c in((-220,'#FF6A1A'),(-120,'#FFB040'),(0,'#FF5A10'),(110,'#FF9A30'),(210,'#C83A10')))+quang_(0,20,420,160,'#FF6A1A',.5*lua)
def ao_hoa(x=0):
    s=p('M-110,-170 L-50,-200 Q0,-170 50,-200 L110,-170 L190,-70 L130,-30 L100,-80 L120,180 H-120 L-100,-80 L-130,-30 L-190,-70Z','#C23A32',11)+_n('M0,-176 V176','#8E241F',8)
    R=random.Random(12)
    for _ in range(26):
        a,b=R.randint(-90,86),R.randint(-140,160); s+=''.join(el(a+11*math.cos(i*1.26),b+11*math.sin(i*1.26),8,8,'#F8E0D0',0) for i in range(5))+el(a,b,6,6,'#E8B030',0)
    return s+''.join(el(0,y,9,9,'#F0D890',4) for y in (-110,-40,30,100))
def dua_(run=0.0,t=0):
    d=run*math.sin(t*43)*6
    return ln(f'M-420,{150+d:.0f} L60,{d:.0f}',c=K,w=30)+ln(f'M-420,{150+d:.0f} L60,{d:.0f}',c='#C8A868',w=18)+ln(f'M-400,{220+d:.0f} L64,{26+d:.0f}',c=K,w=30)+ln(f'M-400,{220+d:.0f} L64,{26+d:.0f}',c='#B89450',w=18)
def bat(com=True,x=0,dao=False):
    s=p('M-150,-20 C-140,90 -60,120 0,120 C60,120 140,90 150,-20Z','#C8BCA0',11)+el(0,-20,150,40,'#E8E0CC',9)+_n('M-130,20 q130,50 260,0','#3A5A8A',9,.8)
    if com: s+=p('M-124,-26 C-90,-100 90,-100 124,-26 C60,4 -60,4 -124,-26Z','#F4F0E4',8)+''.join(_n(f'M{a},{-50-(a%37)} l12,4','#C8C0A8',6) for a in range(-80,90,22))
    return s
def manh_bat(): return ''.join(p(d,'#C8BCA0',8) for d in ('M-260,10 L-150,-50 L-120,40Z','M-90,30 L10,-20 L70,50 L-30,70Z','M110,0 L230,-30 L200,60Z','M-180,80 L-110,70 L-140,120Z'))+_n('M-250,20 L-160,-30 M-60,40 L20,0 M130,10 L210,-10','#3A5A8A',8)
def ca_muoi(): return el(0,0,70,62,'#C8C098',10)+el(-20,-20,22,16,'#E8E0C0',0)+p('M-30,-58 L0,-84 L30,-58 L10,-46 L-14,-46Z','#5A6A34',7)+''.join(f'<rect x="{a}" y="{b}" width="10" height="10" fill="#fff"/>' for a,b in((-44,4),(-8,26),(30,-6),(40,32),(-30,38),(10,-30)))
def mam_com(an_do=False):
    s=el(0,40,420,130,'#8A6A34',11)+el(0,28,380,108,'#A8843E',7)+g(-170,0,.6,bat(True))+g(140,20,.5,bat(False))+g(30,-30,.4,bat(False))
    s+=g(160,0,.55,ca_muoi())+g(105,10,.45,ca_muoi())
    if an_do: s+=''.join(el(a,b,11,7,'#F4F0E4',3) for a,b in((-60,80),(20,96),(-280,120),(250,110),(90,70),(-20,40),(330,70)))+_n('M-240,-10 q60,-20 110,10','#F4F0E4',16)
    return s
def don_ganh(x1,y1,x2,y2): return ln(f'M{x1},{y1} L{x2},{y2}',c=K,w=42)+ln(f'M{x1},{y1} L{x2},{y2}',c='#8A6A38',w=28)
def gay_(x1,y1,x2,y2,w=24): return ln(f'M{x1},{y1} L{x2},{y2}',c=K,w=w+12)+ln(f'M{x1},{y1} L{x2},{y2}',c='#6A4A28',w=w)
def duoc(t,x,y,s=1.0,seed=0):
    f=1+.2*math.sin(t*11+seed); h=130*f; lc=18*math.sin(t*7+seed*3)
    m=gay_(0,20,-14,230,22)+quang_(0,-60,230*f,230*f,'#FF8A24',.45)
    m+=f'<path d="M-34,26 C-60,-30 -14,{-h*.6:.0f} {lc:.0f},{-h:.0f} C{26:.0f},{-h*.5:.0f} 56,-24 34,26Z" fill="#FF7A18"/><path d="M-18,28 C-26,-8 -4,{-h*.45:.0f} {lc*.5:.0f},{-h*.6:.0f} C14,{-h*.3:.0f} 30,-6 18,28Z" fill="#FFD860"/>'
    return g(x,y,s,m)
def dau_chan(cut=False,c='#140E08'):
    s=el(0,30,66,56,c,0)
    for i,(a,b) in enumerate(((-66,-40),(-24,-72),(28,-72),(68,-38))):
        if cut and i==0: s+=el(a+10,b+40,16,13,c,0,'opacity=".8"'); continue
        s+=el(a,b,24,32,c,0)+p(f'M{a-8},{b-28} L{a},{b-62} L{a+9},{b-28}Z',c,0)
    return s+_n('M-50,66 q50,26 100,0','#6A5232',7,.8)
def cui_(t,x,y,s=1.0,u=0):
    """que củi đang cháy"""
    return g(x,y,s,gay_(-260,180,60,-40,34)+el(66,-44,30,26,'#FF6A10',0)+quang_(66,-44,220,200,'#FF7A1A',.6)+duoc(t,70,-52,.45))
def tan_lua(t,x,y,n=60,r=520,u=0):
    R=random.Random(17); return ''.join(el(x+R.randint(-r,r)*kep(u*1.6+.15),y+R.randint(-r,r//2)*kep(u*1.6+.15)+90*u*u,R.randint(3,9),R.randint(3,9),R.choice(('#FFB040','#FF6A10','#FFE090')),0,f'opacity="{kep(1.2-u*.6):.2f}"') for _ in range(n))
def hop_thiec(mo=True):
    s=p('M-260,-40 H260 L240,150 H-240Z','#7A7A74',11)+el(-160,60,60,34,'#8A4A24',0,'opacity=".85"')+el(180,100,44,24,'#8A4A24',0,'opacity=".8"')
    if mo: s+=p('M-260,-40 L-200,-230 H320 L260,-40Z','#6A6A66',11)+p('M-220,-36 H220 L200,40 H-200Z','#2A2624',8)+g(0,0,.9,giay_do(0))
    return s
def gui(): return p('M-150,-160 C-200,0 -180,160 -110,220 H110 C180,160 200,0 150,-160Z','#6A5228',11)+''.join(ln(f'M-170,{y} Q0,{y+40} 170,{y}',c='#3A2A12',w=10) for y in (-100,-20,60,140))+el(0,-160,150,44,'#1A1208',11)+p('M-40,-170 C40,-240 160,-200 180,-80 C100,-110 40,-90 -40,-170Z','#7A5A3A',9)
def hu_(t,sang=1.0,rung=0.0,mo=False,rach=False,trong=False):
    if not mo: return H.hu_ngai(t,0,0,1.0,sang=sang,rung=rung)
    s=p('M-92,-112 C-168,-60 -166,70 -104,128 Q0,164 104,128 C166,70 168,-60 92,-112Z','#3A2A22',10)+el(0,-122,96,30,'#120A06',9)
    if rach: s+=p('M-110,-150 L-60,-178 L-40,-122 L-86,-104Z','#8E2420',7)+p('M30,-190 L104,-160 L84,-108 L40,-126Z','#8E2420',7)+p('M-30,-150 L10,-196 L20,-140Z','#8E2420',6)
    if not trong: s+=g(0,-122,.55,ngai(t,sang))
    return s
def dep(): return ''.join(g(x,y,1,el(0,0,56,112,'#4A3220',9)+_n('M-40,-10 Q0,-90 40,-10','#8A6A44',14),r) for x,y,r in((-90,0,-12),(80,30,20)))
def mui_thu(t):
    """mũi đen ẩm áp vào khe"""
    f=1+.06*math.sin(t*9)
    long_=''.join(_n(f'M{(a:=(i*53)%760-380)},{-260+(i*97)%430} q{a*.08:.0f},{36+(i%4)*14} {a*.2:.0f},{70+(i%5)*16}',('#3A4654' if i%3==0 else '#14121C'),6+i%4) for i in range(150))
    return p('M-430,-330 C-160,-420 160,-420 430,-330 C470,-60 380,230 0,300 C-380,230 -470,-60 -430,-330Z','#0B0A11',0)+long_+quang_(0,90,300,120,'#BFD6E6',.25*abs(math.sin(t*4.5)))+f'<g transform="scale({f:.3f})">'+p('M-150,-60 C-120,-130 120,-130 150,-60 C170,30 90,110 0,112 C-90,110 -170,30 -150,-60Z','#17121A',12)+el(-58,-4,34,28,'#030203',0)+el(58,-4,34,28,'#030203',0)+_n('M-90,-78 Q0,-112 90,-78 M0,30 V100','#6A6478',9,.8)+''.join(el(a,b,7,5,'#8A9AB0',0,'opacity=".7"') for a,b in((-100,-30),(-20,-60),(60,-52),(104,-10),(20,60)))+'</g>'

# ---------- kẻ trong rừng ----------
def ke_gay(t,pose='dung',khuon=None,hon=0.0,mat=1.0,mieng=0.0,vien='#8FA8B8'):
    """gầy như bộ xương khoác da, tóc che mặt, tay quá gối, móng cong. gốc ở chân, cao chừng 620.
    pose: dung | cui | bo · khuon: tên nhân vật (mang mặt người đó) · hon 0…1: thân phình dần thành người"""
    da='#77766A'; toi='#4A4A42'; w=1+1.3*hon; lac=6*math.sin(t*1.6)
    def ch(d,r): return ron._ong(d,r*w+16,K)+ron._ong(d,r*w,da)
    hy=0; than_r=0
    if pose=='cui': hy,than_r=90,28
    if pose=='bo': hy,than_r=230,66
    s=ch(f'M-40,{-250+hy*.3:.0f} L-84,-130 L-70,-4',30)+ch(f'M40,{-250+hy*.3:.0f} L96,-138 L74,-4',30)
    s+=ch('M-70,-4 l-60,8 M74,-4 l62,8',20)
    top=f''
    b=ch(f'M0,-250 L0,-430',54)+''.join(_n(f'M{-34*w:.0f},{y} q{34*w:.0f},22 {68*w:.0f},0',toi,9,.95) for y in (-404,-372,-340,-308))+_n('M0,-430 V-260',toi,7,.8)+el(0,-250,46*w,30,da,8)
    for sx in(-1,1):   # tay dài quá gối
        ex=sx*(120+lac*sx)
        b+=ch(f'M{sx*40},-416 L{ex:.0f},-270 L{sx*(96-lac):.0f},-70',22)+el(sx*(96-lac),-66,22*w,28,da,0)
        b+=''.join(mong(sx*(96-lac)+dx,-52,90+sx*16+dx*.3,70*(1-hon*.8),13,'#B8A878') for dx in (-22,0,22))
    dau=ron._ong('M0,-430 L0,-466',44,da)
    mt=''
    if khuon:
        mt=f'<g transform="translate(0,-520) scale(.86)">{ron.mat_nguoi(khuon,bieu="cuoi",mo_mieng=mieng,chop=0)}</g>'
    else:
        mt=p('M-58,-540 C-66,-600 66,-600 58,-540 C62,-490 26,-452 0,-448 C-26,-452 -62,-490 -58,-540Z','#8A887A',8)
        for sx in(-1,1):
            mt+=el(sx*24,-528,18,15,'#050406',0)+(f'<ellipse cx="{sx*24}" cy="-528" rx="22" ry="17" fill="#8CFFC0" opacity="{.45*mat}" filter="url(#r_mo9)"/>' )+el(sx*24,-528,6.5,6.5,'#DFFFE8',0,f'opacity="{mat}"')
        mt+=el(0,-484,12+10*mieng,6+26*mieng,'#0A0406',5)
        toc=''.join(_n(f'M{x},{-590+abs(x)*.3:.0f} C{x*1.5:.0f},-520 {x*1.2+8*math.sin(t*2+x):.0f},-440 {x*1.6:.0f},{-330-abs(x*2)%90}','#0B0A0E',9 if abs(x)>24 else 4,1 if abs(x)>24 else .8) for x in (-64,-52,-40,-28,-6,12,30,42,54,66))
        mt+=toc+p('M-66,-530 C-78,-640 78,-640 66,-530 C40,-586 -40,-586 -66,-530Z','#0B0A0E',6)
    than=_n('M0,-250 L0,-600',vien,1,.0)
    than+=b+dau+mt
    s+=f'<g transform="translate(0,{hy}) rotate({-than_r} 0 -250)">{than}</g>'
    return s
def tay_dai(t,u=0,kep_=False,ngai_=True):
    """cánh tay gầy dài, khuỷu bẻ ngược, móng cong — thò từ phải sang (gốc ở bàn tay)"""
    run=4*math.sin(t*17)
    d=f'M{820},{-420} L{330},{-330+run:.0f} L{40},{-10}'
    s=ron._ong(d,92,K)+ron._ong(d,70,'#6E6D62')+el(330,-330+run,52,46,'#77766A',0)+_n('M800,-414 L350,-336 M310,-312 L70,-40','#9A988A',9,.7)
    for k,(dx,dy,g_) in enumerate(((-70,30,118),(-24,48,98),(26,46,82))):
        s+=ron._ong(f'M{40},{-10} L{dx},{dy}',44,K)+ron._ong(f'M{40},{-10} L{dx},{dy}',28,'#77766A')+mong(dx,dy+8,g_+(14 if kep_ else 0),120,24,'#C8B888')
    if kep_ and ngai_: s+=g(-30,150,.6,ngai(t,1.0))
    return s

# ---------- hổ ----------
def ho_dau(t,hit=0.0):
    f=1+.035*math.sin(t*(9 if hit else 2))
    s=f'<g transform="scale({f:.3f})">'+el(-250,-210,110,120,'#C87A1E',12)+el(250,-210,110,120,'#C87A1E',12)+el(-250,-200,56,62,'#2A1408',0)+el(250,-200,56,62,'#2A1408',0)
    s+=p(xu([(-330,-60),(-260,-240),(0,-300),(260,-240),(330,-60),(300,160),(150,290),(-150,290),(-300,160)],34,40,3),'#C8761C',10)
    s+=''.join(p(d,'#140A06',0) for d in ('M-36,-290 L0,-180 L40,-292Z','M-130,-270 L-60,-170 L-76,-266Z','M130,-270 L60,-170 L76,-266Z','M-330,-60 L-180,-30 L-326,4Z','M330,-60 L180,-30 L326,4Z','M-300,80 L-170,60 L-290,140Z','M300,80 L170,60 L290,140Z'))
    for sx in(-1,1):
        s+=quang_(sx*130,-70,110,70,'#FFC83A',.55)+f'<path d="M{sx*66},-58 Q{sx*130},-126 {sx*206},-92 Q{sx*140},-24 {sx*66},-58Z" fill="#F4C832" stroke="#140A06" stroke-width="12"/><ellipse cx="{sx*130}" cy="-72" rx="9" ry="30" fill="#050302"/>'+el(sx*122,-84,7,7,'#fff',0)
    s+=el(0,110,190,130,'#EDE4CC',10)+p('M-70,30 Q0,0 70,30 L0,104Z','#5A2A20',9)+_n('M0,104 V150 M0,150 q-60,50 -120,20 M0,150 q60,50 120,20','#140A06',11)
    # miệng hé, nanh dài, mí sụp, sẹo cũ: cho dữ hơn
    s+=p('M-118,142 C-60,118 60,118 118,142 C86,238 -86,238 -118,142Z','#1C0406',10)
    s+=''.join(p(f'M{x},{y} L{x+16*k},{y+L} L{x+34*k},{y+4}Z','#F0E8D0',5) for x,y,k,L in((-96,138,1,86),(96,138,-1,86),(-42,128,1,40),(42,128,-1,40)))
    s+=''.join(p(f'M{x},{y} L{x+13*k},{y-46} L{x+26*k},{y-2}Z','#E0D8C0',5) for x,y,k in((-74,216,1),(74,216,-1)))
    s+=''.join(p(f'M{sx*46},-118 L{sx*236},-158 L{sx*214},-104 L{sx*58},-58Z','#2A1006',0) for sx in(-1,1))
    s+=ln('M150,-210 L236,6 M186,-216 L268,-24',c='#5A120A',w=11)
    s+='<path d="M-300,120 C-200,330 200,330 300,120 C260,300 -260,300 -300,120Z" fill="#000" opacity=".35"/>'
    s+=''.join(el(a,b,6,6,'#3A2414',0) for a,b in((-130,90),(-100,120),(-150,130),(130,90),(100,120),(150,130)))
    s+=''.join(_n(f'M{sx*120},{100+k*22} q{sx*130},{-10+k*14} {sx*260},{10+k*40}','#F4F0E4',4,.9) for sx in(-1,1) for k in range(3))
    return s+'</g>'
def ho_than(t):
    """mảng vằn vàng đen lướt ngang (gốc giữa thân, dài chừng 1500)"""
    s=p('M-760,-220 C-500,-340 300,-330 700,-230 C820,-190 800,-20 700,60 C400,200 -400,210 -720,80 C-830,0 -830,-150 -760,-220Z','#C8761C',12)
    R=random.Random(9)
    s+=''.join(p(f'M{x},{-290+R.randint(0,40)} q{R.randint(20,70)},{R.randint(120,200)} {R.randint(-30,30)},{R.randint(260,380)} q{-R.randint(40,80)},{-R.randint(120,200)} {-R.randint(30,60)},{-R.randint(250,340)}Z','#140A06',0) for x in range(-660,660,150))
    return s+el(0,140,520,56,'#EDE4CC',0,'opacity=".9"')

# ---------- khuôn mặt ----------
def mat_nhai(n,bieu='cuoi',mo=0.0,t=0,liec=0.0,xanh=0.0,chop=0.0):
    """mặt người mượn hình: không chớp; xanh>0: con ngươi loé xanh"""
    s=ron.mat_nguoi(n,bieu=bieu,mo_mieng=mo,liec=liec,chop=chop)
    if xanh>0:
        for sx in(-1,1): s+=f'<ellipse cx="{sx*37+liec}" cy="-6" rx="26" ry="18" fill="#8CFFC0" opacity="{.55*xanh:.2f}" filter="url(#r_mo9)" style="mix-blend-mode:screen"/><circle cx="{sx*37+liec}" cy="-7" r="5" fill="#E8FFF0" opacity="{xanh:.2f}"/>'
    return s
def mieng_ngai(t,mo=1.0,dom=1,rang=False,hong=True):
    """cận miệng há, dưới lưỡi có đốm xanh (gốc giữa miệng, cỡ 1 ≈ 900 rộng)"""
    h=90+200*mo
    s=p(f'M-420,0 C-260,{-h*.8:.0f} -80,{-h:.0f} 0,{-h*.78:.0f} C80,{-h:.0f} 260,{-h*.8:.0f} 420,0 C300,{h*1.1:.0f} 120,{h*1.35:.0f} 0,{h*1.35:.0f} C-120,{h*1.35:.0f} -300,{h*1.1:.0f} -420,0Z','#9A4A48' if hong else '#5A3A3A',14)
    s+=p(f'M-350,4 C-220,{-h*.56:.0f} 220,{-h*.56:.0f} 350,4 C250,{h*.9:.0f} 110,{h*1.1:.0f} 0,{h*1.1:.0f} C-110,{h*1.1:.0f} -250,{h*.9:.0f} -350,4Z','#1C0608',10)
    for i,x in enumerate(range(-280,290,70)):
        y=-h*.42+abs(x)*.001*h*1.3; L=(60+(70 if i%2 else 20)) if rang else 58
        s+=p(f'M{x-28},{y:.0f} L{x+28},{y:.0f} L{x+(0 if rang else 22)},{y+L:.0f}'+('' if rang else f' L{x-22},{y+L:.0f}')+'Z','#D8CCA0',6)
        y2=h*.82-abs(x)*.001*h*2.0; s+=p(f'M{x-26},{y2:.0f} L{x+26},{y2:.0f} L{x+(0 if rang else 20)},{y2-L*.8:.0f}'+('' if rang else f' L{x-20},{y2-L*.8:.0f}')+'Z','#C8B888',6)
    s+=p(f'M-200,{h*.62:.0f} C-150,{h*.2:.0f} 150,{h*.2:.0f} 200,{h*.62:.0f} C120,{h*.96:.0f} -120,{h*.96:.0f} -200,{h*.62:.0f}Z','#8A2A30',8)+_n(f'M0,{h*.36:.0f} V{h*.8:.0f}','#5A1418',8)
    k=.4+.6*abs(math.sin(t*3.4))
    for i in range(dom):
        x=(i-(dom-1)/2)*130
        s+=quang_(x,h*.6,170,100,'#7CFFB0',.8*k)+el(x,h*.62,46,28,'#E0FFEA',0,f'opacity="{.55+.45*k:.2f}" filter="url(#r_mo3)"')
    return s
def mat_to(x=0,liec=0.0,mo=1.0,uot=True,c='#4A2A12',trang='#E4D9C8',duc=False):
    """một con mắt người rất to (gốc giữa mắt, cỡ 1 ≈ 660 rộng)"""
    h=150*max(.03,mo)
    d=f'M-330,0 C-200,{-h:.0f} 180,{-h-14:.0f} 330,-8 C180,{h*.85:.0f} -200,{h*.9:.0f} -330,0Z'
    s=f'<clipPath id="c_mt9"><path d="{d}"/></clipPath><path d="{d}" fill="{trang}" stroke="#120808" stroke-width="14"/><g clip-path="url(#c_mt9)">'
    s+=el(liec,0,122,122,c,0)+el(liec,0,52,52,'#070304',0)+el(liec-44,-44,28,20,'#fff',0)+''.join(_n(d_,'#9A2A24',4,.7) for d_ in ('M-322,2 q70,-8 130,14','M322,-6 q-60,8 -110,-12','M-300,26 q70,34 130,36'))
    if duc: s+=el(liec,0,126,126,'#C8D0C8',0,'opacity=".55"')
    s+='</g>'+_n(f'M-326,-6 C-200,{-h-12:.0f} 180,{-h-28:.0f} 326,-14','#241410',30)+_n(f'M-280,{h*.6+46:.0f} q280,{h*.6:.0f} 560,0','#7A4A42',9,.6)
    if uot: s+=f'<path d="M-250,{h*.55+30:.0f} q-18,34 0,48 q18,-14 0,-48Z" fill="#CFE4EA" opacity=".85"/>'
    return s

# ---------- con thú ở các tư thế ----------
def thu_nam(t,quay=1.0,mat=1.0,tho_=1.0):
    """con thú nằm bẹp, đầu gác lên chân trước (gốc ở giữa thân, rộng chừng 700)"""
    f=14*math.sin(t*2.4)*tho_
    s=el(0,150,420,46,'#000',0,'opacity=".45"')
    pts=[(-150,60),(-90,-70-f),(80,-130-f),(250,-80-f),(330,50),(300,140),(0,156),(-170,140)]
    q=xu(pts,30,30,61); s+=_n(q,'#8FB0CC',8,.8)+_m(q,'#0C0C12')
    R=random.Random(7); s+=''.join(_n(f'M{(a:=R.randint(-90,270))},{(b:=R.randint(-90,70))} q22,22 30,{R.randint(34,62)}','#34404E',4,.9) for _ in range(40))
    s+=ron._ong('M180,110 C260,150 340,150 380,110',54,'#0C0C12')
    for x0 in (-300,-130):
        s+=ron._ong(f'M{x0+190},100 Q{x0+80},140 {x0},138',66,'#14121A')+el(x0-10,138,58,34,'#0E0D14',8)+''.join(mong(x0-52+i*30,150,112,46,15) for i in range(3))
    hx,hy=-200,20-f*.5
    h=xu([(-130,-60),(-60,-130),(70,-124),(130,-40),(110,70),(20,120),(-90,104),(-140,30)],28,24,71)
    m=_n(h,'#8FB0CC',8,.85)+_m(h,'#0C0C12')+''.join(_n(f'M{a},-110 q{a*.4:.0f},80 {a*.6:.0f},{170+abs(a)%50}','#17151F',17) for a in (-84,-52,56,92))
    for sx in(-1,1):
        ex=sx*44-14
        m+=f'<ellipse cx="{ex}" cy="-16" rx="38" ry="26" fill="#000" opacity=".6"/>'
        if mat>0.05:
            oh=16*mat
            m+=f'<path d="M{ex-27},-16 Q{ex},{-16-oh*1.4:.0f} {ex+27},-16 Q{ex},{-16+oh:.0f} {ex-27},-16Z" fill="#DCD4C0" stroke="#3A1410" stroke-width="4"/>'+el(ex+6*(1-quay),-16,min(12,oh),min(12,oh),'#5A3010',0)+el(ex+6*(1-quay),-16,min(5,oh),min(5,oh),'#050203',0)+el(ex-5,-21,4,4,'#fff',0)
        else: m+=_n(f'M{ex-27},-16 q27,14 54,0','#8A7A6A',7)
        m+=f'<path d="M{ex+sx*14},2 q-8,16 0,23 q8,-7 0,-23Z" fill="#CFE4EA" opacity=".85"/>'
    m+=el(-16,44,34,22,'#22202A',6)+el(-30,42,8,6,'#050306',0)+el(-2,42,8,6,'#050306',0)+_n('M-52,78 q36,16 76,0','#4A1A1E',9)
    return s+f'<g transform="translate({hx},{hy:.0f}) rotate({-8+6*math.sin(t*.9):.1f})">{m}</g>'
def chan_dat(t,cut=True):
    """bàn chân trước trái đặt xuống: ba móng, ngón ngoài cùng cụt (gốc ở cổ chân)"""
    s=ron._ong('M340,-520 C200,-300 90,-160 0,-20',196,'#0C0C12')+''.join(_n(f'M{300-i*40},{-470+i*62} q{-20},30 {-52},{44+i%3*16}','#34404E',6,.9) for i in range(8))
    s+=p(xu([(-150,-40),(0,-80),(150,-30),(170,60),(60,104),(-90,100),(-170,40)],22,26,81),'#0E0D14',8)
    for i,dx in enumerate((-96,-28,40,108)):
        if i==0 and cut: s+=el(dx-6,62,40,34,'#14121A',7)+ln(f'M{dx-26},{56} q20,-14 42,2',c='#6A5A60',w=6); continue
        s+=el(dx,82,40,44,'#14121A',7)+mong(dx,108,96-dx*.08,104,28)
    return s
