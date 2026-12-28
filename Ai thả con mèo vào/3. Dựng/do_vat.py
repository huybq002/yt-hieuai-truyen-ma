"""Người toàn thân và đạo cụ của tập (đầu bà dùng chung hình vẽ trong hinh.py để cận cảnh và toàn cảnh giống nhau)."""
import math,random
import ron
from nhanvat import K,p,ln,el,C as NV
from dien import nhieu,em,kep
import hinh as H
from hinh import _m,_n,_l,_r

def G(x,y,s,*ds,r=0,o=1,lat=False,f=None):
    e=(f' opacity="{o}"' if o<1 else '')+(f' filter="url(#{f})"' if f else '')
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.2f}) scale({-s if lat else s:.3f},{s:.3f})"{e}>'+''.join(ds)+'</g>'
def bong(x,y,rx,ry=None,o=.38): return el(x,y,rx,ry or rx*.14,'#000',0,f'opacity="{o}"')
def quang(x,y,rx,ry,c='#E8742A',o=.3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def phu_(c,o): return f'<rect x="-300" y="-300" width="2520" height="1680" fill="{c}" opacity="{o:.3f}"/>'

# ================= BÀ / CÁI XÁC (chân ở (0,0), cao chừng 640) =================
def _dau(xac,mo,fx,xoay,liec,xoa,sc=.6,mat_mo=False,miem=False): return H.HD+f'<g transform="scale({sc}) rotate({xoay:.1f} 0 150)">{H.dau(xac,mo,fx,liec,xoa,mat_mo,miem)}</g>'
def _mau(xac): return ('#A2A89A','url(#h_vai)','#8A8678') if xac else ('#D2A07C','#5B3A28','#3A2519')
def _chan_tran(x,y,da): return p(f'M{x-20},{y-26} C{x-26},{y-6} {x-34},{y+4} {x-18},{y+8} L{x+22},{y+8} C{x+30},{y} {x+22},{y-10} {x+18},{y-26}Z',da,6)
def ba_dung(x,y,sc=1.0,xac=True,mo=.2,fx=0.0,xoay=0.0,liec=0.0,xoa=True,T=None,P=None,cong=0.0,khan=False,dau_=True,nhon=False,mat_mo=False,miem=False):
    """đứng. T,P: điểm bàn tay trái/phải (toạ độ gốc ở chân). cong: lưng còng 0..1 (đầu hạ thấp, chúi trước)"""
    da,ao,net=_mau(xac); hy=-540+70*cong; hx=34*cong
    s=bong(0,6,130,22)
    s+=_chan_tran(-34,-8-(14 if nhon else 0),da)+_chan_tran(36,-8-(14 if nhon else 0),da)
    if not xac: s+=p('M-70,-190 L-62,-22 L-8,-24 L0,-150 L10,-24 L64,-22 L72,-190Z','#1D1A1C',8)
    s+=p(f'M{hx-52},{hy+96} C{hx-120},{hy+130} -100,-220 -96,{-40 if xac else -130} Q0,{-18 if xac else -112} 96,{-40 if xac else -130} C100,-220 {hx+120},{hy+130} {hx+52},{hy+96} Q{hx},{hy+128} {hx-52},{hy+96}Z',ao,9)
    s+=_n(f'M{hx-30},{hy+150} C-40,-280 -52,-160 -56,{-52 if xac else -136} M{hx+36},{hy+160} C40,-260 30,-170 44,{-50 if xac else -136} M{hx},{hy+124} L4,{-40 if xac else -130}',net,6,.8)
    if not xac: s+=''.join(el(14+hx*.3,y_,7,6,'#C9B48A',3) for y_ in (hy+180,hy+230,hy+280))
    for ben,q in ((-1,T),(1,P)):
        S=(hx+ben*62,hy+130); W=q or (ben*108,hy+390-60*cong)
        E=((S[0]+W[0])/2+ben*34,(S[1]+W[1])/2+26)
        s+=ron.tay_mem(S,E,W,da,'#CBC7BA' if xac else '#5B3A28',24,13)
    s+=p(f'M{hx-22},{hy+44} L{hx-26},{hy+106} Q{hx},{hy+124} {hx+26},{hy+106} L{hx+22},{hy+44}Z',da,6)
    if dau_:
        s+=G(hx,hy,1,_dau(xac,mo,fx,xoay,liec,xoa,mat_mo=mat_mo,miem=miem))
        if khan: s+=G(hx,hy,.6,khan_qua(),r=xoay)
    return G(x,y,sc,s)
def khan_qua():
    """khăn mỏ quạ đội trên đầu bà (toạ độ của H.dau)"""
    return (p('M-134,30 C-166,-130 -96,-214 0,-214 C96,-214 166,-130 134,30 C116,-60 92,-116 40,-130 L0,-96 L-40,-130 C-92,-116 -116,-60 -134,30Z','#1C171C',8)
            +p('M-134,26 C-130,110 -80,168 -10,196 L-30,232 L4,206 L34,236 L14,194 C84,166 130,110 134,26 C110,104 60,160 0,176 C-60,160 -110,104 -134,26Z','#1C171C',7)
            +_n('M-108,-120 Q-60,-188 0,-190 Q60,-188 108,-120','#4A4252',6))
def ba_ngoi(x,y,sc=1.0,xac=True,mo=.2,fx=0.0,xoay=0.0,liec=0.0,xoa=True,T=None,P=None,khan=False,quay=0.0,mat_mo=False,miem=False):
    """ngồi xổm/ngồi bậu: mông ở (0,0); cao chừng 430"""
    da,ao,net=_mau(xac); hy=-380
    s=bong(0,70,190,26)
    s+=p('M-150,30 C-170,-30 -80,-60 0,-44 C80,-60 170,-30 150,30 C140,70 60,78 0,62 C-60,78 -140,70 -150,30Z','#C2BEB0' if xac else '#1D1A1C',9)
    s+=_chan_tran(-96,62,da)+_chan_tran(96,62,da)
    s+=p(f'M-48,{hy+92} C-112,{hy+120} -118,-110 -106,-20 Q0,14 106,-20 C118,-110 112,{hy+120} 48,{hy+92} Q0,{hy+126} -48,{hy+92}Z',ao,9)
    s+=_n(f'M-30,{hy+150} q-20,100 -30,170 M34,{hy+160} q10,90 26,160 M0,{hy+122} V-24',net,6,.8)
    for ben,q in ((-1,T),(1,P)):
        S=(ben*62,hy+122); W=q or (ben*104,-18); E=((S[0]+W[0])/2+ben*46,(S[1]+W[1])/2+20)
        s+=ron.tay_mem(S,E,W,da,'#CBC7BA' if xac else '#5B3A28',23,13)
    s+=p(f'M-22,{hy+44} L-26,{hy+100} Q0,{hy+116} 26,{hy+100} L22,{hy+44}Z',da,6)+G(quay*30,hy,1,_dau(xac,mo,fx,xoay,liec,xoa,mat_mo=mat_mo,miem=miem))
    if khan: s+=G(quay*30,hy,.6,khan_qua(),r=xoay)
    return G(x,y,sc,s)
def ba_nam(x,y,sc=1.0,xac=True,mo=.1,liec=0.0,phu=False,mat_mo=True):
    """nằm trên giường, đầu bên trái; (x,y) = giữa lưng, mặt chiếu"""
    da,ao,net=_mau(xac)
    s=p('M-190,0 C-200,-70 -120,-96 -40,-86 C80,-100 200,-70 300,-46 C360,-40 372,-6 330,0Z',ao,9)+_n('M-60,-80 q60,30 40,74 M120,-78 q40,30 20,70',net,6)
    s+=_chan_tran(356,-22,da)
    if phu:   # phủ kín từ đầu tới chân, một khối liền
        s+=p('M-318,0 C-334,-70 -290,-132 -232,-130 C-186,-128 -168,-100 -140,-98 C-90,-112 -40,-104 10,-98 C100,-102 220,-78 300,-56 C352,-58 392,-30 384,0Z','#CFCBBE',9)
        s+=_m('M-272,-86 q22,-24 40,0 q-20,-6 -40,0Z M-236,-100 q22,-20 38,4 q-20,-8 -38,-4Z','#8A8678')+_n('M-150,-90 q24,44 6,82 M-40,-96 q36,40 18,88 M110,-86 q30,32 12,74 M300,-50 q14,20 6,44','#8A8678',6)
    else:     # nằm ngửa: đầu ngả hẳn, cằm liền cổ áo
        s+=p('M-196,-62 C-170,-76 -150,-70 -128,-66 L-128,-20 C-150,-16 -176,-18 -200,-22Z',da,7)
        s+=G(-226,-62,.54,H.HD+H.dau(xac,mo,0,liec,False) if mat_mo else H.HD+H.dau(False,0,0,0,False),r=-68)
        s+=p('M-160,-70 C-128,-92 -96,-84 -80,-72 C-108,-50 -126,-26 -126,0 L-170,0 C-160,-22 -154,-46 -160,-70Z',ao,8)
        s+=ron.tay_mem((-90,-64),(0,-38),(80,-66),da,'#CBC7BA' if xac else '#5B3A28',22,12)
    return G(x,y,sc,s)
def ba_bo(t,x,y,sc=1.0,mo=.3,bo=1.0):
    """bò trên xà nhìn thẳng người xem, tóc xõa; (x,y) = dưới cằm"""
    d=10*math.sin(t*9)*bo
    da,ao,net=_mau(True)
    s=p('M-150,-190 C-230,-120 -220,20 -160,60 L160,60 C220,20 230,-120 150,-190 C90,-260 -90,-260 -150,-190Z',ao,9)+_n('M-90,-200 q-40,100 -20,220 M90,-200 q40,100 20,220',net,6)
    for b in (-1,1): s+=ron.tay_mem((b*130,-150),(b*300,-190+b*d),(b*230,66+b*d),da,'#CBC7BA',30,15)
    s+=G(0,-118,1,_dau(True,mo,0,6*nhieu(t,1.3,4),0,True,.72))
    s+=''.join(_n(f'M{a},-230 C{a-24},-80 {a+20},40 {a-10+6*math.sin(t*2+a)},{150+abs(a)%70}','#B7B3A8',5,.95) for a in (-118,-96,-70,78,104,126))
    return G(x,y,sc,s)
def dau_lon(t,x,y,sc=1.0,mo=.2,liec=0.0):
    """đầu lộn ngược, tóc bạc xổ xuống; (x,y)=sống mũi"""
    s=''.join(_n(f'M{a*.7:.0f},60 C{a},200 {a+20*math.sin(t*1.7+a)},300 {a*1.15:.0f},{440+abs(a)%90}','#B7B3A8',6,.95) for a in range(-110,111,22))
    # cổ ngắn và vai áo liệm nằm SAU đầu, cằm đè lên cổ
    s+=p('M-52,-80 C-64,-130 -62,-180 -56,-225 L56,-225 C62,-180 64,-130 52,-80Z','url(#h_xac)',9)
    s+=(p('M-58,-196 C-170,-215 -300,-280 -340,-700 L340,-700 C300,-280 170,-215 58,-196 C30,-168 -30,-168 -58,-196Z','#CBC7BA',10)
        +''.join(_n(f'M{k},-232 q{k*.25:.0f},-130 {k*.15:.0f},-400','#8E897C',8,.7) for k in (-190,-90,90,190)))
    s+=H.HD+f'<g transform="rotate(180)">{H.dau(True,mo,0,liec,False)}</g>'
    return G(x,y,sc,s)
def co_nam(nv,x,y,sc):
    """cổ và thân nối sang phải cho cái đầu nằm nghiêng (x,y,sc = chỗ đặt đầu)"""
    c=NV[nv]; r=117*sc
    return (p(f'M{x+r*.55:.0f},{y-r*.12:.0f} C{x+r*.9:.0f},{y-r*.14:.0f} {x+r*1.15:.0f},{y-r*.05:.0f} {x+r*1.45:.0f},{y:.0f} L{x+r*1.45:.0f},{y+r*.62:.0f} C{x+r*1.1:.0f},{y+r*.62:.0f} {x+r*.85:.0f},{y+r*.66:.0f} {x+r*.5:.0f},{y+r*.55:.0f}Z',c['da'],11)
            +p(f'M{x+r*1.2:.0f},{y+r*.84:.0f} C{x+r*1.08:.0f},{y+r*.25:.0f} {x+r*1.2:.0f},{y-r*.42:.0f} {x+r*1.95:.0f},{y-r*.45:.0f} C{x+r*2.6:.0f},{y-r*.45:.0f} 2000,{y-r*.3:.0f} 2100,{y-r*.2:.0f} L2100,{y+r*.84:.0f}Z',c['ao'],12)
            +_n(f'M{x+r*1.24:.0f},{y-r*.02:.0f} q{r*.2:.0f},{r*.3:.0f} {r*.1:.0f},{r*.72:.0f}','#1A1210',10,.6))
def mat_xam(x,y,sc,mo=.2,liec=0.0,xac=True,xoay=0.0,xoa=True,than_=True,fx=0.0,mat_mo=False,miem=False):
    """cận mặt bà (liền cổ vai)"""
    return H.ba(x,y,sc,xac=xac,mo=mo,fx=fx,liec=liec,xoay=xoay,xoa=xoa,than_=than_,mat_mo=mat_mo,miem=miem)
def mat_hai_nua(x,y,sc,t):
    """nửa mặt cười (sống) nửa mặt mếu (xác) giằng nhau"""
    j=4*math.sin(t*31)
    return (f'<clipPath id="c_trai"><rect x="-200" y="-200" width="{x+200+j:.0f}" height="1500"/></clipPath><clipPath id="c_phai"><rect x="{x+j:.0f}" y="-200" width="2400" height="1500"/></clipPath>'
            +f'<g clip-path="url(#c_trai)">{H.ba(x,y,sc,xac=False,mo=.5,xoa=False)}</g><g clip-path="url(#c_phai)">{H.ba(x,y,sc,xac=True,mo=.4,xoa=False)}</g>'+_n(f'M{x+j},{y-200*sc} q14,{90*sc} -8,{190*sc} t6,{170*sc}','#1A0E10',6,.7))
def tay_xam(S,E,W,da='#A2A89A',ao='#CBC7BA',k=4.0):
    return H.canh_tay(S,E,W,da,ao,k)
def mong_tay(x,y,sc=1.0,r=0.0,da='#A2A89A',tu=None,khuyu=None,ao=None):
    """bàn tay già: lòng tròn, ngón dài bo tròn xoè ra, móng tím; gốc ở cổ tay, ngón hướng xuống"""
    s=ron._ong('M0,16 L0,16',122,K)
    ngon=(((-32,6),(-84,66),32),((-30,42),(-62,142),29),((-10,52),(-22,180),31),((13,52),(22,178),31),((32,40),(60,136),28))
    for (x1,y1),(x2,y2),w in ngon:
        d=f'M{x1},{y1} L{x2},{y2}'; s+=ron._ong(d,w+17,K)+ron._ong(d,w,da)
    s+=f'<circle cx="0" cy="16" r="53" fill="{da}"/>'
    s+=_n('M-22,30 q2,18 -6,34 M0,32 q0,20 0,38 M22,30 q4,18 10,32','#5E665E',5,.6)+_n('M-34,-14 q18,-14 42,-10','#FFF',7,.2)
    for (x1,y1),(x2,y2),w in ngon:
        g=math.degrees(math.atan2(x1-x2,y2-y1))
        s+=el(x2,y2,w*.24,w*.36,'#5A4A52',0,f'transform="rotate({g:.0f} {x2} {y2})" opacity=".9"')
    if tu is not None:   # xoay bàn tay cho cổ tay quay về phía cánh tay, ống tay không gập đè lên ngón
        moc=khuyu or tu; muon=math.degrees(math.atan2(moc[0]-x,-(moc[1]-y))); lech=(muon-r+180)%360-180
        if abs(lech)>50: r=muon-math.copysign(20,lech)
    g=math.radians(r); d=(math.sin(g),-math.cos(g))
    return H.ong_tay((x+d[0]*24*sc,y+d[1]*24*sc),d,sc,da,ao,tu,khuyu,w=48,vien=7)+G(x,y,sc,s,r=r)

# ================= NGƯỜI NẰM =================
def nam(n,x,y,sc=1.0,bieu='nham',ao=None,vai=None,liec=0.0,phu=False,mo=0.0,nhap=0.0):
    """người nằm ngửa trên chiếu, đầu bên trái; (x,y)=giữa thân, mặt chiếu. nhap: độ phập phồng ngực"""
    c=NV[n]; a=ao or c['ao']
    s=bong(40,6,400,30,.3)
    s+=p(f'M-170,0 C-180,-60 -110,{-92-nhap} -30,{-84-nhap} C70,-90 190,-66 290,-44 C350,-38 360,-6 320,0Z',a,9)+_n('M-40,-76 q50,30 30,70 M130,-62 q30,26 14,56',c['ao2'],7)
    s+=el(338,-22,30,24,c['da'],7)+el(372,-14,24,18,c['da'],7)
    if not phu:
        d=ron.mat_nguoi(n,bieu=bieu,mo_mieng=mo,liec=liec,chop=0,so=False)
        s+=p('M-200,-68 C-176,-80 -154,-74 -130,-68 L-132,-16 C-156,-14 -180,-18 -204,-24Z',c['da'],7)
        s+=G(-232,-64,.86,d,r=-72)
        s+=p('M-164,-78 C-132,-100 -100,-92 -82,-78 C-110,-54 -128,-28 -128,0 L-172,0 C-164,-26 -158,-52 -164,-78Z',a,8)
    s+=ron.tay_mem((-90,-62),(-6,-30),(74,-52),c['da'],c['ao'],21,12)
    if phu: s+=p('M-330,0 C-340,-90 -260,-150 -170,-120 C-60,-130 100,-92 250,-70 C360,-62 390,-10 380,0Z','#CFCBBE',9)+_n('M-240,-116 q-10,60 -40,110 M-90,-112 q30,50 14,106 M100,-90 q20,40 6,84','#8A8678',7)
    return G(x,y,sc,s)
def chieu(x,y,w=900,h=90):
    return p(f'M{x-w/2},{y} H{x+w/2} L{x+w/2+40},{y+h} H{x-w/2-40}Z','#7E6438',8)+''.join(ln(f'M{a},{y+6} l-4,{h-12}',c='#57421F',w=3) for a in range(int(x-w/2)+30,int(x+w/2),40))

# ================= MÈO =================
def meo_ngoi(t,x,y,sc=1.0,liem=False,uot=False,quay=0.0,mo=1.0):
    """mèo đen ngồi, chân ở (0,0)"""
    d=10*math.sin(t*2.1)
    s=bong(0,4,110,14)+_n(f'M70,-14 C160,-10 170,-90 {140+d},-130','#050608',26)
    s+=p('M-70,0 C-96,-60 -76,-130 -40,-160 C-10,-176 30,-168 48,-140 C86,-100 96,-40 80,0Z','#07080A',5)
    s+=_n('M-20,-6 C-24,-50 -22,-80 -14,-108 M24,-6 C26,-44 24,-70 18,-96','#2C4440',5,.85)
    hx,hy=-8+quay*24,-200+(26 if liem else 0)
    dau_=p('M-62,20 C-70,-24 -58,-50 -52,-92 C-30,-72 -18,-56 -12,-48 C-4,-50 8,-50 16,-48 C24,-58 36,-74 56,-92 C62,-52 74,-22 64,20 C40,54 -40,54 -62,20Z','#07080A',5)
    nh=mo*(0 if 2.9<(t%3.7)<3.05 else 1)
    for e in (-24,28):
        dau_+=f'<ellipse cx="{e}" cy="-4" rx="24" ry="18" fill="#9CFF6A" opacity="{.4*nh:.2f}" filter="url(#r_mo9)"/>'
        dau_+=(_n(f'M{e-14},-4 q14,12 28,0','#C8F55A',4) if liem else f'<path d="M{e-15},-4 Q{e},{-18*nh-4} {e+15},-4 Q{e},{12*nh-3} {e-15},-4Z" fill="#C8F55A"/><ellipse cx="{e}" cy="-5" rx="3" ry="{11*nh:.1f}" fill="#050604"/>')
    dau_+=_m('M-6,18 h14 l-7,9Z','#3A2A2C')+_n('M-12,28 l-60,-4 M-12,34 l-56,10 M16,28 l60,-4 M16,34 l56,10','#8A9A94',2,.7)
    s+=G(hx,hy,1,dau_,r=(14 if liem else 6*nhieu(t,.6,8)+quay*14))
    if liem:
        k=math.sin(t*8)*10
        s+=p(f'M-60,-10 C-80,-80 -70,-{130+k:.0f} -28,-{160+k:.0f} C-12,-{166+k:.0f} -6,-{150+k:.0f} -16,-{138+k:.0f} C-40,-110 -40,-60 -28,-10Z','#0B0C10',5)+el(-16,-150-k+14,9,12,'#A8545C',3)
    if uot: s+=''.join(_n(f'M{a},{b} q-2,14 -4,20','#9FB6C4',3,.8) for a,b in ((-66,-70),(-40,-130),(40,-120),(72,-60),(-50,-200),(46,-196),(-10,-60)))
    return G(x,y,sc,s)
def meo_cong(t,x,y,sc=1.0):
    """mèo cong lưng dựng lông, chân ở (0,0)"""
    s=bong(0,6,190,18)
    s+=_n('M140,-90 C210,-130 220,-220 190,-270','#050608',34)
    s+=''.join(p(f'M{a-12},{b+14} L{a+4},{b-34} L{a+16},{b+12}Z','#07080A',0) for a,b in ((-60,-190),(-30,-214),(2,-224),(34,-218),(66,-200),(96,-176),(-88,-160),(198,-250),(206,-210)))
    s+=p('M-130,0 C-140,-80 -110,-150 -80,-166 C-40,-226 60,-240 110,-180 C150,-150 160,-70 146,0 L112,0 C112,-60 90,-100 60,-112 C20,-90 -30,-90 -62,-108 C-90,-70 -96,-40 -96,0Z','#07080A',5)
    s+=_n('M-80,-168 C-40,-226 60,-240 110,-180','#2C4440',4,.9)
    s+=G(-126,-118,.86,p('M-62,20 C-70,-24 -58,-50 -52,-92 C-30,-72 -18,-56 -12,-48 C-4,-50 8,-50 16,-48 C24,-58 36,-74 56,-92 C62,-52 74,-22 64,20 C40,54 -40,54 -62,20Z','#07080A',5)
        +''.join(f'<ellipse cx="{e}" cy="-6" rx="26" ry="18" fill="#C8F55A" opacity=".45" filter="url(#r_mo9)"/><path d="M{e-16},{-12 if e<0 else -2} Q{e},-16 {e+16},{-2 if e<0 else -12} Q{e},8 {e-16},{-12 if e<0 else -2}Z" fill="#E0FF70"/><ellipse cx="{e}" cy="-5" rx="2.4" ry="9" fill="#050604"/>' for e in (-24,26))
        +p('M-24,20 Q2,12 28,20 Q18,50 2,50 Q-14,50 -24,20Z','#3A0C12',3)+_n('M-14,21 l4,13 M18,21 l-4,13','#F0F0E0',4),r=-10)
    return G(x,y,sc,s)
def meo_nhay(x,y,sc=1.0,r=0.0):
    """mèo đang bay người qua, gốc ở giữa thân, đầu bên phải"""
    s=_n('M-150,0 C-220,10 -260,-30 -290,-70','#050608',28)
    s+=p('M-170,10 C-150,-70 -20,-90 90,-56 C130,-60 150,-40 150,-10 C110,30 -40,30 -90,26Z','#07080A',5)
    for d in ('M-130,0 C-180,40 -200,80 -240,86','M-80,16 C-110,60 -120,100 -150,120','M80,-10 C140,30 170,60 220,74','M110,-30 C170,-10 210,10 260,8'): s+=_n(d,'#07080A',30)
    s+=G(176,-52,.82,p('M-62,20 C-70,-24 -58,-50 -52,-92 C-30,-72 -18,-56 -12,-48 C-4,-50 8,-50 16,-48 C24,-58 36,-74 56,-92 C62,-52 74,-22 64,20 C40,54 -40,54 -62,20Z','#07080A',5)
        +''.join(f'<ellipse cx="{e}" cy="-6" rx="13" ry="8" fill="#C8F55A"/><ellipse cx="{e}" cy="-6" rx="2.4" ry="7" fill="#050604"/>' for e in (-20,24)),r=8)
    s+=_n('M-150,-20 C-60,-80 40,-84 120,-58','#2C4440',4,.9)
    return G(x,y,sc,s,r=r)

# ================= ĐẠO CỤ =================
def ong_trau(x,y,sc=1.0,mop=0.0,r=0.0):
    """ống ngoáy trầu bằng đồng, đáy ở (0,0); mop: đáy phình/móp 0..1"""
    s=p(f'M-42,-130 L-36,-12 C-{30+18*mop:.0f},{8+34*mop:.0f} {30+18*mop:.0f},{8+34*mop:.0f} 36,-12 L42,-130Z','#A87E34',8)+el(0,-130,42,13,'#3A2408',7)+el(0,-129,28,7,'#6E2A20')
    s+=_n('M-28,-116 L-24,-20','#E8C46A',9,.85)+_n('M28,-112 L24,-18','#6E4E1A',10,.85)+_n('M-40,-94 Q0,-80 40,-94 M-38,-40 Q0,-28 38,-40','#5E4214',5)
    if mop>.4: s+=_n(f'M-16,{4+18*mop:.0f} q14,10 30,-2','#5E4214',5)
    return G(x,y,sc,s,r=r)
def chia(x,y,sc=1.0,r=0.0): return G(x,y,sc,_n('M0,0 L0,-170','#17100F',22)+_n('M0,0 L0,-170','#9A8A72',11)+el(0,-176,16,10,'#9A8A72',6),r=r)
def qua_cau(x,y,sc=1.0,bo=False,r=0.0):
    if bo: s=''.join(G(a,0,1,p('M-26,0 C-26,-40 -12,-62 0,-66 C12,-62 26,-40 26,0 Q0,12 -26,0Z','#D9C08A',6)+el(0,-22,12,20,'#8A4A2A'),r=b) for a,b in ((-32,-12),(32,12)))
    else: s=p('M-30,0 C-38,-46 -18,-74 0,-78 C18,-74 38,-46 30,0 C20,18 -20,18 -30,0Z','#5E7A34',7)+p('M-20,-66 Q0,-86 20,-66 Q0,-56 -20,-66Z','#7A6A34',5)
    return G(x,y,sc,s,r=r)
def khoai(x,y,sc=1.0,be=False,vo=False,khoi=None):
    """củ khoai nướng; be: bẻ đôi lộ ruột vàng; vo: chỉ còn vỏ"""
    if vo: s=p('M-60,6 C-70,-20 -30,-34 0,-22 C30,-34 66,-18 54,8 C30,-4 -20,0 -60,6Z','#5A2E28',6)+_n('M-40,-8 q30,-12 70,0','#8A4A3A',5)
    elif be:
        s=''
        for b in (-1,1): s+=G(b*62,0,1,p(f'M{-b*44},-28 C{b*10},-52 {b*70},-30 {b*78},4 C{b*60},32 {b*10},40 {-b*44},28Z','#6E342C',6)+el(-b*44,0,17,29,'#F0BE4A',5)+el(-b*44,0,8,17,'#F8D870'),r=b*9)
    else: s=p('M-84,4 C-70,-34 -20,-46 20,-38 C60,-40 88,-18 92,2 C70,34 20,40 -20,32 C-52,34 -76,22 -84,4Z','#6E342C',7)+_n('M-50,-6 q30,-16 70,-12 M-20,16 q34,6 66,-8','#8A4A3A',5,.8)
    if khoi is not None: s+=''.join(_n(f'M{a},-48 c{14*math.sin(khoi*2+a):.0f},-30 {-18*math.sin(khoi*2.4+a):.0f},-54 {10*math.sin(khoi+a):.0f},-92','#E8E2D4',6,.4) for a in (-30,8,46))
    return G(x,y,sc,s)
def bat_com(x,y,sc=1.0,nut=0.0,do=0.0,trung=True):
    """bát cơm đầy, quả trứng, đôi đũa bông; nut: trứng nứt 0..1; do: đũa đổ 0..1; đáy bát ở (0,0)"""
    def dua(dx):
        s=_n('M0,0 L0,-200','#17100F',13)+_n('M0,0 L0,-200','#D8B88A',7)
        s+=''.join(_n(f'M0,-{150+k*12} q{b*(20+k*3)},{-10+k*5} {b*(24+k*2)},{14+k*5}','#E8D8B0',4) for k in range(4) for b in (-1,1))
        return G(dx,-118,1,s,r=do*(86+dx*.2))
    s=bong(0,4,120,16)+p('M-112,-96 C-104,-20 -60,0 -26,2 L26,2 C60,0 104,-20 112,-96Z','#B8C4C8',8)+_n('M-100,-70 Q0,-40 100,-70','#3A6A8A',7)
    s+=p('M-110,-96 C-100,-150 -50,-170 0,-170 C50,-170 100,-150 110,-96 Q0,-70 -110,-96Z','#EDEBE0',7)+''.join(el(a,b,8,5,'#D8D4C4') for a,b in ((-60,-126),(-20,-148),(40,-140),(70,-112),(-84,-106)))
    s+=dua(-34)+dua(34)
    if trung:
        s+=el(0,-164,34,44,'#F4E8D4',7)
        if nut>0: s+=_n(f'M0,-208 l-8,{18*nut:.0f} l12,{18*nut:.0f} l-10,{20*nut:.0f} l8,{24*nut:.0f}','#3A2418',5)
    return G(x,y,sc,s)
def den_bao(t,x,y,sc=1.0,tat=1.0):
    """đèn bão xách tay, đáy ở (0,0)"""
    f=1+.14*nhieu(t,7,3)
    s=f'<ellipse cx="0" cy="-80" rx="{220*f:.0f}" ry="{190*f:.0f}" fill="#FFA63A" opacity="{.36*tat}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    s+=p('M-46,0 H46 L38,-28 H-38Z','#3A3A40',7)+p('M-34,-28 C-52,-60 -46,-100 -24,-128 H24 C46,-100 52,-60 34,-28Z','#FFD27A',7,f'opacity="{.55+.45*tat}"')+el(0,-72,10,26*f,'#FFF4C0',0,f'opacity="{tat}"')
    s+=p('M-30,-128 H30 L20,-156 H-20Z','#3A3A40',7)+_n('M-42,-20 C-66,-90 -40,-176 0,-196 C40,-176 66,-90 42,-20','#2A2A30',7)
    return G(x,y,sc,s)
def cuoc(x,y,sc=1.0,r=0.0):
    """cái cuốc, gốc ở chỗ tay cầm (cán dài 320 xuống dưới)"""
    s=_n('M0,-30 L0,300','#17100F',30)+_n('M0,-30 L0,300','#8A6236',18)+p('M-10,286 L-96,300 L-104,372 Q-60,384 -20,358 L12,312Z','#6E747A',8)+_n('M-86,306 L-94,366','#B8C0C8',7)
    return G(x,y,sc,s,r=r)
def ho(x,y,w=260): return el(x,y,w/2,w*.17,'#120B08',8)+el(x,y+w*.03,w*.36,w*.09,'#000',0)+''.join(el(x+a*w,y+b*w,w*.07,w*.035,'#4A3020',5) for a,b in ((-.6,.02),(-.5,.1),(.56,.06),(.66,-.02),(.4,.16),(-.3,.18)))
def bao_tai(t,x,y,sc=1.0,dong=0.0,tho_=0.0,mo_=False,xep=False,buoc_=True,chan_=False):
    """bao tải ướt, đáy ở (0,0). dong: cựa 0..1; tho_: phập phồng; xep: bao rỗng"""
    if xep: s=bong(0,6,200,20)+p('M-190,0 C-170,-40 -90,-30 -40,-52 C20,-30 90,-60 130,-34 C170,-30 200,-10 190,4Z','#7A6A48',8)+el(150,-22,44,20,'#1A140C',7)+_n('M-130,-12 q60,-20 110,-6 M20,-22 q50,10 100,-8','#52452C',6)
    else:
        a=dong*26*math.sin(t*13); b=tho_*16*math.sin(t*2.2)
        s=bong(0,6,170,22)+p(f'M-140,0 C{-176-b+a:.0f},-90 {-130-b:.0f},-190 -60,-224 L-40,-262 H40 L60,-224 C{130+b:.0f},-190 {176+b+a:.0f},-90 140,0Z','#7A6A48',9)
        s+=_n(f'M-90,-40 q30,-60 10,-130 M60,-30 q-20,-70 20,-150 M-30,-200 q20,60 0,160','#52452C',7)+''.join(el(c,d,10,14,'#4A3E28',0,'opacity=".7"') for c,d in ((-70,-70),(40,-110),(90,-50),(-10,-30)))
        if buoc_: s+=_n('M-46,-236 q46,16 92,0 M30,-232 q34,30 24,66','#C8B48A',10)
        if mo_: s+=el(0,-258,44,16,'#120C06',7)
        if chan_: s+=el(96+a*.6,-100,34+a*.3,26,'#8E7C56',6)+_n(f'M{80+a*.6},-112 l8,14 M{98+a*.6},-116 l4,16 M{114+a*.6},-108 l0,14','#3A3020',5)
    return G(x,y,sc,s)
def chum_(x,y,sc=1.0,v=False,nap=False):
    s=bong(0,4,150,20)+p('M-70,-260 C-190,-200 -180,-50 -100,0 H100 C180,-50 190,-200 70,-260Z','#6E3A22',10)+el(0,-260,78,20,'#160E0A',9)+_n('M-132,-130 Q0,-96 132,-130','#9A5A38',8)+_n('M-110,-200 C-140,-150 -138,-90 -112,-50','#B07048',9,.7)
    if v: s=bong(0,4,200,24)+''.join(G(a,b,1,p(d,'#6E3A22',8),r=c) for a,b,c,d in ((-140,-20,-20,'M-60,10 C-70,-50 -20,-90 30,-70 L50,10Z'),(60,0,30,'M-50,0 L-20,-90 C40,-80 80,-30 70,10Z'),(190,6,-50,'M-40,0 L0,-60 L44,4Z'),(-10,10,8,'M-70,0 L-40,-40 L20,-20 L40,8Z')))
    if nap: s+=nia(0,-268,.9)
    return G(x,y,sc,s)
def nia(x,y,sc=1.0,r=0.0):
    s=el(0,0,190,44,'#A8844A',9)+el(0,-4,160,34,'#C8A462',5)+''.join(_n(f'M{a},-32 l-14,58','#7E5E2E',4) for a in range(-130,160,26))+''.join(_n(f'M-150,{b} h300','#8E6E3A',3,.8) for b in (-18,-4,10))
    return G(x,y,sc,s,r=r)
def hu(x,y,sc=1.0,niem=True,r=0.0):
    """hũ sành còn niêm, đáy ở (0,0)"""
    s=bong(0,4,110,14)+p('M-50,-170 C-130,-140 -120,-30 -74,0 H74 C120,-30 130,-140 50,-170Z','#4E3A2A',9)+_n('M-84,-120 C-100,-90 -96,-60 -80,-36','#8A6A4A',9,.8)+p('M-52,-196 H52 L50,-168 H-50Z','#4E3A2A',8)
    s+=(p('M-62,-206 C-40,-236 40,-236 62,-206 L54,-182 Q0,-196 -54,-182Z','#9A2E24',8)+_n('M-56,-186 Q0,-200 56,-186','#D9B050',6)) if niem else el(0,-196,52,13,'#120C08',7)
    s+=_n('M-92,-92 h184','#2E2016',6,.7)
    return G(x,y,sc,s,r=r)
def quan_tai(x,y,sc=1.0,nap=True,rung=0.0,dung=False,mo_nap=0.0,trong=''):
    """quan tài gỗ mộc, đáy ở giữa (0,0). nap: đậy nắp; mo_nap: nắp xê; trong: hình người bên trong"""
    j=rung
    s=bong(0,10,480,34)
    if not nap: s+=p('M-420,-170 L380,-190 L440,-150 L-440,-126Z','#1A0E08',8)+trong
    s+=p('M-440,-130 L440,-154 L404,-6 L-404,10Z','#6E4A2A',10)+_n('M-400,-80 q200,14 420,-6 t380,-6 M-380,-36 q260,-12 520,4 t200,-12','#4A301A',5)+_n('M-440,-130 L440,-154','#8E6438',10)
    if nap:
        g=p('M-466,-176 C-300,-236 300,-256 470,-196 L444,-150 L-442,-124Z','#7A522E',10)+_n('M-420,-176 C-200,-214 200,-226 430,-188','#9A6E40',9)
        g+=''.join(p(f'M{a},-214 h26 v34 h-26Z','#2A2626',6) for a in (-320,300))
        s+=G(j*math.sin(j*9)*.5+mo_nap*120,-j-mo_nap*30,1,g,r=mo_nap*4)
    return G(x,y,sc,s)
def coi_da(x,y,sc=1.0): return G(x,y,sc,bong(0,4,110,14)+p('M-92,-130 C-100,-60 -76,-10 -54,0 H54 C76,-10 100,-60 92,-130Z','#6A6A66',9)+el(0,-130,92,26,'#8A8A84',8)+el(0,-130,60,15,'#3A3A36',5)+''.join(el(a,b,6,4,'#52524E') for a,b in ((-50,-90),(30,-60),(60,-100),(-20,-40),(0,-84))))
def guong(x,y,sc=1.0,trong=''):
    """gương đồng mờ tròn trên giá, tâm ở (0,0)"""
    s=p('M-40,250 L-90,340 H90 L40,250Z','#4A2E1A',9)+el(0,0,236,262,'#8A6A34',12)+el(0,0,200,226,'#56605A',8)
    s+=f'<clipPath id="c_guong"><ellipse cx="0" cy="0" rx="196" ry="222"/></clipPath><g clip-path="url(#c_guong)">{trong}'+el(0,0,210,240,'#9AAAA4',0,'opacity=".22"')+_n('M-150,-90 C-90,-170 0,-200 60,-196 M-170,20 C-168,-10 -164,-30 -156,-50','#E8F0EC',14,.3)+'</g>'
    return G(x,y,sc,s)
def luoc(x,y,sc=1.0,r=0.0):
    s=p('M-90,-30 C-60,-56 60,-56 90,-30 L84,-8 H-84Z','#C8A05A',7)+''.join(_n(f'M{a},-8 l0,44','#B89048',7) for a in range(-76,80,13))+_n('M-70,-36 q70,-20 140,0','#E8C880',6)
    return G(x,y,sc,s,r=r)
def diem(t,x,y,sc=1.0,lua=1.0):
    """que diêm đang cháy, gốc ở chỗ cầm"""
    f=1+.2*nhieu(t,9,6)
    s=_n('M0,20 L34,-90','#17100F',17)+_n('M0,20 L34,-90','#D8B88A',9)+el(34,-90,9,12,'#5A1E14',4)
    if lua>0: s+=quang(36,-130,300*f*lua,260*f*lua,'#FF9A32',.42*lua)+f'<path d="M20,-96 C4,-130 34,-{150*f:.0f} {40+8*nhieu(t,5,2):.0f},-{96+110*f*lua:.0f} C52,-160 66,-124 50,-98 Q36,-84 20,-96Z" fill="#FFB03A"/><path d="M28,-98 C20,-118 36,-130 38,-{96+56*f*lua:.0f} C46,-128 52,-112 44,-98Z" fill="#FFF0B0"/>'
    return G(x,y,sc,s)
def bao_diem(x,y,sc=1.0,que=2):
    s=p('M-110,-30 L90,-56 L120,10 L-80,40Z','#8A2E24',8)+p('M-70,-16 L60,-34 L76,0 L-54,20Z','#D9B46A',5)+p('M-80,40 L120,10 L118,34 L-80,66Z','#5A3A1A',7)
    s+=''.join(_n(f'M{-30+i*44},{96+i*10} l120,-30','#D8B88A',10)+el(90+i*44,66+i*10,11,9,'#5A1E14',4) for i in range(que))
    return G(x,y,sc,s)
def chau(x,y,sc=1.0): return G(x,y,sc,el(0,0,170,62,'#8E949A',10)+el(0,-6,132,42,'#5A6066',7)+_n('M-140,-10 C-110,-46 -30,-60 40,-54','#E8EEF2',10,.8)+el(0,-4,40,14,'#767C82'))
def dao_cau(x,y,sc=1.0,r=0.0): return G(x,y,sc,p('M-150,-14 L10,-24 Q40,0 10,16 L-150,8Z','#4A2E1A',8)+p('M14,-26 L170,-34 L204,0 L14,14Z','#9AA2AA',7)+_n('M40,-18 L170,-24','#E0E8F0',5),r=r)
def ao_toi(x,y,sc=1.0,r=0.0):
    """áo tơi lá, cổ ở (0,0)"""
    R=random.Random(9)
    s=p('M-60,0 C-170,60 -230,220 -250,420 Q0,470 250,420 C230,220 170,60 60,0Z','#6A5A30',9)
    s+=''.join(_n(f'M{(a:=R.randint(-200,200))*.45:.0f},{R.randint(10,160)} q{a*.3:.0f},90 {a*.6:.0f},{R.randint(170,280)}','#8E7A42' if i%3 else '#4A3E20',7) for i in range(44))
    return G(x,y,sc,s,r=r)
def non(x,y,sc=1.0,r=0.0): return G(x,y,sc,p('M0,-110 L172,20 Q0,70 -172,20Z','#DDC288',8)+ln('M0,-102 L-92,34 M0,-102 L-30,44 M0,-102 L34,44 M0,-102 L96,34',c='#B2935A',w=4),r=r)
def gay(x,y,sc=1.0,r=0.0): return G(x,y,sc,_n('M0,0 C6,-120 -6,-260 0,-360 C2,-384 34,-384 36,-362','#17100F',26)+_n('M0,0 C6,-120 -6,-260 0,-360 C2,-384 34,-384 36,-362','#6E4A28',15),r=r)
def lon_toc(x,y,sc=1.0):
    s=''.join(_n(f'M{-6+i*3},0 C{-70+i*5},60 {60-i*4},110 {-20+i*6},180','#2A1C14',4) for i in range(7))+_n('M-22,28 q22,14 44,0 M-10,32 q-8,30 -26,40 M8,32 q14,26 30,30','#C22A24',8)
    return G(x,y,sc,s)
def goi_giay(x,y,sc=1.0): return G(x,y,sc,p('M-70,-40 L60,-52 L78,30 L-58,44Z','#D9CFAE',7)+_n('M-64,0 L70,-10 M-6,-46 L8,38','#C22A24',7)+p('M-20,-12 h36 v28 h-36Z','#C9BC94',4))
def khuyen(x,y,sc=1.0): return G(x,y,sc,''.join(f'<circle cx="{a}" cy="0" r="34" fill="none" stroke="#17100F" stroke-width="17"/><circle cx="{a}" cy="0" r="34" fill="none" stroke="#9AA0A6" stroke-width="9"/>'+_n(f'M{a-22},-20 q14,-14 32,-10','#E8ECF0',5)+el(a,38,12,15,'#8A9096',5) for a in (-48,48)))
def vang_ma(t,x0=200,x1=1700,n=26):
    R=random.Random(5); s=''
    for i in range(n):
        x=R.randint(x0,x1)+40*math.sin(t*2+i); y=(R.randint(0,900)+t*R.randint(60,140))%1000
        s+=G(x,y,1,p('M-22,-16 h44 v32 h-44Z','#D9B46A' if i%3 else '#E8E2D0',4)+el(0,0,8,8,'#A8482E'),r=(i*47+t*90)%360)
    return s
def giot(x,y,sc=1.0): return G(x,y,sc,p('M0,-40 C-12,-16 -24,0 -24,16 C-24,34 -12,44 0,44 C12,44 24,34 24,16 C24,0 12,-16 0,-40Z','#BFE4F0',5)+el(-8,14,6,10,'#fff'))
def hoi_trang(t,A,B,o=1.0,k=0):
    """làn hơi trắng bị kéo từ A sang B"""
    (x0,y0),(x1,y1)=A,B; s=''
    for i in range(3):
        a=60*math.sin(t*4+i*2.1+k); b=50*math.cos(t*3.3+i+k)
        d=f'M{x0},{y0+i*8} C{x0+(x1-x0)*.3:.0f},{y0+(y1-y0)*.3-90+a:.0f} {x0+(x1-x0)*.7:.0f},{y0+(y1-y0)*.7+90+b:.0f} {x1},{y1}'
        s+=f'<path d="{d}" fill="none" stroke="#DCEAF2" stroke-width="{30-i*8}" stroke-linecap="round" opacity="{(.22+i*.16)*o:.2f}" filter="url(#r_mo{9 if i<2 else 3})" stroke-dasharray="{90+i*40} {40+i*10}" stroke-dashoffset="{-t*420-i*60:.0f}"/>'
    return s
def suong_tho(t,x,y,n=5):
    """hơi lạnh phả"""
    return ''.join(el(x+((t*120+i*70)%320),y+22*math.sin(t*3+i),30+((t*120+i*70)%320)*.16,18,'#CFE4EE',0,f'opacity="{.28*(1-((t*120+i*70)%320)/330):.2f}" filter="url(#r_mo9)"') for i in range(n))
def cao_vach(u,x0,y,x1,dur=2.2):
    """vệt móng cào chạy dọc vách"""
    v=kep(u/dur); x=x0+(x1-x0)*v; s=''
    for k in range(4): s+=_n(f'M{x0},{y+k*26} '+' '.join(f'L{x0+(x-x0)*i/8:.0f},{y+k*26+((i*37+k*11)%19-9)}' for i in range(1,9)),'#E0D4BC',5,.55)
    return s+G(x,y+40,1,mong_tay(0,0,.9,-90 if x1>x0 else 90),o=.85)
def ngoi_roi(u,x,y):
    v=max(0,u); return G(x+v*90,y+v*v*700,1,p('M-70,-24 Q0,-52 70,-24 L58,30 Q0,6 -58,30Z','#7A3E30',8),r=v*220)
def vet_nang(x0,y0,x1,y1,w0=90,w1=330,o=.5):
    return f'<path d="M{x0-w0/2},{y0} L{x0+w0/2},{y0} L{x1+w1/2},{y1} L{x1-w1/2},{y1}Z" fill="#FFE29A" opacity="{o}" filter="url(#r_mo9)" style="mix-blend-mode:screen"/>'+quang(x1,y1,w1*.8,70,'#FFD070',o)
def mo_dat(x,y,sc=1.0,huong=True):
    s=bong(0,8,420,36)+p('M-360,0 C-280,-190 -80,-240 40,-230 C200,-220 320,-110 370,0Z','#6A4A30',10)+''.join(el(a,b,26,14,'#8A6440',5) for a,b in ((-220,-70),(-100,-160),(60,-190),(190,-90),(-40,-60),(90,-40)))+_n('M-280,-30 q120,-20 200,0 M60,-120 q90,10 160,60','#4A3020',7)
    if huong: s+=''.join(_n(f'M{a},-4 l{b},-110','#A84A34',8)+el(a+b,-116,6,6,'#FFB050') for a,b in ((-30,-6),(0,0),(28,8)))
    return G(x,y,sc,s)
def thung(x,y,sc=1.0): return G(x,y,sc,bong(0,6,150,18)+p('M-150,0 C-140,-130 -80,-180 0,-180 C80,-180 140,-130 150,0Z','#A8844A',10)+''.join(_n(f'M{a},-6 C{a*.95:.0f},-100 {a*.55:.0f},-160 {a*.2:.0f},-176','#7E5E2E',5) for a in (-120,-80,-40,0,40,80,120))+_n('M-140,-60 q140,-30 280,0 M-110,-120 q110,-26 220,0','#7E5E2E',5))
def ban_tho(t,x,y,sc=1.0,anh=True,ong=True,den=1.0,chai=False):
    """ban thờ: mặt ban ở (0,0)"""
    s=p('M-430,0 H430 V44 H-430Z','#5A2418',9)+p('M-400,44 h60 v330 h-60Z M340,44 h60 v330 h-60Z','#43190F',8)+_n('M-420,16 H420','#C89A3A',7)+p('M-330,44 Q0,110 330,44 L330,70 Q0,140 -330,70Z','#7A2A1C',7)
    if anh: s+=p('M-90,-330 h180 v230 h-180Z','#8A6A2A',10)+p('M-70,-310 h140 v190 h-140Z','#B8B0A0',5)+G(0,-222,.33,H.HD+H.than(False)+H.dau(False,0,0,0,False),o=.75)
    s+=p('M-60,-82 C-66,-20 -40,0 0,0 C40,0 66,-20 60,-82Z','#8E9AA0',8)+''.join(_n(f'M{a},-80 l{a*.3},-92','#A84A34',6)+el(a*1.3,-172,5,5,'#FFB050') for a in (-22,0,22))
    for a in (-330,330): s+=H.den(t,a,0,.55,tat=den)
    if ong: s+=ong_trau(-150,0,.62,mop=1.0)
    if chai: s+=p('M170,0 H250 V-90 C250,-120 232,-124 230,-150 H190 C188,-124 170,-120 170,-90Z','#4A6A52',8)+p('M192,-170 h36 v22 h-36Z','#6A4A28',6)+_n('M186,-84 v66','#A8D0B0',7,.8)
    return G(x,y,sc,s)
def chan_xam(x,y,sc=1.0,nhon=False,da='#8E968A'):
    """một bàn chân trần dưới gấu áo, gót ở (0,0), mũi về phía người xem"""
    s=p('M-44,-200 C-40,-120 -46,-60 -52,-24 C-66,4 -56,22 -36,24 C-28,36 -8,34 -2,24 C8,34 30,32 36,18 C52,22 66,6 52,-20 C40,-60 40,-120 44,-200Z',da,8)+_n('M-34,22 q4,-16 10,-20 M-2,24 q2,-18 6,-22 M30,20 q0,-16 2,-20','#4A524C',5)+p('M-74,-300 H74 L60,-170 Q0,-150 -60,-170Z','#CFCBBE',9)
    return G(x,y-(40 if nhon else 0),sc,s)
def khiu_xac(x,y,sc=1.0):
    """cả tấm thân đắp chiếu đứng thẳng đuỗn (đám nhà ông Bát)"""
    s=bong(0,6,120,18)+p('M-96,0 L-86,-420 C-80,-470 80,-470 86,-420 L96,0Z','#8A7040',9)+''.join(_n(f'M{a},-430 L{a*1.1:.0f},-6','#57421F',5) for a in (-60,-30,0,30,60))+_n('M-92,-150 Q0,-126 92,-150 M-90,-320 Q0,-298 90,-320','#C8B48A',10)
    return G(x,y,sc,s)
def cho_tru(t,x,y,sc=1.0,lat=False):
    """chó ngửa cổ tru, chân ở (0,0)"""
    a=3*math.sin(t*7)
    s=bong(0,4,110,14)+p('M-90,0 C-110,-60 -90,-120 -30,-130 C20,-150 30,-190 46,-226 L86,-214 C96,-170 82,-110 70,-70 L76,0 L46,0 L40,-60 C0,-44 -40,-44 -60,-52 L-58,0Z','#1A1512',7)
    s+=G(62,-222,1,p('M-26,8 C-30,-20 -10,-34 6,-44 L40,-104 L56,-96 L40,-56 L60,-92 L68,-80 C56,-40 50,-10 26,12 Q0,30 -26,8Z','#1A1512',7)+p('M2,-30 L-12,-60 L20,-44Z','#1A1512',6)+el(20,-30,5,4,'#E8D27A'),r=a)
    s+=_n('M-92,-60 C-140,-70 -150,-120 -130,-150','#1A1512',16)
    return G(x,y,sc,s,lat=lat)
def lon_(t,x,y,sc=1.0,lat=False):
    s=bong(0,4,150,18)+p('M-130,-30 C-150,-130 -40,-160 60,-140 C130,-130 150,-90 140,-40 L120,0 H90 L86,-30 H-60 L-70,0 H-100Z','#6E5250',8)+el(150,-82,44,34,'#7A5C58',8)+el(170,-80,16,20,'#4A3230',6)+p('M110,-126 L130,-170 L156,-118Z','#6E5250',7)+el(132,-96,5,4,'#120808')+_n('M-134,-90 q-30,-10 -20,-40','#6E5250',8)
    return G(x,y+3*math.sin(t*5+x),sc,s,lat=lat)
def quat_nan(t,x,y,sc=1.0):
    return G(x,y,sc,_n('M0,0 L0,90','#6E4A28',16)+el(0,-70,96,86,'#C8A862',8)+''.join(_n(f'M{a},-146 V4','#8E7038',4) for a in range(-64,70,26))+_n('M-92,-70 h184','#8E7038',7),r=16*math.sin(t*2.4))
def chong_tre(x,y,w=1100):
    """chõng tre: mặt chõng ở y"""
    s=p(f'M{x-w/2},{y} H{x+w/2} V{y+46} H{x-w/2}Z','#8A7438',9)+''.join(_n(f'M{a},{y+4} v38','#5E4A22',4) for a in range(int(x-w/2)+30,int(x+w/2),44))
    for a in (x-w/2+40,x+w/2-80): s+=p(f'M{a},{y+46} h40 v160 h-40Z','#6E5A2A',8)
    return s+_n(f'M{x-w/2+60},{y+150} H{x+w/2-60}','#5E4A22',14)
def phen(x0,x1,y0=240,y1=1080):
    """phên nứa đan"""
    s=p(f'M{x0},{y0} H{x1} V{y1} H{x0}Z','#4A3A22',9)
    s+=''.join(_n(f'M{a},{y0+6} V{y1}','#2E2414',9) for a in range(int(x0)+30,int(x1),56))+''.join(_n(f'M{x0},{b} h{x1-x0}','#6A542E',13) for b in range(int(y0)+40,int(y1),90))
    return s
def bong_nguoi(t,x,y,sc=1.0,mieng=True,mau='#030405',o=.94):
    """bóng người không rõ mặt, chân ở (0,0)"""
    s=p('M-90,0 C-100,-150 -90,-300 -54,-350 C-84,-380 -80,-470 0,-478 C80,-470 84,-380 54,-350 C90,-300 100,-150 90,0Z',mau,0,f'opacity="{o}"')
    if mieng: s+=el(0,-396+2*math.sin(t*2),17,28+9*math.sin(t*3),'#3A1016',0,'opacity=".95"')+el(-22,-432,6,4,'#8A9A90',0,'opacity=".6"')+el(22,-432,6,4,'#8A9A90',0,'opacity=".6"')
    return G(x+5*math.sin(t*.9),y,sc,s)
def khoi_nguoi(t,x,y,sc=1.0,u=1.0):
    """khói bếp vẽ thành hình người đang ngồi dậy"""
    v=em(u/2.2)
    s=f'<g opacity="{.55*em(u/.8):.2f}" filter="url(#r_mo9)">'+p('M-200,0 C-160,-30 -60,-36 0,-30 L60,-20 L40,10 H-190Z','#B8B4AC',0)+G(10,-20,1,p('M-50,0 C-56,-80 -40,-150 -18,-170 C-50,-200 -34,-260 8,-258 C50,-256 54,-200 30,-172 C54,-150 60,-80 50,0Z','#C8C4BC',0),r=-78*(1-v))+'</g>'
    return G(x,y+4*math.sin(t*2),sc,s)
def bat(x,y,sc=1.0,up=True):
    d='M-70,0 C-64,-70 64,-70 70,0Z' if up else 'M-70,-52 C-60,10 60,10 70,-52Z'
    return G(x,y,sc,p(d,'#C8CCC4',8)+_n('M-44,-20 q44,-16 88,0','#4A6A8A',6))
def ban_go(x,y,w=700): return p(f'M{x-w/2},{y} H{x+w/2} L{x+w/2+40},{y+70} H{x-w/2-40}Z','#4A2E1A',9)+p(f'M{x-w/2},{y+70} h50 v200 h-50Z M{x+w/2-50},{y+70} h50 v200 h-50Z','#35200F',8)
def khan_uot(x,y,sc=1.0,r=0.0): return G(x,y,sc,p('M-80,-30 C-40,-52 30,-46 76,-28 C90,0 74,34 46,30 C20,52 -40,44 -74,24 C-92,6 -94,-14 -80,-30Z','#D8D4C4',8)+_n('M-50,-16 q40,20 90,6 M-44,14 q36,8 70,-4','#9A968A',6),r=r)
def vai_phu(x,y,sc=1.0): return G(x,y,sc,p('M-130,30 C-150,-40 -90,-90 0,-92 C90,-90 150,-40 130,30 Q0,58 -130,30Z','#E0DCCE',9)+_n('M-60,-40 q40,20 30,60 M30,-60 q40,30 40,80','#9A968A',7))
