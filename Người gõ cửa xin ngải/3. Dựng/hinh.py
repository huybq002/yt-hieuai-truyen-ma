"""Hình vẽ riêng của tập 8: cửa liếp và bóng sau cửa, mắt qua khe, chân thú, con thú bốn chân, hũ ngải, bàn tay."""
import math,random
import ron
from nhanvat import K,p,ln,el
from dien import nhieu,em,kep

def _m(d,f,o=1,e=''): return f'<path d="{d}" fill="{f}" opacity="{o}" {e}/>'
def _n(d,c,w,o=1,e=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" {e}/>'

def xu(diem,dai=18,buoc=22,seed=3):
    """đường viền lông bờm xờm đi qua các điểm (khép kín)"""
    R=random.Random(seed); ds=[]
    n=len(diem); cx=sum(a for a,b in diem)/n; cy=sum(b for a,b in diem)/n
    for i in range(n):
        x0,y0=diem[i]; x1,y1=diem[(i+1)%n]; L=math.hypot(x1-x0,y1-y0); k=max(1,int(L/buoc))
        for j in range(k):
            f=j/k; x=x0+(x1-x0)*f; y=y0+(y1-y0)*f
            nx,ny=(y1-y0)/(L or 1),-(x1-x0)/(L or 1)
            if nx*(x-cx)+ny*(y-cy)<0: nx,ny=-nx,-ny
            ds.append((x,y)); a=dai*R.uniform(.5,1.3)
            ds.append((x+(x1-x0)/k*.5+nx*a, y+(y1-y0)/k*.5+ny*a+a*.5))
    return 'M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in ds)+'Z'

def mong(x,y,goc,l=90,w=22,mau='#C9BFA6'):
    """một cái móng cong, gốc ở (x,y), goc: độ (90 = chĩa xuống)"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({goc-90:.1f})">'+
            p(f'M{-w/2:.0f},0 C{-w*.5:.0f},{l*.45:.0f} {-w*.1:.0f},{l*.8:.0f} {w*.75:.0f},{l:.0f} C{w*.5:.0f},{l*.6:.0f} {w*.62:.0f},{l*.3:.0f} {w/2:.0f},0Z',mau,6)+
            _n(f'M{-w*.12:.0f},{l*.12:.0f} q2,{l*.4:.0f} {w*.45:.0f},{l*.66:.0f}','#7A705E',4,.8)+'</g>')

# ---------- MẶT CON THÚ (mắt người, mõm thú) ----------
def mat_thu(t,cx,cy):
    s=_m(xu([(cx-230,cy-30),(cx-170,cy-190),(cx,cy-230),(cx+170,cy-190),(cx+230,cy-30),(cx+180,cy+170),(cx,cy+240),(cx-180,cy+170)],30,26,51),'#15131C')
    R=random.Random(19)
    for i in range(130):
        a=R.uniform(0,2*math.pi); r=R.uniform(70,200); x=cx+math.cos(a)*r*1.1; y=cy+math.sin(a)*r*.95
        if abs(y-cy+42)<48 and abs(abs(x-cx)-78)<66: continue
        s+=_n(f'M{x:.0f},{y:.0f} q{math.cos(a)*18:.0f},{14+R.randint(0,16)} {math.cos(a)*34:.0f},{34+R.randint(0,30)}',R.choice(('#2E3644','#3C4656','#252B38')),R.choice((3,4,5)),.95)
    h=27 if (t%3.4)>.13 else 3
    for sx in(-1,1):
        ex=cx+sx*78; ey=cy-42
        s+=f'<ellipse cx="{ex}" cy="{ey+2}" rx="68" ry="40" fill="#04040A" opacity=".75" filter="url(#r_mo9)"/>'
        mi=f'M{ex-52},{ey+sx*-7} Q{ex},{ey-h*1.45} {ex+52},{ey+sx*7} Q{ex},{ey+h*1.1} {ex-52},{ey+sx*-7}Z'
        s+=f'<path d="{mi}" fill="#E6DECB" stroke="#5A2420" stroke-width="7" stroke-linejoin="round"/>'
        s+=f'<clipPath id="c_mt{sx+1}"><path d="{mi}"/></clipPath><g clip-path="url(#c_mt{sx+1})"><circle cx="{ex-sx*4}" cy="{ey}" r="22" fill="#6E3E14" stroke="#1A0C06" stroke-width="5"/><circle cx="{ex-sx*4}" cy="{ey}" r="9" fill="#060203"/><circle cx="{ex-sx*4-9}" cy="{ey-8}" r="6" fill="#fff"/></g>'
        s+=_n(f'M{ex-60},{ey-44-sx*10} Q{ex},{ey-66} {ex+60},{ey-44+sx*10}','#05050A',17)+_n(f'M{ex-44},{ey+h*.7:.0f} q44,{h*.8:.0f} 88,-2','#8A2E28',5,.85)+_n(f'M{ex-52},{ey} Q{ex},{ey-h*1.45:.0f} {ex+52},{ey}','#0A0608',12)+f'<path d="M{ex+sx*30},{ey+22} q-9,16 0,23 q9,-7 0,-23Z" fill="#CFE4EA" opacity=".85"/>'
    s+=p(f'M{cx-42},{cy+40} Q{cx},{cy+18} {cx+42},{cy+40} Q{cx+24},{cy+86} {cx},{cy+90} Q{cx-24},{cy+86} {cx-42},{cy+40}Z','#24202A',7)+el(cx-17,cy+56,9,7,'#050306',0)+el(cx+17,cy+56,9,7,'#050306',0)+_n(f'M{cx-22},{cy+36} q22,-9 44,0','#6A6478',5,.8)
    m=8+6*abs(math.sin(t*3.3))
    s+=f'<path d="M{cx-92},{cy+112} Q{cx},{cy+96} {cx+92},{cy+112} Q{cx+50},{cy+150+m:.0f} {cx},{cy+154+m:.0f} Q{cx-50},{cy+150+m:.0f} {cx-92},{cy+112}Z" fill="#2A0608" stroke="#4A1A1E" stroke-width="7" stroke-linejoin="round"/>'
    s+=''.join(f'<path d="M{cx+x-9},{cy+107+abs(x)*.05:.0f} l9,{28 if abs(x)>40 else 18} l9,-{28 if abs(x)>40 else 18}Z" fill="#D8CCA8" stroke="#2A1408" stroke-width="3"/>' for x in (-58,-30,-4,26,54))
    k=(t%2.4)/2.4
    s+=f'<ellipse cx="{cx}" cy="{cy+168+40*k:.0f}" rx="{50+90*k:.0f}" ry="{20+34*k:.0f}" fill="#BFD6E6" opacity="{.2*(1-k):.2f}" filter="url(#r_mo9)"/>'
    return s

# ---------- CỬA LIẾP (ô cửa x 560…1360, y 80…930) ----------
def _bong_thu(t,thap=0.0,quay=0.0):
    """bóng con thú bờm xờm sau liếp; thap: hạ thấp dần"""
    y=thap*140+6*math.sin(t*2.2)
    s=_m(xu([(640,930),(660,720),(760,560),(880,520),(930,430),(1040,420),(1110,500),(1130,600),(1240,680),(1290,930)],34,34,5),'#05060A')
    s+=_m(xu([(860,560),(875,470),(940,420),(1020,416),(1080,470),(1096,560),(1040,640),(930,650)],26,26,9),'#05060A')
    for sx in(-1,1):
        x=980+sx*44+quay*20; h=13 if (t%3.1)>.14 else 2
        s+=f'<ellipse cx="{x}" cy="{548}" rx="34" ry="22" fill="#B8D8C0" opacity=".35" filter="url(#r_mo9)"/>'
        s+=f'<ellipse cx="{x}" cy="{548}" rx="17" ry="{h}" fill="#D9E8C8"/><circle cx="{x+quay*5}" cy="548" r="{min(h,7)}" fill="#241008"/><circle cx="{x-5}" cy="544" r="{3 if h>5 else 0}" fill="#fff"/>'
    return f'<g transform="translate(0,{y:.1f})">{s}</g>'
def cua_lip(t,rung=0.0,bong=True,thap=0.0,vuot=None,thung=0.0,lo=False):
    """cả cánh cửa đan tre nhìn từ trong nhà, trăng sau lưng. rung: phần dưới bật theo tiếng gõ;
    vuot (0…1): ba cái móng thò qua khe kéo xuống, để lại vệt; thung (0…1): liếp bị banh ra"""
    R=random.Random(11)
    s='<rect x="580" y="96" width="760" height="834" fill="#7FA6C4"/>'
    s+='<ellipse cx="1140" cy="240" rx="120" ry="120" fill="#F2F4E0"/><ellipse cx="1000" cy="420" rx="520" ry="420" fill="#BFD6E6" opacity=".6" filter="url(#r_mo30)"/>'
    if bong: s+=_bong_thu(t,thap)
    # nan dọc, khe hở lọt trăng
    x=580; i=0
    while x<1340:
        w=min(R.randint(44,58),1340-x); g=R.randint(15,24)
        dx=rung*math.sin(t*47+i)*(5 if 4<i<10 else 2)
        banh=thung*(70 if i==6 else (-60 if i==5 else 0))
        mau=R.choice(('#4A3220','#543A24','#432C1A'))
        s+=f'<path d="M{x},96 H{x+w-g} V620 C{x+w-g+dx+banh},740 {x+w-g+dx*2+banh},820 {x+w-g+dx},930 H{x+dx} C{x+dx*2+banh},820 {x+dx+banh},740 {x},620Z" fill="{mau}" stroke="#160D07" stroke-width="4"/>'
        s+=_n(f'M{x+w*.3:.0f},110 V{R.randint(400,900)}','#7A5A36',3,.45)
        x+=w; i+=1
    for y in (150,330,520,700,880):
        d=rung*9*math.sin(t*53) if y>600 else 0
        s+=p(f'M580,{y+d:.0f} Q960,{y+d*2+8:.0f} 1340,{y+d:.0f} V{y+34+d:.0f} Q960,{y+42+d*2:.0f} 580,{y+34+d:.0f}Z','#382514',5)
        s+=_n(f'M600,{y+9+d:.0f} Q960,{y+17+d*2:.0f} 1320,{y+9+d:.0f}','#6E4E2E',4,.6)
    s+=p('M540,56 H1380 V100 H540Z','#2A1A0E',9)+p('M540,56 h46 v890 h-46Z','#2A1A0E',9)+p('M1334,56 h46 v890 h-46Z','#2A1A0E',9)
    if lo and bong:   # chỗ liếp rách: cái mặt nó ép sát vào
        R2=random.Random(23)
        ds=[]
        for k in range(30):
            a=2*math.pi*k/30; r=(1 if k%2 else .84)*R2.uniform(.9,1.1)
            ds.append((960+math.cos(a)*236*r, 498+math.sin(a)*196*r))
        rach='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in ds)+'Z'
        s+=f'<path d="{rach}" fill="#04040A" stroke="#120A05" stroke-width="14" stroke-linejoin="round"/><clipPath id="c_lo"><path d="{rach}"/></clipPath><g clip-path="url(#c_lo)">'
        s+=mat_thu(t,960,520)+'</g>'
        for k in (1,5,8,13,18,22,26):     # nan tre gãy quanh lỗ
            x,y=ds[k]; dx,dy=960-x,498-y; L=math.hypot(dx,dy) or 1; dx,dy=dx/L,dy/L
            s+=p(f'M{x-dy*9-dx*30:.0f},{y+dx*9-dy*30:.0f} L{x+dx*(34+k%5*9):.0f},{y+dy*(34+k%5*9):.0f} L{x+dy*7-dx*30:.0f},{y-dx*7-dy*30:.0f}Z','#4E361E',5)
            s+=_n(f'M{x-dx*20:.0f},{y-dy*20:.0f} L{x+dx*26:.0f},{y+dy*26:.0f}','#9A7A50',3,.7)
    # khe dưới cửa
    s+='<rect x="586" y="928" width="748" height="30" fill="#BFD6E6"/>'+_m('M600,928 h720 l-40,14 h-640Z','#05060A',.55 if bong else 0)
    if vuot is not None:
        v=kep(vuot)
        if lo:   # cẳng tay thò ra từ mép trái lỗ rách xuống chỗ móng bấu
            d=f'M770,540 C690,560 700,{590+120*v:.0f} 820,{606+165*v:.0f}'
            s+=_n(d,'#05050A',92)+_n(d,'#15131C',74)
            s+=''.join(_n(f'M{770-i*7},{528+i*(5+9*v):.0f} q{-18},12 {-30},{32+i%3*9}','#34404E',4,.9) for i in range(9))
        for k,xx in enumerate((770,838,902)):
            y0=690+k*14; y1=y0+170*v
            s+=_n(f'M{xx},{y0} C{xx-8},{y0+(y1-y0)*.4:.0f} {xx+10},{y0+(y1-y0)*.7:.0f} {xx-4},{y1:.0f}','#E8D2A0',9,.9)
            s+=_n(f'M{xx+4},{y0+6} L{xx},{y1-10:.0f}','#160D07',4,.8)
            s+=mong(xx-6,y1-70,84+k*4,104,30)
            s+=el(xx-4,y1-92,34,42,'#0A0A10',0)+_m(xu([(xx-40,y1-134),(xx+30,y1-142),(xx+32,y1-62),(xx-34,y1-54)],12,13,k+2),'#0A0A10')+_n(f'M{xx-30},{y1-118} q14,20 6,46','#34404E',4)
    return f'<g transform="translate(960,34) scale(.92) translate(-960,-56)">{s}</g>'

# ---------- MẮT QUA KHE ----------
def mat_khe(t,u):
    """tràn khung: nằm sát đất nhìn qua khe cửa, một con mắt người ướt giữa đám lông đen"""
    mo=1-max(0,1-abs(u-1.25)/.11)            # chớp một lần, chậm
    liec=-26+40*em((u-.4)/.5)+3*nhieu(t,5,1)
    s='<rect x="-100" y="-100" width="2120" height="1280" fill="#0B0D12"/>'
    s+=_m(xu([(-80,300),(520,250),(960,215),(1420,262),(2000,330),(2000,820),(1420,850),(960,880),(500,845),(-80,800)],46,46,21),'#14131A')
    R=random.Random(4)
    for i in range(150):
        x=R.randint(120,1800); y=R.randint(280,830)
        if abs(x-960)<330 and abs(y-545)<190: continue
        s+=_n(f'M{x},{y} q{R.randint(-20,20)},30 {R.randint(-34,34)},{R.randint(50,90)}','#3A4250',R.choice((3,4,5)),.75)
    h=170*max(.04,mo)
    s+=_m('M620,545 C720,300 1180,300 1310,545 C1180,780 730,780 620,545Z','#3B2620',1)
    mi=f'M660,550 C770,{550-h:.0f} 1140,{550-h-12:.0f} 1270,540 C1140,{550+h*.82:.0f} 780,{550+h*.86:.0f} 660,550Z'
    s+=f'<clipPath id="c_mk"><path d="{mi}"/></clipPath><path d="{mi}" fill="#E4D9C8" stroke="#120808" stroke-width="12"/><g clip-path="url(#c_mk)">'
    cx=960+liec
    s+=f'<circle cx="{cx}" cy="545" r="128" fill="#4A2A12" stroke="#1A0C06" stroke-width="12"/>'
    s+=''.join(_n(f'M{cx+math.cos(a)*62:.0f},{545+math.sin(a)*62:.0f} L{cx+math.cos(a)*116:.0f},{545+math.sin(a)*116:.0f}','#8A5A28',5,.7) for a in [i*math.pi/13 for i in range(26)])
    s+=f'<circle cx="{cx}" cy="545" r="{54+5*nhieu(t,1.2,4):.0f}" fill="#070304"/>'
    s+=f'<ellipse cx="{cx-46}" cy="500" rx="30" ry="22" fill="#fff"/><circle cx="{cx+44}" cy="588" r="11" fill="#fff" opacity=".8"/>'
    s+=f'<rect x="{cx-18}" y="488" width="44" height="40" fill="#BFD6E6" opacity=".35"/>'
    s+=''.join(_n(d,'#9A2A24',3,.65) for d in ('M668,548 q70,-6 130,14','M1262,540 q-60,8 -110,-10','M690,566 q60,30 110,34'))
    s+=_m('M660,550 C770,360 1140,350 1270,540 L1270,330 L660,330Z','#2A1810',.45)+'</g>'
    s+=_n(f'M668,540 C780,{540-h:.0f} 1130,{528-h:.0f} 1266,532','#241410',26)
    s+=_n(f'M700,{590+h*.55:.0f} C820,{575+h*.9:.0f} 1100,{575+h*.88:.0f} 1230,{575+h*.4:.0f}','#8A5A4A',9,.6)
    wet=kep(u/1.2)
    s+=f'<path d="M700,{585+90*wet:.0f} q-16,30 0,44 q16,-14 0,-44Z" fill="#CFE4EA" opacity="{.85*wet:.2f}"/>'
    # thanh gỗ đáy cửa phía trên, nền đất phía dưới
    s+=p('M-60,-60 H1980 V214 L-60,232Z','#2A1A0E',12)+''.join(_n(f'M-40,{y} Q960,{y+18} 1960,{y-6}','#4A3220',7,.8) for y in (40,100,160))
    s+=p('M-60,872 L1980,856 V1160 H-60Z','#1C130E',12)+_n('M-40,884 L1960,870','#8FA6B8',7,.55)
    R=random.Random(8); s+=''.join(el(R.randint(0,1920),R.randint(900,1070),R.randint(4,20),R.randint(3,9),'#4A3A30',0) for _ in range(46))
    return s

# ---------- CHÂN THÚ LUỒN DƯỚI CỬA ----------
def chan_thu(t,v):
    """v 0…1: cánh tay lông đen trườn từ khe cửa (giữa phía trên) xuống nền, móng cào thành rãnh"""
    y=250+470*em(v); x=900+150*em(v); run=4*math.sin(t*31)*(v<1)
    s=_n(f'M880,250 Q{x-80:.0f},{(250+y)/2:.0f} {x+run:.0f},{y:.0f}','#000',200,.35)
    pts=[(820,230),(980,230),(x+96,y-60),(x+88,y+30),(x-92,y+34),(x-110,y-50)]
    s+=_m(xu(pts,30,30,13),'#0C0B10')
    R=random.Random(6)
    for i in range(36):
        f=R.random(); px=880+(x-880)*f+R.randint(-60,60); py=250+(y-250)*f
        s+=_n(f'M{px:.0f},{py:.0f} q{R.randint(-10,10)},22 {R.randint(-22,22)},44','#3C4656',4,.8)
    for k,(dx,g) in enumerate(((-62,104),(2,92),(66,80))):   # chỉ ba móng + cụt một ngón phía ngoài
        xx=x+dx+run
        s+=el(xx,y+34,34,40,'#14121A',6)+mong(xx,y+56,g,128,30)
    s+=el(x-112+run,y+2,26,26,'#14121A',6)   # ngón ngoài cùng cụt
    return s
def vet_cao(v):
    s=''
    for k,dx in enumerate((-60,4,70)):
        s+=_n(f'M{900+dx*1.1:.0f},{440+k*6} Q{960+dx},{600} {1046+dx-10},{430+470*em(v):.0f}','#0A0604',9,.85*kep(v*3))+_n(f'M{906+dx*1.1:.0f},{446+k*6} Q{968+dx},{600} {1052+dx-10},{426+470*em(v):.0f}','#8A6A48',3,.7*kep(v*3))
    return s

# ---------- CON THÚ BỐN CHÂN (nhìn ngang, đầu quay sang trái; gốc ở giữa thân, chân chạm y+250) ----------
def thu_bon_chan(t,x,y,sc=1.0,quay=0.0,vien='#9CC4E0'):
    """quay 0→1: đầu từ cúi sát khe cửa ngoảnh ra nhìn người xem"""
    tho_=5*math.sin(t*2.6)
    def khoi(pts,d,b,se): 
        q=xu(pts,d,b,se); return _n(q,vien,7,.85)+_m(q,'#0A0A10')
    def chan(a,k,c,w,xa):
        d=f'M{a[0]},{a[1]} L{k[0]},{k[1]} L{c[0]},{c[1]}'
        mau='#07070C' if xa else '#0E0D14'
        return _n(d,vien,w+9,.35 if xa else .75)+_n(d,mau,w)
    def ban(c,n,xa=False):
        return el(c[0]-22,c[1]+6,46,22,'#0A0A10',0)+''.join(mong(c[0]-52+i*26,c[1]+8,112,48,15,'#8A8270' if xa else '#C9BFA6') for i in range(n))
    s=el(x,y+256*sc,300*sc,26*sc,'#000',0,'opacity=".45"')
    g=chan((120,40),(230,120),(170,244),52,True)+ban((170,244),3,True)+chan((-110,20),(-120,140),(-190,244),44,True)+ban((-190,244),3,True)
    g+=khoi([(-190,-20),(-110,-100+tho_),(40,-120+tho_),(170,-80),(230,10),(180,90),(40,60),(-60,70),(-170,70)],26,26,31)
    R=random.Random(7)
    g+=''.join(_n(f'M{(a:=R.randint(-150,180))},{(b:=R.randint(-80,30))} q18,20 24,{R.randint(34,62)}','#2E3A4C',4,.9) for _ in range(34))
    g+=_n('M-40,-112 q60,-14 130,10',vien,5,.8)
    g+=chan((150,30),(262,110),(214,248),62,False)+ban((214,248),3)
    g+=chan((-140,10),(-176,130),(-238,246),54,False)+ban((-222,246),3)+el(-292,250,16,14,'#0A0A10',0)   # chân trước trái cụt một ngón
    # đầu
    hx=-232-6*quay; hy=20-72*em(quay)
    g+=f'<g transform="translate({hx:.0f},{hy:.0f}) rotate({-24+24*em(quay):.1f})">'
    g+=khoi([(-86,-46),(-40,-100),(40,-100),(94,-40),(84,56),(30,104),(-30,108),(-82,56)],30,24,41)
    g+=''.join(_n(f'M{a},-84 q{a*.4:.0f},70 {a*.7:.0f},{150+abs(a)%40}','#14121C',15) for a in (-58,-30,36,60))
    for sx in(-1,1):
        h=12 if (t%2.9)>.13 else 2; ex=sx*32-6*(1-quay); o=kep(quay*1.5)
        g+=f'<ellipse cx="{ex}" cy="-8" rx="34" ry="24" fill="#B8D8C0" opacity="{.3*o:.2f}" filter="url(#r_mo9)"/>'
        g+=f'<ellipse cx="{ex}" cy="-8" rx="19" ry="{h}" fill="#D9E0CE" opacity="{.35+.65*o:.2f}"/><circle cx="{ex}" cy="-8" r="{min(h,8)}" fill="#2A140A"/><circle cx="{ex-6}" cy="-12" r="{3 if h>5 else 0}" fill="#fff"/>'
    g+=_n(f'M-24,58 Q0,{66+14*quay:.0f} 26,54','#3A1A1E',9)+_n('M-14,20 q14,12 28,0','#2A3040',7)
    g+='</g>'
    return s+f'<g transform="translate({x},{y}) scale({sc})">{g}</g>'

# ---------- HŨ NGẢI ----------
def hu_ngai(t,x,y,sc=1.0,sang=1.0,rung=0.0):
    """hũ sành nhỏ bịt giấy đỏ buộc lạt; dưới giấy lập loè ánh xanh. gốc ở giữa thân"""
    dx=rung*math.sin(t*43)*5
    k=.55+.45*abs(math.sin(t*2.7))
    s=f'<ellipse cx="0" cy="-118" rx="250" ry="170" fill="#7CFFB0" opacity="{.3*sang*k:.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    s+=p('M-92,-112 C-168,-60 -166,70 -104,128 Q0,164 104,128 C166,70 168,-60 92,-112Z','#3A2A22',10)+_n('M-118,-40 C-134,10 -124,70 -92,106','#8A6A54',16,.75)+_n('M-134,20 Q0,62 134,20','#1E140E',8,.8)
    s+=p('M-84,-146 H84 V-108 H-84Z','#2E201A',9)
    s+=p('M-106,-150 C-96,-210 -50,-226 0,-222 C50,-226 96,-210 106,-150 L86,-118 L62,-138 L34,-114 L4,-136 L-30,-112 L-60,-138 L-88,-116Z','#8E2420',9)
    s+=f'<ellipse cx="0" cy="-168" rx="56" ry="30" fill="#B8FFD0" opacity="{.6*sang*k:.2f}" filter="url(#r_mo9)" style="mix-blend-mode:screen"/>'
    s+=_n('M-92,-142 Q0,-120 92,-142','#C9B48A',11)+_n('M58,-132 q34,26 20,66 M62,-132 q50,8 58,44','#C9B48A',7)
    return f'<g transform="translate({x+dx:.1f},{y}) scale({sc})">{s}</g>'

# ---------- BÀN TAY ----------
def chop_trang(u,moc=(.25,.45),o=.55):
    a=max([0]+[1-abs(u-m)/.09 for m in moc])
    return f'<rect width="1920" height="1080" fill="#C8D8F0" opacity="{o*a:.3f}" style="mix-blend-mode:screen"/>' if a>0 else ''
def ban_om(x,y,sc=1.0,da='#D9A67E',lat=False,xoay=0,tu=None,khuyu=None,ao=None):
    """bàn tay nắm tròn mập liền cánh tay: ngón ngắn bo tròn hướng sang trái (lat=True: sang phải).
    tu = điểm vai (ngoài khung), khuyu = điểm khuỷu; bỏ trống thì cánh tay tự đi ra mép khung"""
    k=sc*.76
    long_='M132,4 C132,-46 92,-74 34,-72 C-30,-76 -64,-44 -60,4 C-60,54 -16,82 40,78 C96,76 132,50 132,4Z'
    ban=ron._ong('M40,4 L40,4',164,K)+p(long_,K,16)
    for (x1,y1),(x2,y2),w in (((64,-44),(-6,-84),42),((-10,-44),(-82,-44),36),((-14,-12),(-104,-8),38),((-14,24),(-98,30),38),((-8,56),(-72,60),34)):
        d=f'M{x1},{y1} L{x2},{y2}'; ban+=ron._ong(d,w+15,K)+ron._ong(d,w,da)
    ban+=f'<path d="{long_}" fill="{da}"/>'+_n('M-48,-28 q18,-3 30,2 M-52,6 q18,-2 32,3 M-44,40 q16,0 28,5',K,6,.85)+_n('M62,-58 q30,8 44,34','#FFF',9,.22)
    sx=-k if lat else k; c,si=math.cos(math.radians(xoay)),math.sin(math.radians(xoay))
    F=lambda lx,ly:(x+c*sx*lx-si*k*ly, y+si*sx*lx+c*k*ly)
    W=F(96,4); W2=F(196,4); dn=math.hypot(W2[0]-W[0],W2[1]-W[1]) or 1; d=((W2[0]-W[0])/dn,(W2[1]-W[1])/dn)
    return ong_tay(W,d,k,da,ao,tu,khuyu)+f'<g transform="translate({x},{y}) rotate({xoay}) scale({sx},{k})">{ban}</g>'
def ong_tay(W,d,sc,da,ao=None,tu=None,khuyu=None,w=52,vien=6.4):
    """ống tay áo như ống cao su, to đều, cong mềm từ cổ tay W (hướng d đi ra khỏi bàn tay) tới vai"""
    if ao is None: ao={'#A2A89A':'#CBC7BA','#C99470':'#5B3A28','#D2A07C':'#5B3A28','#DDB394':'#5E4A56','#C28C66':'#3E4A48','#D2A880':'#46403A','#B9AE98':'#5B3A28'}.get(da,'#4C3B2C')
    if tu is None:
        tu=(W[0]+d[0]*800,-350) if d[1]<-.35 else (W[0]+d[0]*760,1450)
    vx,vy=tu[0]-W[0],tu[1]-W[1]; L=math.hypot(vx,vy) or 1
    ex,ey=d
    if (ex*vx+ey*vy)/L<0:
        ex,ey=ex+1.6*vx/L,ey+1.6*vy/L; m=math.hypot(ex,ey) or 1; ex,ey=ex/m,ey/m
    l1=min(300*sc,L*.45)
    P0=W; P1=(W[0]+ex*l1,W[1]+ey*l1)
    P2=khuyu if khuyu else (W[0]+vx*.55+ex*l1*.5, W[1]+vy*.55+ey*l1*.5)
    P3=tu; r=max(w*sc,44); N=28; sang=[]; toi=[]
    for i in range(2,N-1):
        t=i/N; u=1-t
        qx=u**3*P0[0]+3*u*u*t*P1[0]+3*u*t*t*P2[0]+t**3*P3[0]; qy=u**3*P0[1]+3*u*u*t*P1[1]+3*u*t*t*P2[1]+t**3*P3[1]
        gx=3*u*u*(P1[0]-P0[0])+6*u*t*(P2[0]-P1[0])+3*t*t*(P3[0]-P2[0]); gy=3*u*u*(P1[1]-P0[1])+6*u*t*(P2[1]-P1[1])+3*t*t*(P3[1]-P2[1])
        g=math.hypot(gx,gy) or 1; nx,ny=-gy/g,gx/g
        if ny>0 or (ny==0 and nx>0): nx,ny=-nx,-ny
        sang.append(f'{qx+nx*r*.45:.1f},{qy+ny*r*.45:.1f}'); toi.append(f'{qx-nx*r*.5:.1f},{qy-ny*r*.5:.1f}')
    duong=f'M{P0[0]:.1f},{P0[1]:.1f} C{P1[0]:.1f},{P1[1]:.1f} {P2[0]:.1f},{P2[1]:.1f} {P3[0]:.1f},{P3[1]:.1f}'
    v=max(9,vien*sc+3)
    return (ron._ong(duong,2*r+2*v*.75,K)+ron._ong(duong,2*r,ao)+ron._ong('M'+' L'.join(toi),r*.6,'#000',.16)+ron._ong('M'+' L'.join(sang),r*.24,'#FFF',.2))
def canh_tay(S,E,W_,da='#D9A67E',ao='#4C3B2C',k=1.0,dau_=19.0,co=13.0):
    """một cánh tay liền khối (tay_mem) vẽ ở cỡ lớn k lần; S,E,W_ theo toạ độ khung"""
    q=lambda v:(v[0]/k,v[1]/k)
    return f'<g transform="scale({k})">'+ron.tay_mem(q(S),q(E),q(W_),da,ao,dau_,co)+'</g>'
