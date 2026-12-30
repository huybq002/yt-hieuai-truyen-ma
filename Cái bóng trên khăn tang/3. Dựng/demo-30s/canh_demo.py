"""Demo 30s 1080p. Dùng nhân vật ron.py, phông Be Vietnam Pro của repo.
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
    return '<g stroke="#B4CBD6" stroke-width="1.8" opacity=".21">'+''.join(f'<path d="M{x:.1f},{y:.1f} l-12,35"/>' for i in range(105) for x,y in [(rr.uniform(0,1960),(rr.uniform(0,1100)+t*230)%1120)])+'</g>'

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
        s+=ron.nguoi(name,x,y,z,so=True,mo_mieng=.08,liec=3 if name=='lanh' else -3,tang=True,nghieng=-2 if name=='hanh' else 0)
    s+=p('M865,882 H1070 L1094,912 H845Z','#4A3A31',4)+rect(876,913,18,65,'#2F2726')+rect(1042,913,18,65,'#2F2726')
    return s+lamp(t,968,884,1.0)

def close(t,who):
    s=room(t)
    s+=el(970,500,460,450,'url(#glow)')
    if who=='lanh':
        s+=p('M450,1050 L600,790 Q942,700 1250,788 L1460,1050Z','#8E5036',8)+face('lanh',t,940,470,4.5,6.8<=t<9.3)
    else:
        # blouse and face; hand traverses wall behind toward the headband.
        s+=shadow(t,0,1325,780,1.68)
        s+=p('M400,1080 L590,735 Q920,655 1160,754 L1400,1080Z','#365C50',8)
        s+=face('hanh',t,905,468,4.4,False)
        a=em((t-15.7)/4.0); hx=1510-435*a;hy=265+25*a
        s+=f'<path d="M1810,700 Q1600,570 {hx+100:.1f},{hy+72:.1f} Q{hx+60:.1f},{hy+18:.1f} {hx:.1f},{hy:.1f}" stroke="#130E14" stroke-width="52" fill="none" stroke-linecap="round"/>'
        for i in range(5):
            x=hx+(i-2)*12;y=hy+(i-2)*8
            s+=f'<path d="M{x:.1f},{y:.1f} q-56,-35 -{62+i*7},-{30+i*11}" stroke="#130E14" stroke-width="17" fill="none" stroke-linecap="round"/>'
    return s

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
    shots=[(0,3.37,'out'),(3.37,6.82,'wide'),(6.82,9.30,'lanh'),(9.30,12.50,'wide2'),(12.50,15.55,'wall'),(15.55,20.52,'hanh'),(20.52,23.75,'lanh'),(23.75,26.16,'wall'),(26.16,30,'end')]
    a,b,m=next((r for r in shots if r[0]<=t<r[1]),shots[-1]);u=(t-a)/max(.01,b-a)
    if m=='out': f=exterior(t); z=1+.07*em(u);cx=1000;cy=580
    elif m=='wide':f=interior(t,'wide');z=1.0+.028*em(u);cx=960;cy=560
    elif m=='wide2':f=interior(t,'wide');z=1.035+.025*em(u);cx=960;cy=560
    elif m=='wall':f=interior(t,'wall');z=1.19+.09*em(u);cx=1120;cy=400
    elif m in ('lanh','hanh'):f=close(t,m);z=1+.06*em(u);cx=960;cy=500
    elif m=='end':
        f=interior(t,'wall');z=1.10+.13*em(u);cx=1190;cy=475
    else: f=rect(0,0,W,H,'#080B10');z=1;cx=960;cy=540
    f=g(f,f'translate({960-z*cx:.1f},{540-z*cy:.1f}) scale({z:.4f})')
    f+=rect(0,0,W,H,'url(#vig)')
    if m=='end':f+=rect(0,0,W,H,'#05070C',f'opacity="{.80*em((t-29.25)/.75):.2f}"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro" viewBox="0 0 1920 1080" width="1920" height="1080"><defs>{DEFS}</defs>{f}{subtitle(t)}</svg>'
