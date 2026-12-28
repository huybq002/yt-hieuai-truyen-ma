"""Khuôn ghép góc máy: mỗi góc = nền + các lớp vẽ (lớp là chuỗi svg hoặc hàm (t,u) -> svg; u = giây từ đầu góc)."""
import math
from dao_dien import *
from dao_dien import _ve
import hinh as H,ron,do_vat as D
from do_vat import G,quang,phu_,bong
from nen_tap import cau

def B(bg,*lop_,z=(1.02,1.12),at=(960,540),to=None,amb=None,rung=None,loc=None):
    def than(t,a,b):
        u=t-a
        s=''.join(x(t,u) if callable(x) else x for x in lop_)
        return s
    to=to or at
    return goc(bg,than,(z[0],*at),(z[1],*to),amb=amb,rungm=rung)
def F(ls,*lop_):   # lớp được nhuộm theo nguồn sáng
    return lambda t,u:f'<g filter="url(#f_{ls})">'+''.join(x(t,u) if callable(x) else x for x in lop_)+'</g>'
def ng(n,x,y,s=1.2,ls='lua',vai=None,di=None,dur=3.0,o=1,run=0,**kw):
    """người toàn thân (chân ở x,y). bieu, tt, tp, voi_trai, voi_phai, nghieng, flip, dang như ron.nguoi"""
    def f(t,u):
        k=dict(kw); X=x+run*math.sin(t*41); Y=y; ng_=k.pop('nghieng',0)+1.2*math.sin(t*1.7+x*.01)
        if di:
            v=kep(u/dur); X=di[0]+(di[1]-di[0])*v; Y=y-abs(math.sin(t*5.6))*9*s*(v<1)
        k.setdefault('bieu','thuong')
        m=ron.nguoi(n,X,Y,s,nghieng=ng_,mo_mieng=min(1,1.7*am(vai,t)) if vai else None,chop=chop(t,int(abs(x))%50+7),**k)
        return bong(X,Y+4,78*s)+f'<g filter="url(#f_{ls})" opacity="{o}">{m}</g>'
    return f
def mt(n,x,y,s,bieu='so',vai=None,liec=0,rot=0,ls='lua',run=0,lech=0,than_=True):
    """đầu–vai cận của người (liền cổ, vai)"""
    def f(t,u):
        head=ron.mat_nguoi(n,bieu=bieu,mo_mieng=min(1,1.7*am(vai,t)) if vai else None,liec=liec+2.2*math.sin(t*1.9),chop=chop(t,len(n)*13+int(x)%17),lech=lech)
        dx=run*math.sin(t*47); dy=run*math.cos(t*39)+3*tho(t)
        m=(vai_ao(n,x,y,s) if than_ else '')+f'<g transform="translate({x+dx:.1f},{y+dy:.1f}) scale({s},{s*1.08:.3f}) rotate({rot+1.2*nhieu(t,.3,len(n))+(2.5*am(vai,t) if vai else 0):.2f})">{head}</g>'
        return f'<g filter="url(#f_{ls})">{m}</g>'
    return f
def xac(x,y,sc=1.0,vai=None,mo=.15,**k):
    """cái xác đứng (chân ở x,y); vai: miệng theo giọng"""
    return lambda t,u:D.ba_dung(x+1.5*math.sin(t*1.3),y,sc,mo=min(1,mo+1.4*am(vai,t)) if vai else mo,**k)
def xng(x,y,sc=1.0,vai=None,mo=.15,**k): return lambda t,u:D.ba_ngoi(x,y,sc,mo=min(1,mo+1.4*am(vai,t)) if vai else mo,**k)
def mx(x,y,sc,vai=None,mo=.2,xac_=True,xoay=0.0,liec=0.0,rung=0.0,than_=True,xoa=True,khan=False,fx=0.0,mat_mo=False,miem=False,nhai=False,nghieng=0.0):
    """cận mặt bà (xac_=False: bà còn sống)"""
    def f(t,u):
        m=min(1,mo+1.4*am(vai,t)) if vai else mo
        if nhai: m=.08+.16*abs(math.sin(t*5.2))
        X=x+rung*math.sin(t*67); Y=y+4*math.sin(t*1.2)
        s=D.mat_xam(X,Y,sc,mo=m,liec=liec,xac=xac_,xoay=xoay+nghieng*em(u/1.4)+1.2*nhieu(t,.4,3),xoa=xoa,than_=than_,fx=fx,mat_mo=mat_mo,miem=miem)
        if khan: s+=G(X,Y,sc,D.khan_qua(),r=xoay)
        return s
    return f
def L(fn,*a,**k):   # đạo cụ đứng yên
    s=fn(*a,**k); return lambda t,u:s
def den(x,y,sc=1.0,tat=1.0,mau='#FF9A32'): return lambda t,u:H.den(t,x,y,sc,tat=tat,mau=mau)
def Q(x,y,rx=600,ry=420,o=.24,c='#E8742A'): return lambda t,u:quang(x,y,rx,ry,c,o*(.85+.3*nhieu(t,4,7)))
def toi(o,c='#020103'): return phu_(c,o)
def mua_(o=.3,n=120): return lambda t,u:mua(t,o,n)
def sam_(moc=(.3,.55),o=.55): return lambda t,u:H.chop_trang(u,moc,o)
def cu(x,y,s): return ng('cu',x,y,s,bieu='thuong')
def ky_uc(*lop_):   # chuyện nhớ lại: ngả vàng, viền mờ
    return lambda t,u:(f'<g filter="url(#f_am)">'+''.join(x(t,u) if callable(x) else x for x in lop_)+'</g>'+phu_('#6A4410',.12)
        +'<rect x="0" y="0" width="1920" height="1080" fill="none" stroke="#F4E2B0" stroke-width="90" opacity=".16" filter="url(#r_mo30)"/>')
def tay(S,E,W,da='#D9A67E',ao='#4C3B2C',k=4.0): return L(H.canh_tay,S,E,W,da,ao,k)
def om(x,y,sc,lat=False,xoay=0,da='#D9A67E',**k): return L(H.ban_om,x,y,sc,da,lat=lat,xoay=xoay,**k)
def txam(S,E,W,k=4.0): return tay(S,E,W,'#A2A89A','#CBC7BA',k)
def chu_(x,y,s,c='#E8DCC0',co=60,o=1): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="{co}" font-weight="700" fill="{c}" opacity="{o}">{s}</text>'
