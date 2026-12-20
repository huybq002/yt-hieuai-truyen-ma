import random,math,sys,json,re
from nhanvat import *
from ve import chup
W,H=1920,1080
D=DEFS+'''
<filter id="mo8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="mo22" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="mo4" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>
<filter id="bong" x="-10%" y="-40%" width="120%" height="190%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#000" flood-opacity=".85"/></filter>
'''
def lg(i,st,d='x1="0" y1="0" x2="0" y2="1"'): return f'<linearGradient id="{i}" {d}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</linearGradient>'
def rg(i,cx,cy,r,st): return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</radialGradient>'
def chinh(sat,k): return f'<filter id="chinh" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="{sat}"/><feComponentTransfer><feFuncR type="linear" slope="{k}"/><feFuncG type="linear" slope="{k}"/><feFuncB type="linear" slope="{k*1.04:.3f}"/></feComponentTransfer></filter>'
def manh(s,k): return re.sub(r'stroke-width="([\d.]+)"',lambda m:f'stroke-width="{float(m[1])*k:.2f}"',s)
def quang(x,y,rs,c,o): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{c}" opacity="{o}" style="mix-blend-mode:screen"/>' for r_ in rs)
def den_nv(i,k,dx=0,dy=0,bong=.42,mb='#060409',bl=26):
    """ánh sáng riêng cho nhân vật: k = độ sáng r,g,b; bóng đổ phía xa nguồn sáng (dx<0: sáng từ bên phải)"""
    R_,G_,B_=k
    return f'<filter id="{i}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB"><feColorMatrix in="SourceGraphic" values="{R_} 0 0 0 0 0 {G_} 0 0 0 0 0 {B_} 0 0 0 0 0 1 0" result="a"/><feOffset in="SourceAlpha" dx="{dx}" dy="{dy}"/><feGaussianBlur stdDeviation="{bl}" result="b"/><feComposite in="SourceAlpha" in2="b" operator="out" result="c"/><feFlood flood-color="{mb}" flood-opacity="{bong}"/><feComposite in2="c" operator="in" result="d"/><feMerge><feMergeNode in="a"/><feMergeNode in="d"/></feMerge></filter>'
def gc(s): return '<g filter="url(#chinh)">'+s+'</g>'
def rect(x,y,w,h,f,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def nhan(f): return rect(0,0,W,H,f,'style="mix-blend-mode:multiply"')
def sang(f): return rect(0,0,W,H,f,'style="mix-blend-mode:screen"')
F="font-family=\"'Be Vietnam Pro'\""
KENH='TRUYỆN MA'; TAP=''   # tên kênh (muốn đổi: sửa ở đây hoặc đặt KENH trong tap.py); TAP = tên truyện, đặt trong tap.py của từng tập
def kenh(ben='trai',toi=False,vien=False):
    x,a=(72,'start') if ben=='trai' else (W-72,'end'); c='#fff' if not toi else '#5B3D26'
    V=' paint-order="stroke" stroke="#1A120C" stroke-width="5" stroke-linejoin="round" stroke-opacity=".55"' if vien else ''   # cảnh ngày: viền tối cho tên kênh khỏi chìm
    return f'<g {F} text-anchor="{a}" filter="url(#mo0)"><text x="{x}" y="86"{V} font-size="31" font-weight="700" letter-spacing="4.2" fill="{c}" opacity=".55">{KENH}</text><text x="{x}" y="120"{V} font-size="20" font-weight="500" letter-spacing="2.2" fill="{"#F4C56B" if not toi else c}" opacity=".6">{TAP}</text></g>'.replace(' filter="url(#mo0)"','')
def ngat(chu,toi_da=66):
    """câu dài quá thì chia hai dòng cân nhau"""
    if len(chu)<=toi_da: return [chu]
    t=chu.split(); k=min(range(1,len(t)),key=lambda i:abs(len(' '.join(t[:i]))-len(chu)/2)-(18 if t[i-1][-1] in ',.;:?!…' else 0)); return [' '.join(t[:k]),' '.join(t[k:])]
def phude(dong,ten=None):
    y=1012-(len(dong)-1)*54; t=''
    st=f'text-anchor="middle" {F} paint-order="stroke" stroke="#120B08" stroke-linejoin="round"'
    if ten: t+=f'<text x="960" y="{y-56}" {st} stroke-width="5" font-size="25" font-weight="700" letter-spacing="8" fill="#F2B552">{ten}</text>'
    for i,d in enumerate(dong):
        t+=f'<text x="960" y="{y+i*54}" {st} '+('stroke-width="8" font-size="43" font-weight="800" font-style="italic" fill="#FFEFC4"' if ten else 'stroke-width="6" font-size="39" font-weight="500" fill="#FFFFFF"')+f'>{d}</text>'
    return f'<g filter="url(#bong)">{t}</g>'
# ---------- đồ vật ----------
def nha(x,y,s,seed=0,den=False,cau=1):
    R=random.Random(seed); L=ln
    t=f'<ellipse cx="0" cy="6" rx="170" ry="20" fill="#4E5B45" opacity=".35"/>'
    t+=''.join(p(f'M{a-5},-70 L{a-5},8 L{a+5},8 L{a+5},-70Z','#7A5233',4) for a in(-128,-80,-30,30,80,128))
    if cau: t+=L('M96,-66 L176,10 M120,-72 L196,2',c=K,w=9)+L('M96,-66 L176,10 M120,-72 L196,2',c='#A9774A',w=4)+''.join(L(f'M{104+i*17},{-58+i*16} l22,-6',w=6) for i in range(5))
    t+=p('M-150,-78 L150,-78 L150,-64 L-150,-64Z','#9A6A3F',5)
    t+=p('M-126,-168 L126,-168 L130,-78 L-130,-78Z','#C99A5B',6)+''.join(L(f'M{-116+i*14.5:.0f},-160 L{-118+i*14.8:.0f},-82',c='#A0733F',w=2.4) for i in range(17))
    t+=p('M-24,-148 L26,-148 L26,-78 L-24,-78Z','#3A2619' if not den else '#F7B949',5)+p('M66,-142 L104,-142 L104,-112 L66,-112Z','#3A2619' if not den else '#F7B949',5)+L('M85,-142 L85,-112',w=3.5)
    m='M-96,-262 L96,-262 L176,-158 '+' '.join(f'L{176-(i+1)*17.6:.0f},{-158+(9 if i%2==0 else 0)}' for i in range(20))+'Z'
    t+=p(m,'#B58A4C',6)+''.join(L(f'M{-90+i*15:.0f},-256 L{(-90+i*15)*1.75:.0f},-166',c='#8D672F',w=2.6) for i in range(13))+L('M-130,-212 Q0,-200 130,-212',c='#8D672F',w=3)+p('M-102,-270 L102,-270 L106,-254 L-106,-254Z','#8F6A38',5)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def dua(x,y,s,f='#6E8A45',lech=20):
    t=p(f'M-9,0 Q{lech-14},-120 {lech-5},-240 L{lech+7},-240 Q{lech+4},-120 11,0Z','#8A6239',5)
    for a,l in((-168,120),(-140,112),(-108,92),(-70,92),(-38,112),(-10,120),(18,92),(160,92)):
        r=math.radians(a); X,Y=lech+l*math.cos(r),-240+l*math.sin(r)*.62
        mx,my=lech+l*.55*math.cos(r),-240+l*.62*math.sin(r)-34
        t+=p(f'M{lech},-240 Q{mx:.0f},{my:.0f} {X:.0f},{Y+26:.0f} Q{mx:.0f},{my+30:.0f} {lech},-240Z',f,4)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def bui(x,y,s,f='#6F8A45',hoa=False,seed=1):
    R=random.Random(seed); t=''.join(el(a,b,r,r*.86,f,4) for a,b,r in((-34,-24,28),(34,-22,27),(0,-44,34),(-14,-12,24),(18,-10,24)))
    if hoa: t+=''.join(f'<circle cx="{R.randint(-50,50)}" cy="{R.randint(-66,-4)}" r="5.5" fill="#FFD23F" stroke="{K}" stroke-width="2"/>' for _ in range(17))
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def dien(x,y,s,seed=2,f='#5F7A3B'):
    R=random.Random(seed); t=''
    for i in range(6):
        a=-50+i*20; h=R.randint(150,230); X=a*1.9
        t+=ln(f'M{a*.35:.0f},0 Q{a},{-h*.5:.0f} {X:.0f},{-h}',c=K,w=9)+ln(f'M{a*.35:.0f},0 Q{a},{-h*.5:.0f} {X:.0f},{-h}',c=f,w=5)
        for k in range(5):
            u=.42+k*.14; px=a*.35+(X-a*.35)*u; py=-h*u
            t+=f'<ellipse cx="{px-11:.0f}" cy="{py:.0f}" rx="13" ry="4.5" fill="{f}" transform="rotate(24 {px-11:.0f} {py:.0f})"/><ellipse cx="{px+11:.0f}" cy="{py:.0f}" rx="13" ry="4.5" fill="{f}" transform="rotate(-24 {px+11:.0f} {py:.0f})"/>'
            if R.random()<.75: t+=f'<circle cx="{px+R.randint(-9,9):.0f}" cy="{py+R.randint(4,12):.0f}" r="6.5" fill="#FFD23F" stroke="{K}" stroke-width="2.4"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def lucbinh(x,y,s,seed=3):
    R=random.Random(seed); t=''
    for i in range(9):
        a=-70+i*17; b=R.randint(-10,10); t+=p(f'M{a},{b} q-14,-22 0,-36 q15,14 0,36Z','#6C9A4B',4,f'transform="rotate({R.randint(-40,40)} {a} {b})"')
    for a in(-30,28): t+=ln(f'M{a},-14 l2,-30',c='#4B6B36',w=5)+''.join(f'<circle cx="{a+2+u}" cy="{-46+v}" r="7" fill="#B596DA" stroke="{K}" stroke-width="3"/>' for u,v in((-6,4),(6,4),(0,-6)))
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def xuong(x,y,s,nguoi='',e=''):
    return f'<g transform="translate({x},{y}) scale({s})" {e}><ellipse cx="0" cy="36" rx="210" ry="16" fill="#1E2B28" opacity=".3"/>{nguoi}'+p('M-205,-22 Q-150,10 0,12 Q150,10 205,-22 Q170,40 110,44 L-110,44 Q-170,40 -205,-22Z','#8A5B35',8)+ln('M-176,6 Q0,34 176,6',c='#6B4325',w=6)+'</g>'
def nguoixom(x,y,s,ao):
    return f'<g transform="translate({x},{y}) scale({s})">'+p('M-52,8 C-50,-60 -34,-84 0,-84 C34,-84 50,-60 52,8Z',ao,9)+el(0,-112,48,40,'#D9A57C',9)+ln('M-20,-104 q7,6 14,0 M8,-104 q7,6 14,0',w=6)+p('M0,-196 L84,-128 Q0,-104 -84,-128Z','#D8B878',9)+ln('M0,-190 L-40,-124 M0,-190 L40,-124',c='#A9874A',w=4)+'</g>'
def lua(x,y,s):
    return f'<g transform="translate({x},{y}) scale({s})">'+''.join(f'<path d="{d}" fill="{c}" stroke="{k}" stroke-width="4" stroke-linejoin="round"/>' for d,c,k in(('M-48,0 C-66,-40 -40,-60 -38,-96 C-18,-74 -16,-56 -14,-44 C-8,-82 2,-104 8,-132 C30,-98 32,-70 30,-50 C38,-62 40,-72 42,-84 C62,-52 62,-22 48,0Z','#F5862A','#D9541C'),('M-30,0 C-40,-28 -26,-42 -24,-60 C-12,-44 -8,-34 -6,-26 C0,-50 4,-66 8,-82 C22,-56 22,-40 20,-28 C26,-34 28,-40 30,-48 C42,-28 40,-12 32,0Z','#FFC445','none'),('M-12,0 C-16,-16 -6,-24 2,-42 C12,-24 18,-14 12,0Z','#FFF0B0','none')))+'</g>'
def khoi(x,y,s,o=.22): return f'<g transform="translate({x},{y}) scale({s})" filter="url(#mo8)" opacity="{o}">'+ln('M0,0 C-40,-60 40,-110 0,-180 C-34,-240 30,-290 6,-360',c='#fff',w=22)+ln('M24,-10 C0,-70 70,-130 34,-210',c='#fff',w=13)+'</g>'
def caran(x,y,s):
    """bếp cà ràng đất nung miền Tây: lòng bếp + phần đuôi đỡ củi"""
    t=f'<ellipse cx="40" cy="44" rx="230" ry="30" fill="#000" opacity=".35"/>'
    t+=p('M-150,-30 C-160,20 -130,48 -70,50 L190,50 C236,48 244,6 226,-22Z','#B0623C',8)+el(38,-26,190,30,'#8E4A2B',8)+el(-40,-26,92,20,'#3A1D14',0)
    t+=''.join(p(f'M{a-17},{b} q2,-46 17,-48 q15,2 17,48Z','#C47248',7) for a,b in((-122,-18),(44,-18)))
    t+=ln('M40,-22 L262,-50',w=25)+ln('M40,-22 L262,-50',c='#8B5E38',w=13)+ln('M52,-8 L250,-14',w=23)+ln('M52,-8 L250,-14',c='#A06F42',w=11)
    return f'<g transform="translate({x},{y}) scale({s})">{t}{lua(-40,-14,.95)}'+p('M-22,-34 q-18,10 -18,22 h36 q0,-14 -18,-22Z','#C47248',0,'opacity="0"')+'</g>'
def denbao(x,y,s,sang_=True):
    return f'<g transform="translate({x},{y}) scale({s})">'+ln('M-22,-58 Q0,-118 22,-58',w=6)+p('M-24,-62 L24,-62 L16,-80 L-16,-80Z','#6E7B78',6)+p('M-20,-60 C-40,-36 -38,-12 -22,2 L22,2 C38,-12 40,-36 20,-60Z','#FFE9A8' if sang_ else '#9FB0A6',6)+(f'<path d="M0,-44 C14,-24 12,-8 0,-4 C-12,-8 -14,-24 0,-44Z" fill="#F58A2A"/><path d="M0,-28 C6,-18 5,-9 0,-7 C-5,-9 -6,-18 0,-28Z" fill="#FFF3B8"/>' if sang_ else '')+p('M-28,2 L28,2 L32,26 L-32,26Z','#6E7B78',6)+ln('M-30,-58 L-32,4 M30,-58 L32,4',w=4.5)+'</g>'
def gao(x,y,s,f='#3F5638',den=None,seed=5):
    """cây gáo đứng giữa đồng nước"""
    t=el(6,8,120,18,'#101B1B',0,'opacity=".45"')+p('M-44,10 C-26,-60 -34,-150 -60,-220 C-84,-262 -130,-290 -170,-300 C-120,-304 -70,-290 -40,-262 C-30,-310 -10,-360 -22,-420 L10,-424 C22,-370 22,-320 30,-282 C70,-316 120,-326 176,-318 C130,-296 84,-276 58,-232 C34,-180 34,-70 60,10 C40,0 30,6 16,14 C4,2 -20,2 -44,10Z','#6B4A33',8)+ln('M-12,-40 q6,-60 -6,-120 M16,-60 q-2,-50 4,-90',c='#4A3222',w=6)
    R=random.Random(seed)
    for a,b,r in((-190,-330,86),(-100,-400,100),(20,-460,112),(130,-400,100),(212,-330,80),(-30,-370,80),(70,-350,74)):
        t+=el(a,b,r,r*.74,f,8)
    t+=''.join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r*.7:.0f}" fill="{f}"/>' for a,b,r in((-100,-385,74),(20,-430,84),(120,-385,74),(0,-370,90)))
    t+=''.join(ln(f'M{a},{b} q14,10 28,0',c='#26361F',w=5) for a,b in((-200,-330),(-120,-420),(-20,-480),(60,-440),(140,-400),(190,-330),(-60,-380),(20,-390)))
    if den: t+=ln('M150,-306 l0,70',w=5)+denbao(150,-150,.85,True)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def gon(x,y,rx,c='#CFE8E2',o=.5,n=3): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx*(1+i*.34):.0f}" ry="{rx*(1+i*.34)*.17:.0f}" fill="none" stroke="{c}" stroke-width="{4-i}" opacity="{o*(1-i*.27):.2f}"/>' for i in range(n))
def sao(n,y,seed): 
    R=random.Random(seed); return ''.join(f'<circle cx="{R.randint(20,1900)}" cy="{R.randint(20,y)}" r="{R.choice((1.6,2,2.8))}" fill="#E8E6C8" opacity="{R.uniform(.35,.8):.2f}"/>' for _ in range(n))
def rung(y,f,seed,b=26,h=60):
    R=random.Random(seed); d=f'M0,{y+140} L0,{y}'; x=0
    while x<W: w=R.randint(50,110); d+=f' q{w/2:.0f},{-R.randint(b,h)} {w},0'; x+=w
    return p(d+f' L{x},{y+140}Z',f,5)
def suong(ds,o=.5): return f'<g filter="url(#mo22)" opacity="{o}">'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#fff"/>' for x,y,a,b in ds)+'</g>'

# ---------- miền Bắc ----------
def nhatranh(x,y,s,seed=0,den=False):
    """nhà tranh vách đất Bắc Bộ: nền thấp, mái rạ dày, hè gạch"""
    R=random.Random(seed); W_='#F7B949' if den else '#33231A'
    t='<ellipse cx="0" cy="8" rx="200" ry="20" fill="#3E4A35" opacity=".35"/>'+p('M-176,-12 H176 V8 H-176Z','#9C7B5C',5)
    t+=p('M-150,-118 H150 V-12 H-150Z','#C8A071',6)+''.join(ln(f'M{R.randint(-140,130)},{R.randint(-108,-24)} l{R.randint(8,20)},{R.randint(-3,3)}',c='#A67F52',w=3) for _ in range(20))
    t+=p('M-30,-104 H30 V-12 H-30Z',W_,5)+ln('M0,-104 V-12',w=3.5)+''.join(p(f'M{a},-92 h44 v34 h-44Z',W_,5)+ln(f'M{a+11},-92 v34 M{a+22},-92 v34 M{a+33},-92 v34',w=3) for a in(-112,68))
    t+=''.join(p(f'M{a-5},-122 h10 v112 h-10Z','#7A5233',4) for a in(-150,-52,52,150))
    t+=p('M-118,-232 Q0,-244 118,-232 L198,-108 '+' '.join(f'L{198-(i+1)*19.8:.0f},{-108+(10 if i%2==0 else 0)}' for i in range(20))+'Z','#A98A55',6)+''.join(ln(f'M{-108+i*18:.0f},-228 L{(-108+i*18)*1.66:.0f},-116',c='#7F6537',w=3) for i in range(13))+ln('M-150,-176 Q0,-160 150,-176',c='#7F6537',w=3)+p('M-122,-240 Q0,-254 122,-240 L126,-222 Q0,-236 -126,-222Z','#86693B',5)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def cayda(x,y,s,f='#33503F',seed=4):
    """cây đa cổ thụ, rễ phụ buông xuống"""
    R=random.Random(seed); t=el(0,12,210,24,'#0B1512',0,'opacity=".45"')
    t+=p('M-120,14 C-84,-30 -78,-120 -96,-210 C-130,-270 -190,-300 -250,-316 L-236,-344 C-170,-330 -110,-300 -78,-262 C-70,-330 -86,-380 -110,-420 L-76,-430 C-50,-380 -34,-340 -20,-300 C-8,-350 6,-400 40,-440 L70,-424 C44,-380 40,-330 48,-276 C84,-316 140,-340 210,-350 L222,-320 C160,-306 104,-270 80,-212 C64,-120 76,-40 128,14 C96,4 70,8 44,18 C20,4 -20,4 -44,18 C-70,8 -96,4 -120,14Z','#5E4632',8)
    t+=ln('M-56,-10 q14,-90 -6,-190 M-14,-6 q-8,-110 4,-220 M34,-10 q-12,-90 4,-190',c='#413021',w=6)
    for a,l in((-206,150),(-176,200),(-150,120),(150,180),(178,130),(206,170)): t+=ln(f'M{a},-316 q{R.randint(-10,10)},{l/2:.0f} {R.randint(-8,8)},{l}',c=K,w=9)+ln(f'M{a},-316 q0,{l/2:.0f} {R.randint(-4,4)},{l}',c='#6E543C',w=4)
    B_=((-250,-360,110),(-130,-440,130),(20,-490,150),(170,-440,130),(260,-360,104),(-60,-380,110),(90,-380,110))
    t+=''.join(el(a,b,r,r*.72,f,8) for a,b,r in B_)+''.join(f'<ellipse cx="{a}" cy="{b+10}" rx="{r*.9:.0f}" ry="{r*.62:.0f}" fill="{f}"/>' for a,b,r in B_)
    t+=''.join(ln(f'M{R.randint(-320,300)},{R.randint(-520,-330)} q13,9 26,0',c='#22362A',w=5) for _ in range(17))
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def gieng(x,y,s):
    """giếng làng xây gạch, thành tròn"""
    t=el(0,26,210,30,'#0B1512',0,'opacity=".4"')+p('M-172,-50 L-160,10 Q0,66 160,10 L172,-50Z','#8A5A44',8)
    t+=''.join(ln(f'M{-166+k*3},{-30+k*20} Q0,{26+k*20} {166-k*3},{-30+k*20}',c='#5F3A2B',w=4) for k in range(3))+''.join(ln(f'M{a},{18-abs(a)*.16+((i%2)*10):.0f} v-18',c='#5F3A2B',w=4) for i,a in enumerate(range(-140,150,28)))
    t+=el(0,-50,176,46,'#A9785C',8)+el(0,-50,136,32,'#0A1216',7)+'<ellipse cx="0" cy="-42" rx="96" ry="15" fill="#2C5060"/><ellipse cx="18" cy="-42" rx="30" ry="5" fill="#E8EED2" opacity=".75"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def buitre(x,y,s,f='#4F6B3E',seed=3):
    R=random.Random(seed); t=''
    for i in range(9):
        a=-70+i*17; h=R.randint(290,400); b=a+(a*.9)+R.randint(-20,20)
        t+=ln(f'M{a*.5:.0f},0 Q{a},{-h*.6:.0f} {b},{-h}',c=K,w=13)+ln(f'M{a*.5:.0f},0 Q{a},{-h*.6:.0f} {b},{-h}',c='#7E8F4C',w=7)
        for k in range(8):
            u=.38+k*.085; q=1-u; X=q*q*a*.5+2*q*u*a+u*u*b; Y=-(2*q*u*h*.6+u*u*h); r=R.randint(-50,50); t+=f'<ellipse cx="{X:.0f}" cy="{Y:.0f}" rx="30" ry="8" fill="{f}" stroke="{K}" stroke-width="2.4" transform="rotate({r} {X:.0f} {Y:.0f})"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def chum(x,y,s,f='#7A4630'): return f'<g transform="translate({x},{y}) scale({s})">'+el(0,4,80,12,'#000',0,'opacity=".4"')+p('M-40,-128 C-92,-104 -90,-30 -50,0 H50 C90,-30 92,-104 40,-128Z',f,8)+el(0,-128,44,12,'#1C1512',7)+ln('M-58,-76 Q0,-58 58,-76',c='#A4684A',w=5)+'</g>'
# ================= CẢNH 1 =================
def canh1():
    d=D+lg('troi',[(0,'#E8BC80'),(1,'#F8E2B6')])+lg('nuoc',[(0,'#EAD9A6'),(.3,'#CDD2AE'),(1,'#A3C0B2')])+lg('song',[(0,'#A9CBC6'),(1,'#7FAFB0')])+rg('toi1',960,520,1200,[(0,'#fff'),(.75,'#FFF9EE'),(1,'#D9BC92')])
    s=rect(0,0,W,H,'url(#troi)')+'<circle cx="1390" cy="205" r="82" fill="#FFF3CF" opacity=".9"/><circle cx="1390" cy="205" r="140" fill="#FFF3CF" opacity=".28"/>'
    s+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#FFF2D2" opacity=".7"/>' for x,y,a,b in((520,170,190,26),(1010,110,230,24),(1700,130,170,22)))
    s+=f'<g opacity=".55">{rung(312,"#B9925F",3,24,64)}</g>'+rung(346,'#8E8A52',8,18,46)
    for x,k,l in((150,.62,16),(215,.5,-14),(690,.5,14),(1180,.52,-12),(1240,.64,18),(1790,.62,-16)): s+=dua(x,372,k,'#7B8C4A',l)
    s+=rect(0,366,W,720,'url(#nuoc)')+ln('M0,366 L1920,366',w=5)
    # ô ruộng ngập + bờ
    for q,f in((('M60,430 L420,430 L350,500 L-40,500Z'),'#D9A93F'),('M470,424 L760,424 L735,486 L420,486Z','#A9AE55'),('M1180,424 L1480,424 L1540,486 L1200,486Z','#D9A93F'),('M1560,430 L1900,430 L2000,505 L1640,505Z','#A9AE55'),('M-60,560 L300,560 L180,690 L-200,690Z','#A9AE55'),('M1500,570 L1960,570 L2100,710 L1590,710Z','#D9A93F'),('M-60,800 L360,800 L230,1090 L-200,1090Z','#C9A544'),('M1400,830 L1960,830 L2100,1090 L1480,1090Z','#A9AE55')):
        s+=p(q,f,5,'opacity=".92"')
    for q in('M90,452 h270','M60,474 h260','M1215,448 h250','M1225,468 h270','M1560,610 h320','M1590,650 h340','M0,860 h270','M-10,920 h240','M-10,980 h210'): s+=ln(q,c='#8F7A2E',w=4,e='stroke-dasharray="16 20" opacity=".7"')
    # con kinh uốn
    s+=p('M905,366 C860,470 1080,540 1010,660 C950,780 620,860 560,1090 L1190,1090 C1180,900 1270,760 1230,650 C1190,540 980,470 965,366Z','url(#song)',6)
    R=random.Random(11)
    for _ in range(64):
        y=R.randint(400,1060); x=R.randint(0,1900); s+=ln(f'M{x},{y} q{10+y*.02:.0f},-{4+y*.004:.0f} {22+y*.05:.0f},0',c='#F7F6DC',w=2.5+y*.0022,e='opacity=".75"')
    s+=suong([(250,400,260,34),(820,395,240,30),(1560,398,280,34)],.6)
    for x,y,k,sd in((210,450,.42,1),(560,462,.42,2),(770,440,.36,3),(1110,440,.38,4),(1340,462,.42,5),(1800,458,.44,6)): s+=nha(x,y,k,sd)
    s+=bui(440,470,.5)+bui(1240,470,.5)+bui(1740,480,.6)+bui(180,480,.5)
    s+=nha(460,610,.66,7)+nha(720,650,.72,8)+nha(1340,630,.7,9)+nha(1620,590,.62,10)+dua(1480,610,.8,lech=-24)+bui(585,640,.7)+bui(1210,640,.7)
    # cây gáo xa có đèn: điềm của truyện
    s+=gao(1085,560,.2,'#74803F',den=True)
    s+=dua(48,930,1.4,'#6F8A40',30)+nha(300,952,1.22,11)+dua(1880,930,1.4,'#6F8A40',-40)+nha(1620,965,1.22,12)+bui(545,960,1.0)+gon(300,956,220,'#F4FBF2',.5,2)+gon(1620,969,220,'#F4FBF2',.5,2)
    s+=dien(1330,985,.95,4)+dien(70,1060,1.05,6)+dien(1850,1070,1.0,9)
    s=manh(s,.62)
    s+=suong([(330,600,300,44),(1560,600,320,44),(60,760,300,60),(1880,780,300,60)],.5)
    two=dat('thanh',-70,6,.36,dang='ngoi',fx=10)+dat('mot',70,6,.4,dang='ngoi',mieng_='cuoi',mat_='cuoi',may_='cuoi')
    s+=xuong(905,905,.92,two)+gon(905,945,170,'#F4FBF2',.55)+lucbinh(1130,1010,.95)+lucbinh(700,1035,.8,8)
    s+=ln('M1046,150 q16,-16 30,0 q14,-16 30,0 M1120,190 q13,-13 25,0 q12,-13 25,0 M980,200 q13,-13 25,0 q12,-13 25,0 M1180,140 q12,-12 22,0 q11,-12 22,0',w=5)
    s+=suong([(120,720,300,50),(1850,745,260,46),(960,700,190,26),(60,1060,300,46),(1780,1075,330,44)],.42)+nhan('url(#toi1)')
    return d,s+kenh('trai',True)
# ================= CẢNH 2 =================
def canh2():
    fx_,fy_=930,740
    d=D+rg('den2',fx_,fy_-60,980,[(0,'#A08A68'),(.2,'#7A6750'),(.45,'#4A3D30'),(.75,'#261F1C'),(1,'#131014')])+rg('am2',fx_,fy_-50,520,[(0,'#F08A34',.36),(.5,'#A8481A',.1),(1,'#000',0)])
    s=rect(0,0,W,H,'#A87B4B')
    # vách lá dừa nước
    R=random.Random(4)
    for r in range(11):
        y=70+r*54; s+=rect(0,y,W,54,('#B98B55','#AF8150')[r%2])+ln(f'M0,{y+54} '+' '.join(f'l20,{-5 if i%2 else 5}' for i in range(97)),c='#6E4B2B',w=3.5)
        s+=''.join(ln(f'M{x+R.randint(-6,6)},{y+6} l{R.randint(-4,4)},40',c='#8A6238',w=2.4) for x in range(10,W,34))
    for x in(330,760,1190,1600): s+=p(f'M{x-7},60 h14 v600 h-14Z','#C9A05F',5)+''.join(ln(f'M{x-7},{y} h14',w=3.5) for y in range(130,640,90))
    # kèo mái
    s+=rect(0,0,W,74,'#3C291C')+p('M-10,60 H1930 V92 H-10Z','#6B4528',7)
    for x in(80,1840): s+=p(f'M{x-28},0 h56 v680 h-56Z','#7B5131',8)+ln(f'M{x-8},110 v520 M{x+10},60 v500',c='#5A3920',w=4)
    # cửa sổ nhìn ra đồng nước, có đèn giàn quan tài
    s+=p('M1370,200 H1640 V420 H1370Z','#1A3042',10)+'<circle cx="1440" cy="250" r="25" fill="#E9EBD2"/>'+rect(1375,350,260,66,'#27485A')+p('M1375,352 q40,-20 80,0 q50,-18 90,0 q40,-16 90,0',"#16252A",4)+p('M1540,372 h60 v12 h-60Z M1548,384 v16 M1592,384 v16','#6B4A2E',4)+'<circle cx="1570" cy="356" r="26" fill="#FFB949" opacity=".35"/><circle cx="1570" cy="358" r="7" fill="#FFE08A"/>'+ln('M1505,200 V420',w=8)+p('M1356,420 H1654 V440 H1356Z','#7B5131',7)
    # bàn thờ má
    s+='<g transform="translate(495,0)">'+p('M300,396 H660 V420 H300Z','#8A5A34',7)+ln('M330,420 v56 l-24,-30 M630,420 v56 l24,-30',w=6)+p('M430,254 h100 v136 h-100Z','#5B3A22',7)+rect(441,265,78,114,'#E4D3B0')+f'<g transform="translate(480,334) scale(.31)">{dau("ma",giot=False)[0]}</g>'+p('M350,360 h34 l-4,34 h-26Z','#C98F4B',5)+ln('M360,360 l-4,-50 M367,360 v-58 M374,360 l5,-50',c='#B4363A',w=4)+p('M590,376 q24,26 48,0Z','#EDE6D4',5)+el(614,374,24,9,'#fff',4)+khoi(367,300,.45,.28)+'</g>'
    # xoong nồi treo
    s+='<g transform="translate(-700,0)">'+ln('M930,92 v70',w=5)+p('M890,170 a40,40 0 0 0 80,0Z','#4A4A4E',6)+ln('M884,170 H976',w=7)+ln('M1060,92 v46',w=5)+p('M1034,140 h52 l-8,56 h-36Z','#C79A5A',6)+ln('M1040,160 h42',c='#8A6238',w=4)+'</g>'
    # sàn ván
    s+=rect(0,668,W,420,'#9C6C40')+ln('M0,668 H1920',w=8)+''.join(ln(f'M0,{y} H1920',c='#5F3D22',w=5) for y in(712,762,820,886,960,1040))+''.join(ln(f'M{x},{a} V{b}',c='#5F3D22',w=4) for x,a,b in((240,668,712),(880,668,712),(1500,668,712),(520,712,762),(1300,712,762),(140,762,820),(1720,762,820),(700,820,886),(1180,820,886),(360,886,960),(1560,886,960),(960,960,1040)))
    s+=p('M1660,610 C1640,540 1660,520 1690,516 h60 C1782,520 1800,542 1782,612 C1770,690 1672,690 1660,610Z','#8E5A3A',8)+el(1720,518,42,11,'#4A2C1C',7)
    s+=f'<ellipse cx="560" cy="866" rx="215" ry="22" fill="#000" opacity=".5"/><ellipse cx="1330" cy="866" rx="180" ry="20" fill="#000" opacity=".5"/>'
    s=manh(s,.8)+nhan('url(#den2)')
    s+=quang(867,770,(620,440,290,170),'#96683E',.085)
    d+=den_nv('nva',(.86,.82,.76),46,0)+den_nv('nvb',(.80,.75,.70),-46,0)+den_nv('nvc',(.82,.74,.66),0,0,.0)
    s+=dat('thanh',548,872,1.34,e='filter="url(#nva)"',dang='ngoi',fx=16,fy=4,mat_='buon',may_='lo',tt=(22,-70),tp=(-34,-34),nghieng=3)
    s+=dat('mot',1330,868,1.4,e='filter="url(#nvb)"',dang='ngoi',fx=-17,fy=3,mat_='mo',may_='lo',mieng_='noi3',tt=(52,38),tp=(34,50),nghieng=-5)
    s+=f'<g filter="url(#nvc)">{caran(900,826,.82)}</g>'+f'<circle cx="867" cy="770" r="150" fill="url(#quang)"/>'+lua(867,815,.8)+khoi(870,690,.75,.3)
    d+=rg('quang',867,770,150,[(0,'#FF9A3C',.5),(1,'#FF7A1C',0)])
    s+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFB54A" opacity=".95"/>' for x,y,r in((838,600,4),(905,540,3.4),(930,630,4),(880,470,3),(970,510,3),(815,660,3.4)))
    s+=rect(0,930,W,150,'url(#day)'); d+=lg('day',[(0,'#0C0808',0),(1,'#0C0808',.6)])
    return d,s
# ================= CẢNH 3 =================
def canh3():
    gx,gy=800,800
    d=D+lg('troi3',[(0,'#16213F'),(1,'#3C5A73')])+lg('nuoc3',[(0,'#3F6676'),(1,'#16303B')])+rg('toi3',gx,gy-260,1050,[(0,'#8FA9B4'),(.25,'#6B8593'),(.6,'#3E5064'),(1,'#1C2236')])+rg('ma3',gx,gy-250,430,[(0,'#7BE3CF',.16),(1,'#7BE3CF',0)])+rg('trang3',860,235,420,[(0,'#E9F3DC',.55),(.4,'#8FB2B9',.2),(1,'#000',0)])+lg('day3',[(0,'#050A10',0),(1,'#050A10',.78)])
    s=rect(0,0,W,H,'url(#troi3)')+sao(70,400,9)
    s+='<circle cx="860" cy="235" r="150" fill="#EEF0D6"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#D2D8BE" opacity=".8"/>' for x,y,a,b in((800,190,26,20),(905,170,16,12),(930,270,30,22),(835,290,14,11)))+f'<circle cx="860" cy="235" r="150" fill="none" stroke="{K}" stroke-width="5"/>'
    s+=''.join(f'<path d="{q}" fill="#22344A" opacity="{o}"/>' for q,o in(('M520,250 q70,-34 150,-8 q90,-34 170,6 q90,-18 150,14 q-240,30 -470,-12Z',.75),('M930,330 q80,-28 160,-6 q100,-30 190,14 q-180,30 -350,-8Z',.7),('M60,180 q80,-30 170,-4 q80,-24 150,12 q-170,24 -320,-8Z',.6)))
    s+=rung(478,'#1F3540',12,24,60)+rect(0,520,W,570,'url(#nuoc3)')+ln('M0,520 H1920',w=5)
    s+=''.join(f'<ellipse cx="{860+o}" cy="{y}" rx="{a}" ry="{b}" fill="#EAF1D8" opacity="{c}"/>' for o,y,a,b,c in((0,552,120,6,.6),(-14,584,90,5,.5),(12,618,130,6,.4),(-6,660,80,5,.35)))
    s+=''.join(ln(f'M{x},{y} h{l}',c='#9CC3C6',w=4,e='opacity=".4"') for x,y,l in((120,600,140),(420,660,90),(1180,600,150),(1500,580,120),(240,760,170),(1120,720,110),(80,880,130),(600,930,140)))
    s+=gao(240,815,1.16,'#2F4A3C',den=False)+ln('M414,460 V520',w=5)+denbao(414,612,1.0,False)+gon(245,830,140,'#A9D0CF',.4)
    # bóng dưới nước
    # ma da: cắt ngang hông bởi mặt nước
    d+=f'<clipPath id="nuoccat"><path d="M0,0 H1920 V{gy} Q{gx+190},{gy} {gx+150},{gy} Q{gx},{gy+24} {gx-150},{gy} L0,{gy}Z"/></clipPath>'
    nen3=s; s=''
    d+=f'<clipPath id="bongcat"><rect x="0" y="{gy-440}" width="1920" height="500"/></clipPath>'
    ma=dat("dua",gx,gy+110,1.95,tt=(10,-4),tp=(-64,-34),nghieng=-9,phai_tren=True)
    s+=f'<g transform="translate(0,{gy*1.24:.0f}) scale(1,-.24)" opacity=".3" filter="url(#mo4)"><g clip-path="url(#nuoccat)"><g clip-path="url(#bongcat)">{ma}</g></g></g><g filter="url(#nvm)"><g clip-path="url(#nuoccat)">{ma}</g></g>'
    s+=f'<path d="M{gx-146},{gy} Q{gx},{gy+26} {gx+146},{gy}" fill="none" stroke="#CFF3EA" stroke-width="6" stroke-linecap="round"/>'+gon(gx,gy+8,185,'#BFEDE2',.6,4)
    ma3=s; s=nen3+lucbinh(470,872,1.1,5)+lucbinh(1090,846,.75,8)
    # sàn nước + Mót
    s+=''.join(p(f'M{x},860 h26 v170 h-26Z','#6B4A30',7) for x in(1390,1640,1870))+p('M1330,812 H1950 V866 H1330Z','#8A603C',8)+''.join(ln(f'M{x},814 V864',c='#4E331F',w=5) for x in(1420,1520,1620,1720,1820))+p('M1300,800 H1950 V824 H1300Z','#A4764A',7)
    s+=f'<ellipse cx="1560" cy="806" rx="130" ry="14" fill="#000" opacity=".35"/>'
    mot3=dat('mot',1560,808,1.5,e='filter="url(#nvk)"',fx=-19,mat_='to',may_='lo',mieng_='so')
    s=manh(s,.8)+nhan('url(#toi3)')
    s+=quang(860,235,(560,400,270),'#3E6A86',.10)+'<circle cx="860" cy="235" r="150" fill="#F1F2DC"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#D5DAC4"/>' for x,y,a,b in((790,170,24,18),(905,150,15,11),(950,250,24,18)))+f'<circle cx="860" cy="235" r="150" fill="none" stroke="{K}" stroke-width="4"/>'
    s+=f'<g filter="url(#mo22)" opacity=".3"><ellipse cx="{gx}" cy="{gy-40}" rx="420" ry="60" fill="#9BE0D2"/></g>'+suong([(960,545,620,22),(300,700,360,22),(1480,690,300,18)],.16)
    d+=den_nv('nvm',(.93,.97,.97),0,16,.5,'#04141A',20)+den_nv('nvk',(.70,.73,.80),-40,0,.5,'#03040C')
    s+=ma3+mot3
    s+=ln('M1392,560 q-18,20 0,40 M1366,540 q-26,34 0,78 M1728,560 q18,20 0,40 M1754,540 q26,34 0,78',c='#BCD4E6',w=7,e='opacity=".85"')+rect(0,860,W,220,'url(#day3)')
    return d,s
# ================= CẢNH 4 =================
def canh4():
    lx,ly=960,640
    d=D+lg('troi4',[(0,'#1B2140'),(1,'#40506A')])+lg('nuoc4',[(0,'#3D5A66'),(1,'#1B3038')])+rg('toi4',1010,610,1080,[(0,'#A58A66'),(.22,'#7D6950'),(.5,'#4A4143'),(.8,'#26253A'),(1,'#15172A')])+rg('am4',1010,640,560,[(0,'#FF9C3E',.42),(.5,'#B9501C',.14),(1,'#000',0)])+rg('am4b',391,555,250,[(0,'#FFC25C',.5),(1,'#000',0)])+lg('day4',[(0,'#080608',0),(1,'#080608',.72)])
    s=rect(0,0,W,H,'url(#troi4)')+sao(80,380,21)+'<circle cx="1560" cy="170" r="58" fill="#E9EBD2"/><circle cx="1560" cy="170" r="100" fill="#E9EBD2" opacity=".12"/>'
    s+=rung(470,'#233645',30,24,58)+rect(0,512,W,580,'url(#nuoc4)')+ln('M0,512 H1920',w=5)
    s+=''.join(ln(f'M{x},{y} h{l}',c='#A9C3C0',w=4,e='opacity=".4"') for x,y,l in((700,560,130),(1080,580,120),(1500,620,140),(60,600,100),(820,620,90),(1760,680,100)))
    s+=gao(226,770,1.1,'#3A5240',den=False)+ln('M391,434 V500',w=5)+denbao(391,588,1.05)+gon(236,785,140,'#A9D0CF',.35)
    # bè/sàn cúng
    s+=''.join(p(f'M{x},880 h30 v160 h-30Z','#5E3F28',7) for x in(470,900,1330,1760))+p('M410,862 H1860 V912 H410Z','#805735',8)+''.join(ln(f'M{x},866 V908',c='#4E331F',w=5) for x in range(500,1840,110))+p('M380,776 H1890 L1930,866 H340Z','#A4764A',8)+''.join(ln(f'M{380+i*137},778 L{340+i*144.5:.0f},864',c='#6B4628',w=5) for i in range(1,11))
    # hai anh em quỳ phía sau bên phải
    s+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="16" fill="#000" opacity=".5"/>' for x,y,a in((1400,830,140),(1655,830,120),(1010,840,220),(690,848,150)))
    s=manh(s,.8)+nhan('url(#toi4)')+quang(1000,640,(620,440,290,170),'#96683E',.08)+quang(391,560,(250,160,90),'#D08A2C',.12)+quang(1560,170,(190,130),'#52708C',.10)+'<circle cx="1560" cy="170" r="58" fill="#E6E8D2"/>'+f'<circle cx="1560" cy="170" r="58" fill="none" stroke="{K}" stroke-width="4"/>'
    s+=denbao(391,588,1.05)+''.join(f'<g filter="url(#nvx)">{xuong(x,y,k,nguoixom(-40,0,1.15,a)+denbao(120,-14,1.15))}</g>' for x,y,k,a in((1128,628,.36,'#5A4B3E'),(1862,664,.42,'#47506B')))
    d+=den_nv('nvt',(.88,.83,.77),44,0)+den_nv('nva',(.80,.75,.71),-44,0)+den_nv('nvb',(.66,.63,.64),-44,0)+den_nv('nvx',(.62,.58,.56),0,0,0)+den_nv('nvc',(.84,.76,.68),0,0,0)
    chap=dict(tt=(-12,-72),tp=(12,72))
    s+=dat('thanh',1400,832,1.26,e='filter="url(#nva)"',dang='quy',fx=-15,fy=8,mat_='nham',may_='lo',nghieng=-4,**chap)+dat('mot',1664,832,1.32,e='filter="url(#nvb)"',dang='quy',fx=-15,fy=5,mat_='buon',may_='lo',mieng_='buon',nghieng=-5,**chap)
    # bàn cúng
    b=p('M-190,-96 H190 L210,-70 H-210Z','#9A6238',8)+p('M-196,-70 H196 V-44 H-196Z','#7A4A28',7)+p('M-176,-44 h26 v100 h-26Z M150,-44 h26 v100 h-26Z','#7A4A28',7)
    b+=p('M-40,-150 h52 l-7,52 h-38Z','#D7A35A',6)+ln('M-28,-150 l-6,-74 M-14,-150 v-84 M0,-150 l7,-74',c='#B4363A',w=6)+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#FF8A3C"/>' for x,y in((-34,-226),(-14,-236),(7,-226)))
    b+=el(-120,-104,50,12,'#EDE6D4',6)+''.join(p(f'M{-158+i*15},-112 q4,-44 30,-50 q8,4 4,14 q-18,14 -12,38Z','#F2C638',5) for i in range(4))
    b+=p('M62,-126 q32,44 64,0Z','#EDE6D4',6)+p('M66,-127 q28,-30 56,0Z','#fff',5)+p('M140,-124 q20,32 40,0Z','#5A8AA0',5)+el(160,-124,20,6,'#E8D9A0',4)
    b+=''.join(p(f'M{x-7},-100 v-38 h14 v38Z','#F4E7C8',5)+f'<path d="M{x},-164 q11,14 0,24 q-11,-10 0,-24z" fill="#FFB53A" stroke="#E0681E" stroke-width="3"/>' for x in(-62,36))
    s+=f'<g transform="translate(1010,776)" filter="url(#nvc)">{b}</g>'+khoi(996,540,.9,.3)
    # bà Tư Kiến
    nh=ln('M0,10 L0,-78 M-9,10 L-17,-74 M9,10 L17,-74',c='#B4363A',w=6)+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#FF8A3C"/>' for x,y in((0,-80),(-17,-76),(17,-76)))
    s+=dat('batu',690,850,1.6,e='filter="url(#nvt)"',fx=17,fy=2,mieng_='noi1',may_='lo',tt=(-14,-100),tp=(-52,-62),camp=f'<g transform="rotate(146)">{nh}</g>')
    s+=''.join(f'<path d="M{1010+x},{776-164} q12,15 0,26 q-12,-11 0,-26z" fill="#FFC04A" stroke="#EE6A1E" stroke-width="3"/><circle cx="{1010+x}" cy="{776-150}" r="46" fill="#FF9A3C" opacity=".16"/>' for x in(-62,36))+rect(0,880,W,200,'url(#day4)')
    return d,s
def canh5():
    """cận cảnh, nền mờ phía sau"""
    d,s=canh2(); s=s[:s.index('<g transform="translate(548,872)')]
    d+='<filter id="xa" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="9"/></filter>'+den_nv('can',(.93,.89,.84),70,0,.4,'#060409',44)+lg('day5',[(0,'#080506',0),(1,'#080506',.85)])
    s=f'<g transform="translate(1440,500) scale(1.78) translate(-867,-640)" filter="url(#xa)">{s}<g filter="url(#nvc)">{caran(900,826,.82)}</g><circle cx="867" cy="770" r="150" fill="url(#quang)"/>{lua(867,815,.9)}</g>'
    s+=f'<g transform="translate(720,600) scale(2.55)" filter="url(#can)">{nv("thanh",mat_="to",may_="lo",mieng_="so",fx=8,nghieng=-3)}</g>'
    s+=ln('M830,470 v44 M856,466 v50 M882,470 v44',c='#8FA4D8',w=7,e='opacity=".9"')
    s+=ln('M400,250 q-34,40 0,88 M352,330 q-40,54 4,116 M1046,250 q34,40 0,88 M1094,330 q40,54 -4,116',c='#CFDDEA',w=11,e='opacity=".9"')
    s+=rect(0,820,W,260,'url(#day5)')
    return d,s
TEN={1:'01-lang-que-mua-nuoc-noi',2:'02-ben-bep-lua-ban-dem',3:'03-ma-da-duoi-trang',4:'04-ba-tu-kien-lam-le',5:'05-can-canh'}
if __name__=='__main__':
    for i in (map(int,sys.argv[1:]) if sys.argv[1:] else TEN):
        d,s=globals()[f'canh{i}'](); v=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{d}</defs>{s}</svg>'
        open(f'canh{i}.svg','w').write(v); chup(v,f'canh{i}.png',W,H); print(i,'xong')
