"""Nền tập: gian tang V3 và xóm rạch miền Tây hồi tưởng, có nhiều lớp."""
from pathlib import Path
import runpy,random
from canh import D,p,ln,el,rect,lg,dua
N=runpy.run_path(str(Path(__file__).resolve().parent.parent/'nen_tap.py'))['N']
def rach_sang():
    r=random.Random(271)
    d=D+lg('sky_r',[(0,'#788A8D'),(.65,'#B9C0AC'),(1,'#D8CBAA')])+lg('water_r',[(0,'#787C61'),(.45,'#819487'),(1,'#465D58')])+lg('roof_r',[(0,'#736A44'),(1,'#3B4536')])
    b=rect(0,0,1920,1080,'url(#sky_r)')
    # Far bank, atmospheric silhouettes, uneven tree canopy.
    for i in range(30):
        x=i*70-80;y=r.randint(350,425)
        b+=el(x,y,r.randint(65,110),r.randint(25,55),'#8B9C86',0,'opacity=".50"')
    b+=p('M0,468 Q320,417 610,465 T1190,459 Q1530,420 1920,447 V650 H0Z','#65775C',0)
    for i in range(24):
        x=i*87-30;y=r.randint(478,535)
        b+=el(x,y,r.randint(48,85),r.randint(36,68),r.choice(['#526C4E','#627854','#75805A']),0)
    b+=p('M0,566 Q410,591 800,582 T1520,588 L1920,555 V682 H0Z','#827856',0)+rect(0,660,1920,420,'url(#water_r)')
    # Vary house silhouette, scale and depth. Plank walls and leaf roof strokes.
    for i,(x,y,w,h) in enumerate([(-90,560,250,140),(220,552,215,116),(540,583,285,152),(945,553,180,110),(1240,578,260,140),(1580,548,230,129)]):
        roof=y-h-70;col=r.choice(['#78664D','#8D7A55','#6D624E'])
        b+=p(f'M{x},{y-h} H{x+w} V{y+10} H{x}Z',col,4)
        for k in range(1,int(w/18)):
            xx=x+k*18;b+=ln(f'M{xx},{y-h} V{y+9}',c='#554E3D',w=1.7,e='opacity=".55"')
        b+=p(f'M{x-30},{y-h+4} Q{x+w*.5},{roof-8} {x+w+30},{y-h+5}Z','url(#roof_r)',5)
        for k in range(13):
            q=k/12; xx=x-17+q*(w+34)
            b+=ln(f'M{x+w*.5+(xx-(x+w*.5))*.20:.1f},{roof+r.randint(12,28)} L{xx:.1f},{y-h+2}',c='#A19A68',w=1.2,e='opacity=".40"')
        b+=rect(x+w*.20,y-85,42,86,'#3B4136')+rect(x+w*.65,y-83,42,36,'#536759','stroke="#423C30" stroke-width="4"')
        for xx in (x+18,x+w-18,x+w*.7): b+=ln(f'M{xx:.1f},{y} V{y+78}',c='#504635',w=9)
        if i%2==0:
            b+=p(f'M{x+12},{y+8} H{x+w-10} L{x+w+13},{y+39} H{x-10}Z','#A18B62',3)
    for i,(x,y,s) in enumerate([(60,560,1.12),(385,625,1.45),(830,568,.98),(1140,617,1.22),(1500,577,1.0),(1865,640,1.3)]):
        b+=dua(x,y,s,'#526F4D',-18 if i%2 else 22)
    b+=p('M0,632 Q330,612 670,656 T1380,640 Q1660,630 1920,612 L1920,686 Q1480,704 1050,686 T0,674Z','#A2936D',0)
    # Reed clusters and water reflections, not a geometric flat fill.
    for i in range(48):
        x=r.randint(0,1920); y=r.randint(635,675); h=r.randint(12,60)
        b+=ln(f'M{x},{y} q{r.randint(-10,10)},-{h//2} {r.randint(-22,22)},-{h}',c='#586746',w=r.randint(2,5),e='opacity=".76"')
    for i in range(88):
        x=r.randint(-40,1860);y=r.randint(693,1070);w=r.randint(20,160)
        b+=ln(f'M{x},{y} q{w/2:.1f},-{r.randint(0,6)} {w},0',c=r.choice(['#A4AB91','#718D86','#C3C4A0']),w=r.uniform(.8,2.4),e='opacity=".28"')
    return d,b
N['rach_sang']=rach_sang
def bep():
    r=random.Random(118);d=D+lg('bep_wall',[(0,'#514C39'),(.5,'#7A694A'),(1,'#463E30')])+lg('bep_floor',[(0,'#5B4E37'),(1,'#352F29')])+lg('bep_window',[(0,'#A9AB88'),(1,'#6F846F')])
    b=rect(0,0,1920,750,'url(#bep_wall)')+rect(0,750,1920,330,'url(#bep_floor)')
    for i in range(29):
        x=i*70;b+=ln(f'M{x},0 V750',c='#403C2B',w=4)
        b+=ln(f'M{x+8},52 V700',c='#91815C',w=2,e='opacity=".5"')
    for i in range(-4,13):b+=ln(f'M{960+i*110},750 L{960+i*275},1080',c='#302B22',w=3)
    for y in (830,950):b+=ln(f'M0,{y} H1920',c='#3B3428',w=4)
    b+=rect(1230,130,460,500,'#37352B','stroke="#211F1A" stroke-width="15"')+rect(1255,155,410,450,'url(#bep_window)')
    for x in (1390,1524):b+=ln(f'M{x},155 V605',c='#4C4832',w=9)
    b+=ln('M1255,380 H1665',c='#4C4832',w=9)
    b+=p('M0,160 L1920,160 L1920,215 L0,215Z','#4B3D2A',6)
    b+=rect(95,490,230,28,'#6D553B','stroke="#30271D" stroke-width="5"')
    for x,y in [(130,450),(205,454),(285,462)]:b+=el(x,y,31,42,'#786A4A',3)
    b+=rect(1090,665,740,27,'#69573A','stroke="#332D21" stroke-width="6"')
    b+=rect(1145,692,27,160,'#4E3F2B')+rect(1740,692,27,160,'#4E3F2B')
    for i in range(20): 
        x=r.randrange(50,1870);y=r.randrange(260,710)
        b+=ln(f'M{x},{y} l0,{r.randrange(15,70)}',c='#3D3529',w=1,e='opacity=".35"')
    return d,b
N['bep']=bep
