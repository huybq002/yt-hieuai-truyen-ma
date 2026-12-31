"""Đạo diễn đoạn 02 (cảnh 004–005): tình chị em trước biến cố.
Mốc từ lời thật; chưa có đủ giọng đoạn 02, không tạo video giả.
"""
from pathlib import Path
import sys,math
sys.path.append(str(Path(__file__).resolve().parent.parent))
from canh_cau import goc,G
from canh import p,ln,el,rect,xuong
from dien import em,nhieu,tho,chop,am
import ron
from mo_dau import rach

def nguoi(n,x,y,z,t,role=None,**args):
    args.setdefault('bieu','thuong');args.setdefault('tang',False)
    args.setdefault('chop',chop(t,7 if n=='hanh' else 3))
    args.setdefault('mo_mieng',am(role,t)*.75 if role else 0)
    return ron.nguoi(n,x,y+1.6*tho(t,3),z,**args)
def dock():
    s=p('M0,735 L1180,704 L1920,805 V1080 H0Z','#887451',5)
    for i in range(-200,2100,170):s+=ln(f'M{i},730 L{i+290},1080',c='#443C31',w=4)
    for y in (809,912,1018):s+=ln(f'M0,{y} H1920',c='#584B36',w=5)
    return s
def bank(t,a,b):
    u=em((t-a)/max(.1,b-a))
    s=rach(t,a,b)
    # Riverbank soil sheds small clumps, no implied catastrophe.
    s+=p('M0,615 Q340,620 465,687 L437,724 L480,753 L370,805 L0,860Z','#7C6641',5)
    s+=p('M0,615 Q280,603 465,687 L420,696 Q250,662 0,670Z','#77804D',3)
    for i in range(8):
        v=(u+i*.13)%1;x=380+i*12+34*v;y=710+v*125
        s+=el(x,y,9*(1-v)+2,5*(1-v)+1,'#6B5E46',1,f'opacity="{1-v:.2f}"')
    return s
def couple(t,a,b):
    return dock()+nguoi('thanh4',1120,875,1.30,t,liec=-5)+nguoi('lanh',760,880,1.20,t,liec=5)
def sisters(t,a,b):
    return dock()+nguoi('hanh',680,871,1.36,t,liec=5)+nguoi('lanh',1210,871,1.23,t,liec=-5)
def shoe(x,y,s=1,broken=True):
    st=p('M-70,5 Q-85,-20 -48,-88 Q-25,-122 3,-112 Q40,-93 59,-34 Q70,2 46,24 Q10,48 -34,34Z','#A47C4F',5)
    st+=ln('M-50,-57 Q0,-75 42,-49',c='#4B3D2F',w=11)
    if broken:st+=ln('M0,-69 L6,-55 M12,-49 l10,18',c='#C4A362',w=4)
    return G(st,f'translate({x},{y}) scale({s})')
def repair(t,a,b,role=None,close=False):
    u=em((t-a)/max(.1,b-a));s=dock()
    # Kneeling woman; both hands and forearms stay attached to shoulders.
    s+=nguoi('hanh',740,868,1.52,t,role if role=='HANH' else None,dang='quy',liec=5,voi_trai=(874,721),voi_phai=(900,740))
    s+=nguoi('lanh',1250,870,1.35,t,role if role=='LANH' else None,dang='quy',liec=-5,voi_trai=(1000,744))
    s+=shoe(928,775,1.05,broken=u<.70)
    s+=ln(f'M875,725 Q{894+15*u:.0f},690 930,744',c='#C9B071',w=4)
    return s
def bucket(x,y,z):
    return G(p('M-52,0 L-41,85 Q0,99 41,85 L52,0Z','#87704D',6)+el(0,0,52,16,'#4B625D',5)+ln('M-48,0 Q0,-80 48,0',c='#55473D',w=7)+ln('M-36,43 H36',c='#A6A082',w=4),f'translate({x},{y}) scale({z})')
def carry(t,a,b):
    u=em((t-a)/max(.1,b-a));x=760+320*u;y=860
    s=dock()+nguoi('hanh',x,y,1.31,t,liec=4,voi_trai=(x-83,632))
    s+=ln(f'M{x-350},616 Q{x},589 {x+350},616',c='#9E8153',w=13)
    for dx in (-302,302):
        bx=x+dx;by=765+6*math.sin(t*3+dx)
        s+=ln(f'M{bx},614 L{bx},{by-18}',c='#705A3C',w=4)+bucket(bx,by,.92)
    return s
def boat(t,a,b):
    u=em((t-a)/max(.1,b-a));x=520+620*u;y=815+4*math.sin(t*2)
    people=nguoi('hanh',-72,4,.53,t,liec=4,dang='quy',voi_trai=(-42,-120))+nguoi('lanh',83,5,.51,t,liec=-6,dang='quy')
    # Real paddle moves with Hạnh's hand; hull overlays legs.
    people+=ln(f'M-42,-120 L{120+18*math.sin(t*2):.1f},64',c='#866647',w=8)
    return xuong(x,y,1.5,people)
def bananas(t,a,b):
    u=em((t-a)/max(.1,b-a));s=dock()
    s+=nguoi('hanh',740,870,1.46,t,liec=5,voi_phai=(965,645))+nguoi('lanh',1240,870,1.34,t,liec=-5,voi_trai=(1030,690))
    s+=p('M910,700 L926,814 Q1010,845 1094,814 L1110,700Z','#A68B55',5)+ln('M927,700 Q1012,566 1093,700',c='#7A5B36',w=8)
    for k in range(6):
        x=965+12*k;y=655+34*u
        s+=p(f'M{x},{y} q-15,55 20,73 q25,6 38,-18 q-32,11 -42,-49Z','#CFB955',3)
    return s
def canh(M):
    a=M.cau('Nước sông');b=M.cau('Bờ đất');c=M.cau('Tôi mới về');d=M.cau('Còn chị Hai')
    e=M.cau('Đưa đây');f=M.cau('Chị làm cái');g=M.cau('Chị cười');h=M.cau('Rồi chị xắn')
    i=M.cau('Có chị');j=M.cau('Chị biết tôi');k=M.cau('Mỗi lần về');l=M.cau('Chị không kể')
    def sh(t,fn,cam=(1,960,540),cam2=(1.09,960,540)):return (t,goc(fn,cam,cam2,bg='rach_sang'),'ngay_nuoc','am')
    return [sh(0,rach),sh(b,bank,(1.13,560,680),(1.2,600,700)),sh(c,couple),sh(d,sisters),sh(e,lambda t,a,b:repair(t,a,b,'HANH')),sh(f,lambda t,a,b:repair(t,a,b,'LANH')),sh(g,repair,(1.15,950,700),(1.25,940,700)),sh(h,carry),sh(i,sisters),sh(j,boat),sh(k,bananas),sh(l,sisters,(1.24,965,550),(1.3,965,550))]
def tieng(M):
    return [('cheo',.3,.045,-.2),('cloth_cc0',M.cau('Chị cười')+.2,.05,.1),('buoc',M.cau('Rồi chị xắn')+.35,.055,.25),('cheo',M.cau('Chị biết tôi')+.5,.045,-.3)]
def ma(M):return []
