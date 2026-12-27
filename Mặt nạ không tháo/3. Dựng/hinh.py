"""Đạo cụ riêng của tập: cái mặt gỗ, thìa cơm, tay mẹ, mâm cơm, cơm rơi."""
import math,random
from dien import nhieu,kep
from nhanvat import K,p,ln,el

MAT_D='M0,-240 C124,-238 184,-152 178,-36 C172,62 128,196 0,246 C-128,196 -172,62 -178,-36 C-184,-152 -124,-238 0,-240Z'
from ron import union_
import ma_so,ron

def _toc(t,sau,n=1.0):
    """tóc đen ướt mọc từ mép gỗ, bò xuống vách"""
    R=random.Random(5 if sau else 9); s=''
    for i in range(int((46 if sau else 17)*n)):
        u=R.uniform(-1,1); x0=u*150; y0=-232+abs(u)**2.2*150+R.uniform(-6,10); w=1.6*math.sin(t*1.1+i)
        if sau:
            dai=R.uniform(230,520)*(.3+.7*n); x1=x0+(1 if u>0 else -1)*R.uniform(30,100); s+=ln(f'M{x0:.0f},{y0:.0f} C{x1:.0f},{y0-10:.0f} {x1+w*6+R.uniform(-22,22):.0f},{y0+dai*.5:.0f} {x1+R.uniform(-30,30)+w*9:.0f},{y0+dai:.0f}',c='#0C0909',w=R.randint(4,9))
        else:
            dai=R.uniform(36,128) if abs(u)>.35 else R.uniform(14,44); s+=ln(f'M{x0:.0f},{y0:.0f} q{u*30+w:.0f},{dai*.35:.0f} {u*26+R.uniform(-14,14)+w*2:.0f},{dai:.0f}',c='#100C0C',w=R.choice((2.4,3.2,4.4)))
    return s
def mat_go(t,mo=0.0,mat=0.0,liec=0.0,cuoi=0.0,com=0,day=True,ruoi=True,toc=1.0,da=0.0,uot=False,long_mi=False,nham=0.0):
    """cái mặt gỗ quanh gốc (0,0), cao chừng 480. mo: há miệng 0..1; mat: mở mắt 0..1; liec -1..1; cuoi: nhếch mép 0..1; com: số hạt cơm dính môi"""
    R=random.Random(7); s=''
    if day:   # dây vải chàm treo lên đinh
        s+=ln('M-128,-190 Q-60,-300 0,-338 Q60,-300 128,-190',c='#0A0810',w=24)+ln('M-128,-190 Q-60,-300 0,-338 Q60,-300 128,-190',c='#2A2E55',w=14)+el(0,-340,17,17,'#6A625A',6)+el(-4,-344,5,5,'#C9C0B0',0)
    s+=el(16,30,196,250,'#000',0,'opacity=".5" filter="url(#r_mo9)"')+(_toc(t,True,toc) if toc>0 else '')
    s+='<radialGradient id="g_go" gradientUnits="userSpaceOnUse" cx="-30" cy="-50" r="330"><stop offset="0" stop-color="#B07C4C"/><stop offset=".55" stop-color="#7C4F2C"/><stop offset="1" stop-color="#2E1A0D"/></radialGradient>'
    if da>0: s+=f'<radialGradient id="g_dn" gradientUnits="userSpaceOnUse" cx="-30" cy="-50" r="330"><stop offset="0" stop-color="#F0C4A0"/><stop offset=".6" stop-color="#D49A74"/><stop offset="1" stop-color="#8A5A40"/></radialGradient>'
    s+=p(MAT_D,'url(#g_go)',11)+f'<clipPath id="c_go"><path d="{MAT_D}"/></clipPath><g clip-path="url(#c_go)">'
    if da>0: s+=f'<path d="{MAT_D}" fill="url(#g_dn)" opacity="{da:.2f}"/>'
    for i in range(int(17*(1-.8*da))):   # thớ dọc
        x=-190+i*24+R.uniform(-8,8); a=R.uniform(10,24)*(1 if x>0 else -1)
        s+=ln(f'M{x*.55:.0f},-250 C{x+a:.0f},-130 {x-a*.3:.0f},-20 {x+a*.8:.0f},70 S{x*.7:.0f},200 {x*.45:.0f},260',c='#4A2C16',w=R.choice((2.6,3.4,5)),e='opacity=".8"')
    for cx,cy,rx,ry in(((-104,62,40,30),(108,56,36,28),(6,-158,48,24)) if da<.5 else ()):
        for k in range(4): s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*(1-k*.23):.0f}" ry="{ry*(1-k*.23):.0f}" fill="none" stroke="#43260F" stroke-width="3.4" transform="rotate({-18+k*7} {cx} {cy})" opacity=".85"/>'
    if da<.5: s+=ln('M-44,-242 l14,44 -18,32 12,40 -10,26',c='#150A04',w=7)+ln('M120,120 l-22,28 8,30',c='#150A04',w=5)
    else: s+=''.join(el(x,48,34,20,'#D0604A',0,f'opacity="{.34*da:.2f}" filter="url(#r_mo9)"') for x in(-96,96))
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
        if nham>0:
            nap=f'M{x-44},-50 Q{x},{-86} {x+44},-50 Q{x},{-50-34+68*nham:.0f} {x-44},-50Z'
            s+=p(nap,'#8A5A34' if da<.5 else '#D49A74',6)+(''.join(ln(f'M{x-32+i*8},{-50+30*nham*(1-((i-4)/4.6)**2):.0f} l{(i-4)*3},20',c='#140A06',w=4) for i in range(9)) if nham>.6 else '')
        s+=ln(f'M{x-50},-92 Q{x},{-112-4*sx*sx} {x+52},{-84 if sx>0 else -84}',c='#2E1A0C',w=11)
        if long_mi: s+=''.join(ln(f'M{x-34+i*9},{-48+(1-((i-3.8)/4.2)**2)*14:.0f} l{(i-4)*3},18',c='#140A06',w=3) for i in range(9))
        if uot: s+=ln(f'M{x},-10 q{sx*8},60 {sx*2},150',c='#BFDCE6',w=8,e='opacity=".75"')+el(x+sx*2,142,8,12,'#BFDCE6',0,'opacity=".8"')
        if da>.3: s+=ln(f'M{x-48},-96 Q{x},-122 {x+50},-92',c='#2A1610',w=15,e=f'opacity="{da:.2f}"')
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
    if ruoi: s+=el(w*.86+(0 if ruoi is True else ruoi),goc+17,8,8,'#140A06',0)   # nốt ruồi bên mép trái (của nó)
    if da>.3: s+=ln(f'M{-w:.0f},{goc:.0f} Q0,{y-20:.0f} {w:.0f},{goc:.0f}',c='#8A3A36',w=13,e=f'opacity="{da:.2f}"')+ln('M14,100 l6,18',c='#5A1E1E',w=4)
    for i in range(com):
        x=R.uniform(-w*.7,w*.7); yy=y+h+R.uniform(2,30)
        s+=f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="10" ry="5.5" fill="#F1ECD8" stroke="#8F8A72" stroke-width="2" transform="rotate({R.randint(-50,50)} {x:.0f} {yy:.0f})"/>'
    return s+(_toc(t,False,toc) if toc>0 else '')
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
    # tay: ống áo chàm liền một đường cong mềm, bàn tay một khối cầm cán thìa (không nét ngang)
    g+=p('M-244,92 C-330,104 -520,204 -900,452 L-800,664 C-520,440 -340,300 -214,196 C-200,160 -214,108 -244,92Z','#1C1F38',10)
    g+=union_(['M-256,98 C-238,58 -190,42 -148,54 C-118,62 -102,82 -108,100 C-116,122 -142,120 -154,126 C-150,150 -160,168 -186,178 C-214,188 -244,178 -258,156 C-268,138 -266,116 -256,98Z',
               'M-176,58 C-150,34 -112,28 -88,40 C-72,50 -78,68 -96,68 C-118,66 -134,72 -152,84Z'],da,9)
    g+=ln('M-152,88 C-136,94 -122,94 -110,90',c='#8A5A48',w=5)+ln('M-162,124 C-150,122 -140,118 -132,116',c='#8A5A48',w=4.5)+ln('M-172,152 C-164,152 -158,148 -154,144',c='#8A5A48',w=4)
    m=f'<g transform="translate({x:.0f},{y:.0f}) rotate({r}) scale({s})">{g}</g>'
    if khoi and com and thia: m+=khoi_com(t,x+6*s,y-60*s,s,.55)
    return m
def thia_nho(t,tx,ty,x,y):
    """thìa cơm cỡ nhỏ cho cảnh toàn: cán từ tay (tx,ty) tới lòng thìa (x,y)"""
    g=ln(f'M{tx-10},{ty+6} L{x-14},{y+4}',c='#141012',w=14)+ln(f'M{tx-10},{ty+6} L{x-14},{y+4}',c='#C9C3B4',w=7)
    g+=p(f'M{x-28},{y} C{x-26},{y+17} {x+16},{y+20} {x+27},{y-1} C{x+12},{y-6} {x-16},{y-7} {x-28},{y}Z','#C9C3B4',5)
    g+=p(f'M{x-22},{y-1} C{x-20},{y-23} {x+14},{y-26} {x+23},{y-2} Q{x},{y+5} {x-22},{y-1}Z','#E8E3CE',3.5)
    return g+khoi_com(t,x,y-24,.4,.45)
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

# ================= ĐỒ VẬT CẢ TẬP (vẽ quanh gốc 0,0 nếu không ghi khác) =================
def G(x,y,s,m,r=0): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.2f}) scale({s})">{m}</g>'
def tay(x,y,s=1.0,r=0,da='#E6C4A8',ao='#1C1F38',vien='#8E2430',nam=0.0,flip=False,go=0.0):
    """bàn tay nhìn từ mu, cổ tay ở (0,0), ngón hướng lên, tay áo kéo ra ngoài khung; nam 0..1 co ngón; go: vân gỗ.
    Ống áo, cổ tay, lòng bàn tay, ngón: một khối mềm, không có đường ghép ngang"""
    l=1-.62*nam
    if go>=1: da='#8A5A34'
    t=p('M-56,-6 C-66,40 -88,160 -100,320 L-134,1600 L138,1600 L104,320 C92,160 68,40 56,-6 C24,-22 -24,-22 -56,-6Z',ao,9)
    khoi=['M-52,14 C-66,-18 -70,-76 -60,-112 C-40,-140 40,-138 60,-110 C74,-76 68,-20 52,14 C24,30 -24,30 -52,14Z']
    net=''; mong=''
    for gx,a,h,g_,rd in((-42,-9,112,-7,15.5),(-14,-3,138,-2,16.5),(16,3,134,3,16),(45,10,100,9,14.5)):
        hh=max(14,h*l); q=math.radians(g_); c,sn=math.cos(q),math.sin(q)
        T=lambda u,v:f'{gx+u*c-v*sn:.1f},{-112+u*sn+v*c:.1f}'
        khoi.append(f'M{T(-rd-1,26)} C{T(-rd,-hh*.45)} {T(-rd*.82,-hh*.8)} {T(-rd*.72,-hh)} C{T(-rd*.6,-hh-rd*1.25)} {T(rd*.6,-hh-rd*1.25)} {T(rd*.72,-hh)} C{T(rd*.82,-hh*.8)} {T(rd,-hh*.45)} {T(rd+1,26)}Z')
        mong+=f'<ellipse cx="{gx+(hh+2)*sn:.1f}" cy="{-112-(hh+2)*c:.1f}" rx="6.5" ry="9" transform="rotate({g_} {gx+(hh+2)*sn:.1f} {-112-(hh+2)*c:.1f})" fill="{"#5A3A22" if go else "#F2DCC8"}" opacity=".8"/>'
    qa=math.radians(-44+40*nam); ca,sa=math.cos(qa),math.sin(qa)
    T=lambda u,v:f'{-52+u*ca-v*sa:.1f},{-34+u*sa+v*ca:.1f}'
    khoi.append(f'M{T(-24,34)} C{T(-22,-20)} {T(-17,-50)} {T(-13,-68)} C{T(-9,-92)} {T(13,-92)} {T(15,-68)} C{T(19,-40)} {T(24,0)} {T(20,34)}Z')
    t+=union_(khoi,da,9)+mong
    for gx in(-28,1,31): t+=ln(f'M{gx},{-124-10*l:.0f} q{gx*.04:.0f},-{26*l:.0f} {gx*.1:.0f},-{52*l:.0f}',c=K,w=5)   # kẽ giữa các ngón, chạy dọc
    t+=ln('M-30,-108 C-22,-80 -18,-52 -16,-24 M8,-110 C9,-84 10,-58 9,-34 M38,-104 C32,-80 26,-58 24,-40',c='#8A5A46',w=3,e='opacity=".35"')   # gân mu tay
    if go: t+=ln('M-44,-6 C-24,-50 -44,-84 -32,-122 M6,6 C-6,-42 18,-80 2,-134 M40,-4 C52,-52 30,-80 40,-124 M-20,40 C-34,140 -26,240 -48,360 M30,60 C46,150 34,260 56,380',c='#43260F',w=3.5,e=f'opacity="{go:.2f}"')
    return G(x,y,s,f'<g transform="scale(-1,1)">{t}</g>' if flip else t,r)
def cho(t,x,y,s=1.0,the='dung',sua=0.0,flip=False,vay=0.0,tai=0.0):
    """con Vện (chó vàng vện), chân ở (x,y), đầu quay phải. the: dung | ngoi | nam | rut (cụp đuôi)"""
    m,d,v='#B4854E','#6E4A26','#4A2E18'; rung=math.sin(t*9)*3*(sua>0)
    w=math.sin(t*11)*22*vay
    g=el(0,6,190,22,'#000',0,'opacity=".35"')
    if the=='nam':
        g+=p('M-170,0 C-180,-70 -90,-92 20,-80 C90,-72 130,-40 130,0Z',m,8)+ln('M-150,-30 Q-200,-20 -214,4',c=m,w=26)+ln('M70,-4 H200',c=m,w=30)+p('M-90,-60 l20,38 M-30,-74 l18,42 M30,-70 l10,36',v,6)
        hx,hy=150,-62
    else:
        duoi=f'M-130,-140 q-50,-30 -40,{-96+w:.0f}' if the!='rut' else 'M-130,-110 q-30,60 20,108'
        g+=ln(duoi,c='#140C06',w=38)+ln(duoi,c=m,w=22)
        if the=='ngoi':
            g+=''.join(ln(f'M{a},-110 L{a+8},-4',c=m,w=30) for a in(40,86))+p('M-150,0 C-170,-90 -60,-180 40,-200 C110,-200 120,-120 90,-80 C50,-30 0,0 -60,0Z',m,8)
            hx,hy=82,-234
        else:
            g+=''.join(ln(f'M{a},-110 L{a+(-10 if a<0 else 6)},-4',c='#140C06',w=42)+ln(f'M{a},-110 L{a+(-10 if a<0 else 6)},-4',c=m,w=28) for a in(-112,-60,44,90))
            g+=p('M-150,-130 C-140,-190 -40,-180 20,-182 C90,-200 130,-160 116,-110 C90,-70 20,-92 -40,-86 C-90,-76 -146,-84 -150,-130Z',m,8)
            hx,hy=(120,-150) if the=='rut' else (128,-216)
        g+=ln('M-90,-150 l14,40 M-40,-162 l12,44 M10,-166 l8,38',c=v,w=9)
    a=16*sua
    dau=p('M-52,-14 C-56,-70 -14,-86 22,-74 C54,-64 60,-34 56,-18 L112,-6 Q128,8 108,20 L48,26 C20,48 -46,38 -52,-14Z',m,8)
    dau+=p(f'M48,26 L{104-a:.0f},{26+a*1.6:.0f} Q{80-a:.0f},{48+a*1.8:.0f} 34,42Z','#5A1A18' if sua>.1 else d,7)
    if sua>.1: dau+=''.join(p(f'M{xx},24 l6,{11+a*.3:.0f} 6,-11Z','#F4EEDC',2) for xx in(58,74,90))
    dau+=el(108,2,13,11,'#140C08',0)+el(16,-34,10,8,'#1A0E08',0)+el(13,-37,3,3,'#fff',0)+p(f'M-34,-60 L{-46-tai*30:.0f},{-128+tai*18:.0f} L-2,-76Z',d,7)+p(f'M2,-72 L{18+tai*20:.0f},{-132+tai*6:.0f} L34,-70Z',d,7)
    if the=='rut': dau+=ln('M0,-52 L30,-42',c='#140C08',w=7)
    g+=G(hx,hy+rung,1,dau,(-18*sua if the!='nam' else 4))
    return G(x,y,1,f'<g transform="scale({-s if flip else s},{s})">{g}</g>')
def chau(x=0,y=0,s=1.0,nuoc='#33424E',m='',duc=0.0):
    """chậu gỗ nhìn chếch từ trên; m: hình soi dưới nước (vẽ quanh 0,0 trong mặt nước bán kính ~360x190)"""
    g=el(0,190,470,80,'#000',0,'opacity=".4"')+p('M-430,0 C-420,150 -330,250 0,262 C330,250 420,150 430,0Z','#4A3018',10)+''.join(ln(f'M{a},{70+120*(1-(a/430)**2)**.5:.0f} L{a*1.05:.0f},30',c='#24160A',w=6) for a in range(-320,330,106))
    g+=el(0,0,430,222,'#6A4826',10)+el(0,4,380,192,nuoc,7)
    g+=f'<clipPath id="c_nc"><ellipse cx="0" cy="4" rx="376" ry="188"/></clipPath><g clip-path="url(#c_nc)">{m}'
    if duc>0: g+=el(0,4,390,200,'#6A5A40',0,f'opacity="{.92*duc:.2f}"')+''.join(el(int(math.sin(i*7)*260),int(math.cos(i*5)*110),90,34,'#8A7656',0,f'opacity="{.6*duc:.2f}" filter="url(#r_mo9)"') for i in range(9))
    g+='</g>'+ln('M-300,-60 Q-180,-130 40,-134',c='#C8D8E0',w=8,e='opacity=".35"')
    return G(x,y,s,g)
def gon_(t,x,y,rx,n=3,c='#C8D8E0',o=.55,cy_=2.4):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{(u:=((t/cy_+i/n)%1))*rx:.0f}" ry="{u*rx*.45:.0f}" fill="none" stroke="{c}" stroke-width="5" opacity="{o*(1-u):.2f}"/>' for i in range(n))
def giot(x,y0,y1,t,chu=1.6):
    u=(t/chu)%1
    return el(x,y0+(y1-y0)*u*u,9,14,'#BFDCE6',3) if u<.8 else gon_(t,x,y1,70,2,cy_=.8)
def mat_giay(x=0,y=0,s=1.0):
    """mặt nạ giấy vẽ tay đỏ vàng của thầy cúng (hình giản lược)"""
    g=p('M-150,-170 Q0,-230 150,-170 Q176,20 90,150 Q0,214 -90,150 Q-176,20 -150,-170Z','#E8D8AE',8)+p('M-150,-170 Q0,-230 150,-170 L130,-96 Q0,-140 -130,-96Z','#A8231C',6)
    g+=''.join(el(a,-168,17,24,'#D9A52E',4) for a in(-80,0,80))
    for sx in(-1,1):
        g+=f'<path d="M{sx*22},-40 Q{sx*66},-86 {sx*118},-52" fill="none" stroke="#1A0E0A" stroke-width="13" stroke-linecap="round"/>'+el(sx*64,-10,30,17,'#FFF8E4',5)+el(sx*64,-10,9,10,'#1A0E0A',0)+el(sx*94,48,26,18,'#C8382A',0,'opacity=".75"')
    g+=p('M-14,-24 Q0,-30 14,-24 L20,44 Q0,56 -20,44Z','#D9A52E',5)+p('M-58,86 Q0,66 58,86 Q34,124 0,126 Q-34,124 -58,86Z','#A8231C',6)+ln('M-40,94 H40',c='#FFF8E4',w=6)
    return G(x,y,s,g)
def rang_mat_nho(x,y,s,seed=1,mo=0.0,to=0):
    """một cái mặt gỗ đẽo tay nhỏ, cùng một chàng trai, lông mày trái đứt; mo: mở mắt"""
    R=random.Random(seed); mau=R.choice(('#8A5A34','#7A4C2A','#9A6A40','#6E4628'))
    g=el(8,14,92,120,'#000',0,'opacity=".45"')+p('M0,-116 C62,-114 92,-72 88,-18 C84,40 46,100 0,118 C-46,100 -84,40 -88,-18 C-92,-72 -62,-114 0,-116Z',mau,7)
    g+=''.join(ln(f'M{a},-108 C{a*1.4:.0f},-40 {a*.8:.0f},30 {a*.6:.0f},108',c='#43260F',w=2.4,e='opacity=".7"') for a in(-52,-22,14,48))
    for sx in(-1,1):
        h=16*mo*(1.3 if to and seed%3==0 else 1)
        g+=el(sx*34,-22,23,13,'#0A0402',4)
        if mo>.05: g+=el(sx*34,-22,18,h*.62,'#D8D0BC',0)+el(sx*34,-22,min(7,h*.5),min(7,h*.5),'#160C08',0)
    g+=ln('M-60,-46 Q-34,-60 -12,-46',c='#2A160A',w=8)+ln('M12,-48 Q22,-55 31,-55 M44,-53 Q52,-52 60,-45',c='#2A160A',w=8)+ln('M34,-70 l8,30',c='#E8C8A0',w=4)
    g+=ln('M-6,-20 L-12,28 Q0,38 12,28',c='#2E1A0C',w=5)+ln('M-28,62 Q0,76 28,62',c='#1A0C06',w=8)
    return G(x,y,s,g,R.uniform(-9,9))
def ruong_mo(t,mo=0.0,den=0.0):
    """rương mở, nhìn từ trên: các lớp mặt gỗ (toạ độ toàn khung 1920x1080)"""
    s=p('M180,110 H1740 L1850,1060 H70Z','#2A1A0E',12)+p('M250,170 H1670 L1762,990 H158Z','#0E0804',8)
    R=random.Random(4); i=0
    for hang,(y,k,n) in enumerate(((300,1.0,8),(510,1.16,7),(740,1.34,6),(960,1.5,5))):
        for j in range(n):
            x=960+(j-(n-1)/2)*(1300+hang*40)/n+R.uniform(-30,30); i+=1
            s+=rang_mat_nho(x,y+R.uniform(-30,26),k,i,mo=mo,to=1)
    s+=p('M180,110 H1740 L1738,150 H182Z','#5A3A20',8)+p('M70,1060 L1850,1060 L1860,1100 H60Z','#5A3A20',8)
    if den>0: s+=f'<radialGradient id="g_dr" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{.8*den:.2f}"/></radialGradient>'+f'<rect width="1920" height="1080" fill="url(#g_dr)"/>'
    return s
def day_vai(t,x,y,n=1.0):
    """sợi dây vải chàm quấn quanh đinh; n: số vòng 0..2"""
    s=dinh_(0,0)
    for i in range(int(n*24)):
        a=i/24*6.283; b=(i+1)/24*6.283; r=44+i*.5
        s+=ln(f'M{r*math.cos(a):.0f},{r*.55*math.sin(a)+i*.9:.0f} L{(r+.5)*math.cos(b):.0f},{(r+.5)*.55*math.sin(b)+(i+1)*.9:.0f}',c='#2A2E55',w=20)
    return G(x,y,1,s)
def dinh_(x,y,s=1.0): return G(x,y,s,el(8,10,30,26,'#000',0,'opacity=".5"')+el(0,0,26,26,'#6A625A',7)+el(-8,-8,8,8,'#D9D0C0',0)+ln('M0,0 l-6,40',c='#1A120C',w=5))
def den_bat(t,x,y,s=1.0,chay=1.0,pha=0.0,yeu=0.0):
    """ngọn đèn nến dựng trên đáy bát cơm úp; (x,y): đáy bát"""
    g=el(0,8,92,20,'#000',0,'opacity=".4"')+p('M-86,0 Q-72,-60 0,-64 Q72,-60 86,0Z','#D8D0BC',8)+el(0,-64,30,10,'#8A8272',5)+p('M-11,-66 h22 v-86 h-22Z','#E8D8A8',6)+ln('M0,-152 v-14',c='#1A120A',w=5)
    if chay>0:
        k=chay*(1-.6*yeu)*(1+.12*nhieu(t,9,int(pha*7))); ng=(10+26*yeu)*nhieu(t,3,int(pha*13)+1)
        g+=el(0,-196,70*k,86*k,'#FF9A34',0,'opacity=".3" filter="url(#r_mo30)"')+p(f'M-{15*k:.0f},-170 Q-{22*k:.0f},{-200*k-4:.0f} {ng:.0f},{-170-76*k:.0f} Q{6*k+ng*.4:.0f},{-200*k-6:.0f} {17*k:.0f},-172 Q0,-160 -{15*k:.0f},-170Z','#FF9A34',4)+el(0,-180,7*k,13*k,'#FFE8A0',0)
    return G(x,y,s,g)
def dao_sac(x=0,y=0,s=1.0,mo=1.0,phai=0.0,cu=0):
    """đạo sắc: cuộn giấy dài chữ đỏ đen (nét giả chữ), buộc dây đỏ; mo: độ mở 0..1"""
    w=60+600*mo; giay='#C9B484' if cu else '#EADDB4'
    g=el(0,190,w*.6,34,'#000',0,'opacity=".35"')+p(f'M{-w/2:.0f},-170 H{w/2:.0f} V170 H{-w/2:.0f}Z',giay,8)
    if mo>.2:
        R=random.Random(8)
        for cot in range(int(mo*7)):
            x0=w/2-70-cot*82
            for k in range(5 if cot else 3):
                yy=-128+k*56; ten=(cot==2 and k>0)
                g+=''.join(ln(f'M{x0+R.randint(-22,4)},{yy+R.randint(-18,16)} l{R.randint(8,28)},{R.randint(-6,18)}',c='#9E1E18' if ten else '#1C140E',w=6,e=f'opacity="{1-phai*(.85 if ten else .3):.2f}"') for _ in range(5))
        g+=p('M-60,60 h70 v70 h-70Z','#B02A20',0,'opacity=".55"') if not cu else ''
    for sx in(-1,1): g+=p(f'M{sx*w/2-20:.0f},-190 h40 v380 h-40Z','#7E1C1C',8)
    if mo<.2: g+=ln('M-60,0 H60 M0,0 q30,50 10,90 M0,0 q-30,46 -16,86',c='#C0282A',w=12)
    return G(x,y,s,g)
def ngo_hat(x,y,s=1.0,ve=None):
    """ba hạt ngô: ve = None | 'mat' | 'mieng' | 'cua' (hình gợi trên hạt)"""
    g=el(10,66,86,20,'#000',0,'opacity=".45"')+p('M-62,-40 C-56,-92 56,-92 62,-40 C66,16 30,66 0,70 C-30,66 -66,16 -62,-40Z','#E0A62C',8)+p('M-24,70 Q0,30 24,70 Q0,80 -24,70Z','#F2E4C0',5)+el(-24,-48,16,22,'#F8D070',0)
    if ve=='mat': g+=ln('M-34,-14 Q-18,-30 -4,-14 Q-18,0 -34,-14 M4,-14 Q18,-30 34,-14 Q18,0 4,-14',c='#3A1E0A',w=6)
    if ve=='mieng': g+=ln('M-30,-4 Q0,-24 30,-4 Q0,26 -30,-4Z',c='#3A1E0A',w=7)
    if ve=='cua': g+=ln('M-24,22 V-34 H24 V22 M-38,-34 L0,-60 L38,-34 M6,-6 h6',c='#3A1E0A',w=6)
    return G(x,y,s,g)
def bat_com(t,x,y,s=1.0,com=1.0,khoi=True,dua_=True):
    g=el(0,86,170,30,'#000',0,'opacity=".4"')+p('M-160,0 Q-142,100 0,108 Q142,100 160,0Z','#8A8272',9)+el(0,0,160,54,'#D8D0BC',9)+ln('M-130,36 Q0,74 130,36',c='#2E4A7E',w=10)
    if com>0: g+=p(f'M-128,4 C-104,{-110*com:.0f} 104,{-110*com:.0f} 128,4 Q0,42 -128,4Z','#ECE7D2',6)+''.join(hat(math.sin(i*5)*86,-8-abs(math.cos(i*3))*62*com,.8,i*31) for i in range(22))
    if dua_: g+=ln('M-200,-30 L190,-66',c='#140D08',w=20)+ln('M-200,-30 L190,-66',c='#B8894E',w=11)+ln('M-204,-6 L186,-42',c='#140D08',w=20)+ln('M-204,-6 L186,-42',c='#B8894E',w=11)
    m=G(x,y,s,g)
    return m+(khoi_com(t,x,y-90*s*com,s*.9,.4) if khoi and com>0 else '')
def giay_vai(x=0,y=0,s=1.0):
    """đôi giày vải cũ"""
    g=''
    for dx in(-130,130): g+=G(dx,0,1,el(6,40,110,20,'#000',0,'opacity=".35"')+p('M-104,30 C-110,-20 -60,-52 -6,-48 C30,-10 80,-12 108,6 Q120,36 96,40 H-96Z','#2A2E48',8)+p('M-104,28 H104 Q110,50 92,52 H-94Z','#C8B48A',6)+el(-46,-34,42,16,'#0E0C14',5)+ln('M-10,-30 l30,22 M14,-36 l26,20',c='#8E2430',w=5),0 if dx<0 else 4)
    return G(x,y,s,g)
def san_cu(x=0,y=0,s=1.0,an=1):
    """nửa củ sắn nướng"""
    g=p('M-130,-10 C-120,-56 40,-60 110,-34 L96,-8 L122,10 L94,30 C40,52 -110,40 -130,-10Z' if an else 'M-160,-6 C-120,-56 120,-52 164,0 C120,46 -110,40 -160,-6Z','#7A5230',8)
    if an: g+=p('M110,-34 L96,-8 L122,10 L94,30 Q66,0 110,-34Z','#EFE4C4',6)
    g+=''.join(ln(f'M{a},-34 q14,30 -6,56',c='#3A2414',w=4) for a in(-88,-40,8,52))
    return G(x,y,s,g)
def duoc(t,x,y,s=1.0):
    return G(x,y,s,ln('M0,200 L0,-40',c='#140C06',w=34)+ln('M0,200 L0,-40',c='#6A4A26',w=20)+el(0,-110,110,140,'#FF8A2A',0,'opacity=".3" filter="url(#r_mo30)"')+p(f'M-34,-40 Q-60,{-120+10*nhieu(t,7,2):.0f} {18*nhieu(t,4,3):.0f},{-190+14*nhieu(t,8,5):.0f} Q10,-120 40,{-110+10*nhieu(t,6,7):.0f} Q56,-70 32,-40Z','#FF8A2A',5)+p('M-16,-44 Q-24,-86 2,-116 Q26,-80 16,-44Z','#FFD860',0))
def lua_to(t,x,y,s=1.0):
    g=el(0,-60,260,200,'#FF7A1A',0,'opacity=".32" filter="url(#r_mo30)"')
    for i,(a,h,c) in enumerate(((-110,210,'#D9481A'),(96,230,'#D9481A'),(-40,330,'#F07A20'),(44,300,'#F07A20'),(-6,240,'#FFC040'),(-70,150,'#FFD860'),(66,160,'#FFD860'))):
        w=nhieu(t,6+i,i+1); g+=p(f'M{a-52},0 Q{a-70},{-h*.45:.0f} {a+w*26:.0f},{-h*(1+.16*nhieu(t,8,i+9)):.0f} Q{a+22+w*10},{-h*.5:.0f} {a+52},0Z',c,0,'opacity=".94"')
    g+=ln('M-200,6 L150,-30 M200,10 L-130,-34',c='#2A160A',w=44)+''.join(el(a,8,30,17,'#FF9A34',0) for a in(-90,-20,60,120))
    return G(x,y,s,g)
def khoi_huong(t,x,y,s=1.0,o=.45,n=3):
    g=''
    for i in range(n):
        a=(i-(n-1)/2)*46
        g+=ln(f'M{a},0 C{a+44*math.sin(t*.9+i):.0f},-120 {a-52*math.sin(t*1.1+i*2):.0f},-230 {a+30*math.sin(t*.7+i):.0f},-340 S{a+56*math.sin(t*.8+i*3):.0f},-520 {a+20:.0f},-640',c='#D8D4CA',w=12,e=f'opacity="{o*(.7+.3*math.sin(t*1.4+i*2)):.2f}" filter="url(#r_mo3)"')
    return G(x,y,s,g)
def huong(t,x,y,s=1.0):
    g=el(0,40,96,28,'#000',0,'opacity=".35"')+p('M-84,-20 Q-70,54 0,58 Q70,54 84,-20Z','#5A5048',8)+el(0,-20,84,24,'#8A7E70',7)+''.join(ln(f'M{a},-24 L{a*1.5:.0f},-250',c='#8A5A2A',w=10)+el(a*1.5,-254,9,9,'#FF8A34',0)+el(a*1.5,-254,26,26,'#FF8A34',0,'opacity=".3" filter="url(#r_mo9)"') for a in(-30,0,30))
    return G(x,y,s,g)+khoi_huong(t,x,y-254*s,s*.8,.4)
def nguoi_mo(t,x,y,s=1.0,o=.55,mau='#C9D4DC',pha=0.0):
    """người không mặt: gầy, tay dài, đầu trơn nghiêng giật; chân ở (x,y)"""
    g=ma_so.khong_mat(t,0,0,.72*s,seed=int(pha*3)+5,go=False)
    return f'<g transform="translate({x},{y+6*math.sin(t*1.1+pha):.1f})" opacity="{min(1,o*1.35):.2f}">{g}</g>'
def nguoi_ngoi_mo(t,x,y,s=1.0,o=.5,pha=0.0,mau='#C9D4DC'):
    R=int(pha*3)+5; nac=(0,0,12,12,-10,18,18)[math.floor((t*1.3+R)%7)]
    g=ron.ma_doi(0,0,.7*s,ngoi=True,seed=R,dau_=f'<g transform="rotate({nac},0,90)">{ma_so.dau_tron(t,R,go=False)}</g>')
    return f'<g transform="translate({x},{y+3*math.sin(t+pha):.1f})" opacity="{min(1,o*1.35):.2f}">{g}</g>'
def chu_than(x,y,s=1.0,u=1.0,xoa=0.0):
    """chữ 'con đây' viết bằng than trên nền đất; u: viết dần, xoa: chổi quét"""
    n=int(u*7.99)
    ks=['M-90,-70 q-70,-10 -74,66 q0,66 72,56','M-58,-10 q-44,4 -40,42 q10,34 44,14 q24,-30 -4,-56','M14,44 V-8 q36,-24 46,10 v44','M190,-8 q-46,-4 -46,32 q6,38 50,8 M198,-80 V46 M172,-54 H226','M250,-6 q30,-20 42,6 l-4,46 M288,20 q-44,4 -38,22 q14,18 38,-6','M262,-44 l16,-16 16,16','M330,-8 l24,48 M386,-10 L330,96']
    g=''.join(ln(d,c='#0C0806',w=17) for d in ks[:n+1])
    if xoa>0: g+=el(-180+620*xoa/2,10,330*xoa+1,80,'#140E0A',0,f'opacity="{min(.9,xoa*1.1):.2f}" filter="url(#r_mo9)"')+''.join(ln(f'M{-190},{-60+i*24} q{300*xoa:.0f},{18} {600*xoa:.0f},{-10+i*3}',c='#1A120C',w=9,e='opacity=".8"') for i in range(6))
    return G(x,y,s,g,-4)
def choi(x=0,y=0,s=1.0,r=0):
    g=ln('M0,-520 L0,0',c='#140D08',w=34)+ln('M0,-520 L0,0',c='#A8844E',w=22)+''.join(ln(f'M{a*.2:.0f},0 Q{a*.6:.0f},110 {a},250',c='#C8A868' if a%3 else '#8A6E3E',w=11) for a in range(-130,135,13))+p('M-40,-14 h80 v46 h-80Z','#5A3A1E',7)
    return G(x,y,s,g,r)
def ong_tre(x=0,y=0,s=1.0,r=0,nuoc=0.0,t=0):
    g=p('M-44,-250 h88 v500 h-88Z','#7A8A46',8)+el(0,-250,44,16,'#2A3420',7)+''.join(ln(f'M-44,{a} h88',c='#3A4420',w=9) for a in(-90,90))+ln('M-22,-230 v460',c='#A8B870',w=8)
    if nuoc>0: g+=p(f'M-36,-250 q-20,{-90*nuoc:.0f} -110,{-30+200*nuoc:.0f} l40,30 q40,{-150*nuoc:.0f} 106,-200Z','#9AC4D8',0,'opacity=".8"')+''.join(el(-150-60*math.sin(i*4)-90*nuoc,-180+((t*700+i*97)%430),9,15,'#BFDCE6',0) for i in range(14))
    return G(x,y,s,g,r)
def then_cua(x=0,y=0,s=1.0,u=0.0):
    """then cài cửa gỗ; u: cài 0..1"""
    g=p('M-640,-340 H-20 V340 H-640Z','#4A3420',9)+p('M20,-340 H640 V340 H20Z','#43301E',9)+''.join(ln(f'M{a},-330 V330',c='#24160A',w=5) for a in(-470,-240,230,470))
    g+=p('M-300,-60 h90 v120 h-90Z','#2A1A0E',8)+p('M180,-60 h90 v120 h-90Z','#2A1A0E',8)+p(f'M{-600+300*u:.0f},-34 h{600} v68 h-600Z','#7A5A30',9)+ln(f'M{-570+300*u:.0f},0 h{530}',c='#A8844E',w=8)
    return G(x,y,s,g)
def but_long(x=0,y=0,s=1.0,r=0):
    return G(x,y,s,ln('M0,-20 L150,-330',c='#140D08',w=30)+ln('M0,-20 L150,-330',c='#8A5A2A',w=18)+p('M-4,-30 C-30,0 -22,40 -30,66 C10,50 24,14 24,-18Z','#140E0C',5),r)
def giay_chu(x=0,y=0,s=1.0,n=1.0,seed=5,den=0):
    """tờ giấy dài có nét chữ (giả chữ Nôm), viết dần theo n"""
    R=random.Random(seed); g=p('M-430,-260 L430,-280 L450,290 L-450,270Z','#E4D6AC',8)
    k=0; tong=int(120*n)
    for cot in range(5):
        for h in range(4):
            x0=300-cot*150; y0=-190+h*120
            for _ in range(6):
                if k<tong: g+=ln(f'M{x0+R.randint(-36,10)},{y0+R.randint(-34,30)} q{R.randint(0,30)},{R.randint(-8,14)} {R.randint(10,46)},{R.randint(-12,30)}',c='#18100A',w=R.randint(7,12))
                else: R.randint(0,1); R.randint(0,1); R.randint(0,1); R.randint(0,1); R.randint(0,1); R.randint(0,1)
                k+=1
    return G(x,y,s,g)
def sach(x=0,y=0,s=1.0):
    g=el(0,210,470,50,'#000',0,'opacity=".4"')+p('M-470,-190 Q-240,-240 0,-180 Q240,-240 470,-190 L470,190 Q240,150 0,200 Q-240,150 -470,190Z','#17121A',10)+p('M-440,-175 Q-240,-214 -8,-160 V176 Q-240,130 -440,170Z','#E4D6AC',6)+p('M440,-175 Q240,-214 8,-160 V176 Q240,130 440,170Z','#DCCD9E',6)
    R=random.Random(9)
    for x0 in(-370,-270,-170,-80,90,180,280,370):
        for y0 in(-120,-55,10,75): g+=''.join(ln(f'M{x0+R.randint(-18,6)},{y0+R.randint(-16,16)} l{R.randint(6,22)},{R.randint(-5,13)}',c='#1C140E',w=5) for _ in range(4))
    return G(x,y,s,g)
def trong(t,x=0,y=0,s=1.0,dap=0.0):
    k=1+.02*dap
    return G(x,y,s*k,el(0,150,200,40,'#000',0,'opacity=".4"')+p('M-170,-60 Q-210,40 -170,140 H170 Q210,40 170,-60Z','#7E2A20',9)+el(0,-60,170,62,'#D8C09A',9)+el(0,-60,120,42,'#C8AE86',4)+''.join(el(a,-24,9,9,'#C9A24A',3) for a in range(-140,150,40)))
def chieng(t,x=0,y=0,s=1.0,dap=0.0):
    r=math.sin(t*60)*6*dap
    return G(x+r,y,s,ln('M-60,-190 L0,-150 L60,-190',c='#2A1A0E',w=12)+el(0,0,170,170,'#B8862E',10)+el(0,0,126,126,'#C9992E',6)+el(0,0,44,44,'#E0B84A',6)+el(-60,-64,34,22,'#F4D880',0,'opacity=".7"'))+(''.join(f'<circle cx="{x}" cy="{y}" r="{(190+((t*260+i*70)%210))*s:.0f}" fill="none" stroke="#F4D880" stroke-width="5" opacity="{.3*dap:.2f}"/>' for i in range(3)) if dap>0 else '')
def chuong(t,x=0,y=0,s=1.0):
    return G(x,y,s,p('M-60,60 C-56,-20 -40,-80 0,-84 C40,-80 56,-20 60,60Z','#C9992E',8)+el(0,64,66,18,'#8A6A1E',7)+el(0,-96,18,18,'#C9992E',6),14*math.sin(t*7))
def vet_duoc(x,y,o=.5): return f'<ellipse cx="{x}" cy="{y}" rx="300" ry="240" fill="#FF8A2A" opacity="{o*.4:.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def gui_cui(x=0,y=0,s=1.0):
    g=''.join(ln(f'M{a},-20 L{a*1.3:.0f},-230',c='#140D08',w=30)+ln(f'M{a},-20 L{a*1.3:.0f},-230',c='#7A5A34',w=18) for a in(-50,-20,10,40,62))+p('M-84,-90 L-62,70 H62 L84,-90Z','#8A6A38',9)+''.join(ln(f'M{-80+i*4},{-66+i*30} H{80-i*4}',c='#4A3418',w=6) for i in range(5))
    return G(x,y,s,g)
def hoa_roi(t,n=34,seed=2,x0=0,x1=1920):
    R=random.Random(seed); s=''
    for i in range(n):
        x=R.uniform(x0,x1); v=R.uniform(40,90); y=(R.uniform(0,1100)+t*v)%1150-40
        s+=f'<ellipse cx="{x+30*math.sin(t+i):.0f}" cy="{y:.0f}" rx="9" ry="6" fill="#F4F1EA" opacity=".9" transform="rotate({(t*40+i*30)%360:.0f} {x+30*math.sin(t+i):.0f} {y:.0f})"/>'
    return s
def dat_roi(t,x0,y0,x1,y1,chu=1.3,pha=0.0):
    u=(t/chu+pha)%1; x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-260*u*(1-u)
    return G(x,y,1,p('M-30,-8 L-10,-30 L22,-24 L32,4 L8,26 L-22,18Z','#6A4A2A',6)+el(-44,10,9,7,'#6A4A2A',3)+el(-58,-14,6,5,'#6A4A2A',3),u*400)
def nuoc_ban(t,x,y,r=300,u=0.0):
    R=random.Random(6); s=''
    for i in range(34):
        a=R.uniform(-2.9,-.25); v=R.uniform(.35,1.0); uu=(u+R.random()*.15)%1
        s+=el(x+math.cos(a)*r*v*uu*1.6,y+math.sin(a)*r*v*uu*1.5+r*uu*uu*1.4,9*(1-uu*.5),13*(1-uu*.5),'#CFE4EE',0,f'opacity="{.95*(1-uu):.2f}"')
    return s
def chu_lon(x,y,s=1.0,n=1.0):
    """một chữ lớn kiểu Nôm (nét giả chữ), viết dần theo n"""
    ks=['M-150,-190 q40,30 60,70','M-190,-60 q90,-24 190,-34','M-100,-50 q4,150 -40,250','M-100,30 q50,20 76,58','M40,-190 q-6,60 -50,110','M20,-150 q90,-10 170,-30','M60,-90 v210','M60,-20 q60,-12 110,-8','M20,130 q100,-20 190,-6','M30,40 q40,30 56,60']
    k=n*len(ks); g=''
    for i,d in enumerate(ks):
        if i<k: g+=ln(d,c='#140C06',w=38 if i%3 else 30)
    return G(x,y,s,g)
def dao_vo(x=0,y=0,s=1.0,r=0):
    """dao đi rừng NẰM TRONG VỎ gỗ, buộc dây (không thấy lưỡi)"""
    return G(x,y,s,p('M-26,-60 H30 L22,300 Q2,340 -20,300Z','#7A5A30',9)+''.join(ln(f'M-28,{a} h60',c='#3A2414',w=14) for a in(-30,90,210))+p('M-18,-190 h38 v132 h-38Z','#3A2414',8)+ln('M-12,-170 h26 M-12,-130 h26 M-12,-90 h26',c='#C9A24A',w=6),r)
def cot_khac(x=960,y=540,s=1.0,n=0.0):
    """cột gỗ có vạch than; n: số vạch 0..3"""
    g=p('M-230,-640 H230 L250,640 H-250Z','#6A4A2A',10)+''.join(ln(f'M{a},-640 q{a*.1:.0f},640 0,1280',c='#43260F',w=6) for a in(-150,-70,40,140))
    for i in range(3):
        u=kep(n-i)
        if u>0: g+=ln(f'M-90,{-160+i*170} L{-90+180*u:.0f},{-176+i*170+10*u:.0f}',c='#0C0806',w=34)
    return G(x,y,s,g)
def mat_trong(x=960,y=540,s=1.5):
    """mặt trong của mặt nạ: lõm, nhẵn bóng, mòn đúng hình một gương mặt"""
    g=el(14,30,200,262,'#000',0,'opacity=".5" filter="url(#r_mo9)"')+p(MAT_D,'#3A2414',13)
    g+=f'<radialGradient id="g_lm" cx="50%" cy="46%" r="56%"><stop offset="0" stop-color="#C8946A"/><stop offset=".7" stop-color="#8A5A38"/><stop offset="1" stop-color="#3A2214"/></radialGradient><g transform="scale(.9)"><path d="{MAT_D}" fill="url(#g_lm)"/></g>'
    for sx in(-1,1):
        cx=sx*70
        g+=el(cx,-44,56,36,'#5A3820',0,'opacity=".75" filter="url(#r_mo3)"')+p(f'M{cx-40},-48 Q{cx},-80 {cx+40},-48 Q{cx},-18 {cx-40},-48Z','#070302',6)+ln(f'M{cx-54},-88 Q{cx},-112 {cx+54},-86',c='#E0B48A',w=12,e='opacity=".55"')+el(sx*96,52,40,28,'#E4BC94',0,'opacity=".35" filter="url(#r_mo9)"')
    g+=p('M-16,-58 C-22,-10 -40,28 -30,46 Q0,58 30,46 C40,28 22,-10 16,-58Z','#6A4226',5)+p('M-56,116 Q0,96 56,116 Q0,146 -56,116Z','#6A4226',5)+el(0,190,46,26,'#E4BC94',0,'opacity=".35" filter="url(#r_mo9)"')+el(0,-170,70,42,'#E4BC94',0,'opacity=".3" filter="url(#r_mo9)"')
    return G(x,y,s,g)
def lo_mat(t,o=1.0,rung=0.0):
    """nhìn qua hai lỗ mắt gỗ: che đen toàn khung, chừa hai lỗ hình hạnh nhân"""
    a=lambda cx:f'M{cx-400},540 Q{cx},170 {cx+400},520 Q{cx+40},880 {cx-400},540Z'
    b=lambda cx:f'M{cx-400},520 Q{cx},170 {cx+400},540 Q{cx-40},880 {cx-400},520Z'
    d=f'M-200,-200 H2120 V1280 H-200Z {a(520)} {b(1400)}'
    return f'<g transform="translate({rung*math.sin(t*3):.1f},{rung*math.cos(t*2.3):.1f})"><path d="{d}" fill="#0C0604" fill-rule="evenodd" opacity="{o}"/>'+''.join(ln(q,c='#5A3418',w=26,e='opacity=".9"') for q in(a(520),b(1400)))+'</g>'
def cuc_dat(x,y,s=1.0,r=0): return G(x,y,s,p('M-30,-8 L-10,-30 L22,-24 L32,4 L8,26 L-22,18Z','#6A4A2A',6),r)
def sang(x,y,s=1.0,r=0):
    g=el(0,0,190,186,'#B8945A',10)+el(0,0,156,152,'#C9A96E',7)+''.join(ln(f'M{-150},{a} Q0,{a+14} 150,{a}',c='#8A6A38',w=5)+ln(f'M{a},-150 Q{a+14},0 {a},150',c='#8A6A38',w=5) for a in range(-110,130,44))
    return G(x,y,s,g,r)
def ruong_dong(t,x=960,y=700,s=1.0,rung=0.0):
    r=rung*math.sin(t*46)
    g=el(0,210,420,44,'#000',0,'opacity=".45"')+p('M-360,-120 H360 L376,200 H-376Z','#4A2E1A',11)+p(f'M-384,{-190-abs(r)*1.4:.0f} H384 L364,-112 H-364Z','#5A3A22',11)+''.join(ln(f'M{a},-110 V190',c='#24160A',w=8) for a in(-240,-80,80,240))+p('M-54,-134 h108 v96 q-54,30 -108,0Z','#8A7240',8)+el(0,-88,15,17,'#1A0E06',0)+ln('M-330,160 H330',c='#C9A24A',w=8,e='opacity=".6"')
    return G(x+r*.5,y,s,g,r*.12)
def go_vang(t,x,y,u,n=3,cach=.45):
    """vòng âm loang cho tiếng gõ; u: giây từ lúc bắt đầu"""
    g=''
    for i in range(n):
        v=(u-i*cach)/.5
        if 0<v<1: g+=f'<circle cx="{x}" cy="{y}" r="{60+260*v:.0f}" fill="none" stroke="#F4E8C8" stroke-width="{14*(1-v):.1f}" opacity="{.85*(1-v):.2f}"/>'
    return g
def luoc(x,y,s=1.0,r=0): return G(x,y,s,p('M-150,-40 Q0,-86 150,-40 L150,0 H-150Z','#8A5A2A',8)+''.join(ln(f'M{a},0 v96',c='#6A4420',w=13) for a in range(-134,140,30)),r)
def khe(ben_trong,rong=150,x=960):
    """nhìn qua khe liếp: trong khe là cảnh ben_trong, hai bên là phên nứa tối"""
    g=ben_trong
    for x0,x1 in((-200,x-rong/2),(x+rong/2,2120)):
        g+=p(f'M{x0:.0f},-60 H{x1:.0f} V1140 H{x0:.0f}Z','#160F0A',10)
        a=x0+46
        while a<x1-30: g+=ln(f'M{a:.0f},-40 V1120',c='#2A1C10',w=26)+ln(f'M{a-7:.0f},-40 V1120',c='#4A341C',w=5); a+=74
    for y in(150,900): g+=ln(f'M-100,{y} H{x-rong/2:.0f} M{x+rong/2:.0f},{y} H2020',c='#3A2814',w=30)
    return g
def vet_sang(x,y,rx,ry,o=.5,c='#FFF2D0'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def toc_chum(x,y,s=1.0,seed=3):
    R=random.Random(seed); g=''.join(ln(f'M{R.randint(-40,40)},{R.randint(-24,20)} q{R.randint(-70,70)},{R.randint(30,120)} {R.randint(-80,80)},{R.randint(120,300)}',c=R.choice(('#0E0A0A','#1A1412','#24201E')),w=R.choice((3,4,6))) for _ in range(46))
    return G(x,y,s,g)
def toc_bo(t,u,x=960,y0=300,n=26,dai=760,seed=12):
    """tóc đen mọc dài, bò xuống vách; u 0..1"""
    R=random.Random(seed); g=''
    for i in range(n):
        x0=x+R.uniform(-260,260); l=dai*R.uniform(.5,1)*u; d=f'M{x0:.0f},{y0}'
        for k in range(1,7): d+=f' L{x0+38*math.sin(k*1.7+i+t*1.4)*(k/6):.0f},{y0+l*k/6:.0f}'
        g+=ln(d,c='#0A0708',w=R.choice((4,6,9)))+el(x0+38*math.sin(6*1.7+i+t*1.4),y0+l,5,7,'#BFDCE6',0,'opacity=".6"')
    return g
def ga(x,y,s=1.0,gay=0.0):
    """gà trống đen trên nền trời hửng"""
    g=p('M-90,0 C-110,-90 -30,-130 20,-90 C30,-150 50,-170 80,-168 L122,-158 L86,-140 C100,-80 90,-10 20,12 C-30,24 -76,26 -90,0Z','#120A08',7)+p('M60,-170 q6,-28 16,-6 q10,-24 16,0 q14,-16 12,12Z','#8E2A22',4)+ln('M-86,-30 C-170,-120 -190,-20 -150,40 M-84,-14 C-160,-60 -160,30 -122,56 M-80,-40 C-130,-150 -200,-90 -186,-10',c='#120A08',w=18)+ln('M-20,14 V80 M20,12 V80 M-40,82 H0 M4,82 H44',c='#C9A24A',w=9)+el(74,-150,5,5,'#F4E8C8',0)
    if gay>0: g+=p(f'M122,-158 L{150+10*gay:.0f},{-176-12*gay:.0f} L104,-166Z','#C9A24A',4)
    return G(x,y,s,g,-8*gay)
def gay(x,y,s=1.0,r=0): return G(x,y,s,ln('M0,0 L40,-420 q6,-60 60,-40',c='#140D08',w=34)+ln('M0,0 L40,-420 q6,-60 60,-40',c='#8A6A3A',w=21),r)
def coi_banh(t,x,y,s=1.0):
    d=abs(math.sin(t*4.2))
    return G(x,y,s,p('M-190,0 L-150,170 H150 L190,0Z','#4A2E1A',10)+el(0,0,190,52,'#6A4426',9)+el(0,4,140,34,'#E8E2CC',5)+ln(f'M{60},{-60-230*d:.0f} L{300},{-240-230*d:.0f}',c='#140D08',w=34)+ln(f'M{60},{-60-230*d:.0f} L{300},{-240-230*d:.0f}',c='#8A6A3A',w=20)+p(f'M6,{-70-230*d:.0f} l60,-40 40,56 -60,42Z','#7A5A32',8))
def mo_hoi_tho(t,x,y,s=1.0,o=1.0):
    k=(t*.7)%1
    return f'<g opacity="{o*(1-abs(k-.45)*1.4):.2f}" filter="url(#r_mo30)">'+el(x,y-40*k,(110+120*k)*s,(70+80*k)*s,'#EAF4F8',0)+'</g>'
def khac_vach(x,y,s=1.0,n=30,u=1.0):
    """mặt sau tấm gỗ với n vạch khắc"""
    g=p(MAT_D,'#6A4426',12)+''.join(ln(f'M{a},-230 q{a*.2:.0f},230 0,460',c='#4A2E18',w=4) for a in(-130,-60,20,100))
    for i in range(int(n*u+.5)):
        cx=-135+(i%10)*30; cy=-110+(i//10)*120
        g+=ln(f'M{cx},{cy} l8,74',c='#E8C8A0',w=8)+ln(f'M{cx+5},{cy} l8,74',c='#2A160A',w=5)
    return G(x,y,s,g)
def mat_mon(x,y,s=1.0):
    """cái mặt cũ nhất, mòn nhẵn, chỉ còn vết đứt ở lông mày"""
    g=el(12,18,196,250,'#000',0,'opacity=".45" filter="url(#r_mo9)"')+p(MAT_D,'#B0845A',11)+el(-30,-60,120,150,'#D8B48A',0,'opacity=".5" filter="url(#r_mo30)"')
    for sx in(-1,1): g+=el(sx*70,-48,40,17,'#7A5230',0,'opacity=".7" filter="url(#r_mo9)"')
    g+=el(0,20,26,50,'#C89A6E',0,'opacity=".7" filter="url(#r_mo9)"')+ln('M-44,116 Q0,126 44,116',c='#8A5E3A',w=7,e='opacity=".55"')
    g+=ln('M26,-92 Q46,-108 62,-100 M86,-92 Q104,-90 116,-80',c='#5A3418',w=13)+ln('M70,-122 l12,54',c='#E8C8A0',w=8)+ln('M75,-122 l12,54',c='#3A2210',w=4)
    return G(x,y,s,g)

def mat_tran(x,y,rx,ry,da='#DDAE88'):
    """mặt trơn: da liền kín, còn gờ hốc mắt, sống mũi, vết miệng dính lại bên dưới (không làm mờ, tránh giống che mặt)"""
    k=da[1:]; d=f'M{x},{y-ry} C{x+rx*1.2:.0f},{y-ry} {x+rx*1.28:.0f},{y+ry*.9:.0f} {x},{y+ry} C{x-rx*1.28:.0f},{y+ry*.9:.0f} {x-rx*1.2:.0f},{y-ry} {x},{y-ry}Z'
    g=f'<radialGradient id="g_tr{k}" cx="40%" cy="32%" r="72%"><stop offset="0" stop-color="#FFF0DC" stop-opacity=".45"/><stop offset=".45" stop-color="#FFF0DC" stop-opacity="0"/><stop offset="1" stop-color="#1A0A06" stop-opacity=".62"/></radialGradient>'
    g+=p(d,da,max(4,rx*.045))+f'<path d="{d}" fill="url(#g_tr{k})"/>'
    for s in(-1,1):
        g+=el(x+s*rx*.38,y-ry*.08,rx*.25,ry*.14,'#3A140C',0,'opacity=".34" filter="url(#r_mo9)"')
        g+=ln(f'M{x+s*rx*.62:.0f},{y-ry*.2:.0f} Q{x+s*rx*.38:.0f},{y-ry*.34:.0f} {x+s*rx*.14:.0f},{y-ry*.2:.0f}',c='#4A2012',w=max(3,rx*.04),e='opacity=".45"')
        g+=ln(f'M{x+s*rx*.56:.0f},{y-ry*.05:.0f} Q{x+s*rx*.38:.0f},{y+ry*.02:.0f} {x+s*rx*.2:.0f},{y-ry*.05:.0f}',c='#4A2012',w=max(2,rx*.022),e='opacity=".35"')
    g+=ln(f'M{x-rx*.02:.0f},{y-ry*.1:.0f} Q{x-rx*.08:.0f},{y+ry*.2:.0f} {x-rx*.1:.0f},{y+ry*.24:.0f} q{rx*.1:.0f},{ry*.07:.0f} {rx*.2:.0f},0',c='#4A2012',w=max(3,rx*.035),e='opacity=".4"')
    g+=ln(f'M{x-rx*.3:.0f},{y+ry*.5:.0f} Q{x:.0f},{y+ry*.46:.0f} {x+rx*.3:.0f},{y+ry*.5:.0f}',c='#4A2012',w=max(3,rx*.035),e='opacity=".5"')
    g+=''.join(ln(f'M{x+rx*a:.0f},{y+ry*.44:.0f} l{rx*.01:.0f},{ry*.11:.0f}',c='#4A2012',w=max(2,rx*.02),e='opacity=".45"') for a in(-.18,-.05,.09,.2))
    return g
