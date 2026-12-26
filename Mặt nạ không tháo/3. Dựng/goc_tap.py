"""Khung góc máy dùng chung cho cả tập."""
from dao_dien import *
from dao_dien import _ve
import math,random
import hinh as H,ron
from nen_tap import ban_tho,ngo,san_dat,bep_da
from dien import tan,troisuong,khoidong,laroi,luadong
from nhanvat import C as NV
CAU={}; TIENG={}
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>' if ls else m
def quang_(t,x,y,rx,ry,o=.3,c='#E8742A'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def den_(o): return f'<rect width="1920" height="1080" fill="#000" opacity="{o:.2f}"/>'
# phủ màu ký ức
KY=('<radialGradient id="g_ky" cx="50%" cy="50%" r="62%"><stop offset=".45" stop-color="#1A0E04" stop-opacity="0"/><stop offset="1" stop-color="#1A0E04" stop-opacity=".82"/></radialGradient>'
    '<rect width="1920" height="1080" fill="#C08A40" opacity=".15"/><rect width="1920" height="1080" fill="url(#g_ky)"/>')
def P(n,x,y,s=1.45,**k): return dict(n=n,x=x,y=y,s=s,**k)
def c_(z=1.02,x=960,y=540): return (z,x,y)
def CANH(bg,*ds,truoc=None,sau=None,c0=(1.02,960,540),c1=(1.1,960,540),loc=None,tren=None,rung=None,amb=None,ky=False):
    """nền + người (dict hoặc hàm(t,a,b)->dict) + lớp vẽ tay sau lưng (truoc) / trước mặt (sau)"""
    ls=loc or anh_sang(bg)
    def than(t,a,b):
        s=_ve(truoc,t,a,b) if truoc else ''
        for q in ds: s+=nguoi1(t,a,b,q(t,a,b) if callable(q) else q,ls)
        if sau: s+=_ve(sau,t,a,b)
        return s
    return goc(bg,than,c0,c1,tren=KY if ky else tren,rungm=rung,amb=amb)
def VE(bg,ve,c0=(1.02,960,540),c1=(1.12,960,540),loc=None,ky=False,rung=None,amb=None,tren=None):
    """đồ vật: ve(t,u) vẽ theo toạ độ toàn khung; u = giây từ đầu góc"""
    ls=anh_sang(bg) if loc is None else loc
    return goc(bg,lambda t,a,b:mau(ls,ve(t,t-a)),c0,c1,tren=KY if ky else tren,rungm=rung,amb=amb)
def CM(n,bieu='thuong',bg='nha_dao_mo',vai=None,c0=(1.02,960,540),c1=(1.11,960,520),s=None,x=960,y=None,liec=0,rot=0,loc=None,sau=None,truoc=None,ky=False,run=0,amb=None):
    """cận mặt liền cổ vai"""
    k=NV[n]['toc_kieu']
    if s is None: s=2.5 if k=='khan_do' else 2.75
    if y is None: y=655 if k=='khan_do' else 575
    return C(n,bieu=bieu,bg=bg,vai=vai,s=s,x=x,y=y,liec=liec,rot=rot,c0=c0,c1=c1,loc=loc,sau=sau,truoc=truoc,tren=KY if ky else None,run=run,amb=amb)
def MAT(bg='vach',x=960,y=520,s=1.45,c0=(1.02,960,540),c1=(1.14,960,540),sau=None,truoc=None,loc=None,ky=False,rung=None,**k):
    """cái mặt gỗ; k: mo, mat, liec, cuoi, com, toc, ruoi, da, uot, day, long_mi (số hoặc hàm của u)"""
    def ve(t,u):
        kk={a:(v(u) if callable(v) else v) for a,v in k.items()}
        m=_ve(truoc,t,u,0) if False else (truoc(t,u) if truoc else '')
        m+=quang_(t,x-520,y+300,520,420,.18)+H.mat_o(t,x,y,s,**kk)
        return m+(sau(t,u) if sau else '')
    return VE(bg,ve,c0,c1,loc=loc,ky=ky,rung=rung)
def rung_lac(u,m,k=8): return k*math.exp(-max(0,u-m)*6)*(u>m)*math.sin(u*55)
def cui(x,y,s=1.0,o=1.0):   # vài cọng nứa / lá che phía trước ống kính
    R=random.Random(int(x)); g=''.join(ln(f'M{x+R.randint(-160,160)},1100 Q{x+R.randint(-200,200)},{R.randint(400,700)} {x+R.randint(-260,260)},{R.randint(-20,260)}',c='#0E1610',w=R.randint(14,30)) for _ in range(6))
    g+=''.join(p(f'M{(a:=x+R.randint(-270,260))},{(b:=R.randint(120,900))} q-60,6 -100,52 q58,4 100,-52Z','#15240F',3) for _ in range(20))
    return f'<g opacity="{o}">{g}</g>'
def nguoi_nam(t,n,x,y,s=1.0,bieu='nham',chan_=True,flip=False,dap=1.0,vai=None,ao=None,**k):
    """người nằm ngang đắp chăn; (x,y) = chỗ đầu gối lên"""
    c=NV[n]; d=-1 if flip else 1
    g=el(x+d*200*s,y+86*s,430*s,44*s,'#000',0,'opacity=".4"')
    g+=p(f'M{x-d*40*s},{y+30*s} q{d*40*s},{-30*s} {d*110*s},{-22*s} L{x+d*300*s},{y+2*s} L{x+d*300*s},{y+84*s} L{x-d*40*s},{y+84*s}Z',c['ao'],8)
    g+=el(x,y+44*s,92*s,34*s,'#5A4A3A',7)
    g+=f'<g transform="translate({x},{y}) rotate({-d*24}) scale({s*.95})">{ron.mat_nguoi(n,bieu=bieu,mo_mieng=min(1,1.6*am(vai,t)) if vai else 0,chop=0,**k)}</g>'
    if dap>0: g+=f'<g opacity="{min(1,dap)}">'+p(f'M{x+d*76*s},{y+(6+2.5*math.sin(t*1.4))*s} C{x+d*220*s},{y-52*s} {x+d*420*s},{y-30*s} {x+d*640*s},{y+40*s} L{x+d*650*s},{y+96*s} L{x+d*60*s},{y+92*s}Z',ao or '#3A2430',9)+ln(f'M{x+d*96*s},{y+30*s} Q{x+d*340*s},{y+6*s} {x+d*620*s},{y+62*s}',c='#8E2430',w=12)+'</g>'
    return g
def tay2(t,x,y,s=1.0,da='#E6C4A8',ao='#1C1F38',nam=.3,go=0.0,cach=150,goc_=14,run=0):
    """hai bàn tay úp xuống / đỡ nhau, cổ tay ở hai bên (x,y)"""
    r=run*math.sin(t*37)
    return H.tay(x-cach+r,y,s,goc_,da=da,ao=ao,nam=nam,go=go)+H.tay(x+cach-r,y,s,-goc_,da=da,ao=ao,nam=nam,go=go,flip=True)
