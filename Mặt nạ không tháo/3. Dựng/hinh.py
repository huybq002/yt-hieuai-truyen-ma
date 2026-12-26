"""Đạo cụ riêng của tập: cái mặt gỗ, thìa cơm, tay mẹ, mâm cơm, cơm rơi."""
import math,random
from nhanvat import K,p,ln,el

MAT_D='M0,-240 C124,-238 184,-152 178,-36 C172,62 128,196 0,246 C-128,196 -172,62 -178,-36 C-184,-152 -124,-238 0,-240Z'
def _toc(t,sau):
    """tóc đen ướt mọc từ mép gỗ, bò xuống vách"""
    R=random.Random(5 if sau else 9); s=''
    for i in range(46 if sau else 17):
        u=R.uniform(-1,1); x0=u*150; y0=-232+abs(u)**2.2*150+R.uniform(-6,10); w=1.6*math.sin(t*1.1+i)
        if sau:
            dai=R.uniform(230,520); x1=x0+(1 if u>0 else -1)*R.uniform(30,100); s+=ln(f'M{x0:.0f},{y0:.0f} C{x1:.0f},{y0-10:.0f} {x1+w*6+R.uniform(-22,22):.0f},{y0+dai*.5:.0f} {x1+R.uniform(-30,30)+w*9:.0f},{y0+dai:.0f}',c='#0C0909',w=R.randint(4,9))
        else:
            dai=R.uniform(36,128) if abs(u)>.35 else R.uniform(14,44); s+=ln(f'M{x0:.0f},{y0:.0f} q{u*30+w:.0f},{dai*.35:.0f} {u*26+R.uniform(-14,14)+w*2:.0f},{dai:.0f}',c='#100C0C',w=R.choice((2.4,3.2,4.4)))
    return s
def mat_go(t,mo=0.0,mat=0.0,liec=0.0,cuoi=0.0,com=0,day=True):
    """cái mặt gỗ quanh gốc (0,0), cao chừng 480. mo: há miệng 0..1; mat: mở mắt 0..1; liec -1..1; cuoi: nhếch mép 0..1; com: số hạt cơm dính môi"""
    R=random.Random(7); s=''
    if day:   # dây vải chàm treo lên đinh
        s+=ln('M-128,-190 Q-60,-300 0,-338 Q60,-300 128,-190',c='#0A0810',w=24)+ln('M-128,-190 Q-60,-300 0,-338 Q60,-300 128,-190',c='#2A2E55',w=14)+el(0,-340,17,17,'#6A625A',6)+el(-4,-344,5,5,'#C9C0B0',0)
    s+=el(16,30,196,250,'#000',0,'opacity=".5" filter="url(#r_mo9)"')+_toc(t,True)
    s+='<radialGradient id="g_go" gradientUnits="userSpaceOnUse" cx="-30" cy="-50" r="330"><stop offset="0" stop-color="#B07C4C"/><stop offset=".55" stop-color="#7C4F2C"/><stop offset="1" stop-color="#2E1A0D"/></radialGradient>'
    s+=p(MAT_D,'url(#g_go)',11)+f'<clipPath id="c_go"><path d="{MAT_D}"/></clipPath><g clip-path="url(#c_go)">'
    for i in range(17):   # thớ dọc
        x=-190+i*24+R.uniform(-8,8); a=R.uniform(10,24)*(1 if x>0 else -1)
        s+=ln(f'M{x*.55:.0f},-250 C{x+a:.0f},-130 {x-a*.3:.0f},-20 {x+a*.8:.0f},70 S{x*.7:.0f},200 {x*.45:.0f},260',c='#4A2C16',w=R.choice((2.6,3.4,5)),e='opacity=".8"')
    for cx,cy,rx,ry in((-104,62,40,30),(108,56,36,28),(6,-158,48,24)):
        for k in range(4): s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*(1-k*.23):.0f}" ry="{ry*(1-k*.23):.0f}" fill="none" stroke="#43260F" stroke-width="3.4" transform="rotate({-18+k*7} {cx} {cy})" opacity=".85"/>'
    s+=ln('M-44,-242 l14,44 -18,32 12,40 -10,26',c='#150A04',w=7)+ln('M120,120 l-22,28 8,30',c='#150A04',w=5)
    s+=f'<path d="M60,-240 C170,-140 190,60 40,246 L200,250 L200,-250Z" fill="#0A0503" opacity=".42" filter="url(#r_mo9)"/></g>'
    for sx in(-1,1):   # hốc mắt
        x=sx*70
        s+=f'<path d="M{x-58},-62 Q{x},-108 {x+58},-62 Q{x+46},-6 {x},-2 Q{x-46},-6 {x-58},-62Z" fill="#2A160A" opacity=".75" filter="url(#r_mo3)"/>'
        hoc=f'M{x-42},-48 Q{x},-84 {x+42},-48 Q{x},-14 {x-42},-48Z'
        s+=p(hoc,'#070302',7)
        if mat>.03:
            h=30*mat
            s+=f'<path d="M{x-36},-48 Q{x},{-48-h:.0f} {x+36},-48 Q{x},{-48+h*.8:.0f} {x-36},-48Z" fill="#CFC8B4" stroke="#1A0C06" stroke-width="3"/>'
            r=min(12,h*.55); ix=x+liec*20
            s+=f'<circle cx="{ix:.1f}" cy="-48" r="{r:.1f}" fill="#160C08"/><circle cx="{ix-4:.1f}" cy="-52" r="{r*.24:.1f}" fill="#fff"/>'+ln(f'M{x-36},-48 Q{x},{-52-h:.0f} {x+36},-48',c='#2A160A',w=7)
        s+=ln(f'M{x-50},-92 Q{x},{-112-4*sx*sx} {x+52},{-84 if sx>0 else -84}',c='#2E1A0C',w=11)
        s+=ln(f'M{x+sx*6},-16 q{sx*6},52 {-sx*4},{112+sx*14}',c='#3A2210',w=13,e='opacity=".75"')+ln(f'M{x+sx*4},-14 q{sx*6},50 {-sx*4},{96+sx*14}',c='#E8D4B4',w=2.6,e='opacity=".42"')
    s+=ln('M-12,-70 C-18,-20 -26,20 -34,42 Q0,62 34,42 C26,20 18,-20 12,-70',c='#2E1A0C',w=6)+ln('M-4,-60 L-10,30',c='#C89864',w=7,e='opacity=".55"')+el(-18,46,8,6,'#0E0603',0)+el(18,46,8,6,'#0E0603',0)
    w=62+44*cuoi; h=4+66*mo; y=112; goc=y-34*cuoi
    mieng=f'M{-w:.0f},{goc:.0f} Q0,{y-14+10*cuoi:.0f} {w:.0f},{goc:.0f} Q{w*.55:.0f},{y+h+18*cuoi:.0f} 0,{y+h+20*cuoi:.0f} Q{-w*.55:.0f},{y+h+18*cuoi:.0f} {-w:.0f},{goc:.0f}Z'
    s+=p(mieng,'#0A0302',9)
    if mo>.12 or cuoi>.4:   # răng gỗ cắm lệch
        for i in range(-3,4):
            x=i*w*.24; lech=R.uniform(-4,4)
            s+=p(f'M{x-9:.0f},{y-7+8*cuoi-(i*i)*3.4*cuoi:.0f} h18 l{-6+lech:.0f},{min(25,h*.5+14*cuoi):.0f} h-7Z','#C9A878',3)
            if mo>.3: s+=p(f'M{x-7:.0f},{y+h*.82+16*cuoi-(i*i)*(1.2+4*cuoi):.0f} h15 l-5,{-min(20,h*.3):.0f} h-5Z','#B8955E',3)
    s+=ln(f'M{-w:.0f},{goc:.0f} Q0,{y-14+10*cuoi:.0f} {w:.0f},{goc:.0f}',c='#4A2812',w=6)+ln(f'M{-w*.6:.0f},{y+h+20:.0f} Q0,{y+h+42:.0f} {w*.6:.0f},{y+h+20:.0f}',c='#3A200E',w=6,e='opacity=".8"')
    s+=el(w*.86,goc+17,8,8,'#140A06',0)   # nốt ruồi bên mép trái (của nó)
    for i in range(com):
        x=R.uniform(-w*.7,w*.7); yy=y+h+R.uniform(2,30)
        s+=f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="10" ry="5.5" fill="#F1ECD8" stroke="#8F8A72" stroke-width="2" transform="rotate({R.randint(-50,50)} {x:.0f} {yy:.0f})"/>'
    return s+_toc(t,False)
def mat_o(t,x,y,s,**k): return f'<g transform="translate({x},{y}) rotate({.5*math.sin(t*.9):.2f}) scale({s})">{mat_go(t,**k)}</g>'
def hat(x,y,r=1.0,g=0): return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{11*r:.0f}" ry="{6*r:.0f}" fill="#F1ECD8" stroke="#8F8A72" stroke-width="2" transform="rotate({g} {x:.0f} {y:.0f})"/>'
def cuc_com(x,y,s=1.0,seed=3,bep=0.0):
    """cục cơm nhai dở, nhão và ướt; bep: bẹp xuống nền"""
    R=random.Random(seed); w=38+26*bep; h=30-18*bep
    d=f'M{-w:.0f},4 '+' '.join(f'Q{x0+R.uniform(-8,8):.0f},{y0+R.uniform(-9,9):.0f} {x1:.0f},{y1:.0f}' for x0,y0,x1,y1 in((-w*.9,-h*.7,-w*.45,-h*.8),(-w*.2,-h*1.25,w*.15,-h*.85),(w*.6,-h*1.1,w*.75,-h*.35),(w*1.15,0,w*.6,h*.35),(0,h*.9,-w*.6,h*.4),(-w*1.1,h*.5,-w,4)))+'Z'
    g=f'<path d="{d}" fill="#B9AF8E" stroke="#5A4E36" stroke-width="3" stroke-linejoin="round"/>'
    for _ in range(26):
        a=R.uniform(-w*.82,w*.82); c=R.uniform(-h*.8,h*.35)*(1-(a/w)**2*.6); g+=f'<ellipse cx="{a:.0f}" cy="{c:.0f}" rx="{R.uniform(6,10):.0f}" ry="{R.uniform(3,5):.0f}" fill="{R.choice(("#EDE7D0","#DDD5B8","#CFC6A4"))}" transform="rotate({R.randint(-80,80)} {a:.0f} {c:.0f})"/>'
    g+=f'<ellipse cx="{-w*.25:.0f}" cy="{-h*.45:.0f}" rx="{w*.22:.0f}" ry="{h*.16:.0f}" fill="#fff" opacity=".55"/>'+(f'<ellipse cx="0" cy="{h*.5:.0f}" rx="{w*1.3:.0f}" ry="{9+8*bep:.0f}" fill="#C9C4AC" opacity=".22"/>' if bep>.4 else '')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">{g}</g>'
def com_roi(t,x,y0,y1,n=3,chu_ky=1.5,s=1.0):
    """cơm rơi từng cục từ dưới cằm (y0) xuống nền (y1)"""
    r=''
    for i in range(n):
        u=((t/chu_ky+i/n)%1); roi=min(1,u/.55); y=y0+(y1-y0)*roi*roi
        r+=cuc_com(x+(i-1)*34*s+10*math.sin(i*5),y,s*(.8+.2*((i*7)%3)/2),seed=i+2,bep=max(0,(u-.55)/.1) if u<.65 else 1)
        if u<.55: r+=ln(f'M{x+(i-1)*34*s:.0f},{y-34*s:.0f} v{-60*roi*s:.0f}',c='#D8D2B8',w=3,e='opacity=".45"')
    return r
def com_nam(n=5,x=0,y=0,rx=190,seed=12):
    """những cục cơm đã nằm trên nền"""
    R=random.Random(seed); return ''.join(cuc_com(x+R.uniform(-rx,rx),y+R.uniform(-26,26),R.uniform(.55,.85),seed=i,bep=1) for i in range(n))
def khoi_com(t,x,y,s=1.0,o=.5):
    g=''
    for i in range(3):
        a=(i-1)*30; g+=ln(f'M{a},0 q{22*math.sin(t*1.7+i):.0f},-44 0,-84 q{-22*math.sin(t*1.9+i*2):.0f},-40 {10*math.sin(t+i):.0f},-84',c='#F2EEE4',w=11,e=f'opacity="{o*(.7+.3*math.sin(t*2+i*2)):.2f}" filter="url(#r_mo3)"')
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def thia_tay(t,x,y,s=1.0,r=0,com=True,khoi=True,da='#E6C4A8',thia=True):
    """thìa cơm trong tay mẹ; (0,0) là lòng thìa, tay cầm kéo về bên trái dưới"""
    g='' if not thia else ln('M-30,8 L-250,96',c='#141012',w=40)+ln('M-30,8 L-250,96',c='#B8B2A4',w=26)+ln('M-40,6 L-240,88',c='#E8E4D8',w=6)
    if thia: g+=p('M-64,-4 C-60,34 34,42 62,0 C30,-12 -40,-14 -64,-4Z','#C9C3B4',8)
    if com and thia:
        R=random.Random(2); g+=p('M-52,-6 C-44,-56 30,-62 52,-4 Q0,10 -52,-6Z','#E8E3CE',5)+''.join(hat(R.uniform(-34,36),R.uniform(-34,-4),.75,R.randint(-60,60)) for _ in range(16))
    # tay: ống tay áo chàm viền đỏ, ngón cái đè lên cán
    g+=p('M-300,74 C-420,120 -640,260 -900,470 L-780,640 C-560,400 -380,240 -240,168Z','#1C1F38',10)+p('M-312,68 C-286,104 -268,140 -244,176 L-206,154 C-226,120 -246,82 -272,48Z','#8E2430',8)
    g+=p('M-276,66 C-236,40 -186,48 -158,66 C-138,80 -140,100 -162,104 C-150,122 -168,140 -192,132 C-190,152 -218,160 -232,148 C-254,164 -282,140 -288,116Z',da,8)+p('M-216,68 C-190,44 -150,48 -126,62 C-116,74 -130,86 -146,80 C-168,74 -190,82 -204,92Z',da,7)+ln('M-190,100 q18,6 30,2 M-200,126 q16,8 30,4',c='#8A5A48',w=5)
    m=f'<g transform="translate({x:.0f},{y:.0f}) rotate({r}) scale({s})">{g}</g>'
    if khoi and com and thia: m+=khoi_com(t,x+6*s,y-60*s,s,.55)
    return m
def nhat(t,x,y,s=1.0,kep_com=False):
    """bàn tay mẹ từ trên bên phải xuống nhặt; đầu ngón ở (x,y)"""
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({-s},{s}) rotate(68) translate(130,-92)">{thia_tay(t,0,0,1.0,thia=False)}</g>'+(cuc_com(x,y+8*s,s*.9,seed=4) if kep_com else '')
def bat_canh(x,y,s,mau='#3E6A34'):
    return f'<g transform="translate({x},{y}) scale({s})">'+el(0,66,150,30,'#000',0,'opacity=".35"')+p('M-150,0 Q-132,100 0,108 Q132,100 150,0Z','#8A8272',9)+el(0,0,150,56,'#D8D0BC',9)+el(0,2,122,42,'#26321C',0)+''.join(p(f'M{a},{b} q30,-24 66,0 q-32,20 -66,0Z',mau,4) for a,b in((-86,0),(-20,-14),(16,10),(-48,18)))+'</g>'
def dua(x,y,r,s=1.0,com=False):
    g=''.join(ln(f'M-280,{a} L280,{a*.4}',c='#140D08',w=24)+ln(f'M-280,{a} L280,{a*.4}',c='#B8894E',w=14)+ln(f'M-270,{a-3} L260,{a*.4-3}',c='#E0B878',w=4) for a in(-20,20))
    if com: g+=hat(262,-10,1.1,30)+hat(236,12,.9,-20)
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})">{g}</g>'
def mam(t):
    """mâm mây thấp: bát canh rau, đĩa muối ớt, bát cơm, hai đôi đũa (một đôi chưa ai động)"""
    s=el(0,44,660,330,'#000',0,'opacity=".42"')+el(0,0,640,330,'#7A5A30',12)+el(0,-8,580,286,'#94703C',7)+''.join(f'<ellipse cx="0" cy="-8" rx="{r}" ry="{r*.49:.0f}" fill="none" stroke="#6A4C26" stroke-width="5"/>' for r in(520,430,330,230,130))+''.join(ln(f'M0,-8 L{580*math.cos(a):.0f},{-8+286*math.sin(a):.0f}',c='#6A4C26',w=4) for a in[i*math.pi/14 for i in range(28)])
    s+=bat_canh(-20,-100,1.25)+khoi_com(t,-20,-140,.9,.35)
    s+=el(300,-60,112,48,'#C9C0A8',8)+el(300,-64,84,32,'#E8E4D8',0)+''.join(el(a,b,15,8,'#B8281E',3) for a,b in((270,-70),(318,-58),(296,-78),(336,-74)))
    s+=f'<g transform="translate(-330,-30)">'+p('M-112,0 Q-98,86 0,94 Q98,86 112,0Z','#8A8272',9)+el(0,0,112,40,'#D8D0BC',8)+p('M-90,-2 C-70,-78 70,-78 90,-2 Q0,26 -90,-2Z','#E8E3CE',5)+'</g>'
    s+=dua(-280,176,24,.8,com=True)   # đôi của mẹ: đã ăn, gác lệch, dính cơm
    s+=dua(300,150,0,.86)              # đôi của con: xếp ngay ngắn, chưa ai động
    return s
