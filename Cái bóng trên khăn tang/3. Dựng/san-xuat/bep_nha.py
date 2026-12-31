"""Đoạn 03: bếp, gia đình và lời hứa qua hai chiếc bóng."""
import math
from canh import p,ln,el,rect
from dien import em,tho
from hoi_tuong import nguoi
from canh_cau import goc,G,lamp
def noi(t,a,b,smoke=True,quiet=False):
    u=em((t-a)/max(.1,b-a));x=960;y=770
    q=p('M760,840 L780,720 L1120,720 L1160,840Z','#826147',6)+el(960,723,172,34,'#493E31',5)
    q+=p('M850,818v-47q110,-83 220,0v47Z','#271E1A',3)
    q+=ln('M854,803 L1060,783 M873,781 L1055,813',c='#9D7850',w=18)
    for i in range(3):
        h=(36 if quiet else 58)+8*math.sin(t*7+i);xx=910+i*50
        q+=p(f'M{xx-20},798 Q{xx-36},{798-h*.8} {xx},{798-h} Q{xx+32},{798-h*.4} {xx+25},798Z','#D88C43',2)
    q+=p('M821,650 L848,730 Q960,768 1072,730 L1099,650Z','#50483D',6)+el(960,649,140,35,'#AA9470',5)+el(960,630,112,23,'#716451',5)+rect(937,605,46,24,'#554837','stroke="#342D27" stroke-width="4"')
    if smoke:
        for i in range(5):
            v=(t*.35+i*.2)%1; q+=el(960+math.sin(v*5+i)*((30+65*v)),595-v*210,34+24*v,12+17*v,'#B9AE8B',0,f'opacity="{.21*(1-v):.2f}"')
    return q
def burnt(t,a,b):
    return nguoi('lanh',682,875,1.38,t,liec=5,bieu='buon')+noi(t,a,b)
def mom(t,a,b):
    u=em((t-a)/max(.1,b-a)); return burnt(t,a,b)+nguoi('mabay',1550-245*u,880,1.25,t,liec=-5,bieu='buon')
def defend(t,a,b,role='HANH'):
    return nguoi('lanh',575,879,1.19,t,liec=5)+nguoi('hanh',1140,878,1.35,t,role,liec=5,voi_trai=(1020,700))+nguoi('mabay',1520,882,1.16,t,liec=-5)+noi(t,a,b)
def teach(t,a,b,role=None):
    return nguoi('lanh',640,870,1.32,t,liec=5)+nguoi('hanh',1250,871,1.42,t,role,liec=-6,voi_trai=(1070,675))+noi(t,a,b,False,True)
def cheer(t,a,b):
    return nguoi('hanh',685,875,1.40,t,liec=5)+nguoi('lanh',1220,875,1.30,t,liec=-5)
def father(t,a,b,role=None):
    q=rect(1330,750,270,35,'#7C6444','stroke="#372E25" stroke-width="5"')+rect(1375,785,25,115,'#4F402D')+rect(1530,785,25,115,'#4F402D')
    q+=nguoi('tiabay',1440,840,1.18,t,role,dang='quy',liec=-3,bieu='buon')+lamp(t,1120,825,.93)
    q+=ln('M1120,733 l-10,12 15,14 -8,12',c='#382F29',w=3)
    return q
def cracked(t,a,b):
    q=lamp(t,960,840,3.0)
    q+=ln('M955,565 l-13,29 25,31 -18,30',c='#342820',w=5)
    return q
def shadows(t,a,b,role=None):
    u=em((t-a)/max(.1,b-a)); q=''
    for x,y,z in [(465,285,1.40),(1065,375,1.12)]:
        q+=G(el(0,-23,60,73,'#241F1B',0)+p('M-65,35 Q-112,63 -125,280 H125 Q112,63 65,35Z','#241F1B',0),f'translate({x},{y}) scale({z})')
    q+=nguoi('hanh',680,880,1.36,t,role,liec=5,voi_phai=(865,651))+nguoi('lanh',1220,880,1.25,t,liec=-5)+lamp(t,875,740,.75)
    return q
def canh(M):
    names=['Hồi mới về','Má Bảy','Con để lửa','Chị nhận','Đừng để lửa','Tôi bật cười','Tía chồng','Có cái đèn','Còn sáng','Hai đứa','Chị Hai nhấc','Một cái cao','Đi đâu']
    f=[burnt,mom,defend,teach,lambda t,a,b:teach(t,a,b,'HANH'),cheer,father,cracked,lambda t,a,b:father(t,a,b,'TIA'),lambda t,a,b:father(t,a,b,'TIA'),shadows,shadows,lambda t,a,b:shadows(t,a,b,'HANH')]
    shots=[]
    for i,(n,fn) in enumerate(zip(names,f)):
        a=0 if i==0 else M.cau(n)
        c=(1,960,540) if i not in (4,7,8,11) else (1.15,1090 if i in (7,8) else 950,650)
        d=(c[0]+.07,c[1],c[2])
        shots.append((a,goc(fn,c,d,bg='bep'),'trong_nha','am'))
    out=[]
    for i,row in enumerate(shots):
        out.append(row); b=shots[i+1][0] if i+1<len(shots) else M.tong
        if b-row[0]>5.6:out.append(((b+row[0])/2,goc(f[i],(1.16,960,560),(1.23,960,560),bg='bep'),'trong_nha','am'))
    return out
def tieng(M):return [('sot',M.cau('Chị nhận')+.35,.045,-.25),('buoc',M.cau('Má Bảy')+.2,.06,.2),('cloth_cc0',M.cau('Chị Hai nhấc')+.3,.035,-.3),('go',M.cau('Một cái cao')+.4,.05,.1)]
def ma(M):return []
