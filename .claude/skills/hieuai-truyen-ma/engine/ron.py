"""Bộ hình KIỂU RỢN (tuỳ chọn, tập nào cần thì gọi, không đổi hình của các tập cũ).
ma_doi: ma gầy, hốc mắt sâu, tay dài · tuong: tượng gỗ nhà mồ · nguoi: người dáng dài hơn, mặt đổ bóng
canh_nha_mo, canh_cau_thang: nền đêm · hat (nhiễu phim), toi_goc: phủ lên trên cùng."""
import random,math,re
from nhanvat import K,p,ln,el,nv,dau,than,chan,khan,tay,C,MAT_MAT,g
W,H=1920,1080

DEFS='''
<filter id="r_mo3" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="r_mo9" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="r_mo30" x="-80%" y="-120%" width="260%" height="340%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="r_go" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".13 .009" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 .10 0 0 0 0 .06 0 0 0 0 .03 3.2 0 0 0 -1.35" result="t"/><feComposite in="t" in2="SourceAlpha" operator="in" result="c"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="c"/></feMerge></filter>
<filter id="r_ban" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="4" seed="11" result="n"/><feColorMatrix in="n" values="0 0 0 0 .09 0 0 0 0 .09 0 0 0 0 .08 3 0 0 0 -1.45" result="t"/><feComposite in="t" in2="SourceAlpha" operator="in" result="c"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="c"/></feMerge></filter>
<filter id="r_vien" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feOffset in="SourceAlpha" dx="-9" dy="5" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation="2.2" result="b"/><feFlood flood-color="#9CC8D8" flood-opacity=".8"/><feComposite in2="b" operator="in" result="r"/><feComposite in="r" in2="SourceAlpha" operator="in" result="rr"/><feColorMatrix in="SourceGraphic" values=".62 0 0 0 0 0 .68 0 0 0 0 0 .78 0 0 0 0 0 1 0" result="toi"/><feMerge><feMergeNode in="toi"/><feMergeNode in="rr"/></feMerge></filter>
<filter id="r_hat" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 .9 0 0 0 -.3"/></filter>
<radialGradient id="r_goc" gradientUnits="userSpaceOnUse" cx="960" cy="500" r="1150"><stop offset=".42" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".86"/></radialGradient>
<radialGradient id="r_da" cx=".5" cy=".38" r=".68"><stop offset="0" stop-color="#C6CBBE"/><stop offset=".62" stop-color="#8E9A93"/><stop offset="1" stop-color="#4A5755"/></radialGradient>
<radialGradient id="r_hoc" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000"/><stop offset=".7" stop-color="#070303"/><stop offset="1" stop-color="#2A1A1C"/></radialGradient>
<linearGradient id="r_gomau" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A08B72"/><stop offset=".45" stop-color="#77614C"/><stop offset="1" stop-color="#3A2C22"/></linearGradient>
<linearGradient id="r_gomoi" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E6D2A8"/><stop offset=".45" stop-color="#BFA275"/><stop offset="1" stop-color="#6E5638"/></linearGradient>
<linearGradient id="r_bong" x1="0" y1="0" x2="1" y2="0"><stop offset=".35" stop-color="#0A1428" stop-opacity="0"/><stop offset=".62" stop-color="#0A1428" stop-opacity=".5"/><stop offset="1" stop-color="#05080F" stop-opacity=".8"/></linearGradient>
'''

def _mo(d,f,o=1,m=3,e=''): return f'<path d="{d}" fill="{f}" opacity="{o}" filter="url(#r_mo{m})" {e}/>'
def _net(d,c,w,o=1): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'

# ---------- MA ĐÓI ----------
def dau_ma(seed=5,mieng=1.0,sang=1.0,toc=True):
    """đầu ma vẽ quanh gốc (0,0), cao chừng 260. mieng = độ há, sang = đốm sáng trong hốc mắt"""
    R=random.Random(seed)
    s=_mo('M-84,-40 C-92,-130 -44,-150 0,-150 C48,-150 94,-124 86,-34 L70,40 L-70,40Z','#000',.55,9)
    s+=f'<path d="M-76,-44 C-80,-112 -40,-136 2,-136 C46,-136 82,-108 78,-42 C76,-10 58,2 54,26 C50,44 62,48 46,76 C34,104 18,120 0,122 C-20,120 -38,102 -48,74 C-64,46 -50,42 -54,24 C-60,0 -74,-12 -76,-44Z" fill="url(#r_da)" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    # má hóp, thái dương lõm, gò mày
    for sx in(-1,1):
        k=f'transform="scale({sx},1)"'
        s+=_mo('M54,18 C40,34 24,40 22,58 C26,80 34,88 42,82 C56,58 48,40 54,18Z','#1C2826',.75,3,k)
        s+=_mo('M74,-60 C60,-52 62,-20 74,-14 C80,-32 80,-48 74,-60Z','#26332F',.6,3,k)
        s+=_mo('M8,-44 C24,-66 56,-62 70,-34 C52,-46 30,-44 8,-30Z','#2A3733',.85,3,k)
    s+=_mo('M-60,-92 Q0,-70 60,-94 Q30,-108 0,-104 Q-32,-108 -60,-92Z','#56635E',.6,3)
    # hốc mắt sâu + đốm sáng
    for sx,rx,ry,y in((-1,27,25,-20),(1,24,29,-17)):
        x=34*sx
        s+=_mo(f'M{x-rx-8},{y} a{rx+8},{ry+9} 0 1 0 {2*rx+16},0 a{rx+8},{ry+9} 0 1 0 {-2*rx-16},0Z','#2B1D24',.7,3)
        s+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#r_hoc)" transform="rotate({9*sx} {x} {y})"/>'
        s+=f'<circle cx="{x-4*sx}" cy="{y+3}" r="10" fill="#D8F0C8" opacity="{.35*sang}" filter="url(#r_mo3)"/><circle cx="{x-4*sx}" cy="{y+3}" r="3.4" fill="#F4FFE6" opacity="{sang}"/>'
        s+=_net(f'M{x-20},{y+ry+6} q18,10 38,-2 M{x-14},{y+ry+16} q12,7 26,0','#33423E',3,.8)
    s+=_net('M-4,4 C-8,22 -16,28 -8,34 M6,6 C8,22 16,26 9,34','#1A2422',4)+_mo('M-12,30 q12,-8 24,0 q-6,10 -12,4 q-6,6 -12,-4Z','#141B1A',.85,3)
    # miệng há lệch, răng lởm chởm
    h=34+34*mieng
    s+=f'<path d="M-36,56 C-22,44 -8,52 2,48 C14,44 28,44 36,54 C34,{56+h*.6:.0f} 20,{52+h:.0f} 2,{54+h:.0f} C-20,{52+h:.0f} -34,{56+h*.55:.0f} -36,56Z" fill="#0B0406" stroke="#3B2630" stroke-width="6" stroke-linejoin="round"/>'
    for x,y0,huong,day in [(x,52,1,0) for x in(-27,-18,-9,1,11,21)]+[(x,50+h,-1,1) for x in(-21,-11,0,10)]:
        if R.random()<.18: continue
        w=R.uniform(6,8.5); l=R.uniform(9,19)*huong; ng=R.uniform(-9,9)
        s+=f'<path d="M{x},{y0:.0f} L{x+w:.1f},{y0:.0f} L{x+w-1:.1f},{y0+l*.8:.0f} Q{x+w/2:.1f},{y0+l:.0f} {x+1},{y0+l*.8:.0f}Z" fill="{R.choice(("#A89C6E","#8F845C","#B7AE86"))}" stroke="#2A1A14" stroke-width="1.6" transform="rotate({ng:.0f} {x+w/2:.1f} {y0})"/>'
    s+=_net('M-36,56 l-12,-6 M36,54 l13,-9 M-10,44 l-2,-9 M14,42 l3,-10','#2A1C22',3.5)
    # gân, vết nứt, đất xám
    s+=_net('M-60,-84 l16,14 -4,18 14,10 M-44,-70 l-16,4 M52,-96 l-8,22 12,12 -6,18 M60,22 l-14,10 2,16','#33463F',3.2,.85)
    s+=_mo('M-58,-104 q22,-14 36,4 q-12,20 -36,-4Z','#4B4A42',.55,3)+_mo('M20,86 q22,-4 24,10 q-20,18 -24,-10Z','#4B4A42',.6,3)
    if toc:
        # tóc bết, từng sợi rủ xuống mặt
        s+=f'<path d="M-80,-40 C-96,-128 -48,-156 0,-154 C52,-156 98,-126 82,-38 C74,-78 60,-96 44,-104 C30,-80 24,-108 10,-112 C-6,-86 -14,-112 -26,-106 C-40,-82 -46,-104 -56,-96 C-68,-84 -74,-66 -80,-40Z" fill="#0C0E10"/>'
        for i in range(34):
            x=R.uniform(-78,78); y=R.uniform(-134,-96); l=R.uniform(50,190) if abs(x)>46 else R.uniform(24,74)
            s+=_net(f'M{x:.0f},{y:.0f} q{R.uniform(-22,22)+x*.14:.0f},{l*.5:.0f} {R.uniform(-16,16)+x*.2:.0f},{l:.0f}','#0C0E10',R.uniform(1.6,6.5))
    return s

def _khuc(x1,y1,x2,y2,w1,w2,f='url(#r_da)'):
    """một đoạn tay/chân gầy, hai đầu khớp phình"""
    a=math.atan2(y2-y1,x2-x1)+math.pi/2; cx,sy=math.cos(a),math.sin(a); mx,my=(x1+x2)/2,(y1+y2)/2; m=min(w1,w2)*.55
    d=f'M{x1+cx*w1:.0f},{y1+sy*w1:.0f} Q{mx+cx*m:.0f},{my+sy*m:.0f} {x2+cx*w2:.0f},{y2+sy*w2:.0f} L{x2-cx*w2:.0f},{y2-sy*w2:.0f} Q{mx-cx*m:.0f},{my-sy*m:.0f} {x1-cx*w1:.0f},{y1-sy*w1:.0f}Z'
    return p(d,f,6)+el(x2,y2,w2+2,w2+2,f,5)

def ban_tay(x,y,goc,s=1.0,mau='url(#r_da)'):
    """bàn tay ngón dài, móng đen; goc = hướng ngón (độ, 90 = xuống)"""
    t=''
    for i,(lech,l) in enumerate(((-34,70),(-12,96),(9,104),(30,86),(64,50))):
        a=math.radians(lech); x1,y1=math.sin(a)*12,8+math.cos(a)*14; x2,y2=x1+math.sin(a)*l*.55,y1+math.cos(a)*l*.55; x3,y3=x2+math.sin(a*.35)*l*.5,y2+math.cos(a*.35)*l*.5
        t+=_net(f'M0,4 L{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f}',K,17)+_net(f'M0,4 L{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f} L{x3:.0f},{y3:.0f}','#7F8C85',8)
        t+=el(f'{x2:.0f}',f'{y2:.0f}',6,6,'#8E9A93',0)+_net(f'M{x3:.0f},{y3:.0f} l{math.sin(a*.2)*16:.0f},{math.cos(a*.2)*18:.0f}','#120A0A',6)
    t+=p('M-18,-6 L18,-6 L20,20 Q0,30 -20,20Z',mau,6)
    return f'<g transform="translate({x},{y}) rotate({goc-90}) scale({s})">{t}</g>'

def ma_doi(x,y,s=1.0,tay='buong',seed=5,mieng=1.0,sang=1.0,flip=False,vien=True,cui=0.0,ngoi=False,dau_=None):
    """ma đói đứng, chân ở (x,y), cao chừng 640 lúc s=1. tay: buong | voi (vươn ra phía trước) | vai (đặt lên vai người); cui 1 = cúi gằm, mặt chìm trong tóc (lần đầu cho thấy ma thì dùng)"""
    R=random.Random(seed+1)
    t=''
    # chân
    for sx in(-1,1):
        if ngoi:
            t+=_khuc(34*sx,-90,112*sx,-176,19,13)+_khuc(112*sx,-176,62*sx,-12,13,10)+p(f'M{62*sx-12},-18 Q{62*sx+30*sx},-6 {62*sx+46*sx},6 L{62*sx-16},8Z','url(#r_da)',5); continue
        t+=_khuc(34*sx,-230,48*sx,-120,19,12)+_khuc(48*sx,-120,42*sx,-14,12,9)+p(f'M{42*sx-12},-18 Q{42*sx+30*sx},-6 {42*sx+46*sx},6 L{42*sx-16},8Z','url(#r_da)',5)
    chan_=len(t)
    t+=p('M-66,-262 L66,-262 L74,-150 L56,-178 L46,-118 L30,-170 L14,-134 L0,-190 L-18,-128 L-32,-176 L-50,-116 L-60,-168 L-76,-140Z','#20231F',6)
    # thân: lồng ngực, xương sườn
    t+=p('M-70,-430 C-92,-400 -66,-330 -44,-290 C-36,-270 -54,-262 -62,-250 L62,-250 C54,-262 36,-270 44,-290 C66,-330 92,-400 70,-430 C30,-452 -30,-452 -70,-430Z','url(#r_da)',7)
    for i in range(5):
        yy=-396+i*24; t+=_net(f'M-6,{yy} Q-34,{yy-6} {-58+i*5},{yy+14} M6,{yy} Q34,{yy-6} {58-i*5},{yy+14}','#232F2C',7,.8)+_net(f'M-8,{yy-8} Q-32,{yy-14} {-52+i*5},{yy+2} M8,{yy-8} Q32,{yy-14} {52-i*5},{yy+2}','#C3C9BC',3,.45)
    t+=_net('M0,-428 L0,-268 M-6,-428 Q-34,-440 -64,-426 M6,-428 Q34,-440 64,-426','#232F2C',6,.85)+_mo('M-30,-300 Q0,-260 30,-300 Q20,-262 0,-258 Q-20,-262 -30,-300Z','#101817',.8,3)
    # áo rách hai vạt
    for sx in(-1,1):
        t+=f'<g transform="scale({sx},1)">'+p('M30,-448 C70,-446 92,-424 96,-384 L90,-250 L76,-276 L66,-214 L54,-268 L42,-236 C34,-300 48,-372 30,-448Z','#262B29',6)+_net('M70,-400 q-12,30 4,62 M80,-340 l-14,40','#0E1110',5)+'</g>'
    # cổ gân
    t+=_khuc(2,-468,0,-432,17,23)+_net('M-10,-470 L-18,-434 M12,-470 L18,-434','#232F2C',4)
    # tay
    THE=dict(buong=(((-92,-420),(-132,-292),(-118,-166),92),((92,-420),(126,-290),(132,-164),88)),
             voi=(((-92,-420),(-150,-352),(-232,-330),172),((92,-420),(30,-318),(-112,-276),168)),
             vai=(((-92,-420),(-176,-372),(-196,-442),186),((92,-420),(-26,-350),(-132,-414),196)))[tay]
    for vai,khuyu,co,goc in THE:
        t+=_khuc(*vai,*khuyu,20,13)+_khuc(*khuyu,*co,13,10)+ban_tay(co[0],co[1],goc,1.0)
    t+=p('M-100,-430 C-96,-456 -60,-458 -46,-446 L-74,-376 L-108,-396Z','#262B29',6)+p('M100,-430 C96,-456 60,-458 46,-446 L74,-376 L108,-396Z','#262B29',6)
    che=''
    if cui>0:
        r=random.Random(seed+9)
        che=f'<g opacity="{min(1,cui):.2f}">'+_mo('M-86,-70 Q0,-112 86,-70 Q96,40 46,116 Q0,150 -46,116 Q-96,40 -86,-70Z','#06080A',.92,9)
        che+=''.join(_net(f'M{x:.0f},{-104+r.uniform(-14,14):.0f} q{r.uniform(-18,18):.0f},{r.uniform(70,120):.0f} {r.uniform(-20,20):.0f},{r.uniform(130,240):.0f}','#0C0E10',r.uniform(3,9)) for x in range(-74,80,9))+'</g>'
    t+=f'<g transform="translate({-4-6*cui:.0f},{-548+52*cui:.0f}) rotate({-13-9*cui:.1f})">{dau_ or dau_ma(seed,mieng,sang)}{che}</g>'
    if ngoi: t=t[:chan_]+f'<g transform="translate(0,160)">{t[chan_:]}</g>'
    t=f'<g filter="url(#r_ban)">{t}</g>'
    if vien: t=f'<g filter="url(#r_vien)">{t}</g>'
    return f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">{t}</g>'

# ---------- TƯỢNG NHÀ MỒ ----------
def _go(d,w=7): return p(d,'url(#r_gomau)',w)
def _tay_go(x,y,goc,s=1.0):
    t=''.join(_go(f'M{a-9},0 L{a-10},{-l} Q{a},{-l-13} {a+9},{-l} L{a+10},0Z',6) for a,l in((-30,58),(-9,74),(12,70),(32,50)))
    t+=_go('M-42,-6 L44,-6 L30,42 Q0,52 -28,42Z',6)+_net('M-24,4 q22,10 46,0','#2A1E17',4,.8)
    return f'<g transform="translate({x},{y}) rotate({goc}) scale({s})">{t}</g>'
def _cut(x,y,goc):
    """cổ tay trái gãy, buộc mảnh vải"""
    return (f'<g transform="translate({x},{y}) rotate({goc})">'+p('M-24,8 L-22,-20 L-12,-10 L-5,-34 L4,-14 L12,-28 L18,-8 L24,-18 L24,8Z','#C9B08A',5)
        +p('M-28,2 L28,-4 L30,22 L6,20 L-4,62 L-18,24 L-30,28Z','#6A302A',5)+_net('M-24,12 L26,6','#3A1712',4)+'</g>')
def tuong(x,y,s=1.0,tay='che',mat=True,flip=False,vien=True,moi=False,mat_mo=1.0,dung=0.0,quay=0.0):
    """tượng gỗ đàn bà ngồi chồm hổm trên cọc; chân cọc ở (x,y), cao chừng 540. Tay PHẢI của tượng ở bên trái màn hình.
    moi=True: mới đẽo (gỗ sáng, chưa rêu) – tượng của truyện đang kể; moi=False: tượng cũ phơi mưa nắng
    tay: che (tay phải ôm mặt, hé một mắt; cổ tay trái gãy buộc vải) | ha (tay phải hạ xuống cằm, lộ mặt) | nguc (hạ xuống ngực) | bat (hai tay nâng bát)"""
    t=_go('M-118,-146 L-112,4 Q0,26 112,4 L118,-146Z')+el(0,-146,118,22,'url(#r_gomau)',6)+el(0,-146,74,12,'none',3)+_net('M-74,-128 l-4,104 M46,-122 l6,96','#241811',5,.6)
    # tóc khắc dài sau lưng
    than=len(t)
    t+=_go('M-66,-470 C-92,-420 -92,-340 -74,-286 L-44,-300 L-40,-400Z M66,-470 C92,-420 92,-340 74,-286 L44,-300 L40,-400Z',6)
    chan_=len(t)
    for sx in(-1,1):   # chân: co (đầu gối xoè) hoặc duỗi dần khi đứng dậy
        if dung>0:
            h=170*dung; t+=f'<g transform="scale({sx},1)">'+_go(f'M14,{-224-h:.0f} L66,{-222-h:.0f} L{92-30*dung:.0f},{-196-h*.45:.0f} L{42-10*dung:.0f},{-190-h*.45:.0f}Z')+_go(f'M{42-10*dung:.0f},{-200-h*.45:.0f} L{94-30*dung:.0f},{-200-h*.45:.0f} L86,-154 L48,-152Z')+_go('M40,-166 L104,-166 L118,-146 L40,-146Z',6)+'</g>'; continue
        t+=f'<g transform="scale({sx},1)">'+_go('M10,-216 L112,-306 Q140,-322 150,-294 L146,-262 L60,-184Z')+_go('M112,-290 L150,-292 L112,-158 L74,-160Z')+_go('M66,-168 L130,-166 L142,-148 L64,-148Z',6)+'</g>'
    tren=len(t)
    t+=_go('M-52,-372 C-66,-320 -40,-262 -42,-206 Q0,-164 42,-206 C40,-262 66,-320 52,-372 C24,-390 -24,-390 -52,-372Z')
    t+=_net('M0,-362 L0,-216 M-34,-336 q16,18 32,0 M34,-336 q-16,18 -32,0 M-30,-290 q30,10 60,0 M-28,-268 q28,10 56,0','#2A1E17',5,.75)
    # đầu + mặt khắc
    dau_=_go('M-68,-474 C-74,-536 -38,-562 0,-562 C38,-562 74,-536 68,-474 C66,-420 34,-374 0,-366 C-34,-374 -66,-420 -68,-474Z')+_net('M0,-562 L0,-530 M-12,-558 Q-52,-540 -64,-494 M12,-558 Q52,-540 64,-494','#1E140E',5,.8)
    if mat:
        dau_+=_mo('M-50,-492 Q-26,-514 -4,-488 Q-26,-476 -50,-492Z M50,-492 Q26,-514 4,-488 Q26,-476 50,-492Z','#140C08',.92,3)
        dau_+=''.join(el(x_,-482,17,12,'#0A0504',0)+f'<circle cx="{x_+3}" cy="-481" r="4.4" fill="#E9E2C8"/>' for x_ in(-27,27))
        dau_+=_net('M-58,-500 Q-30,-518 -4,-498 M58,-500 Q30,-518 4,-498 M-4,-498 L-8,-440 L9,-440 M4,-498 L7,-452','#241811',7)+p('M-30,-414 Q0,-426 30,-414 Q22,-392 0,-391 Q-22,-392 -30,-414Z','#160B08',5)+_net('M-20,-413 l2,9 M-8,-418 l1,10 M6,-418 l0,10 M19,-414 l-2,9','#B7A98A',3.4)
    if quay: dau_=f'<g transform="translate({quay*34:.1f},0) translate(0,-470) scale({1-abs(quay)*.3:.2f},1) rotate({quay*7:.1f}) translate(0,470)">{dau_}</g>'
    t+=dau_
    canh=lambda sx,x2,y2: _go(f'M{sx*46},-374 L{sx*120},-312 L{sx*114},-280 L{sx*88},-282 L{sx*38},-340Z')+_go(f'M{sx*122},-304 L{x2+sx*24},{y2} L{x2-sx*14},{y2+16} L{sx*92},-282Z')
    if tay=='che':
        t+=canh(1,66,-404)+_cut(66,-408,-20)+canh(-1,-22,-414)+_tay_go(-6,-424,14,1.12)
        t+=el(25,-482,11,15,'#050202',0)+f'<circle cx="24" cy="-481" r="10" fill="#D8F0C8" opacity="{.4*mat_mo:.2f}" filter="url(#r_mo3)"/><circle cx="24" cy="-481" r="4.2" fill="#F4FFE6" opacity="{mat_mo:.2f}"/>'+_go('M31,-520 L42,-518 L32,-446 L20,-448 Q34,-482 31,-520Z',5)
    elif tay in('ha','nguc'):
        dy=0 if tay=='ha' else 74
        t+=canh(1,92,-378)+_cut(92,-382,24)+canh(-1,-36,-336+dy)+_tay_go(-20,-346+dy,30,1.0)
    else:
        t+=canh(-1,-40,-286)+canh(1,40,-286)+p('M-70,-298 L70,-298 Q60,-238 0,-232 Q-60,-238 -70,-298Z','#6B4A30',7)+el(0,-298,70,14,'#2A1A10',6)+_tay_go(-48,-262,62,.82)+_tay_go(48,-262,-62,.82)
    if dung>0:   # nâng phần thân trên lên khi đứng (tóc, thân, đầu, tay); chân vẽ ở dưới
        h=170*dung; t=t[:than]+t[chan_:tren]+f'<g transform="translate(0,{-h:.0f})">'+t[than:chan_]+t[tren:]+'</g>'
    t=f'<g filter="url(#r_go)">{t}</g>'
    if moi:
        t=t.replace('url(#r_gomau)','url(#r_gomoi)')
    else: t+=_net('M-34,-552 l12,34 -8,22 M34,-360 l-14,40 8,36 -10,34 M-18,-112 l8,40 -6,52 M62,-516 l-12,20','#120A06',4.5,.9)
    R=random.Random(9)
    for cx,cy in(() if moi else((-46,-548),(54,-354),(-128,-296),(96,-170),(-24,-62),(134,-288))):
        t+=''.join(f'<circle cx="{cx+R.randint(-20,20)}" cy="{cy+R.randint(-13,13)}" r="{R.uniform(2.5,8):.1f}" fill="{R.choice(("#56684A","#7D8A6C","#A9AD98"))}" opacity=".75"/>' for _ in range(9))
    if vien: t=f'<g filter="url(#r_vien)">{t}</g>'
    return f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">{t}</g>'

def com(x,y,s=1.0):
    """nắm cơm trên tàu lá"""
    R=random.Random(4)
    t=p('M-96,0 Q-40,-30 0,-28 Q60,-26 100,-4 Q50,26 0,24 Q-58,22 -96,0Z','#34492B',5)+_net('M-92,0 Q0,-6 96,-4','#1F2D1A',4)
    t+=p('M-52,2 C-50,-34 -20,-46 4,-46 C30,-46 52,-30 54,2 Q0,16 -52,2Z','#D6D1B8',5)
    t+=''.join(f'<ellipse cx="{R.uniform(-38,40):.0f}" cy="{R.uniform(-34,0):.0f}" rx="6" ry="3" fill="#F1EEDC" stroke="#8F8A72" stroke-width="1.2" transform="rotate({R.randint(-60,60)})" transform-origin="center"/>' for _ in range(0))
    t+=''.join(f'<circle cx="{R.uniform(-38,40):.0f}" cy="{R.uniform(-34,-2):.0f}" r="3.4" fill="#F4F1E0" opacity=".9"/>' for _ in range(28))
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'

# ---------- NGƯỜI DÁNG RỢN ----------
def net_ron(n,bieu='so',fx=0,fy=0,mo_mieng=0.0,liec=0.0,chop=0.0,lech=0.0):
    """nét mặt kiểu rợn (bớt tròn trĩnh): mắt hẹp có mí, quầng tối, má hóp.
    bieu: so | thuong | buon | gian | cuoi | nham (nhắm) | khoc | sung (sững) | hon (mặt người chết: tròng trắng)"""
    mau=C[n].get('may_mau') or C[n]['toc']; gia=bool(C[n].get('mat_gia') or C[n].get('gia')); s=''
    mo=dict(so=1.0,sung=1.15,thuong=.72,buon=.5,gian=.62,cuoi=.55,nham=0,khoc=0,hon=.95)[bieu]*(1-.92*chop)
    may_=dict(so=(7,-9),sung=(4,-12),thuong=(1,-2),buon=(8,-8),gian=(-8,9),cuoi=(0,-3),nham=(0,-1),khoc=(9,-10),hon=(0,0))[bieu]
    for sx in(-1,1):
        x=sx*37+fx; y=-6+fy+sx*lech; h=12*mo
        s+=_mo(f'M{x-25},{y-6} Q{x},{y-24} {x+25},{y-6} Q{x+22},{y+22} {x},{y+24} Q{x-22},{y+22} {x-25},{y-6}Z','#5A3540',.46 if bieu in('so','khoc','hon','sung') else .24,3)
        if mo>.12:
            s+=f'<path d="M{x-19},{y} Q{x},{y-h-3:.1f} {x+19},{y} Q{x},{y+h:.1f} {x-19},{y}Z" fill="{"#C9D1C6" if bieu=="hon" else "#DDD8C4"}" stroke="{K}" stroke-width="3.5" stroke-linejoin="round"/>'
            r=min(6,h*.75) if bieu!='sung' else 4
            s+=f'<circle cx="{x+liec-sx*2}" cy="{y-1}" r="{r:.1f}" fill="{"#8E9A93" if bieu=="hon" else "#1B0F0C"}"/>'+('' if bieu=='hon' else f'<circle cx="{x+liec-sx*2-2}" cy="{y-3}" r="1.6" fill="#fff"/>')
            s+=_net(f'M{x-21},{y} Q{x},{y-h-8:.1f} {x+21},{y}',K,6)
        elif bieu=='cuoi': s+=_net(f'M{x-18},{y+5} Q{x},{y-9} {x+18},{y+5}',K,6)
        else: s+=_net(f'M{x-19},{y} Q{x},{y+9} {x+19},{y}',K,6)
        s+=_net(f'M{x-15},{y+17} q15,7 30,0','#7A4A42',2.5,.75)+(_net(f'M{x-12},{y+25} q12,5 24,-1','#7A4A42',2,.55) if gia or bieu in('so','khoc') else '')
        trong,ngoai=may_
        s+=_net(f'M{sx*14+fx},{-30+fy-trong+sx*lech} Q{sx*36+fx},{-35+fy+sx*lech} {sx*59+fx},{-28+fy-ngoai*.6+sx*lech}','#D8D3C8' if gia else mau,7)
    if bieu in('so','khoc','gian','buon'): s+=_net(f'M{-7+fx},{-32+fy} l3,13 M{7+fx},{-32+fy} l-3,13','#8A5A4A',3,.8)
    if gia: s+=_net(f'M{-30+fx},{-52+fy} q30,-6 60,0 M{-24+fx},{-64+fy} q24,-5 48,0 M{-66+fx},{2+fy} l-12,6 M{66+fx},{2+fy} l12,6 M{-26+fx},{34+fy} q-10,14 -8,30 M{26+fx},{34+fy} q10,14 8,30','#8A5A4A',3.2,.85)
    s+=_net(f'M{3+fx},{-2+fy} L{6+fx},{24+fy} Q{2+fx},{32+fy} {-8+fx},{27+fy}',K,4.5)+_mo(f'M{7+fx},{2+fy} L{17+fx},{28+fy} L{5+fx},{29+fy}Z','#6A3E36',.55,3)
    if bieu=='cuoi':
        k=10+14*mo_mieng
        s+=f'<path d="M{-24+fx},{46+fy} Q{fx},{52+fy} {24+fx},{44+fy} Q{16+fx},{50+k+fy:.1f} {fx},{51+k+fy:.1f} Q{-16+fx},{50+k+fy:.1f} {-24+fx},{46+fy}Z" fill="#2A0C10" stroke="#4A2222" stroke-width="4" stroke-linejoin="round"/>'+_net(f'M{-18+fx},{50+fy} L{18+fx},{49+fy}','#CFC8AE',4,.9)
    elif mo_mieng>.12 or bieu in('so','sung','hon'):
        k=4+22*mo_mieng+(6 if bieu=='sung' else 0)
        s+=f'<path d="M{-18+fx},{52+fy} Q{-8+fx},{46+fy} {1+fx},{49+fy} Q{10+fx},{46+fy} {17+fx},{51+fy} Q{9+fx},{52+k+fy:.1f} {-1+fx},{51+k+fy:.1f} Q{-12+fx},{52+k+fy:.1f} {-18+fx},{52+fy}Z" fill="#2A0C10" stroke="{"#3B3346" if bieu=="hon" else "#5A2A2A"}" stroke-width="4" stroke-linejoin="round"/>'
        if mo_mieng>.25: s+=_net(f'M{-11+fx},{52+fy} L{11+fx},{52+fy}','#C9C2A8',3.5,.85)
    else:
        cg=dict(buon=8,khoc=10,gian=4,thuong=0,nham=0)[bieu]
        s+=_net(f'M{-17+fx},{54+fy+cg*.4} Q{fx},{54+fy-cg} {17+fx},{54+fy+cg*.4}','#5A2A2A',5)+_net(f'M{-9+fx},{62+fy} q9,4 18,0','#8A5A4A',2.5,.6)
    if gia or bieu in('so','khoc','hon'):   # má hóp: chỉ người già, người đang sợ/khóc, người chết
        s+=_net(f'M{-64+fx},{14+fy} Q{-48+fx},{40+fy} {-30+fx},{56+fy} M{66+fx},{14+fy} Q{50+fx},{40+fy} {32+fx},{56+fy}','#8A5A4A',3,.5 if gia else .35)+_net(f'M{-12+fx},{70+fy} q12,5 24,0','#8A5A4A',3,.6)
    if bieu=='so': s+=''.join(f'<path d="M{x},{y} q-6,10 0,14 q6,-4 0,-14z" fill="#CFE4EA" opacity=".75"/>' for x,y in((-66,-28),(-56,-44),(70,-8)))
    if bieu=='khoc': s+=''.join(_net(f'M{sx*46+fx},{8+fy} q{sx*6},24 {-sx*2},58','#CFE4EA',5,.75)+f'<path d="M{sx*44+fx},{62+fy} q-7,12 0,17 q7,-5 0,-17z" fill="#CFE4EA" opacity=".9"/>' for sx in(-1,1))
    return s

def net_so(n,fx=0,fy=0,mo_mieng=.35,liec=0.0,chop=0.0): return net_ron(n,'so',fx,fy,mo_mieng,liec,chop)

def mat_nguoi(n,so=True,quang=True,mo_mieng=None,liec=0.0,bieu=None,lech=0.0,**f):
    """đầu người: bỏ má hồng, thêm quầng mắt, nửa mặt chìm trong bóng"""
    if bieu is None and so: bieu='so'
    if bieu: f.setdefault('mat_','mo')
    d=dau(n,**f)[0]
    d=re.sub(r'<ellipse [^>]*fill="#E0664E"[^>]*/>','',d)
    if bieu:
        i=d.index('<g id="net-mat">'); j=d.index('<g id="toc-truoc"')
        rau=''
        if C[n].get('rau')=='dai': rau=p('M-34,66 Q-30,56 0,72 Q30,56 34,66 C36,112 14,150 0,166 C-14,150 -36,112 -34,66Z',C[n].get('rau_mau','#D8D3C8'),5)+ln('M-12,88 Q-10,120 -2,142 M12,88 Q10,120 2,142',c='#9A948A',w=3)
        d=d[:i]+'<g id="net-mat">'+net_ron(n,bieu,f.get('fx',0),f.get('fy',0),(.35 if bieu=='so' else 0) if mo_mieng is None else mo_mieng,liec,f.get('chop',0),lech)+rau+'</g>'+d[j:]
        quang=False
    b=''
    if quang: b+=''.join(_mo(f'M{x-22},{14} Q{x},{34} {x+22},{14} Q{x},{24} {x-22},{14}Z','#4A2F3C',.62,3) for x in(-39,39))
    b+=f'<clipPath id="r_cm"><path d="{MAT_MAT}"/></clipPath><g clip-path="url(#r_cm)"><rect x="-120" y="-120" width="240" height="220" fill="url(#r_bong)"/>'+_mo('M-110,-70 L110,-70 L110,-36 Q0,-58 -110,-36Z','#0A1020',.5,9)+'</g>'
    return d.replace('<g id="toc-truoc"',b+'<g id="toc-truoc"')
# ---------- TAY MỀM ----------
def _ong(d,w,c,o=1.0): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def tay_tron(da,vien=3.6):
    """bàn tay mở kiểu hoạt hình: lòng tròn, bốn ngón ngắn bo tròn và ngón cái; gốc ở cổ tay, ngón hướng xuống"""
    s=f'<circle cx="0" cy="12" r="{14.5+vien}" fill="{K}"/>'
    for (x1,y1),(x2,y2),w in (((-9,8),(-21,18),10),((-9,18),(-14,34),9),((-3.5,20),(-5,39),9.4),((3.5,20),(5,39),9.4),((9,18),(13.5,33),8.6)):
        d=f'M{x1},{y1} L{x2},{y2}'; s+=_ong(d,w+2*vien,K)+_ong(d,w,da)
    return s+f'<circle cx="0" cy="12" r="14.5" fill="{da}"/>'
def tay_mem(S,E,W_,da,ao,dau_=19.0,co=13.0):
    """cánh tay như ống cao su: to đều, khuỷu bo cong, không nét cắt ngang; bàn tay tròn đè lên cửa tay"""
    (sx,sy),(ex,ey),(wx,wy)=S,E,W_
    mx,my=(sx+wx)/2,(sy+wy)/2; cx,cy=ex+.6*(ex-mx),ey+.6*(ey-my)
    r=co*1.08; N=16; sang=[]; toi=[]; huong=(0,1)
    for i in range(N+1):
        t=i/N
        px=(1-t)**2*sx+2*(1-t)*t*cx+t*t*wx; py=(1-t)**2*sy+2*(1-t)*t*cy+t*t*wy
        dx=2*(1-t)*(cx-sx)+2*t*(wx-cx); dy=2*(1-t)*(cy-sy)+2*t*(wy-cy); d=math.hypot(dx,dy) or 1
        nx,ny=-dy/d,dx/d
        if ny>0 or (ny==0 and nx>0): nx,ny=-nx,-ny   # phía đón sáng là phía trên
        if 2<=i<=N-3: sang.append(f'{px+nx*r*.45:.1f},{py+ny*r*.45:.1f}'); toi.append(f'{px-nx*r*.5:.1f},{py-ny*r*.5:.1f}')
        huong=(dx/d,dy/d)
    hx,hy=huong; a=math.degrees(math.atan2(hy,hx))-90
    d=f'M{sx:.1f},{sy:.1f} Q{cx:.1f},{cy:.1f} {wx:.1f},{wy:.1f}'
    ong=_ong(d,2*r+7.6,K)+_ong(d,2*r,ao)+_ong('M'+' L'.join(toi),r*.62,'#000',.16)+_ong('M'+' L'.join(sang),r*.26,'#FFF',.2)
    ban=f'<g transform="translate({wx-hx*3:.1f},{wy-hy*3:.1f}) rotate({a:.1f}) scale({-co/13 if sx<0 else co/13:.2f},{co/13:.2f})">{tay_tron(da)}</g>'
    return ong+ban
def union_(ds,f,w=7):
    """nhiều mảnh thành một khối: viền chung bên ngoài, bên trong không có đường ghép"""
    return ''.join(f'<path d="{d}" fill="{K}" stroke="{K}" stroke-width="{w}" stroke-linejoin="round"/>' for d in ds)+''.join(f'<path d="{d}" fill="{f}"/>' for d in ds)
def _diem(x,y,goc,l):
    g=math.radians(goc); return x-l*math.sin(g),y+l*math.cos(g)
def nguoi(n,x,y,s=1.0,tt=(16,-10),tp=(-16,10),nghieng=0,flip=False,dang='dung',**f):
    """người dáng dài (đầu nhỏ lại, chân tay dài ra), chân ở (x,y), cao chừng 440 lúc s=1. dang: dung | quy
    voi_trai / voi_phai=(X,Y): tay đó vươn tới đúng điểm ấy (toạ độ khung)"""
    voi={'trai':f.pop('voi_trai',None),'phai':f.pop('voi_phai',None)}
    c=C[n]; k=c['cao']
    day=214 if dang=='dung' else 196; gian=1.42 if dang=='dung' else 1.22
    keo=lambda m:f'<g transform="translate(0,{day}) scale(.94,{gian}) translate(0,-{day})">{m}</g>'
    cao=lambda q:(.94*q[0],day+(q[1]-day)*gian)
    tay_=''
    for ben,(a1,a2) in (('trai',tt),('phai',tp)):
        sgn=-1 if ben=='trai' else 1
        S0=(sgn*46,26); E0=_diem(*S0,a1,48); W0=_diem(*E0,a1+a2,44)
        S,E,W_=cao(S0),cao(E0),cao(W0)
        if voi[ben]:
            X,Y=voi[ben]; u=(X-x)/(s*k*(-1 if flip else 1)); v=day+(Y-y)/(s*k)
            d=math.hypot(u-S[0],v-S[1]) or 1
            W_=(u-(u-S[0])/d*22,v-(v-S[1])/d*22)   # cổ tay lùi lại để bàn tay chạm đúng điểm
            E=((S[0]+W_[0])/2+sgn*14,(S[1]+W_[1])/2+34*max(.25,1-d/170))   # khuỷu chùng xuống
        tay_+=tay_mem(S,E,W_,c['da'],c['ao'])
    t=(keo(g('chan',chan(n,c,dang))+g('than',than(n,c)))+tay_+keo(khan(c.get('khan'))))
    dinh=day-(day+12)*gian   # mép cổ áo sau khi kéo dài
    t+=f'<g transform="translate(0,{dinh-34:.0f}) rotate({nghieng}) scale(.64)">{mat_nguoi(n,**f)}</g>'
    return f'<g transform="translate({x},{y}) scale({-s*k if flip else s*k},{s*k}) translate(0,-{day})">{t}</g>'

# ---------- NỀN ----------
def cay(x,y,l,goc,day,seed,mau='#05070A',cap=5):
    """cây khộp khô: cành khẳng khiu như ngón tay"""
    R=random.Random(seed); s=[]
    def nhanh(x,y,l,a,w,c):
        r=math.radians(a); mx,my=x+math.cos(r+R.uniform(-.35,.35))*l*.55,y+math.sin(r+R.uniform(-.35,.35))*l*.55; X,Y=x+math.cos(r)*l,y+math.sin(r)*l
        s.append(f'<path d="M{x:.0f},{y:.0f} Q{mx:.0f},{my:.0f} {X:.0f},{Y:.0f}" stroke="{mau}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/>')
        if c>0:
            for i in range(R.choice((2,2,3))): nhanh(X,Y,l*R.uniform(.6,.82),a+R.uniform(-62,62),w*.62,c-1)
            if R.random()<.5: nhanh(mx,my,l*.4,a+R.choice((-1,1))*R.uniform(40,80),w*.4,max(0,c-2))
    nhanh(x,y,l,goc,day,cap); return ''.join(s)
def _troi(xt,yt,r=96):
    return ('<linearGradient id="r_t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070B17"/><stop offset=".6" stop-color="#17283C"/><stop offset="1" stop-color="#3B5362"/></linearGradient>'
        f'<rect width="{W}" height="{H}" fill="url(#r_t)"/>'+''.join(f'<circle cx="{xt}" cy="{yt}" r="{q}" fill="#7FA0A8" opacity="{o}"/>' for q,o in((r*3.6,.05),(r*2.4,.07),(r*1.5,.12)))
        +f'<circle cx="{xt}" cy="{yt}" r="{r}" fill="#E4E6CC"/>'+''.join(f'<ellipse cx="{xt+a}" cy="{yt+b}" rx="{c}" ry="{d}" fill="#BFC4AA" filter="url(#r_mo3)"/>' for a,b,c,d in((-34,-20,22,16),(20,-44,12,10),(30,24,26,18),(-16,40,14,10),(-52,26,9,8)))
        +''.join(_mo(f'M{a},{b} q160,-30 330,-4 q140,22 300,0 q-200,44 -630,4Z','#0A1120',.8,9) for a,b in((xt-420,yt+18),(xt-120,yt-70))))
def _la_kho(y0,n,seed):
    R=random.Random(seed); s=''
    for _ in range(n):
        x=R.uniform(0,W); y=y0+R.random()**.8*(H-y0); k=.4+(y-y0)/(H-y0)
        s+=f'<path d="M-15,0 Q0,-9 15,0 Q0,7 -15,0Z" fill="{R.choice(("#3A2418","#4C2E1C","#2A1A14","#5A3D22"))}" transform="translate({x:.0f},{y:.0f}) rotate({R.randint(-80,80)}) scale({k:.2f})"/>'
    return s
def suong(y,o=.2,seed=2,mau='#9DB8C0',n=7):
    R=random.Random(seed)
    return f'<g filter="url(#r_mo30)" opacity="{o}">'+''.join(f'<ellipse cx="{R.uniform(0,W):.0f}" cy="{y+R.uniform(-30,40):.0f}" rx="{R.uniform(220,460):.0f}" ry="{R.uniform(18,46):.0f}" fill="{mau}"/>' for _ in range(n))+'</g>'
def nha_mo(x,y,s,mau=('#2A1C16','#0E0B09')):
    """nhà mồ Jrai theo ảnh báo: mái dốc, nóc võng hai đầu vểnh, hoa văn đỏ đen, hai cột trang trí cao, rào gỗ (bản cũ, bạc màu)"""
    mai='M-250,-190 C-210,-250 -186,-320 -196,-400 C-130,-356 -60,-346 0,-348 C60,-346 130,-356 196,-400 C186,-320 210,-250 250,-190Z'
    t=''
    for sx in(-1,1):   # cột cao có các nhánh đẽo
        t+=_net(f'M{sx*176},0 L{sx*176},-600',K,13)+_net(f'M{sx*176},0 L{sx*176},-600','#5A3226',5)
        for i in range(5):
            yy=-430-i*36; w=46-i*6
            t+=_net(f'M{sx*176},{yy} q{-w*.6},4 {-w},{-24} M{sx*176},{yy} q{w*.6},4 {w},{-24}','#5A3226',7)+el(sx*176-w,yy-26,6,9,'#8A6A4A',3)+el(sx*176+w,yy-26,6,9,'#8A6A4A',3)
        t+=p(f'M{sx*176-9},-598 L{sx*176},-636 L{sx*176+9},-598Z','#6E2B22',4)
    t+=''.join(p(f'M{a-11},-192 L{a+11},-192 L{a+11},0 L{a-11},0Z',mau[0],5) for a in(-190,-66,66,190))
    t+=p(mai,'#6D6252',8)
    cid=f'r_mai{int(x)}_{int(y)}'
    t+=f'<clipPath id="{cid}"><path d="{mai}"/></clipPath><g clip-path="url(#{cid})">'
    for i,yy in enumerate(range(-380,-190,38)):
        mauh='#6E2620' if i%2==0 else '#151010'
        t+=_net('M-260,%d '%yy+' '.join(f'L{-260+26*k},{yy+(24 if k%2 else 0)}' for k in range(1,21)),mauh,9,.9)
    t+=_net('M-260,-214 H260','#151010',10)+_mo('M-240,-200 q60,-90 120,-40 q-30,60 -120,40Z M60,-330 q80,-20 110,50 q-90,40 -110,-50Z','#14100C',.7,9)+'</g>'
    t+=_net('M-196,-400 C-130,-356 -60,-346 0,-348 C60,-346 130,-356 196,-400','#7A2E24',10)+''.join(_net(f'M{sx*196},-400 q{sx*34},-18 {sx*30},-62',K,13)+_net(f'M{sx*196},-400 q{sx*34},-18 {sx*30},-62','#7A2E24',6) for sx in(-1,1))
    for i in range(-11,12):
        h=78+(26 if i%3==0 else 0)
        t+=p(f'M{i*24-7},0 L{i*24-7},{-h} L{i*24},{-h-20} L{i*24+7},{-h} L{i*24+7},0Z',mau[1],4)
    t+=_net('M-270,-52 H270 M-270,-20 H270',mau[1],9)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def canh_nha_mo():
    """khu nhà mồ đêm trăng (nền tĩnh, chưa phủ tối góc)"""
    s=_troi(1360,230,110)
    s+=''.join(cay(x,720,R_,-90+a,w,i,'#0D1822',4) for i,(x,R_,a,w) in enumerate(((120,120,4,13),(330,96,-8,10),(560,110,6,11),(820,82,-3,8),(1100,104,9,10),(1520,116,-7,12),(1780,128,3,13))))
    s+=suong(690,.34,4)
    s+='<path d="M0,700 Q480,664 960,706 Q1440,740 1920,686 L1920,1080 L0,1080Z" fill="#1E1614"/>'+_mo('M760,720 Q960,780 800,1080 L1240,1080 Q1100,800 1010,718Z','#4A3328',.55,9)
    s+=nha_mo(470,760,.92)+nha_mo(1640,742,.62)
    s+=''.join(f'<g opacity=".92">{tuong(x,y,k,vien=True,flip=f)}</g>' for x,y,k,f in((150,800,.34,False),(790,752,.27,True),(1420,748,.25,False),(1850,790,.33,True)))
    s+=_la_kho(720,520,8)+suong(770,.22,6)
    s+=cay(-40,1110,330,-78,74,21,'#030406',5)+cay(1985,1100,300,-106,66,33,'#030406',5)
    return s
def nha_san():
    """thân nhà sàn dài (cột, sàn, vách nan, mái tranh, ô cửa)"""
    s=''
    # nhà sàn dài: cột, gầm tối, vách nan, mái tranh
    s+='<rect x="-20" y="520" width="1120" height="330" fill="#05060A"/>'
    s+=''.join(p(f'M{x},480 L{x+44},480 L{x+40},{838+x*.03:.0f} L{x+4},{838+x*.03:.0f}Z','#1B130F',6) for x in(30,250,470,690,910,1050))
    s+=p('M-20,450 L1110,450 L1110,524 L-20,524Z','#32231A',8)+_net('M-20,486 H1110','#0E0906',6)
    s+=p('M-20,150 L1080,190 L1080,452 L-20,452Z','#241C17',8)+''.join(_net(f'M{a},{160+a*.037:.0f} L{a},450','#0F0B09',5,.9) for a in range(0,1080,34))
    s+=p('M-20,-20 L920,-20 L1170,250 L1120,232 L1090,268 L1040,224 L990,250 L940,214 L880,240 L-20,196Z','#171210',9)+''.join(_net(f'M{a},-10 L{a+a*.12:.0f},214','#342A1C',4,.7) for a in range(10,900,30))
    s+=p('M800,232 L960,238 L960,452 L800,452Z','#060304',8)
    return s
def thang_go():
    """cầu thang đẽo từ một thân cây: đỉnh ~(880,452), chân ~(1150–1300,950)"""
    s=''
    # thang: một thân cây đẽo bậc
    s+=p('M830,452 L930,452 L1300,950 L1150,970Z','#3A2A1E',9)
    for i in range(7):
        u=i/7+.07; x=845+(1175-845)*u; y=466+(930-466)*u; w=92+40*u
        s+=p(f'M{x:.0f},{y:.0f} L{x+w:.0f},{y:.0f} L{x+w+26:.0f},{y+22:.0f} L{x+22:.0f},{y+26:.0f}Z','#6A5038',5)+_net(f'M{x+22:.0f},{y+30:.0f} L{x+w+22:.0f},{y+27:.0f}','#0E0806',9,.8)
    return s
def canh_cau_thang():
    """sân nhà sàn lúc nửa đêm, cầu thang đẽo từ một thân cây, một đốm lửa sau cửa"""
    s=_troi(1610,190,70)
    s+=''.join(cay(x,700,l,-92,w,i+40,'#0C1620',4) for i,(x,l,w) in enumerate(((1180,100,11),(1420,130,14),(1800,120,12),(60,90,9))))
    s+=suong(670,.3,9)+'<path d="M0,690 Q900,660 1920,712 L1920,1080 L0,1080Z" fill="#211817"/>'
    s+=nha_san()
    s+='<radialGradient id="r_lua" gradientUnits="userSpaceOnUse" cx="872" cy="420" r="300"><stop offset="0" stop-color="#FF8A2A" stop-opacity=".75"/><stop offset=".35" stop-color="#B4431A" stop-opacity=".3"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    s+=f'<rect x="560" y="200" width="640" height="460" fill="url(#r_lua)" style="mix-blend-mode:screen"/>'+_mo('M846,436 q26,-18 52,0Z','#FFB347',1,3)
    s+=thang_go()
    s+=_net('M300,704 h2 M326,704 h2','#E9F4D8',11)+f'<circle cx="314" cy="704" r="34" fill="#B8D8B0" opacity=".07" filter="url(#r_mo9)"/>'   # hai đốm mắt dưới gầm sàn
    s+=_la_kho(800,260,13)
    s+=cay(1990,1100,280,-108,62,71,'#030406',5)
    return s

def phu(hat=.22,goc=1.0):
    """lớp phủ trên cùng: tối bốn góc + nhiễu phim"""
    return f'<rect width="{W}" height="{H}" fill="url(#r_goc)" opacity="{goc}"/><rect width="{W}" height="{H}" filter="url(#r_hat)" opacity="{hat}" style="mix-blend-mode:overlay"/>'

TOI_GOC='<radialGradient id="r_goc_t" gradientUnits="userSpaceOnUse" cx="960" cy="500" r="1150"><stop offset=".42" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>'
def toi_goc():
    """tối bốn góc cho lớp trên cùng của góc máy (o['tren']); nhiễu phim thì nướng sẵn vào nền bằng phu()"""
    return f'<defs>{TOI_GOC}</defs><rect width="{W}" height="{H}" fill="url(#r_goc_t)"/>'
