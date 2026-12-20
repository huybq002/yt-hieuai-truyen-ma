"""Nền tĩnh từng cảnh → assets/nen/*.png (vẽ ở 1,5 lần cho máy quay phóng vào vẫn nét)"""
import sys,os,canh
from canh import *
LUA0=canh.lua
def tat_lua(f):
    canh.lua=lambda *a:''
    try: return f()
    finally: canh.lua=LUA0
def blur(d,s,k,tr=''): return d+f'<filter id="xa" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="{k}"/></filter>',rect(0,0,W,H,'#0B0706')+f'<g filter="url(#xa)"><g transform="{tr}">{s}</g></g>'
def bep():
    d,s=tat_lua(canh2); s=s[:s.index('<g transform="translate(548,872)')]; return d,s.replace('<ellipse cx="1330" cy="866" rx="180" ry="20" fill="#000" opacity=".5"/>','')
def chieu(): # chiếu + gối cho Mót, nằm trong cùng ánh sáng của phòng
    return ''
def bepmo(): d,s=bep(); return blur(d,s,9,'translate(1440,500) scale(1.78) translate(-867,-640)')
def ongmo(): d,s=bep(); return blur(d,s,10,'translate(1270,470) scale(1.75) translate(-1500,-330)')
def tho():
    d,s=canh2(); s=s[:s.index('<g transform="translate(548,872)')]
    d+=rg('tho1',975,345,330,[(0,'#FFB45A',.34),(.6,'#E07A2C',.10),(1,'#000',0)])
    i=s.index('<g transform="translate(495,0)">'); j=s.index('<g transform="translate(-700,0)">'); b=s[i:j]
    d+=den_nv('ban',(.80,.72,.62),0,0,0)
    return d,s+rect(0,0,W,H,'url(#tho1)')+f'<g filter="url(#ban)">{b}</g>'
def dem():
    d=D+lg('t',[(0,'#1B2749'),(1,'#48667E')])+lg('n',[(0,'#54798A'),(1,'#1B3844')])+rg('toi',1230,560,1250,[(0,'#A4B4BC'),(.3,'#71879A'),(.65,'#3D4C66'),(1,'#1A2036')])
    s=rect(0,0,W,H,'url(#t)')+sao(120,400,5)
    s+=''.join(f'<path d="{q}" fill="#2A3D58" opacity="{o}"/>' for q,o in(('M120,210 q90,-40 190,-8 q110,-40 210,8 q110,-20 190,16 q-300,34 -590,-16Z',.6),('M1240,150 q80,-30 170,-6 q100,-32 200,14 q-190,30 -370,-8Z',.6)))
    s+=rung(470,'#2B4550',14,24,58)+rect(0,512,W,580,'url(#n)')+ln('M0,512 H1920',w=5)
    for x,k,l in((690,.6,14),(1010,.52,-14),(1790,.7,-20),(1850,.56,16)): s+=dua(x,520,k,'#46604A',l)
    s+=nha(600,572,.4,21)+nha(1000,562,.36,22)+nha(1780,584,.46,23)
    s+=''.join(ln(f'M{x},{y} h{l}',c='#B5D2D4',w=4,e='opacity=".35"') for x,y,l in((560,640,130),(880,700,110),(1660,760,150),(700,840,170),(1500,900,180),(420,950,130)))
    s+=gao(215,850,1.22,'#33503F',den=False)+ln('M397,477 V545',w=5)+denbao(397,640,1.05,False)+gon(220,866,150,'#A9D0CF',.35)
    s+=dien(1800,1060,1.15,6,'#4F6A3C')+dien(60,1090,1.2,9,'#4F6A3C')+lucbinh(620,960,1.1,4)+lucbinh(1640,1010,1.0,7)
    s=manh(s,.8)+nhan('url(#toi)')
    s+=quang(800,170,(520,360,230),'#3E6A86',.10)+'<circle cx="800" cy="170" r="92" fill="#F1F2DC"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#D5DAC4"/>' for x,y,a,b in((766,136,16,12),(832,120,10,8),(852,196,17,12),(776,206,9,7)))+f'<circle cx="800" cy="170" r="92" fill="none" stroke="{K}" stroke-width="4"/>'
    s+=''.join(f'<ellipse cx="{800+o}" cy="{y}" rx="{a}" ry="{b}" fill="#EAF1D8" opacity="{c}"/>' for o,y,a,b,c in((0,545,90,5,.5),(-12,575,68,4,.4),(10,610,100,5,.32),(-6,655,60,4,.28)))
    # nhà hai anh em, sáng lửa
    d+=den_nv('nh',(.62,.6,.66),0,0,0)+rg('nhs',1285,700,330,[(0,'#FFB04A',.42),(.5,'#E0762A',.12),(1,'#000',0)])
    s+=quang(1285,690,(330,230,150),'#96683E',.07)+f'<g filter="url(#nh)">{manh(nha(1300,800,1.25,3),.8)}</g>'
    q=lambda x,y,w,h:rect(1300+x*1.25,800+y*1.25,w*1.25,h*1.25,'#FFC257',f'stroke="{K}" stroke-width="5"')
    s+=q(-24,-148,50,70)+q(66,-142,38,30)+ln('M1406,623 V660',w=4)+rect(0,0,W,H,'url(#nhs)')
    s+=f'<ellipse cx="1300" cy="850" rx="120" ry="9" fill="#FFC257" opacity=".28"/><ellipse cx="1310" cy="884" rx="80" ry="7" fill="#FFC257" opacity=".18"/>'
    s+=suong([(960,540,640,22),(300,760,380,24),(1560,760,320,20)],.16)
    return d,s
def gaoma(mo=0):
    gx,gy=800,800
    d=D+lg('troi3',[(0,'#16213F'),(1,'#3C5A73')])+lg('nuoc3',[(0,'#3F6676'),(1,'#16303B')])+rg('toi3',gx,gy-260,1050,[(0,'#8FA9B4'),(.25,'#6B8593'),(.6,'#3E5064'),(1,'#1C2236')])+lg('day3',[(0,'#050A10',0),(1,'#050A10',.7)])
    s=rect(0,0,W,H,'url(#troi3)')+sao(90,400,9)
    s+=''.join(f'<path d="{q}" fill="#22344A" opacity="{o}"/>' for q,o in(('M1020,330 q80,-28 160,-6 q100,-30 190,14 q-180,30 -350,-8Z',.7),('M60,180 q80,-30 170,-4 q80,-24 150,12 q-170,24 -320,-8Z',.6)))
    s+=rung(478,'#1F3540',12,24,60)+rect(0,520,W,570,'url(#nuoc3)')+ln('M0,520 H1920',w=5)
    s+=''.join(ln(f'M{x},{y} h{l}',c='#9CC3C6',w=4,e='opacity=".4"') for x,y,l in((120,600,140),(420,660,90),(1180,600,150),(1500,580,120),(240,760,170),(1120,720,110),(80,880,130),(1300,930,140),(1600,800,160)))
    s+=gao(330,815,1.45,'#2F4A3C',den=False)+ln('M547,372 V440',w=5)+denbao(547,530,1.05,False)+gon(335,832,170,'#A9D0CF',.4)
    s+=lucbinh(560,960,1.2,5)+lucbinh(1290,900,.9,8)+dien(1820,1070,1.2,6,'#4F6A3C')
    s=manh(s,.8)+nhan('url(#toi3)')
    s+=quang(1130,230,(560,400,270),'#3E6A86',.10)+'<circle cx="1130" cy="230" r="140" fill="#F1F2DC"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#D5DAC4"/>' for x,y,a,b in((1070,170,24,18),(1175,150,15,11),(1210,255,24,18),(1100,290,14,10)))+f'<circle cx="1130" cy="230" r="140" fill="none" stroke="{K}" stroke-width="4"/>'
    s+=''.join(f'<ellipse cx="{1130+o}" cy="{y}" rx="{a}" ry="{b}" fill="#EAF1D8" opacity="{c}"/>' for o,y,a,b,c in((0,552,120,6,.5),(-14,584,90,5,.4),(12,622,130,6,.3),(-6,670,80,5,.25)))
    s+=suong([(960,545,620,22),(300,700,360,22),(1480,690,300,18)],.16)+rect(0,860,W,220,'url(#day3)')
    return (d,s) if not mo else blur(d,s,9,'translate(960,470) scale(1.7) translate(-900,-470)')
def gaomo(): return gaoma(1)
def lang():
    d,s=canh1(); a=s.index('<g transform="translate(905,905)'); b=s.index('<g filter="url(#mo22)" opacity="0.42"')
    s=s[:a]+lucbinh(1130,1010,.6)+s[b:]; s=s.replace(kenh('trai',True),'')
    i=s.index('<circle cx="1390"'); s=s[:i]+s[s.index('<ellipse',i):]   # trời âm u, bỏ mặt trời
    d+='<filter id="amu" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values=".62"/><feComponentTransfer><feFuncR type="linear" slope=".70"/><feFuncG type="linear" slope=".76"/><feFuncB type="linear" slope=".86"/></feComponentTransfer></filter>'
    return d,f'<g filter="url(#amu)">{s}</g>'
def quantai(x,y,s=1):
    """quan tài gác trên giàn tre"""
    t=''.join(p(f'M{a-8},-60 L{a-8},{b} h16 L{a+8},-60Z','#B9924F',6)+''.join(ln(f'M{a-8},{k} h16',w=3) for k in range(-30,b-10,46)) for a,b in((-230,150),(-80,158),(80,158),(230,150)))
    t+=ln('M-230,110 L-80,-40 M-80,110 L80,-40 M80,110 L230,-40',w=13)+ln('M-230,110 L-80,-40 M-80,110 L80,-40 M80,110 L230,-40',c='#A9844A',w=6)
    t+=p('M-275,-76 H275 V-52 H-275Z','#B9924F',7)+''.join(ln(f'M{a},-74 v20',w=4) for a in range(-240,260,40))
    t+=p('M-212,-80 L-200,-150 L206,-160 L222,-80Z','#7A3B22',8)+p('M-216,-146 Q-190,-186 -150,-184 L176,-194 Q216,-192 222,-156Z','#8F4A2B',8)+ln('M-196,-112 L212,-118',c='#5A2815',w=5)+ln('M-150,-168 L180,-177',c='#B2643D',w=5)
    t+=p('M-120,-182 l40,-2 l4,104 l-46,0Z M110,-190 l40,-1 l6,110 l-44,0Z','#EDE7D5',5)
    t+=p('M262,-64 L262,-330 h14 V-64Z','#B9924F',6)+ln('M268,-318 H180',w=12)+ln('M268,-318 H180',c='#B9924F',w=6)
    return f'<g transform="translate({x},{y}) scale({s})">{t}</g>'
def gian(dem_=0):
    d=D+lg('t',[(0,'#A9B4B4'),(1,'#D9D8C6')] if not dem_ else [(0,'#1B2749'),(1,'#40596F')])+lg('n',[(0,'#C9CDB8'),(1,'#86A09B')] if not dem_ else [(0,'#4A6C7C'),(1,'#19333F')])
    s=rect(0,0,W,H,'url(#t)')+(sao(110,400,8) if dem_ else ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#E9E9DD" opacity=".6"/>' for x,y,a,b in((360,160,260,30),(1010,100,300,28),(1620,190,240,28))))
    s+=f'<g opacity=".6">{rung(440,"#8D9A86" if not dem_ else "#2A4150",3,24,60)}</g>'+rung(474,'#6F7F5E' if not dem_ else '#22394A',8,18,46)
    for x,k,l in((120,.7,16),(210,.56,-14),(1480,.56,14),(1840,.7,-18)): s+=dua(x,510,k,'#62774C',l)
    s+=rect(0,502,W,590,'url(#n)')+ln('M0,502 H1920',w=5)
    s+=nha(420,560,.44,31)+nha(1330,556,.4,32)+nha(1700,580,.5,33)+gao(700,552,.22,'#5F7040')
    R=random.Random(15)
    for _ in range(38):
        y=R.randint(540,1050); x=R.randint(0,1900); s+=ln(f'M{x},{y} q{10+y*.02:.0f},-{4+y*.004:.0f} {22+y*.05:.0f},0',c='#F2F4E6',w=2.5+y*.0022,e='opacity=".6"')
    s+=gon(960,812,330,'#EAF3EC',.45,3)+quantai(960,700,1.15)+lucbinh(380,960,1.1,4)+lucbinh(1560,1000,1.0,7)+dien(60,1080,1.15,9)+dien(1870,1075,1.1,6)
    s=manh(s,.75)
    if dem_:
        d+=rg('to',1168,420,1100,[(0,'#B5A78C'),(.2,'#7F7B78'),(.55,'#3B465E'),(1,'#161B30')])
        s+=nhan('url(#to)')+quang(1168,420,(520,360,230,120),'#96683E',.08)
        s+='<ellipse cx="1168" cy="880" rx="60" ry="6" fill="#FFC257" opacity=".3"/><ellipse cx="1160" cy="920" rx="90" ry="7" fill="#FFC257" opacity=".2"/><ellipse cx="1172" cy="970" rx="50" ry="6" fill="#FFC257" opacity=".15"/>'
    else:
        d+='<filter id="amu" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values=".72"/><feComponentTransfer><feFuncR type="linear" slope=".78"/><feFuncG type="linear" slope=".82"/><feFuncB type="linear" slope=".90"/></feComponentTransfer></filter>'
        s=f'<g filter="url(#amu)">{s}</g>'
    return d,s+suong([(500,540,420,24),(1500,545,420,24)],.35 if not dem_ else .15)
def giandem(): return gian(1)
def denmo(): d,s=gian(1); return blur(d,s,12,'translate(960,520) scale(2.5) translate(-1168,-430)')
# ---------- miền Bắc ----------
def trang(x,y,r): return quang(x,y,(r*4,r*2.8,r*1.9),'#3E6A86',.10)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F1F2DC"/>'+''.join(f'<ellipse cx="{x+a*r:.0f}" cy="{y+b*r:.0f}" rx="{c*r:.0f}" ry="{c*.75*r:.0f}" fill="#D5DAC4"/>' for a,b,c in((-.4,-.4,.17),(.34,-.55,.11),(.55,.2,.17),(-.2,.42,.1)))+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="4"/>'
def datdem(d,s,tx,ty,r=1150): # phủ tối quanh một điểm sáng
    d+=rg('toib',tx,ty,r,[(0,'#A6B8C0'),(.3,'#7C93A4'),(.65,'#4C5D77'),(1,'#232C46')]); return d,manh(s,.8)+nhan('url(#toib)')
def giengdem(mo=0):
    """giếng làng dưới gốc đa, đêm trăng (Bắc Bộ)"""
    d=D+lg('t',[(0,'#19233F'),(1,'#43607A')])+lg('dat',[(0,'#6F7A55'),(1,'#3C4534')])
    s=rect(0,0,W,H,'url(#t)')+sao(110,400,12)+f'<g opacity=".8">{rung(520,"#24394A",5,24,60)}</g>'
    for x,k,sd in((1180,.62,2),(1330,.72,5),(1800,.95,7),(90,.8,9)): s+=buitre(x,610,k,'#3F5A3E',sd)
    s+=p('M0,598 Q480,570 960,590 Q1440,608 1920,586 V1090 H0Z','url(#dat)',6)+nhatranh(1560,628,.62,3,True)
    s+=p('M1520,640 C1430,700 1260,740 1180,820 C1120,900 1140,1000 1180,1090 L1560,1090 C1480,980 1430,880 1470,800 C1500,740 1580,700 1600,640Z','#A48F68',5,'opacity=".85"')
    R=random.Random(6)
    for _ in range(46): x,y=R.randint(0,1900),R.randint(660,1060); s+=ln(f'M{x},{y} q-4,-14 -9,-18 M{x},{y} q2,-16 1,-22 M{x},{y} q5,-12 10,-17',c='#2F4630',w=4)
    s+=cayda(430,860,1.24)+p('M610,900 H1130 L1170,968 H570Z','#8C7B68',7)+''.join(ln(f'M{610+i*74},902 L{572+i*85},966',c='#5E5145',w=4) for i in range(1,7))+gieng(870,900,1.05)
    d,s=datdem(d,s,940,700); s+=trang(1120,190,96)
    s+=quang(1560,590,(190,120,70),'#96683E',.10)+suong([(980,640,640,26),(260,900,320,28),(1620,880,320,26)],.17)
    return (d,s) if not mo else blur(d,s,10,'translate(960,540) scale(1.7) translate(-980,-620)')
def giengmo(): return giengdem(1)
def langbac():
    """làng Bắc Bộ ban ngày: luỹ tre, ruộng lúa, nhà tranh"""
    d=D+lg('t',[(0,'#AFC6CF'),(1,'#E9E2C4')])+lg('r',[(0,'#A9B25A'),(1,'#8E9A46')])
    s=rect(0,0,W,H,'url(#t)')+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#FFF8E6" opacity=".75"/>' for x,y,a,b in((430,150,220,28),(980,90,260,26),(1580,170,230,30)))
    s+=p('M0,420 Q260,300 560,380 Q820,270 1120,372 Q1450,280 1920,400 V520 H0Z','#8FA5A0',4,'opacity=".8"')+rung(452,'#6F8A55',9,22,54)
    for x,k,sd in((120,.7,1),(330,.62,2),(760,.56,3),(1190,.6,4),(1420,.7,5),(1800,.76,6)): s+=buitre(x,540,k,'#6C8A48',sd)
    s+=rect(0,520,W,570,'url(#r)')+ln('M0,520 H1920',w=5)
    for q,f in(('M-20,560 H560 L470,650 H-120Z','#C9B24A'),('M640,556 H1180 L1230,640 H590Z','#9DB055'),('M1270,560 H1960 V660 H1330Z','#C9B24A'),('M-140,690 H440 L300,860 H-300Z','#9DB055'),('M1390,700 H2000 V880 H1490Z','#B7B04E')): s+=p(q,f,5)
    R=random.Random(3)
    for _ in range(130):
        x,y=R.randint(0,1900),R.randint(575,1060)
        if not 500<x<1340 or y<650: s+=ln(f'M{x},{y} l-5,-{12+y*.012:.0f} M{x+6},{y} l4,-{12+y*.012:.0f}',c='#7C7A2E',w=3)
    s+=p('M900,650 C860,760 760,850 620,1090 H1340 C1220,860 1080,760 1010,650Z','#C7A878',6)
    s+=nhatranh(420,900,1.12,8)+nhatranh(1520,930,1.2,9)+nhatranh(960,640,.62,10)+buitre(60,960,1.25,'#5F7F3F',12)+buitre(1870,980,1.25,'#5F7F3F',13)+chum(660,925,.6)+bui(1280,960,1.1)+bui(230,960,.9)
    return d,manh(s,.75)+suong([(500,560,420,22),(1450,555,420,22)],.4)
def bactrong(mo=0):
    """trong nhà tranh Bắc Bộ ban đêm: phản gỗ bên phải, đèn dầu trên kỷ ở giữa, cửa liếp mở ra vườn"""
    d=D+rg('den',960,700,1050,[(0,'#A98E66'),(.22,'#7C6548'),(.5,'#473A2E'),(.8,'#241E1C'),(1,'#121013')])
    s=rect(0,0,W,H,'#B79A72'); R=random.Random(8)
    s+=''.join(ln(f'M{R.randint(0,1900)},{R.randint(110,650)} l{R.randint(14,44)},{R.randint(-4,4)}',c='#957A55',w=4) for _ in range(120))
    s+=rect(0,0,W,80,'#3A2A1D')+p('M-10,66 H1930 V98 H-10Z','#63432A',7)
    for x in(90,640,1290,1830): s+=p(f'M{x-24},98 h48 v570 h-48Z','#70492E',8)+ln(f'M{x-6},130 v510',c='#50321E',w=4)
    s+=p('M170,200 H470 V668 H170Z','#15242F',9)+'<circle cx="390" cy="270" r="30" fill="#E9EBD2"/>'+p('M172,470 q60,-40 120,-10 q80,-40 176,0 V664 H172Z','#14221F',4)+p('M470,196 L580,226 V690 L470,668Z','#A98A5A',8)+''.join(ln(f'M{488+i*18},{206+i*5} V{672+i*4}',c='#7C6238',w=4) for i in range(5))+ln('M472,330 L578,352 M472,520 L578,538',w=7)
    s+=p('M760,300 H1170 V326 H760Z','#7A4A2B',7)+ln('M780,326 v40 M1150,326 v40',w=7)+p('M930,196 h76 v104 h-76Z','#5B3A22',6)+rect(938,204,60,88,'#DCCBA6')+f'<g transform="translate(968,256) scale(.24)">{dau("bacu",giot=False)[0]}</g>'+p('M856,272 h34 l-4,28 h-26Z','#C98F4B',5)+ln('M866,272 l-4,-44 M873,272 v-50 M880,272 l5,-44',c='#B4363A',w=4)+p('M1046,280 q26,26 52,0Z','#EDE6D4',5)
    s+=rect(0,668,W,420,'#8D6E4E')+ln('M0,668 H1920',w=8)+''.join(f'<ellipse cx="{R.randint(0,1900)}" cy="{R.randint(700,1060)}" rx="{R.randint(20,60)}" ry="5" fill="#75583B" opacity=".6"/>' for _ in range(40))
    s+=p('M1160,770 H1880 L1930,850 H1120Z','#96643C',8)+p('M1120,850 H1930 V886 H1120Z','#7A4E2C',8)+p('M1150,886 h40 v70 h-40Z M1850,886 h40 v70 h-40Z','#6A4326',7)+p('M1200,776 H1860 L1892,838 H1176Z','#C9B17E',5)+''.join(ln(f'M{1200+i*66},778 L{1178+i*71.4:.0f},836',c='#A18A58',w=3) for i in range(1,10))
    s+=p('M840,800 H1060 L1076,832 H824Z','#85552F',7)+p('M846,832 h22 v84 h-22Z M1032,832 h22 v84 h-22Z','#6A4326',6)+chum(700,760,.8)
    s=manh(s,.8)+nhan('url(#den)')+quang(950,720,(620,430,280,160),'#96683E',.09)
    return (d,s) if not mo else blur(d,s,10,'translate(960,520) scale(1.7) translate(-760,-430)')
def bacmo(): return bactrong(1)
CX,CY,RX,RY=960,500,760,440   # mặt nước hình bầu dục; doan.py dùng lại số này để cắt bóng người
def matgieng():
    d=D+rg('nc',960,470,800,[(0,'#4E7E92'),(.45,'#2C5468'),(1,'#10242F')])+rg('tg',960,480,1150,[(0,'#C9D6D6'),(.55,'#93A6AE'),(.8,'#56667A'),(1,'#242C42')])
    s=rect(0,0,W,H,'#6B5546')
    R=random.Random(4)
    for j,(a,b,n,c) in enumerate(((1330,860,34,'#8A6A55'),(1130,700,30,'#9A7660'),(950,570,26,'#A98369'))): # ba vòng gạch, ngoài vào trong
        s+=el(CX,CY,a,b,c,9)
        for i in range(n):
            q=(i+.5*(j%2))/n*6.283; k=(a-200)/a if j<2 else RX/a; s+=ln(f'M{CX+a*math.cos(q):.0f},{CY+b*math.sin(q):.0f} L{CX+a*k*math.cos(q):.0f},{CY+b*k*math.sin(q):.0f}',c='#5F4536',w=6)
    for i in range(26): # rêu bám miệng giếng
        q=R.uniform(0,6.283); k=R.uniform(1.03,1.2); s+=el(round(CX+RX*k*math.cos(q)),round(CY+RY*k*math.sin(q)),R.randint(22,58),R.randint(9,18),R.choice(['#5C7A4B','#4C6A45','#6F8A55']))
    s+=el(CX,CY,RX+26,RY+24,'#3B2B23',9)+el(CX,CY,RX,RY,'url(#nc)',8)
    s=manh(s,.85)+nhan('url(#tg)')
    s+=f'<ellipse cx="560" cy="250" rx="70" ry="52" fill="#EFF1DC" opacity=".9"/><ellipse cx="560" cy="250" rx="112" ry="84" fill="#BFD8DC" opacity=".14"/>'
    return d,s
N=dict(dem=dem,bep=bep,bepmo=bepmo,ongmo=ongmo,tho=tho,gao=gaoma,gaomo=gaomo,lang=lang,gian=gian,giandem=giandem,denmo=denmo,
  giengdem=giengdem,giengmo=giengmo,langbac=langbac,bactrong=bactrong,bacmo=bacmo,matgieng=matgieng,matgiengmo=lambda: blur(*matgieng(),10,'translate(960,540) scale(1.5) translate(-960,-470)'))
NGAY={'lang','gian','langbac'}   # nền ban ngày: tên kênh có viền, phụ đề có dải tối đậm hơn
def xuat(ds,kho,ra):
    os.makedirs(ra,exist_ok=True)
    for k in ds:
        d,s=kho[k](); v=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{d}</defs>{s}</svg>'
        chup(v,f'{ra}/{k}.png',W,H,1.5 if not k.endswith('mo') else 1); print('nền',k)
if __name__=='__main__': xuat(sys.argv[1:] or N,N,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/assets/nen')
