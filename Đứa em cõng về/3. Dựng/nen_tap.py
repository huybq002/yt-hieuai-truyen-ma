"""Nền riêng của tập: nhà trình tường người Mông và nương đêm sau nhà (vẽ tạm, chưa đối chiếu ảnh thật)."""
from nen import *
def nhamong():
    d=D+rg('den',1180,800,1150,[(0,'#C79A6C'),(.25,'#8A6446'),(.55,'#46342C'),(.85,'#201A1C'),(1,'#121014')])
    R=random.Random(5); s=rect(0,0,W,H,'#B48A5C')
    s+=''.join(ln(f'M{x},{y} h{R.randint(60,200)}',c='#9A7248',w=4) for y in range(150,660,62) for x in (R.randint(0,500),R.randint(600,1100),R.randint(1200,1750)))
    s+=rect(0,0,W,90,'#33241A')+p('M-10,80 H1930 V118 H-10Z','#5E3F28',8)
    for x in(150,1780): s+=p(f'M{x-26},118 h52 v560 h-52Z','#5A3B24',8)
    s+=p('M250,210 H520 V440 H250Z','#1B2A3C',10)+ln('M385,210 V440 M250,325 H520',c='#3A281A',w=10)
    s+=rect(0,672,W,420,'#6E533C')+ln('M0,672 H1920',w=8)+''.join(f'<ellipse cx="{R.randint(0,1900)}" cy="{R.randint(710,1060)}" rx="{R.randint(20,60)}" ry="6" fill="#5A4330" opacity=".7"/>' for _ in range(45))
    s+=p('M880,80 h120 v690 h-120Z','#3A261C',9)+ln('M910,130 v600',c='#5A3F2C',w=6)+p('M850,760 h180 v40 h-180Z','#7E776C',8)
    for i,x in enumerate((640,690,740)): s+=ln(f'M{x},118 v{60+i*22}',c='#3A281A',w=4)+p(f'M{x-22},{178+i*22} q22,-22 44,0 l-8,110 q-14,16 -28,0Z','#D9A93F',5)
    s+=p('M1230,760 H1900 L1945,842 H1190Z','#96643C',8)+p('M1190,842 H1945 V880 H1190Z','#7A4E2C',8)+p('M1220,880 h44 v72 h-44Z M1860,880 h44 v72 h-44Z','#6A4326',7)+p('M1270,768 H1870 L1902,830 H1248Z','#C9B17E',5)
    s+=p('M1040,930 q80,-40 170,0 v30 h-170Z','#7E776C',8)+p('M1060,915 l120,22 M1180,912 l-120,28','#4A2A1C',16)+el(1122,926,54,16,'#F0802E')+el(1122,922,28,9,'#FFD27A')
    s=manh(s,.8)+nhan('url(#den)')+quang(1122,900,(560,380,240,130),'#A8622E',.09)
    return d,s
def nhamongmo(): return blur(*nhamong(),10,'translate(960,520) scale(1.7) translate(-900,-520)')
def nuong():
    d=D+lg('troi',[(0,'#101B30'),(1,'#3C5468')])+rg('t2',1180,560,1200,[(0,'#C8D4D6'),(.4,'#7C8E9C'),(.8,'#39465C'),(1,'#1C2234')])
    s=rect(0,0,W,H,'url(#troi)')+p('M-20,470 L300,230 L520,400 L820,170 L1180,420 L1480,250 L1940,460 V700 H-20Z','#2A3E54',0)+rung(540,'#22343F',9,30,70)
    s+=suong([(400,540,520,60),(1300,560,600,70)],.4)+rect(0,600,W,480,'#3E4A3C')+ln('M0,600 H1920',w=5)
    R=random.Random(11)
    for _ in range(46):
        x,y=R.randint(0,1900),R.randint(610,760); h=R.randint(60,130); s+=ln(f'M{x},{y} l{R.randint(-10,10)},{-h} M{x},{y-h*.6:.0f} l{R.randint(24,44)},{-R.randint(6,30)} M{x},{y-h*.4:.0f} l{-R.randint(24,44)},{-R.randint(4,24)}',c='#8A7C55',w=5)
    for row,(y0,k) in enumerate(((800,0),(862,40))):
        for x in range(-60+k,1960,112): s+=el(x+R.randint(-12,12),y0+R.randint(-8,8),R.randint(54,66),R.randint(30,38),'#6C7178' if (x//112)%2 else '#5D636C',7)
    s+=rect(0,900,W,180,'#2E352C')
    s=manh(s,.8)+nhan('url(#t2)')+suong([(960,640,900,46),(300,760,480,34),(1600,720,520,40)],.22)
    return d,s
N=dict(nhamong=nhamong,nhamongmo=nhamongmo,nuong=nuong)

# ---------- nền đoạn 2–21 ----------
def _troi(dem):
    if dem: return lg('tr',[(0,'#0D1628'),(1,'#31465A')])+rg('mo_',1180,520,1250,[(0,'#C2CFD2'),(.4,'#728595'),(.8,'#354259'),(1,'#1A2032')])
    return lg('tr',[(0,'#9FC3D6'),(1,'#E6E2CC')])+rg('mo_',600,200,1800,[(0,'#FFFFFF'),(.6,'#EDE6D6'),(1,'#B9B6B4')])
def _nui(dem,y=470):
    a,b=('#22354B','#1B2B33') if dem else ('#7E9AA6','#5F7F6A')
    return rect(0,0,W,H,'url(#tr)')+p(f'M-20,{y} L260,{y-260} L520,{y-60} L820,{y-300} L1180,{y-40} L1500,{y-230} L1940,{y} V760 H-20Z',a,0)+rung(y+80,b,9,30,70)
def _da(x0,x1,y,R,mau=('#8A8E92','#767D84')):
    return ''.join(el(x+R.randint(-10,10),y+R.randint(-8,8),R.randint(48,62),R.randint(28,36),mau[(x//100)%2],7) for x in range(x0,x1,100))
def _nhadat(x,y,s,sang=False):
    g=f'<g transform="translate({x},{y}) scale({s})">'+p('M-330,0 V-250 H330 V0Z','#C79A58',9)+''.join(ln(f'M-326,{-y_} H326',c='#A77E42',w=4) for y_ in(60,125,190))
    g+=p('M-410,-236 L-250,-400 H250 L410,-236Z','#5A4636',10)+''.join(ln(f'M{-250+i*62},-396 L{-380+i*95},-240',c='#3F3026',w=6) for i in range(9))
    g+=p('M-60,0 V-180 H70 V0Z','#3A2618',9)+ln('M5,-176 V-4',c='#5A3F2C',w=5)+p('M150,-170 H250 V-90 H150Z','#FFB04A' if sang else '#23303C',8)+ln('M200,-170 V-90',c='#3A2618',w=6)
    return g+'</g>'
def _san(dem,nha=True,sang=False,xa=False):
    d=D+_troi(dem); R=random.Random(21); s=_nui(dem)+rect(0,620,W,460,'#4A4436' if dem else '#A98F66')+ln('M0,620 H1920',w=5)
    if nha: s+=_nhadat(1230,760,1.15,sang)+_nhadat(330,640,.45)
    s+=_da(-40,520,850,R)+_da(-90,560,795,R)+_da(1720,2000,850,R)+_da(1680,2000,795,R)
    s+=''.join(ln(f'M{R.randint(540,1700)},{R.randint(800,1060)} h{R.randint(20,70)}',c='#3A342A' if dem else '#8C744E',w=5) for _ in range(30))
    s=manh(s,.8)+nhan('url(#mo_)')+suong([(300,560,520,50),(1500,540,600,60)],.3 if dem else .45)
    return d,s
def sanngay(): return _san(False)
def sandem(): return _san(True,sang=True)
def _nuong(dem,cay=False):
    d=D+_troi(dem); R=random.Random(33); s=_nui(dem,430)+rect(0,590,W,490,'#3E4A3C' if dem else '#B59A62')+ln('M0,590 H1920',w=5)
    for hang,(y,k) in enumerate(((650,.6),(750,.85),(900,1.2))):
        for i in range(26):
            x=R.randint(-20,1940); 
            if hang==2 and 480<x<1440: continue
            h=R.randint(110,190)*k; s+=ln(f'M{x},{y} l{R.randint(-10,10)},{-h:.0f} M{x},{y-h*.6:.0f} l{R.randint(24,44)*k:.0f},{-R.randint(6,30)} M{x},{y-h*.4:.0f} l{-R.randint(24,44)*k:.0f},{-R.randint(4,24)}',c='#8A7C55' if dem else '#C9A95A',w=6*k)
    if cay: s+=_cay(1500,900,1.25)
    s=manh(s,.8)+nhan('url(#mo_)')+suong([(960,620,900,46),(300,760,480,34),(1600,720,520,40)],.22 if dem else .35)
    return d,s
def _cay(x,y,s): # gốc đào cụt
    return f'<g transform="translate({x},{y}) scale({s})">'+p('M-70,0 C-46,-60 -54,-200 -40,-300 L-8,-262 L20,-322 L44,-250 C52,-160 44,-60 80,0Z','#4A3527',10)+ln('M-30,-250 L-140,-350 M-110,-322 L-118,-384 M36,-240 L140,-320 M104,-292 L170,-290',c='#4A3527',w=20)+ln('M-20,-200 C-6,-140 -24,-80 -10,-30',c='#2E2018',w=6)+'</g>'
def nuongn(): return _nuong(False,True)
def nuongd(): return _nuong(True,True)
def cho():
    d,s=_san(False,nha=False); R=random.Random(44); m=['#B5423B','#D9A93F','#27304E','#4C6B57','#8C4A78']
    for i,x in enumerate(range(80,1900,150)):
        y=R.randint(650,720); s+=el(x,y-78,26,28,'#E9C4A0',6)+p(f'M{x-26},{y-90} q26,-34 52,0Z',m[(i+2)%5],6)+p(f'M{x-24},{y-52} L{x-52},{y+30} H{x+52} L{x+24},{y-52}Z',m[i%5],6)+ln(f'M{x-40},{y+8} h80',c=m[(i+1)%5],w=8)
    for x in(260,960,1660): s+=p(f'M{x-190},430 L{x},350 L{x+190},430Z','#B5523B',9)+ln(f'M{x-170},430 V640 M{x+170},430 V640',c='#5A3B24',w=12)
    return d,s
def doc():
    d=D+_troi(True); R=random.Random(51); s=_nui(True,480)+p('M-20,620 L500,700 L900,640 L1400,780 L1940,700 V1100 H-20Z','#3A4038',8)
    for _ in range(34):
        x,y=R.randint(0,1900),R.randint(700,1060); r=R.randint(20,70); s+=p(f'M{x-r},{y} l{r*.4:.0f},{-r*.8:.0f} l{r:.0f},{-r*.1:.0f} l{r*.6:.0f},{r*.9:.0f}Z','#5D636C' if x%2 else '#4C525A',6)
    s+=p('M1560,720 C1500,560 1600,470 1700,500 C1800,430 1900,520 1940,500 V760Z','#3D434B',9)
    s=manh(s,.8)+nhan('url(#mo_)')+suong([(500,640,700,60),(1400,700,700,50),(900,860,700,36)],.3)
    return d,s
def goccay():
    d,s=doc(); return d,s+_cay(1180,940,1.7)+suong([(700,900,700,40),(1400,960,600,34)],.25)
def nhahoang():
    d=D+_troi(True); R=random.Random(61); s=_nui(True)+rect(0,640,W,440,'#333A2E')
    s+=p('M520,820 V500 H1400 V820Z','#7A6440',10)+p('M430,512 L640,330 L900,360 L960,470 L1040,400 L1180,520 L1500,512Z','#3A2E26',10)+ln('M900,362 L1010,520 M960,470 L900,540 M660,340 L540,505',c='#241C17',w=12)
    s+=p('M850,820 V590 H1100 V820Z','#07070A',10)+p('M620,620 H730 V710 H620Z','#07070A',8)+ln('M560,560 l60,90 -20,70',c='#4A3A28',w=6)
    for _ in range(90):
        x=R.randint(0,1920); y=R.randint(800,1040); s+=ln(f'M{x},{y} q{R.randint(-20,20)},-{R.randint(30,90)} {R.randint(-40,40)},-{R.randint(60,130)}',c='#55663F',w=6)
    s=manh(s,.8)+nhan('url(#mo_)')+suong([(300,700,500,50),(1600,760,560,60)],.28)
    return d,s
def khe():
    d=D+rg('k_',960,620,1100,[(0,'#8D9AA0'),(.4,'#4C5866'),(.75,'#232A38'),(1,'#0D1018')]); R=random.Random(71)
    s=rect(0,0,W,H,'#1A2234')+p('M-20,-20 H700 L620,230 L760,480 L650,760 L720,900 L-20,1100Z','#6A7078',10)+p('M1940,-20 H1240 L1320,200 L1180,450 L1300,720 L1220,900 L1940,1100Z','#5E646E',10)+p('M620,900 L1320,880 L1940,1100 H-20Z','#4A4C48',10)
    for x,y,rx,ry in((250,200,90,60),(470,420,70,50),(200,560,100,66),(520,690,60,44),(330,820,70,46),(1480,240,85,58),(1700,470,100,64),(1440,610,70,50),(1650,780,80,50),(930,840,130,56)):
        s+=el(x,y,rx,ry,'#05060A',9)
    s+=''.join(ln(f'M{R.choice([R.randint(20,600),R.randint(1340,1900)])},{R.randint(40,900)} l{R.randint(-40,40)},{R.randint(30,110)}',c='#3C414A',w=5) for _ in range(46))
    s=manh(s,.8)+nhan('url(#k_)')
    return d,s
def hocda():
    d=D+rg('h_',960,560,1100,[(0,'#A8B0B0'),(.45,'#565E68'),(1,'#141821')]); R=random.Random(81)
    s=rect(0,0,W,H,'#6A7078')+p('M430,860 C380,500 640,230 980,240 C1330,250 1560,520 1500,860Z','#05060A',14)+p('M-20,860 H1940 V1100 H-20Z','#4A4C48',10)
    s+=''.join(ln(f'M{R.randint(0,1900)},{R.randint(30,220)} l{R.randint(-60,60)},{R.randint(30,90)}',c='#424850',w=6) for _ in range(30))
    s=manh(s,.8)+nhan('url(#h_)')
    return d,s
def moda():
    d=D+_troi(False); R=random.Random(91); s=_nui(False,450)+rect(0,640,W,440,'#8F8A60')
    for hang,(y,a,b) in enumerate(((900,640,1340),(845,700,1280),(790,770,1210),(735,850,1130),(690,930,1050))): s+=_da(a,b,y,R)
    s=manh(s,.8)+nhan('url(#mo_)')+suong([(300,600,600,60),(1500,560,600,70),(960,980,900,40)],.45)
    return d,s
def _mo(f,s=1.7,y=-620): return lambda: blur(*f(),9,f'translate(960,540) scale({s}) translate(-960,{y})')
N.update(sanngay=sanngay,sandem=sandem,nuongn=nuongn,nuongd=nuongd,cho=cho,doc=doc,goccay=goccay,nhahoang=nhahoang,khe=khe,hocda=hocda,moda=moda,
 sanngaymo=_mo(sanngay),sandemmo=_mo(sandem),nuongnmo=_mo(nuongn),nuongdmo=_mo(nuongd),chomo=_mo(cho),docmo=_mo(doc),khemo=_mo(khe,1.5,-520),modamo=_mo(moda))
NGAY_TAP=('sanngay','nuongn','cho','moda')
