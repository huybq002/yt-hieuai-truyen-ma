"""Hình cận RỢN theo lời kể: mỗi hàm vẽ đúng một chi tiết mà người dẫn chuyện đang nói.
Toạ độ khung 1920×1080 (hàm có tên khung_…) hoặc quanh gốc (0,0). t = giây, u = giây từ đầu góc máy."""
import math,random
from nhanvat import K,p,ln,el,C as NV
from dien import kep,em,nhieu,tho
import ron,hinh_tap as H
g=H.g
mo=ron._mo; net=ron._net
XAM='#8E9A93'; XAM_TOI='#4A5755'

# ---------- NGƯỜI NHÌN TỪ SAU LƯNG ----------
def dung_lung(n,x,y,s,t,di=0.0,gui=False,tay_go=None,om=False):
    """người đứng/đi quay lưng, chân ở (x,y), cao chừng 440. di: 0..1 biên độ bước; gui: đeo gùi; tay_go 0..1: tay phải giơ gõ"""
    c=NV[n]; toc,ao,ao2,quan,da=c['toc'],c['ao'],c['ao2'],c['quan'],'#D8A887'
    b=math.sin(t*5.2)*di; m=''
    for sx in(-1,1):
        k=sx*b; m+=p(f'M{sx*6},-150 L{sx*50},-150 L{sx*44+k*3},{-22-max(0,k)*16:.0f} L{sx*12+k*3},{-22-max(0,k)*16:.0f}Z',quan,7)+el(sx*28+k*3,-12-max(0,k)*16,20,11,da,5)
    # tay
    for sx in(-1,1):
        if sx==1 and tay_go is not None:
            v=tay_go; m+=p(f'M44,-318 L92,-330 L{128},{-392-26*v:.0f} L{98},{-408-26*v:.0f}Z',ao,7)+el(116,-410-26*v,19,19,da,5); continue
        if om: m+=p(f'M{sx*50},-318 C{sx*92},-300 {sx*98},-240 {sx*66},-214 L{sx*50},-240Z',ao,7); continue
        k=b*16*sx; m+=p(f'M{sx*48},-322 C{sx*86},-300 {sx*88+k},-240 {sx*82+k},-186 L{sx*56+k},-188 L{sx*50},-250Z',ao,7)+el(sx*69+k,-178,14,16,da,5)
    m+=p('M-30,-342 C-64,-330 -70,-250 -68,-130 Q0,-108 68,-130 C70,-250 64,-330 30,-342Z',ao,8)+ln('M-67,-146 Q0,-124 67,-146',c=ao2,w=8)+ln('M0,-330 Q5,-240 0,-122',c=ao2,w=4)
    if gui: m+=p('M-54,-310 L54,-310 L40,-176 Q0,-162 -40,-176Z','#7A5A34',7)+''.join(ln(f'M{-52+i*3},{-286+i*26} Q0,{-274+i*26} {52-i*3},{-286+i*26}',c='#4A341C',w=4) for i in range(5))+el(0,-310,54,12,'#2A1C10',6)
    m+=p('M-18,-368 h36 v30 h-36Z',da,5)
    d=el(-55,-396,9,14,da,5)+el(55,-396,9,14,da,5)
    if c.get('toc_kieu') in('toc_dai','ma'): d+=p('M-54,-420 C-66,-340 -52,-280 -36,-254 Q0,-240 36,-254 C52,-280 66,-340 54,-420Z',toc,6)
    d+=p('M-54,-384 C-66,-440 -36,-466 0,-466 C36,-466 66,-440 54,-384 C56,-364 44,-352 30,-354 C12,-346 -12,-346 -30,-354 C-44,-352 -56,-364 -54,-384Z',toc,7)+ln('M-2,-460 Q-6,-410 0,-370',c='#4A3A40',w=3)
    m+=f'<g transform="rotate({1.6*math.sin(t*2.6)*di+1.2*nhieu(t,.3,3):.1f} 0 -350)">{d}</g>'
    m+=ln('M20,-464 C50,-458 64,-430 55,-392 M34,-338 C60,-320 68,-250 66,-150',c='#A8CCDC',w=5,e='opacity=".6"')
    return el(x,y,90*s,13*s,'#000',0,'opacity=".4"')+f'<g transform="translate({x},{y-abs(b)*6*s:.1f}) scale({s})">{m}</g>'

# ---------- BỤI CÂY CHE TRƯỚC MẶT ----------
def bui(t,mo_=0.0,seed=3,dam=1.0):
    """cành lá đen sát ống kính, mọc từ hai mép khung; mo_ 0..1: vạch sang hai bên"""
    R=random.Random(seed); s=''
    for i in range(int(15*dam)):
        sx=-1 if i%2 else 1; x=960+sx*(1000+mo_*130); y=R.uniform(-60,1090); dai=R.uniform(330,640); a=(180 if sx>0 else 0)+R.uniform(-26,26)*sx+1.6*math.sin(t*1.1+i); m=f'M0,0 Q{dai*.5:.0f},{R.uniform(-60,60):.0f} {dai:.0f},0'
        m=f'<path d="{m}" stroke="#04060A" stroke-width="{R.uniform(8,15):.0f}" fill="none" stroke-linecap="round"/>'
        for k in range(9):
            q=dai*(.2+.8*k/8); l=R.uniform(80,150); b=(-1 if k%2 else 1)*R.uniform(28,60) if k<8 else 0
            m+=f'<path d="M0,0 Q{l*.45:.0f},{-l*.24:.0f} {l:.0f},0 Q{l*.45:.0f},{l*.24:.0f} 0,0Z" fill="{R.choice(("#05070A","#070B10","#0A1015"))}" stroke="#15212A" stroke-width="2.5" transform="translate({q:.0f},0) rotate({b+3*math.sin(t*1.4+k+i):.1f})"/>'
        s+=f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.1f})">{m}</g>'
    return s
# ---------- MA ----------
def lung_ma(t,x=0,y=0,s=1.0,nhai=0.0,quay=0.0):
    """ma ngồi xổm quay lưng: gai sống lưng, bả vai, tóc bết. chân ở (0,0), cao chừng 560. nhai: độ giật vai khi nhai"""
    da='url(#r_da)'; r=nhai*5*math.sin(t*15); R=random.Random(4)
    m=el(0,6,250,26,'#000',0,'opacity=".55"')
    for sx in(-1,1):   # đùi, bàn chân, tay chống
        m+=ron._khuc(70*sx,-90,214*sx,-196,30,20)+ron._khuc(214*sx,-196,150*sx,-14,20,14)+p(f'M{128*sx},-22 Q{196*sx},-20 {226*sx},6 L{120*sx},10Z',da,6)
    m+=p('M-120,-150 L-108,-60 L-84,-96 L-56,-30 L-24,-80 L6,-22 L34,-76 L66,-34 L90,-92 L116,-54 L124,-150 Q0,-196 -120,-150Z','#1B1E1B',7)
    m+=f'<g transform="translate(0,{r:.1f})">'
    m+=p('M-112,-140 C-150,-250 -170,-372 -128,-428 C-70,-474 70,-474 128,-428 C170,-372 150,-250 112,-140 Q0,-106 -112,-140Z',da,9)
    for sx in(-1,1):
        m+=mo(f'M{sx*30},-400 C{sx*110},-410 {sx*132},-352 {sx*96},-290 C{sx*66},-276 {sx*40},-318 {sx*30},-400Z','#2C3936',.72,9)+net(f'M{sx*34},-404 C{sx*112},-414 {sx*134},-352 {sx*96},-288 Q{sx*66},-284 {sx*44},-326','#20292B',6,.9)
        for i in range(6): m+=net(f'M{sx*20},{-296+i*25} Q{sx*74},{-306+i*25} {sx*(122-i*4)},{-268+i*25}','#26332F',7,.75)+net(f'M{sx*24},{-304+i*25} Q{sx*74},{-314+i*25} {sx*(116-i*4)},{-279+i*25}','#C3C9BC',3,.4)
    for i in range(12): m+=el(4*math.sin(i*.9),-428+i*25,12+(i%2),9,'#B9C0B2',5)+f'<ellipse cx="{4*math.sin(i*.9)-3:.0f}" cy="{-431+i*25}" rx="5" ry="3" fill="#E6EADC" opacity=".8"/>'
    m+=''.join(net(f'M{R.randint(-110,110)},{R.randint(-400,-170)} l{R.randint(-16,16)},{R.randint(16,44)}','#6B2F2C',4,.5) for _ in range(9))
    for sx in(-1,1): m+=ron._khuc(122*sx,-410,190*sx,-300,25,17)
    m+=f'<g transform="translate({quay*40:.0f},{-448+r*1.4:.0f}) rotate({quay*16+r*.9:.1f})">'+p('M-84,30 C-104,-60 -60,-112 0,-112 C60,-112 104,-60 84,30 C70,86 40,96 0,92 C-40,96 -70,86 -84,30Z','#0C0E10',7)
    m+=''.join(net(f'M{R.uniform(-80,80):.0f},{R.uniform(-70,20):.0f} q{R.uniform(-20,20):.0f},{R.uniform(50,90):.0f} {R.uniform(-26,26):.0f},{R.uniform(110,190):.0f}','#0C0E10' if i%3 else '#2A3438',R.uniform(3,8)) for i in range(26))+'</g></g>'
    return f'<g transform="translate({x},{y}) scale({s})"><g filter="url(#r_vien)"><g filter="url(#r_ban)">{m}</g></g></g>'
def tuong_lung(x,y,s):
    """tượng gỗ nhìn từ phía sau: lưng, tóc khắc dài, khuỷu gỗ hai bên"""
    t=ron._go('M-118,-146 L-112,4 Q0,26 112,4 L118,-146Z')+ron._go('M-150,-300 L-112,-306 L-60,-170 L-100,-150Z M150,-300 L112,-306 L60,-170 L100,-150Z')
    t+=''.join(ron._go(f'M{sx*46},-374 L{sx*122},-312 L{sx*112},-270 L{sx*40},-330Z') for sx in(-1,1))+ron._go('M-56,-378 C-72,-300 -66,-220 -74,-150 Q0,-120 74,-150 C66,-220 72,-300 56,-378Z')
    t+=ron._go('M-68,-460 C-76,-536 -38,-562 0,-562 C38,-562 76,-536 68,-460 C70,-380 66,-300 50,-250 Q0,-226 -50,-250 C-66,-300 -70,-380 -68,-460Z')+net('M0,-556 L0,-240 M-26,-550 Q-44,-420 -30,-246 M26,-550 Q44,-420 30,-246 M-50,-520 Q-62,-400 -46,-270 M50,-520 Q62,-400 46,-270','#241811',5,.8)
    return f'<g transform="translate({x},{y}) scale({s})"><g filter="url(#r_vien)"><g filter="url(#r_go)">{t.replace("url(#r_gomau)","url(#r_gomoi)")}</g></g></g>'
def mat_duc(x,y,r,lia=0.0,ho=1.0):
    """nhãn cầu người chết: đục như sữa, mí trên sụp, con ngươi mờ; lia -1..1 hướng nhìn"""
    cx=x+lia*r*.4; h=r*.78*ho
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{h:.1f}" fill="#A3AC99" stroke="#0C0507" stroke-width="{r*.14:.1f}"/>'
        f'<circle cx="{cx:.1f}" cy="{y+r*.1:.1f}" r="{min(r*.44,h):.1f}" fill="#C9D0C0"/><circle cx="{cx:.1f}" cy="{y+r*.1:.1f}" r="{r*.16:.1f}" fill="#5E6E67"/>'
        f'<path d="M{x-r*1.1:.1f},{y-r*.05:.1f} Q{x},{y-r*.62:.1f} {x+r*1.1:.1f},{y-r*.12:.1f} L{x+r*1.1:.1f},{y-r*1.1:.1f} L{x-r*1.1:.1f},{y-r*1.1:.1f}Z" fill="#140C10"/>'
        +net(f'M{x-r*.9:.1f},{y+r*.2:.1f} l{r*.4:.1f},{r*.1:.1f} M{x+r*.9:.1f},{y+r*.16:.1f} l{-r*.36:.1f},{r*.16:.1f}','#7E3230',r*.07,.8))
def than_ma(t,tay=True):
    """cổ, vai, ngực xương của ma, vẽ theo thước của đầu ma (cằm ở y=122). Cận mặt ma LUÔN kèm lớp này, không để cái đầu trôi"""
    da='url(#r_da)'; h=2.2*math.sin(t*1.5); R=random.Random(8); m=''
    for sx in(-1,1):
        if tay: m+=ron._khuc(150*sx,238+h,196*sx,470,30,20)
    m+=p(f'M-34,70 C-30,130 -34,170 -58,196 L58,196 C34,170 30,130 34,70Z',da,7)+net('M-20,112 C-18,150 -12,176 -4,196 M20,112 C18,150 12,176 4,196 M-30,120 l-6,60 M30,120 l6,60','#26332F',5,.9)
    m+=p(f'M-58,{184+h:.1f} C-120,{196+h:.1f} -176,{204+h:.1f} -178,{246+h:.1f} C-150,320 -138,400 -128,560 L128,560 C138,400 150,320 178,{246+h:.1f} C176,{204+h:.1f} 120,{196+h:.1f} 58,{184+h:.1f} Q0,214 -58,{184+h:.1f}Z',da,8)
    for sx in(-1,1):
        m+=net(f'M{sx*10},{218+h:.1f} Q{sx*70},{196+h:.1f} {sx*156},{222+h:.1f}','#26332F',9,.95)+net(f'M{sx*12},{211+h:.1f} Q{sx*70},{189+h:.1f} {sx*150},{214+h:.1f}','#C3C9BC',3,.5)+mo(f'M{sx*24},232 Q{sx*70},214 {sx*130},236 Q{sx*70},256 {sx*24},232Z','#1C2826',.7,3)
        for i in range(6): m+=net(f'M{sx*10},{264+i*36} Q{sx*66},{250+i*36} {sx*(132-i*3)},{292+i*36}','#232F2C',8,.85)+net(f'M{sx*12},{256+i*36} Q{sx*66},{242+i*36} {sx*(126-i*3)},{281+i*36}','#C3C9BC',3,.42)
    m+=net('M0,226 L0,540','#232F2C',7,.9)
    for sx in(-1,1): m+=f'<g transform="scale({sx},1)">'+p(f'M178,{240+h:.0f} C176,204 128,196 96,190 L70,300 L92,286 L84,392 L108,352 L112,470 L132,410 L140,560 L190,560 L196,330Z','#1E2320',7)+net('M150,230 q-10,60 6,130 M120,216 l-14,60','#0E1110',5)+'</g>'
    m+=''.join(net(f'M{sx*R.uniform(52,84):.0f},{R.uniform(-20,40):.0f} q{sx*R.uniform(4,22):.0f},{R.uniform(80,130):.0f} {sx*R.uniform(-6,26):.0f},{R.uniform(180,300):.0f}','#0C0E10',R.uniform(3,8)) for sx in(-1,1) for _ in range(7))
    return m
def nguoi_can(n,t,s=3.0,x=0,y=0,rot=0,**k):
    """cận mặt CÓ vai áo (đầu gắn vào thân)"""
    from dao_dien import vai_ao
    return vai_ao(n,x,y,s)+f'<g transform="translate({x:.1f},{y+3*tho(t):.1f}) scale({s},{s*1.06:.3f}) rotate({rot})">{ron.mat_nguoi(n,**k)}</g>'
def dau_duc(t,mieng=.1,lia=0.0,mo_=1.0,seed=5):
    """đầu ma có hai con mắt trắng đục trong hốc (đúng lời kể “con mắt đục”)"""
    s=ron.dau_ma(seed,mieng,0)
    i=s.index('<path d="M-80,-40 C-96')   # mắt nằm dưới lớp tóc
    return s[:i]+(mat_duc(-33,-17,16.5,lia,mo_)+mat_duc(33,-14,16.5,lia,mo_) if mo_>.03 else '')+s[i:]
def khung_mat(t,u,lia=0.0,guong=True,mo_=1.0):
    """cận hết cỡ MỘT con mắt đục: gân, nếp da, bóng người nấp phản trong con ngươi. Vẽ quanh (0,0), rộng cỡ màn hình"""
    R=random.Random(12); da='#77837D'
    s=f'<rect x="-1200" y="-800" width="2400" height="1600" fill="{da}"/>'
    s+=mo('M-1200,-800 H1200 V-420 Q500,-560 0,-420 Q-560,-320 -1200,-520Z','#39443F',.9,30)+mo('M-1200,800 H1200 V330 Q500,520 0,400 Q-560,300 -1200,480Z','#414C47',.8,30)
    for i in range(46):
        a=R.uniform(0,6.28); d=R.uniform(480,900); x,y=math.cos(a)*d*1.1,math.sin(a)*d*.62; s+=net(f'M{x:.0f},{y:.0f} l{R.randint(-60,60)},{R.randint(-26,26)} l{R.randint(-50,50)},{R.randint(-30,30)}','#33403B',R.uniform(3,8),.7)
    s+=mo('M-620,20 C-460,-330 420,-370 620,0 C480,330 -420,370 -620,20Z','#23151B',.95,30)+mo('M-560,20 C-400,-280 380,-300 560,0 C420,280 -380,300 -560,20Z','#3A1C24',.85,9)
    h=max(.02,mo_)
    s+=f'<clipPath id="mk"><path d="M-470,10 C-300,{-300*h:.0f} 300,{-310*h:.0f} 480,0 C320,{235*h:.0f} -300,{245*h:.0f} -470,10Z"/></clipPath><g clip-path="url(#mk)"><rect x="-600" y="-400" width="1200" height="800" fill="#C3CAB8"/>'
    for i in range(34):
        a=R.uniform(0,6.28); x,y=math.cos(a)*470,math.sin(a)*250; s+=net(f'M{x:.0f},{y:.0f} q{-x*.18+R.randint(-30,30):.0f},{-y*.14+R.randint(-26,26):.0f} {-x*R.uniform(.3,.55):.0f},{-y*R.uniform(.3,.5):.0f}','#8A3A38',R.uniform(2,6),.6)
    cx=lia*190
    s+=f'<circle cx="{cx:.0f}" cy="0" r="205" fill="#4E5F59"/><circle cx="{cx:.0f}" cy="0" r="192" fill="#93A69D"/>'+''.join(net(f'M{cx+math.cos(a/36*6.283)*78:.0f},{math.sin(a/36*6.283)*78:.0f} L{cx+math.cos(a/36*6.283+.05)*184:.0f},{math.sin(a/36*6.283+.05)*184:.0f}','#6D8078',5,.7) for a in range(36))
    s+=f'<circle cx="{cx:.0f}" cy="0" r="104" fill="#141C1C"/>'
    if guong:   # trong con ngươi: bụi cây và người đang nấp
        o=em((u-.5)/.5)
        s+=f'<g opacity="{o:.2f}" transform="translate({cx:.0f},6)"><ellipse cx="0" cy="20" rx="86" ry="72" fill="#25404C"/>'+el(0,6,24,28,'#C9A68C',4)+p('M-25,0 C-30,-32 30,-32 25,0 Q0,-14 -25,0Z','#120C0A',3)+''.join(el(a,6,4,5,'#0A0606',0) for a in(-9,9))+''.join(net(f'M{a},84 Q{a*.8:.0f},40 {a*.55+b:.0f},{c}','#071014',7) for a,b,c in((-70,8,10),(-46,-6,24),(-20,0,40),(24,4,36),(48,0,16),(72,-6,6)))+'</g>'
    s+=f'<ellipse cx="{cx:.0f}" cy="0" rx="205" ry="205" fill="#DCE4D4" opacity=".24"/><ellipse cx="{cx-70:.0f}" cy="-84" rx="46" ry="26" fill="#fff" opacity=".75" transform="rotate(-24 {cx-70:.0f} -84)"/>'
    s+=mo('M-600,-400 H600 V-150 Q0,-250 -600,-60Z','#120A10',.75,30)+'</g>'
    s+=net(f'M-470,10 C-300,{-300*h:.0f} 300,{-310*h:.0f} 480,0','#0B0608',30)+net(f'M-470,10 C-300,{245*h:.0f} 320,{235*h:.0f} 480,0','#2A161A',15)
    s+=''.join(net(f'M{-420+i*70},{(-60-abs(6-i)*-14-190*h+22)*.95:.0f} q{(i-6)*5},-40 {(i-6)*13},-74','#0B0608',8) for i in range(1,12,2))
    s+=''.join(net(f'M{R.randint(-1000,900)},-800 q{R.randint(-90,90)},400 {R.randint(-160,160)},{R.randint(560,1000)}','#0A0C0E',R.uniform(7,24)) for _ in range(9))
    return s
def khung_mieng(t,u,nhai=1.0,com=True):
    """cận hết cỡ nửa mặt dưới: môi tím nứt, răng vỡ. nhai>0: hàm đưa qua lại, cơm lẫn sạn rơi ra. Vẽ quanh (0,0)"""
    R=random.Random(21); v=(.5+.5*math.sin(t*7.4))*nhai if nhai else .05; ng=nhai*30*math.sin(t*3.7); h=26+150*v
    s='<radialGradient id="kmg" gradientUnits="userSpaceOnUse" cx="0" cy="40" r="980"><stop offset="0" stop-color="#8C9790"/><stop offset=".45" stop-color="#65716B"/><stop offset="1" stop-color="#1A2321"/></radialGradient><rect x="-1200" y="-800" width="2400" height="1600" fill="url(#kmg)"/>'
    for sx in(-1,1): s+=mo(f'M{sx*430},-520 C{sx*340},-240 {sx*520},60 {sx*400},420 C{sx*560},360 {sx*760},0 {sx*640},-480Z','#1E2927',.8,30)+net(f'M{sx*200},-330 Q{sx*400},-190 {sx*430},60','#2E3B37',13,.7)
    s+=mo('M-150,-600 C-190,-440 -120,-378 0,-368 C120,-378 190,-440 150,-600Z','#4E5A55',.9,9)+net('M-150,-560 C-196,-430 -120,-376 -60,-372 M150,-560 C196,-430 120,-376 60,-372','#1E2826',11)+el(-62,-420,42,20,'#090B0B',0)+el(62,-420,42,20,'#090B0B',0)+mo('M-30,-350 L30,-350 L20,-200 L-20,-200Z','#46524D',.7,9)
    for i in range(54): s+=net(f'M{R.randint(-800,800)},{R.choice((R.randint(-700,-250),R.randint(330,760)))} l{R.randint(-50,50)},{R.randint(-30,50)} l{R.randint(-40,40)},{R.randint(-10,50)}','#2C3834',R.uniform(3,7),.7)
    s+=mo(f'M-300,{170+h*.8:.0f} Q0,{250+h:.0f} 300,{170+h*.8:.0f} Q160,{330+h:.0f} 0,{330+h:.0f} Q-160,{330+h:.0f} -300,{170+h*.8:.0f}Z','#333F3B',.8,30)
    day=f'M-340,-46 C-190,-120 190,-120 340,-46 C{300+ng:.0f},{30+h*.9:.0f} {170+ng:.0f},{70+h*1.2:.0f} {ng:.0f},{74+h*1.2:.0f} C{-170+ng:.0f},{70+h*1.2:.0f} {-300+ng:.0f},{30+h*.9:.0f} -340,-46Z'
    s+=f'<clipPath id="kmc"><path d="{day}"/></clipPath><path d="{day}" fill="#080204" stroke="#120709" stroke-width="16"/><g clip-path="url(#kmc)">'
    s+=mo(f'M{-190+ng:.0f},{90+h:.0f} Q{ng:.0f},{-20+h*.7:.0f} {190+ng:.0f},{90+h:.0f} L{ng:.0f},{260+h:.0f}Z','#4A2330',.9,9)
    if com:
        for i in range(80):
            a,b=R.uniform(-230,230),R.uniform(0,1)**.7; y=10+b*(30+h); x=a+ng*b+12*math.sin(t*9+i); c=R.choice(("#DAD5BF","#CFC8AA","#B5AD8C","#5A4634","#2E241C")); s+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{19 if c>"#A" else 13}" ry="{10 if c>"#A" else 11}" fill="{c}" stroke="#2A2018" stroke-width="2" transform="rotate({R.randint(-80,80)+20*math.sin(t*8+i):.0f} {x:.0f} {y:.0f})"/>'
    for x in range(-250,251,50):
        if x in(-100,150): continue
        l=R.randint(74,118); s+=p(f'M{x-22},-130 L{x+22},-130 L{x+R.randint(8,19)},{-104+l-20} L{x+R.randint(-6,4)},{-104+l-R.randint(8,24)-14} L{x-R.randint(10,19)},{-104+l-22}Z',R.choice(('#A89C6E','#8F845C','#6E6444')),6)+net(f'M{x-6},-96 l3,40','#3E3420',4,.7)
    for x in range(-210,211,50):
        if x==40: continue
        l=R.randint(50,84); y=84+h*1.12-abs(x)*.13; s+=p(f'M{x-21+ng:.0f},{y+30:.0f} L{x+21+ng:.0f},{y+30:.0f} L{x+14+ng:.0f},{y-l:.0f} L{x+2+ng:.0f},{y-l+R.randint(4,18):.0f} L{x-13+ng:.0f},{y-l+4:.0f}Z',R.choice(('#988C60','#7F744E','#5E5438')),6)
    s+='</g>'
    d1=f'M-352,-52 C{-300+ng:.0f},{26+h*.9:.0f} {-180+ng:.0f},{66+h*1.2:.0f} {ng:.0f},{70+h*1.2:.0f} C{180+ng:.0f},{66+h*1.2:.0f} {300+ng:.0f},{26+h*.9:.0f} 352,-52 C{350+ng:.0f},{60+h*.95:.0f} {200+ng:.0f},{128+h*1.24:.0f} {ng:.0f},{130+h*1.24:.0f} C{-200+ng:.0f},{128+h*1.24:.0f} {-350+ng:.0f},{60+h*.95:.0f} -352,-52Z'
    s+=p(d1,'#4B3A52',8)+net(''.join(f'M{x+ng:.0f},{78+h*1.18-abs(x)*.16:.0f} l{R.randint(-8,8)},{R.randint(26,40)} ' for x in range(-180,181,40)),'#1C0F20',6)
    s+=p('M-362,-50 C-250,-140 -120,-150 0,-122 C120,-150 250,-140 362,-50 C230,-98 120,-100 0,-88 C-120,-100 -230,-98 -362,-50Z','#57455E',8)+net('M-230,-118 l8,28 M-150,-130 l-4,34 M-60,-128 l6,34 M40,-124 l-4,32 M130,-132 l8,34 M220,-120 l-6,28','#1C0F20',6)+net('M-250,-108 Q-120,-138 0,-108 Q120,-138 250,-108','#8A7892',5,.45)
    s+=net('M-362,-50 l-46,26 M362,-50 l44,30 M-366,-54 l-40,-22','#1E2826',9)
    s+=''.join(f'<ellipse cx="{a}" cy="{b}" rx="18" ry="9" fill="#E4DFCA" stroke="#5E5844" stroke-width="3" transform="rotate({c} {a} {b})"/>' for a,b,c in((-292,-104,30),(214,-150,-20),(330,16,60),(-250,60,70)))
    if com and nhai:
        for i in range(20):
            k=(t*1.1+i*.137)%1; a=-290+i*31+ng; y=150+h+k*k*620; to=i%3; s+=f'<ellipse cx="{a+20*math.sin(i):.0f}" cy="{y:.0f}" rx="{16 if to else 11}" ry="{9 if to else 10}" fill="{"#D9D4BE" if to else "#2E261E"}" stroke="#2A2018" stroke-width="2" opacity="{min(1,k*6):.2f}" transform="rotate({i*40+k*300:.0f} {a:.0f} {y:.0f})"/>'
    return s
def tro_bay(t,n=60,seed=6):
    """tro xám bay lên"""
    R=random.Random(seed); s=''
    for i in range(n):
        v=R.uniform(50,130); y=1120-((R.uniform(0,1200)+v*t)%1240); x=R.uniform(0,1920)+34*math.sin(t*.8+i); s+=f'<path d="M-8,0 L2,-7 L9,2 L-2,7Z" fill="{R.choice(("#A9B0A6","#7D8781","#D2D6CB"))}" opacity="{R.uniform(.3,.85):.2f}" transform="translate({x:.0f},{y:.0f}) rotate({t*60+i*50:.0f}) scale({R.uniform(.6,1.9):.2f})"/>'
    return s
def tay_boc(t,x,y,s=1.0,nam=0.0,r=90,com=True):
    """bàn tay ma nắm cơm: nam 0 xoè → 1 bóp chặt; cổ tay ở (x,y), ngón hướng r độ"""
    m=''; da='#95A199'; toi='#5C6964'
    ct=lambda i:(-39+26*i,(-30,-10,8,26)[i],(92,112,116,98)[i])
    m+=p('M-34,-230 L34,-230 L30,-60 L44,30 Q0,64 -50,30 L-32,-60Z',da,8)+net('M-10,-220 L-14,-60 M10,-220 L12,-50 M-30,20 L-22,-50 M-4,30 L-4,-40 M22,26 L16,-46','#3A4844',5,.85)+el(0,-62,31,17,da,5)
    if com: m+=g(6,92-6*nam,1.12-.12*nam,0,p('M-70,16 C-78,-40 -34,-66 4,-64 C44,-64 78,-34 68,18 Q40,58 0,56 Q-44,58 -70,16Z','#DDD8C2',7)+H.com_hat(0,-4,54,42,54,9))
    for i in range(4):
        x0,lech,l=ct(i); a=math.radians(lech*(1-.5*nam)); a2=a-math.radians(lech*(.7+1.0*nam)); l1,l2=l*.62,l*(.72-.18*nam); x2,y2=x0+math.sin(a)*l1,34+math.cos(a)*l1; x3,y3=x2+math.sin(a2)*l2,y2+math.cos(a2)*l2
        m+=ron._khuc(x0,30,x2,y2,14,10,da)+ron._khuc(x2,y2,x3,y3,10,7,da)+el(f'{x2:.0f}',f'{y2:.0f}',13,12,'#A9B3AA',5)+p(f'M{x3-7:.0f},{y3-4:.0f} L{x3+7:.0f},{y3-4:.0f} L{x3+math.sin(a2)*24:.0f},{y3+30:.0f}Z','#1A0F10',3)
    a=math.radians(64-40*nam); x2,y2=40+math.sin(a)*62,4+math.cos(a)*62; x3,y3=x2+math.sin(a-1.0*nam)*52,y2+math.cos(a-1.0*nam)*52
    m+=ron._khuc(34,0,x2,y2,16,12,da)+ron._khuc(x2,y2,x3,y3,12,8,da)+p(f'M{x3-8:.0f},{y3-3:.0f} L{x3+8:.0f},{y3-3:.0f} L{x3+2:.0f},{y3+28:.0f}Z','#1A0F10',3)
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r-90:.1f}) scale({s})"><g filter="url(#r_ban)">{m}</g>'+ln('M40,-226 L36,-64',c='#BFE0EC',w=6,e='opacity=".6"')+'</g>'
def hat_roi(t,x,y,n=9,cham=1.0,cao=520):
    """hạt cơm rơi từng hạt từ kẽ tay"""
    s=''
    for i in range(n):
        k=((t*.62*cham+i/n)%1); s+=f'<ellipse cx="{x+30*math.sin(i*2.4):.0f}" cy="{y+k*k*cao:.0f}" rx="12" ry="6.5" fill="#F4F1E0" stroke="#9A957C" stroke-width="1.6" opacity="{min(1,(1-k)*5):.2f}" transform="rotate({i*47+k*260:.0f} {x+30*math.sin(i*2.4):.0f} {y+k*k*cao:.0f})"/>'
    return s
def nam_tay_ma(x,y,s=1.0,r=0):
    """nắm tay ma gõ, cẳng tay xương ở phía phải"""
    m=ron._khuc(30,0,470,-40,30,40,XAM)+ln('M70,-6 L420,-36 M70,10 L420,4',c='#3A4844',w=6)+p('M-62,-50 C-20,-78 40,-62 58,-30 L58,34 C34,62 -30,68 -64,46 C-92,20 -90,-28 -62,-50Z',XAM,9)
    m+=''.join(el(-66,a,17,14,'#A9B3AA',6)+ln(f'M-52,{a+15} q30,-4 62,2',c='#26332F',w=6) for a in(-34,-4,26))+p('M-24,-58 q42,-8 48,24 q-26,18 -56,0Z','#A9B3AA',7)
    return g(x,y,s,r,f'<g filter="url(#r_vien)"><g filter="url(#r_ban)">{m}</g></g>')
# ---------- NGƯỜI SỢ ----------
def bit_tai(t,n='din',bieu='khoc',run=5):
    """nhắm nghiền, hai bàn tay ép chặt hai tai; có vai áo"""
    d=run*math.sin(t*46); m=nguoi_can(n,t,2.75,d,-70,bieu=bieu,mo_mieng=.5+.3*math.sin(t*11))
    return m+''.join(f'<g transform="translate({sx*262+d:.1f},84) rotate({-sx*9}) scale({sx*.92},1)">{H.tay(0,0,1.08,0,nam=.1,dai=1.9)}</g>' for sx in(-1,1))
def bit_mieng(t,n='din',run=3,liec=0):
    """tự bịt miệng mình, mắt mở trừng; có vai áo"""
    d=run*math.sin(t*44); return nguoi_can(n,t,2.75,d,-60,bieu='sung',liec=liec)+H.tay(270+d,232,1.2,-62,nam=.05,dai=1.5)
def vach_la(t,u,n='din'):
    """nấp sau bụi: vai thu lại, hai tay vạch lá, mắt nhìn qua khe"""
    v=em(u/.9); d=2*math.sin(t*30)
    return nguoi_can(n,t,2.7,d,-60,bieu='sung',liec=7*math.sin(u*1.7))+''.join(f'<g transform="translate({sx*(330+120*v):.0f},330) rotate({sx*(10+12*v):.0f}) scale({sx},1)">{H.tay(0,0,1.15,0,nam=.55,dai=1.6)}</g>' for sx in(-1,1))
def lung_rach(t,u,ao='#4E5C54'):
    """nhìn sau lưng: người lăn trên đá nhọn, áo rách toạc, lấm đất, tay vẫn bịt tai (không vẽ máu)"""
    R=random.Random(5); da='#D9AE8C'
    m=''.join(p(f'M{sx*210},-150 C{sx*400},-190 {sx*430},-330 {sx*300},-450 L{sx*210},-420 C{sx*280},-330 {sx*250},-270 {sx*170},-240Z',ao,11)+el(sx*205,-470,62,72,da,9)+ln(f'M{sx*170},-500 l{sx*-34},-20 M{sx*168},-474 l{sx*-40},-10 M{sx*172},-446 l{sx*-38},2',w=7) for sx in(-1,1))
    m+=p('M-70,-330 h140 v100 h-140Z',da,9)+p('M-70,-270 C-200,-250 -300,-210 -310,-120 C-290,60 -280,220 -290,420 L290,420 C280,220 290,60 310,-120 C300,-210 200,-250 70,-270 Q0,-236 -70,-270Z',ao,12)
    m+=p('M-176,-420 C-206,-600 -110,-680 0,-680 C110,-680 206,-600 176,-420 C170,-350 90,-320 0,-318 C-90,-320 -170,-350 -176,-420Z','#1E1614',10)+ln('M-6,-660 Q-16,-520 0,-380',c='#4A3A40',w=6)
    m+=''.join(el(sx*200,-478,56,60,da,9)+''.join(ln(f'M{sx*(176+a)},{-520+b} L{sx*(120+a)},{-556+b}',c=K,w=36)+ln(f'M{sx*(176+a)},{-520+b} L{sx*(120+a)},{-556+b}',c=da,w=22) for a,b in((0,0),(-6,34),(-4,68))) for sx in(-1,1))
    m+=p('M-190,-140 L-120,-176 L-60,-140 L10,-170 L90,-138 L170,-168 L206,-90 L180,0 L214,90 L150,140 L110,230 L20,180 L-60,240 L-110,170 L-196,180 L-170,60 L-216,-30Z',da,10)+mo('M-14,-160 Q16,20 -4,200 Q-34,20 -14,-160Z','#9A6A50',.8,9)
    m+=mo('M-130,-90 Q-60,-130 -40,-20 Q-90,-10 -130,-90Z M130,-90 Q60,-130 40,-20 Q90,-10 130,-90Z','#B07E5E',.6,9)
    for i in range(13):
        k=kep((u-.1*i)/.35); x,y,l=R.randint(-170,40),R.randint(-120,130),R.randint(80,160)
        if k>0 and i<6: m+=net(f'M{x},{y} l{l*k*.55:.0f},{l*k:.0f}','#A9745A',6,.75)   # chỉ vết trầy mờ, không máu (an toàn YouTube)
    m+=''.join(net(f'M{x},{y} l{a_},{b_}','#5C4636',9,.55) for x,y,a_,b_ in((-120,-60,50,34),(40,60,70,26),(-60,120,46,40),(90,-90,40,50)))
    m+=''.join(p(f'M{x},{y} l{26+8*math.sin(t*8+x):.0f},{44+6*math.cos(t*7+x):.0f} l-34,-8Z',ao,7) for x,y in((-190,-60),(196,30),(-150,150),(120,190)))   # vải rách phất
    da_=lambda x,y,h,w,c:p(f'M{x-w},{y} L{x-w*.6:.0f},{y-h*.6:.0f} L{x-w*.1:.0f},{y-h} L{x+w*.5:.0f},{y-h*.66:.0f} L{x+w},{y}Z',c,9)+net(f'M{x-w*.1:.0f},{y-h+6} l{-w*.12:.0f},{h*.45:.0f} l{w*.24:.0f},{h*.36:.0f}','#141B1F',6)
    sau=''.join(da_(x,560,h,w,c) for x,h,w,c in((-820,560,150,'#2C363B'),(-560,420,130,'#36424A'),(640,470,150,'#323D43'),(900,600,160,'#2A3439')))
    tr=''.join(da_(x,560,h,w,c) for x,h,w,c in((-400,260,120,'#4C585C'),(-170,190,110,'#3F4A4E'),(80,230,110,'#525E60'),(330,300,130,'#45514F')))
    lac=(u<1.7); return sau+f'<g transform="translate({16*math.sin(t*9)*lac:.1f},{40+24*math.sin(t*7)*lac:.1f}) rotate({-16+4*math.sin(t*6)*lac:.1f}) scale(.98)">{m}</g>'+tr
def nam_sot(t,n='din'):
    """mặt người sốt nhìn gần: khăn ướt trên trán, chăn ba lớp kéo tới cằm, mồ hôi"""
    r=4*math.sin(t*33)
    m=f'<ellipse cx="0" cy="40" rx="430" ry="190" fill="#6E5A40" stroke="{K}" stroke-width="10"/>'+f'<g transform="translate({r:.1f},-30) rotate(-8) scale(3.1,3.3)">{ron.mat_nguoi(n,bieu="nham",mo_mieng=.3+.2*math.sin(t*2.4))}</g>'
    m+=f'<g transform="translate({r:.1f},-30) rotate(-8)">'+p('M-236,-196 C-120,-260 130,-262 238,-190 L246,-96 C120,-150 -120,-152 -246,-100Z','#B9C4C0',9)+net('M-190,-190 q20,30 6,60 M60,-222 q16,40 2,74','#7E8C8A',6)+'</g>'
    m+=''.join(f'<path d="M{a},{b+((t*26+i*30)%60):.0f} q-9,16 0,22 q9,-6 0,-22z" fill="#DDEBEE" opacity=".85"/>' for i,(a,b) in enumerate(((-190,20),(-150,90),(206,10),(170,100))))
    for i,(c,v) in enumerate((('#5A2E2A','#D8B060'),('#2E3A4A','#C8C0A0'),('#3E4A30','#B85A3A'))):
        y=176+i*66; m+=p(f'M-1100,{y+60} C-560,{y-30} -300,{y+16+r:.0f} 0,{y+8} C300,{y+16-r:.0f} 560,{y-30} 1100,{y+60} L1100,900 L-1100,900Z',c,10)+net(f'M-1100,{y+86} C-540,{y+2} -300,{y+46} 0,{y+38} C300,{y+46} 540,{y+2} 1100,{y+86}',v,9,.7)
    return m
def bat_day(t,u,n='din'):
    """bật ngồi dậy khỏi chăn"""
    k=em(u/.32); a=-78*(1-k); r=5*math.sin(t*40)*(u<1.4)
    return f'<g transform="rotate({a:.1f} 0 200)"><g transform="translate({r:.1f},0)">'+ron.nguoi(n,0,420,2.7,tt=(-46,-70),tp=(20,40),bieu='so',mo_mieng=.7)+'</g></g>'+p('M-520,250 C-300,160 240,150 420,214 C620,250 700,330 720,420 L-620,430Z','#3E4A30',10)+net('M-480,280 C-280,200 230,190 400,250','#B85A3A',9,.7)
def then_tan(t,u,tan=.5):
    """then cửa trước tay, rồi tan thành khói; tay nắm vào khoảng không"""
    k=em((u-tan)/.55); v=em(u/tan) if tan>.1 else 1; m=''
    if k<1: m+=f'<g opacity="{1-k:.2f}" filter="url(#r_mo{9 if k>.25 else 3})">{H.then(0,-60,1.35)}</g>' if k>.02 else H.then(0,-60,1.35)
    if k>.05: m+=''.join(f'<ellipse cx="{-300+i*75+40*math.sin(t+i):.0f}" cy="{-60-120*k-20*(i%3)-60*math.sin(i):.0f}" rx="{90+90*k:.0f}" ry="{34+30*k:.0f}" fill="#5F7C8C" opacity="{.3*(1-k*.7):.2f}" filter="url(#r_mo30)"/>' for i in range(9))
    return m+H.tay(-420+330*v,360-150*v,1.55,30,nam=.15+.75*k*(.7+.3*math.sin(t*6)))

# ---------- an toàn YouTube: thương tích chỉ gợi, không vẽ máu, không lưỡi sắc chạm da ----------
def can_tay(t,n='din'):
    """cắn vào tay mình cho khỏi kêu: mắt nhắm nghiền, nắm tay áp miệng"""
    d=3*math.sin(t*44); return nguoi_can(n,t,2.75,d,-60,bieu='nham')+H.tay(230+d,250,1.25,-64,nam=.95)
def riu_roi(t,u):
    """đúng nhát rìu: màn tối; rồi cán rìu nằm giữa dăm gỗ, còn rung"""
    k=1-em((u-.28)/.4); r=14*math.exp(-3*max(0,u-.3))*math.sin(u*42)
    s=H.dam_bay(t,40,60,12,1.2)+H.riu(-40,150,1.7,72+r)
    return s+f'<rect x="-1400" y="-1200" width="2800" height="2400" fill="#020203" opacity="{k:.2f}"/>'
def tay_quan(t):
    """cổ tay quấn vải, bàn tay rũ xuống"""
    d=2.5*math.sin(t*23); s=H.tay(-90,20+d,1.75,104,da='#D8B49A',nam=.25)
    v=''.join(p(f'M{a},-66 l34,2 l-6,140 l-34,-2Z','#B9AE98',6) for a in(-120,-92,-64))+p('M-96,70 l-30,74 l24,-10 l8,24 l26,-84Z','#A89C86',6)
    return s+f'<g transform="translate(-52,{18+d:.1f}) scale(1.75)">{v}</g>'
