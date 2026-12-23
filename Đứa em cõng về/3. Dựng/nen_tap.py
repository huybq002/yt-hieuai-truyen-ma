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
