"""Demo V2 – native 30 FPS, 1080p. Dùng nhân vật ron.py, phông Be Vietnam Pro của repo.
Khuôn vách, bóng và nhà miền Tây vẽ riêng; mốc lời có thể sửa qua timing.json."""
import math,random,sys,os,json,html
from pathlib import Path
HERE=Path(__file__).resolve().parent
SK=HERE.parents[2]/'.claude/skills/hieuai-truyen-ma'
sys.path.insert(0,str(SK/'engine'))
import ron, nhanvat as nv
from nhanvat import p,ln,el
W,H=1920,1080
nv.them_nv('lanh',goc='ma',ten='Tư Lành',ao='#8E5036',ao2='#623423',quan='#261F25',khan=None,not_ruoi=0)
nv.them_nv('hanh',goc='ma',ten='Chị Hai Hạnh',ao='#365C50',ao2='#234238',quan='#202A2B',khan=None,not_ruoi=0,cao=.99)
nv.them_nv('duoc',goc='cha',ten='Anh Hai Được',ao='#79664A',ao2='#50402E',quan='#26272C',rau=None,cao=1.05)
nv.them_nv('thanh4',goc='cha',ten='Tư Thành',ao='#53656B',ao2='#354850',quan='#242B2F',rau=None,cao=1.01)
nv.them_nv('mabay',goc='ma',ten='Má Bảy',ao='#544052',ao2='#392D37',toc='#C8C2B5',toc_bong='#E3D8CE',khan=None,mat_gia=1,cao=.91)
TIMING=[
(.2,3.2,'Đêm đó, trong nhà tôi có năm người.','KE'),
(3.48,6.62,'Nhưng trên vách lại có sáu cái bóng.','KE'),
(6.9,9.27,'Chị Hai. Đừng nhúc nhích.','LANH'),
(9.38,12.42,'Chị nghe lời tôi, đứng yên như tượng.','KE'),
(12.62,15.44,'Cái bóng sau lưng chị vẫn cúi xuống.','KE'),
(15.62,20.44,'Rồi nó đưa một bàn tay lên, chụp lấy chiếc khăn tang trên đầu chị.','KE'),
(20.70,23.67,'Mấy chục năm qua, tôi vẫn nhớ bàn tay đó.','KE'),
(23.85,26.1,'Không phải vì nó dài tới tận sàn.','KE'),
(26.22,29.8,'Mà vì chính miệng tôi đã giúp nó mọc ra.','KE')]
try: TIMING=json.loads((HERE/'timing.json').read_text())
except FileNotFoundError: pass

def rect(x,y,w,h,fill,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'
def em(u): u=max(0,min(1,u));return u*u*(3-2*u)
def g(s,t):return f'<g transform="{t}">{s}</g>'
def sc(u,a,b): return a+(b-a)*em(u)

DEFS=nv.DEFS+ron.DEFS+'''
<linearGradient id="wall" x2="0.08" y2="1"><stop stop-color="#423B34"/><stop offset=".52" stop-color="#76634B"/><stop offset="1" stop-color="#312C29"/></linearGradient>
<linearGradient id="floor" x2="0" y2="1"><stop stop-color="#3C3230"/><stop offset="1" stop-color="#171B22"/></linearGradient>
<radialGradient id="lamp" gradientUnits="userSpaceOnUse" cx="960" cy="715" r="1240"><stop stop-color="#EFA65B" stop-opacity=".33"/><stop offset=".36" stop-color="#9E6535" stop-opacity=".17"/><stop offset="1" stop-color="#142032" stop-opacity=".57"/></radialGradient>
<radialGradient id="outside" cx=".59" cy=".25" r=".83"><stop stop-color="#526F7D"/><stop offset=".4" stop-color="#263B4E"/><stop offset="1" stop-color="#101822"/></radialGradient>
<linearGradient id="water" x2="0" y2="1"><stop stop-color="#354B55"/><stop offset="1" stop-color="#0D1F2C"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#FFB84D" stop-opacity=".65"/><stop offset="1" stop-color="#F09A45" stop-opacity="0"/></radialGradient>
<filter id="sh"><feColorMatrix type="matrix" values="0 0 0 0 .025 0 0 0 0 .018 0 0 0 0 .02 0 0 0 1 0"/><feGaussianBlur stdDeviation="2"/></filter>
<radialGradient id="vig"><stop offset=".58" stop-color="#0A1019" stop-opacity="0"/><stop offset="1" stop-color="#070A12" stop-opacity=".79"/></radialGradient>
<linearGradient id="subfade" x2="0" y2="1"><stop stop-color="#080B10" stop-opacity="0"/><stop offset="1" stop-color="#080B10" stop-opacity=".92"/></linearGradient>'''

def rain(t):
    rr=random.Random(12)
    return '<g stroke="#B4CBD6" stroke-width="1.4" opacity=".31">'+''.join(f'<path d="M{x:.1f},{y:.1f} l-12,35"/>' for i in range(170) for x,y in [(rr.uniform(0,1960),(rr.uniform(0,1100)+t*440)%1120)])+'</g>'

def exterior(t):
    rr=random.Random(47)
    s=rect(0,0,W,H,'url(#outside)')+rect(0,640,W,440,'url(#water)')
    for i in range(15):
        x=i*154-40;y=572+rr.randrange(-25,40)
        s+=ron.cay(x,y,rr.randint(120,260),-83+rr.randint(-8,8),9,i+4,'#26353D',cap=3)
    for n in range(24):
        x=rr.randint(-90,1750);y=rr.randint(675,1060); w=rr.randint(80,380)
        s+=f'<path d="M{x},{y} q{w/2},{math.sin(t*.9+n)*5:.1f} {w},0" fill="none" stroke="#728C94" stroke-width="{rr.randint(2,4)}" opacity=".17"/>'
    # house on low wooden piles, thatched roof
    s+=p('M560,492 L1300,492 L1320,788 L552,788Z','#51483F',6)
    s+=p('M510,498 L688,302 L1190,302 L1378,498Z','#292925',8)
    for i in range(16):
        x=680+i*31
        s+=ln(f'M{x},312 L{x-115},493',c='#554B3A',w=3)
    for i in range(15):
        x=570+i*49;s+=ln(f'M{x},502 V780',c='#29282A',w=4)
    for x in (585,820,1155,1280):s+=rect(x,780,23,170,'#211D1B')
    s+=rect(895,525,198,248,'#100F13')+rect(911,539,166,234,'#BD8649')+rect(985,539,7,234,'#5D4030')
    s+=rect(655,553,146,123,'#1A222C')+rect(664,563,126,104,'#26323B')+rect(728,560,5,109,'#59473A')
    s+=f'<ellipse cx="1003" cy="647" rx="310" ry="245" fill="url(#glow)" opacity=".46"/>'
    s+=p('M892,786 H1085 L1142,938 H850Z','#37322D',6)
    for y in (814,842,875,912):s+=ln(f'M{892-(y-786)*.27},{y} H{1085+(y-786)*.4}',c='#80684F',w=6)
    for i in range(9):
        y=920+i*12;x=1000+math.sin(i+t)*18
        s+=f'<ellipse cx="{x}" cy="{y}" rx="{130-i*9}" ry="3" fill="#D7A25E" opacity="{.17-i*.013}"/>'
    s+=ron.cay(150,1040,430,-78,30,18,'#10181D',cap=4)+ron.cay(1800,1000,450,-106,28,13,'#121A20',cap=4)
    # Wet roof texture, reflected porch and foreground vegetation.
    for i in range(80):
        y=322+i*2.1; x=688-(y-302)*.91
        s+=ln(f'M{x:.1f},{y:.1f} L{1190+(y-302)*.96:.1f},{y+rr.uniform(-2,2):.1f}',c=rr.choice(['#625744','#242827','#403B31']),w=rr.uniform(.8,2.7),e='opacity=".47"')
    for i in range(100):
        x=rr.uniform(565,1315);y=rr.uniform(503,781)
        if 650<x<805 and 550<y<685 or 895<x<1095 and y>522:continue
        s+=ln(f'M{x:.1f},{y:.1f} q{rr.uniform(-5,5):.1f},12 0,{rr.uniform(8,38):.1f}',c=rr.choice(['#8F7660','#242A2B','#332D29']),w=rr.uniform(.7,2.1),e='opacity=".42"')
    for i in range(38):
        y=rr.uniform(790,1040); x=1000+rr.uniform(-155,155)*(y-720)/320
        w=rr.uniform(8,68); dx=math.sin(t*2.4+i)*8
        s+=ln(f'M{x+dx:.1f},{y:.1f} h{w:.1f}',c='#D4A371',w=rr.uniform(1,3),e='opacity=".23"')
    for i in range(17):
        x=rr.uniform(0,1920);y=rr.uniform(780,1080);u=(t*.8+i*.13)%1
        s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{5+30*u:.1f}" ry="{2+7*u:.1f}" fill="none" stroke="#9EB0B1" stroke-width="1.2" opacity="{.24*(1-u):.2f}"/>'
    s+=rain(t)
    return s

def room(t):
    rr=random.Random(8);s=rect(0,0,1920,830,'url(#wall)')+rect(0,830,1920,250,'url(#floor)')
    for i in range(23):
        x=i*88-30
        s+=ln(f'M{x},0 Q{x-5},430 {x+8},835',c='#332B26',w=6)
        for j in range(4):
            y=rr.randint(65,785);xx=x+rr.randint(13,64)
            s+=ln(f'M{xx},{y} q{rr.randint(-7,8)},30 1,62',c='#5B4D3C',w=2,e='opacity=".55"')
    for y in [180,796,832]:s+=rect(0,y,1920,19,'#2F2926')
    for i in range(9):s+=ln(f'M{960+(i-4)*70},837 L{960+(i-4)*360},1080',c='#28252A',w=5)
    s+=rect(0,0,1920,120,'#191C22')
    for x in (0,1760):s+=rect(x,0,55,1080,'#27231F')
    # altar and framed portrait in left corner, unlit
    s+=rect(55,390,190,22,'#3A3029')+rect(72,275,102,115,'#493B2D')+rect(81,285,84,97,'#8A7B66')+el(122,318,22,27,'#4C4841')+p('M90,379 Q89,337 121,345 Q157,337 156,379Z','#49413B',2)
    s+=rect(1565,225,170,220,'#1C252B')+rect(1578,239,143,192,'#263843')
    s+=ln('M1648,239 V430 M1578,335 H1720',c='#22262B',w=8)
    # Wood knots, irregular weathering, window rain and furniture details.
    for i in range(23):
        x=i*88-30
        for j in range(13):
            xx=x+rr.uniform(7,75); y=rr.uniform(8,785); leng=rr.uniform(15,135)
            s+=ln(f'M{xx:.1f},{y:.1f} q{rr.uniform(-7,7):.1f},{leng*.4:.1f} {rr.uniform(-4,4):.1f},{leng:.1f}',c=rr.choice(['#231F21','#967E5D','#594D40']),w=rr.uniform(.6,2.0),e='opacity=".30"')
        y=rr.uniform(250,750);xx=x+40
        s+=f'<ellipse cx="{xx}" cy="{y:.1f}" rx="7" ry="15" fill="#252324" opacity=".55"/><ellipse cx="{xx}" cy="{y:.1f}" rx="12" ry="24" fill="none" stroke="#302B28" opacity=".42" stroke-width="2"/>'
    for i in range(8):
        x=1592+i*17
        s+=ln(f'M{x},{245+(t*89+i*23)%138:.1f} l-3,23',c='#A1B5C0',w=1.4,e='opacity=".28"')
    s+=p('M52,413 H245 L225,437 H70Z','#352C26',3)
    for i in range(3):
        s+=ln(f'M{195+i*7},391 l-3,-53',c='#80644A',w=2)
        s+=el(192+i*7,338,2,2,'#DE9651',0)
    s+=p('M180,399 Q176,376 217,377 Q230,388 219,410Z','#514335',3)
    s+=rect(0,0,1920,1080,'url(#lamp)')
    return s

def lamp(t,x=970,y=850,s=1):
    k=math.sin(t*11)
    body=f'<ellipse cx="0" cy="-70" rx="205" ry="190" fill="url(#glow)" opacity=".74"/>'+el(0,0,44,15,'#473C31',4)+p('M-38,-2 Q-53,-61 -11,-65 H11 Q53,-61 38,-2Z','#6E5C42',4)
    body+=p('M-20,-62 L20,-62 L32,-137 Q28,-151 19,-162 L-19,-162 Q-28,-151 -32,-137Z','#D7B273',3,e='fill-opacity=".31"')
    body+=f'<path d="M-10,-70 Q-18,-96 {k*4:.1f},-127 Q14,-101 10,-70Z" fill="#F2A447"/><path d="M-5,-70 Q-8,-93 {k*3:.1f},-114 Q7,-94 5,-70Z" fill="#FFF3BB"/>'
    body+=ln('M14,-143 l-12,14 7,12 -10,13',c='#B7AB90',w=2)
    return g(body,f'translate({x},{y}) scale({s})')

# Each figure has one physically cast silhouette; sixth is independently animated.
PEOPLE=[('mabay',265,875,1.18),('duoc',520,886,1.19),('lanh',780,897,1.15),('hanh',1105,893,1.22),('thanh4',1512,892,1.18)]
SHADOWS=[(270,680,1.16,'mabay'),(520,684,1.24,'duoc'),(745,688,1.20,'lanh'),(1050,683,1.25,'hanh'),(1550,681,1.24,'thanh4')]
def silhouette(name,x,y,s):
    return f'<g opacity=".79" filter="url(#sh)">{ron.nguoi(name,x,y,s,so=False,quang=False,tang=True)}</g>'

def shadow(t,phase,x=1260,y=720,s=1):
    # silhouetted, faceless elongated entity; reach toward Hạnh (left).
    u=em((t-12.6)/3.0); a=em((t-15.6)/4.0)
    head_y=-420+u*76; head_x=-20-u*42
    body=f'<path d="M-64,0 C-83,-110 -41,-179 -51,-236 Q-104,-288 -66,-346 Q-22,-382 29,-339 C80,-300 52,-207 76,-123 L95,0Z" fill="#100D13"/>'
    body+=f'<ellipse cx="{head_x}" cy="{head_y}" rx="42" ry="65" fill="#100D13" transform="rotate({-12-25*u} {head_x} {head_y})"/>'
    body+=f'<path d="M-48,-333 Q{-87-35*a},-302 {-110-100*a}, {-240-52*a} Q{-122-100*a},{-212-74*a} {-146-148*a},{-199-85*a}" stroke="#100D13" stroke-width="27" fill="none" stroke-linecap="round"/>'
    handx=-146-148*a; handy=-199-85*a
    for j in range(5):
        q=j-2
        body+=f'<path d="M{handx+q*5},{handy} q{-19+q*7},{-31-q*5} {-38+q*10},{-61-q*7}" stroke="#100D13" stroke-width="9" fill="none" stroke-linecap="round"/>'
    body+=f'<path d="M43,-338 Q109,-248 78,-145 L90,-80" stroke="#100D13" stroke-width="20" fill="none" stroke-linecap="round"/>'
    return g(body,f'translate({x},{y}) scale({s})')

def face(name,t,x=960,y=490,s=4,whisper=False):
    mouth=.04+(.27*abs(math.sin(t*10)) if whisper else 0)
    return f'<g transform="translate({x},{y}) scale({s})">{ron.mat_nguoi(name,so=True,mo_mieng=mouth,liec=-7 if name=="hanh" else 7,tang=True,chop=.88 if int(t*10)%46==0 else 0)}</g>'

def interior(t,mode):
    s=room(t)
    for x,y,z,name in SHADOWS:s+=silhouette(name,x,y,z)
    s+=shadow(t,0)
    if mode=='wall':return s+lamp(t,970,850)
    # foreground figures, separate outfits, full bodies integrated with wood plank floor
    for name,x,y,z in PEOPLE:
        s+=el(x,y+1,45,10,'#160F13',0,e='opacity=".65"')
        # Subtle breathing, eye movement and hesitant posture; Hạnh stays still.
        breathe=0 if name=='hanh' else math.sin(t*1.7+x)*1.8
        blink=max(0,1-abs((t+x*.003)%4.7-.25)/.12)
        s+=ron.nguoi(name,x,y+breathe,z,so=True,mo_mieng=.08,liec=(4+math.sin(t*1.5)*2) if name=='lanh' else -3,tang=True,chop=blink,nghieng=(-2 if name=='hanh' else math.sin(t*.9+x)*1.7))
    s+=p('M865,882 H1070 L1094,912 H845Z','#4A3A31',4)+rect(876,913,18,65,'#2F2726')+rect(1042,913,18,65,'#2F2726')
    return s+lamp(t,968,884,1.0)

def cloth_detail(t,x,y,z=1):
    f=math.sin(t*2.8)*7
    return g(f'<path d="M0,0 Q54,17 92,72 Q123,132 {150+f:.1f},190 L{119+f:.1f},207 Q93,147 65,108 Q22,69 -9,45Z" fill="#D1C8B7" stroke="#3E3B40" stroke-width="4"/><path d="M14,19 Q49,51 90,107 T{133+f:.1f},194" fill="none" stroke="#9A9185" stroke-width="3"/><path d="M15,35 Q40,58 51,77" fill="none" stroke="#EEE7D6" stroke-width="3"/>',f'translate({x},{y}) scale({z})')

def close(t,who):
    s=room(t)
    s+=el(875,550,575,480,'url(#glow)')
    if who=='lanh':
        # Medium close, not an oversized isolated head.
        s+=p('M340,1080 L490,828 Q655,735 835,740 Q1060,741 1210,839 L1360,1080Z','#694031',8)
        s+=p('M490,828 Q690,850 825,765 L785,1080 H340Z','#42302D',4)
        s+=face('lanh',t,820,486,3.45,6.8<=t<9.3)
        s+=ln('M745,800 Q780,860 785,1080 M937,798 Q923,931 931,1080',c='#A16A4C',w=4,e='opacity=".55"')
        # Another person out of focus in dark foreground.
        s+=p('M1710,1080 Q1500,900 1500,706 Q1560,610 1700,704 L1920,840 V1080Z','#14191D',0)
    else:
        a=em((t-15.65)/4.1)
        s+=shadow(t,0,1520,815,1.65)
        s+=p('M260,1080 L448,793 Q610,722 810,734 Q1000,735 1170,815 L1360,1080Z','#365C50',8)
        s+=p('M448,793 L640,845 L615,1080 H260Z','#263C37',4)+ln('M730,765 Q792,870 783,1080',c='#1A302C',w=7)
        s+=face('hanh',t,790,484,3.42)
        s+=cloth_detail(t,1000,323,.78)
        # Fingers creep in from right; each bends and contacts the visible scarf.
        hx=1550-465*a;hy=233+108*a
        s+=f'<path d="M1910,717 Q1690,610 {hx+146:.1f},{hy+116:.1f} Q{hx+60:.1f},{hy+33:.1f} {hx:.1f},{hy:.1f}" stroke="#120E16" stroke-width="43" fill="none" stroke-linecap="round"/>'
        for i in range(5):
            x=hx+(i-2)*12;y=hy+(i-2)*12
            curl=em((a-.65)*3)
            s+=f'<path d="M{x:.1f},{y:.1f} q-35,-{32+i*3} -{67+i*7},-{27+i*11} q-22,{-9+curl*25:.1f} -{28-curl*13:.1f},{12+curl*31:.1f}" stroke="#120E16" stroke-width="{15-i*.7:.1f}" fill="none" stroke-linecap="round"/>'
        s+=ln(f'M{hx+25:.1f},{hy+34:.1f} Q{hx+140:.1f},{hy+140:.1f} 1870,697',c='#524653',w=4,e='opacity=".48"')
    return s

def detail(t,kind):
    if kind=='lamp':
        s=room(t);s+=g(lamp(t,0,0,1), 'translate(930,890) scale(3.2)')
        return s
    if kind=='eye':
        s=close(t,'lanh')
        return g(s,'translate(-770,-380) scale(1.82)')
    return interior(t,'wall')

def subtitle(t):
    q=next((x for x in TIMING if x[0]<=t<x[1]),None)
    s=rect(0,845,1920,235,'url(#subfade)')
    if t<6:
        s+=f'<g opacity="{min(1,(6-t)/.65):.2f}" fill="#F0E6D2" font-size="24" text-anchor="middle" font-weight="500" stroke="#151016" stroke-width="4" paint-order="stroke"><text x="960" y="94">Truyện hư cấu, sáng tác để giải trí.</text><text x="960" y="127">Nhân vật, sự việc và luật của cái bóng không có thật.</text></g>'
    s+='<text x="61" y="50" fill="#D5C4A8" font-weight="700" font-size="24" letter-spacing="3">HIEUAI TRUYỆN MA</text>'
    if q:
        txt=q[2];words=txt.split();lines=[]
        while words:
            line=''
            while words and len(line+' '+words[0])<=48:line=(line+' '+words.pop(0)).strip()
            lines.append(line)
        col='#FFF0CC' if q[3]=='LANH' else '#F8F6F1'
        s+=f'<g fill="{col}" font-size="44" font-weight="700" text-anchor="middle" stroke="#120D11" stroke-width="7" stroke-linejoin="round" paint-order="stroke">'+''.join(f'<text x="960" y="{1010-(len(lines)-1)*52+i*52}">{html.escape(line)}</text>' for i,line in enumerate(lines))+'</g>'
    return s
def frame(t):
    # one persistent camera motion per shot; every shot shorter than 5.6s
    shots=[(0,3.37,'out'),(3.37,6.82,'wide'),(6.82,9.30,'lanh'),(9.30,12.50,'wide2'),(12.50,15.55,'wall'),(15.55,18.1,'hanh'),(18.1,20.52,'hand'),(20.52,22.1,'eye'),(22.1,23.75,'lamp'),(23.75,26.16,'wall'),(26.16,30,'end')]
    a,b,m=next((r for r in shots if r[0]<=t<r[1]),shots[-1]);u=(t-a)/max(.01,b-a)
    if m=='out': f=exterior(t); z=1+.07*em(u);cx=1000;cy=580
    elif m=='wide':f=interior(t,'wide');z=1.0+.028*em(u);cx=960;cy=560
    elif m=='wide2':f=interior(t,'wide');z=1.035+.025*em(u);cx=960;cy=560
    elif m=='wall':f=interior(t,'wall');z=1.19+.09*em(u);cx=1120;cy=400
    elif m in ('lanh','hanh'):f=close(t,m);z=1+.06*em(u);cx=960;cy=500
    elif m=='hand':f=close(t,'hanh');z=1.32+.10*em(u);cx=1105;cy=380
    elif m in ('eye','lamp'):f=detail(t,m);z=1.02+.055*em(u);cx=960;cy=540
    elif m=='end':
        f=interior(t,'wall');z=1.10+.13*em(u);cx=1190;cy=475
    else: f=rect(0,0,W,H,'#080B10');z=1;cx=960;cy=540
    f=g(f,f'translate({960-z*cx:.1f},{540-z*cy:.1f}) scale({z:.4f})')
    f+=rect(0,0,W,H,'url(#vig)')
    # Airborne dust/smoke in the lamp beam (animated at true frame rate).
    if m!='out':
        rr=random.Random(220); items=[]
        for i in range(22):
            x=rr.uniform(650,1370)+17*math.sin(t*.55+i);y=180+(rr.uniform(0,760)-t*(9+i%5))%760
            items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr.uniform(.7,2.1):.1f}" fill="#DFBA8C" opacity="{.17+.09*math.sin(t+i):.2f}"/>')
        f+=''.join(items)
    if m=='end':f+=rect(0,0,W,H,'#05070C',f'opacity="{.80*em((t-29.25)/.75):.2f}"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro" viewBox="0 0 1920 1080" width="1920" height="1080"><defs>{DEFS}</defs>{f}{subtitle(t)}</svg>'
