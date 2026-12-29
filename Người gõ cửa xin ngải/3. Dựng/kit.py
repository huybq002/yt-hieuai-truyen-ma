"""Đồ nghề viết góc máy của tập 8. K[số cảnh] = [góc máy, ('cụm chữ', góc máy), …]."""
import math,random
from dao_dien import *
from dao_dien import _ve
from canh_cau import quang_,toi_,den_
import hinh as H,ron,vat as V_
from vat import g as G
K_={}; LS=['dem']
def huong(a): return (math.cos(math.radians(a)),math.sin(math.radians(a)))   # hướng ống tay theo góc
def _ap(ls,t,u): return ''.join(x(t,u) if callable(x) else x for x in ls if x)

def B(bg,*lop,z=(1.02,1.11),at=(960,540),to=None,amb=None,rung=None,loc=None):
    ls=loc or anh_sang(bg)
    def than(t,a,b):
        LS[0]=ls; return _ap(lop,t,t-a)
    return goc(bg,than,(z[0],*at),(z[1],*(to or at)),amb=amb,rungm=rung)

def F(ls,*lop):   # nhuộm một nhóm lớp theo nguồn sáng
    return lambda t,u:f'<g filter="url(#f_{ls})">'+_ap(lop,t,u)+'</g>'
def N(n,x,y=1010,s=1.5,bieu='thuong',vai=None,di=None,dur=3.0,o=1,run=0,xoay=0,ls=None,bong=True,**kw):
    """người toàn thân, chân ở (x,y). tt, tp, voi_trai, voi_phai, nghieng, flip, dang='quy', liec, fx, fy"""
    def f(t,u):
        k=dict(kw); X=x+run*math.sin(t*41); Y=y; ng_=k.pop('nghieng',0)+1.2*math.sin(t*1.7+x*.01)
        if di:
            v=kep(u/dur); X=di[0]+(di[1]-di[0])*v; Y=y-abs(math.sin(t*5.6))*9*s*(v<1)
            if v<1:
                q=math.sin(t*5.6)*16; k['tt']=(k.get('tt',(16,-10))[0]+q,-10); k['tp']=(k.get('tp',(-16,10))[0]+q,10)
        m=ron.nguoi(n,X,Y,s,nghieng=ng_,mo_mieng=min(1,1.7*am(vai,t)) if vai else None,chop=chop(t,int(abs(x))%50+7),bieu=bieu,**k)
        if xoay: m=f'<g transform="rotate({xoay} {X} {Y})">{m}</g>'
        sh=el(X,Y+4,78*s,14*s,'#000',0,'opacity=".34"') if bong and not xoay else ''
        return sh+f'<g filter="url(#f_{ls or LS[0]})" opacity="{o}">{m}</g>'
    return f
def M(n,bieu='thuong',vai=None,x=960,y=440,s=3.2,liec=0.0,rot=0,ls=None,run=0,lech=0,than=True,nhai=0,o=1,xanh=0.0,chop_=True):
    """đầu–vai cận (liền cổ, vai)"""
    def f(t,u):
        mo=min(1,1.7*am(vai,t)) if vai else (nhai*abs(math.sin(t*6)) if nhai else None)
        head=V_.mat_nhai(n,bieu=bieu,mo=mo,t=t,liec=liec+2.2*math.sin(t*1.9),chop=chop(t,len(n)*13+int(x)%17) if chop_ else 0,xanh=xanh) if xanh else ron.mat_nguoi(n,bieu=bieu,mo_mieng=mo,liec=liec+(2.2*math.sin(t*1.9) if chop_ else 0),chop=chop(t,len(n)*13+int(x)%17) if chop_ else 0,lech=lech)
        dx=run*math.sin(t*47); dy=run*math.cos(t*39)+3*tho(t)
        m=(vai_ao(n,x,y,s) if than else '')+f'<g transform="translate({x+dx:.1f},{y+dy:.1f}) scale({s},{s*1.08:.3f}) rotate({rot+1.2*nhieu(t,.3,len(n))+(2.5*am(vai,t) if vai else 0):.2f})">{head}</g>'
        return f'<g filter="url(#f_{ls or LS[0]})" opacity="{o}">{m}</g>'
    return f
def O(fn,x=960,y=540,s=1.0,r=0,ls=None,o=1,di=None,dur=3.0,run=0,loc=True):
    """đồ vật: fn(t,u)->svg vẽ quanh gốc; di=(x0,y0,x1,y1) trượt trong dur giây"""
    def f(t,u):
        X,Y=x,y
        if di:
            v=em(u/dur); X=di[0]+(di[2]-di[0])*v; Y=di[1]+(di[3]-di[1])*v
        X+=run*math.sin(t*43); Y+=run*math.cos(t*37)
        m=f'<g transform="translate({X:.1f},{Y:.1f}) rotate({r}) scale({s})" opacity="{o}">{fn(t,u)}</g>'
        return f'<g filter="url(#f_{ls or LS[0]})">{m}</g>' if loc and (ls or LS[0]) else m
    return f
def I(fn,*a,x=960,y=540,s=1.0,r=0,ls=None,o=1,di=None,dur=3.0,run=0,loc=True,**k):
    """đồ vật đứng yên: I(V_.oi_nua,x=..)"""
    return O(lambda t,u:fn(*a,**k),x,y,s,r,ls,o,di,dur,run,loc)
def Q(x,y,rx=600,ry=420,o=.24,c='#E8742A'): return lambda t,u:quang_(t,x,y,rx,ry,o,c)
def toi(o,c='#020103'): return toi_(o,c)
def mo_(u0,u1,o=1,c='#020103'): return lambda t,u:toi_(o*kep((u-u0)/max(.01,u1-u0)),c)      # tối dần
def den(x,y,sc=1.0,tat=1.0): return lambda t,u:den_(t,x,y,sc,tat)
def mua_(o=.3,n=120): return lambda t,u:mua(t,o,n)
def suong(y=930,o=.14): return lambda t,u:suong_(t,y,o)
def sam_(moc=(.3,.55),o=.55): return lambda t,u:H.chop_trang(u,moc,o)
def TH(x,y,sc=1.0,quay=0.0,di=None,dur=3.0,lat=False,vien='#9CC4E0',q1=None):
    def f(t,u):
        X=x
        if di: X=di[0]+(di[1]-di[0])*kep(u/dur)
        q=quay if q1 is None else quay+(q1-quay)*em(u/dur)
        m=H.thu_bon_chan(t,X,y-abs(math.sin(t*5))*10*sc*(1 if di and u<dur else 0),sc,q,vien)
        return f'<g transform="translate({2*X},0) scale(-1,1)">{m}</g>' if lat else m
    return f
def bong(*lop,o=.8,x=0,y=0,s=1.0,mo=True):   # bóng đen trên vách
    return lambda t,u:(f'<g transform="translate({x},{y}) scale({s})" opacity="{o}"><g filter="url(#f_bong)">'+(f'<g filter="url(#r_mo3)">' if mo else '<g>')+_ap(lop,t,u)+'</g></g></g>')
def ky_uc(*lop):
    return lambda t,u:(f'<g filter="url(#f_am)">'+_ap(lop,t,u)+'</g>'+toi_(.1,'#6A4410')
        +'<rect x="0" y="0" width="1920" height="1080" fill="none" stroke="#F4E2B0" stroke-width="100" opacity=".2" filter="url(#r_mo30)"/>')
def mo_mong(*lop):   # giấc mơ: viền xanh mờ
    return lambda t,u:(_ap(lop,t,u)+'<rect x="0" y="0" width="1920" height="1080" fill="none" stroke="#8AB0E0" stroke-width="140" opacity=".3" filter="url(#r_mo30)"/>')
def mat_(c='#8CFFB8',x=960,y=420,d=90,r=14,o=1.0,nghieng=0.0,chop_=()):
    """hai đốm mắt trong bóng tối"""
    def f(t,u):
        k=1
        for m in chop_:
            if m<=u<m+.16: k=.08
        a=nghieng*em(u/1.6)
        s=''.join(f'<ellipse cx="{sx*d}" cy="0" rx="{r*2.6}" ry="{r*1.8*k:.1f}" fill="{c}" opacity="{.35*o}" filter="url(#r_mo9)"/><ellipse cx="{sx*d}" cy="0" rx="{r}" ry="{r*.8*k:.1f}" fill="#E8FFF0" opacity="{o}"/>' for sx in(-1,1))
        return f'<g transform="translate({x},{y+2*math.sin(t*2)}) rotate({a:.1f})">{s}</g>'
    return f
def chu_(x,y,s,c='#E8DCC0',co=60,o=1): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="{co}" font-weight="700" fill="{c}" opacity="{o}">{s}</text>'
def tay(S,E,W,n='dac',k=4.0): return lambda t,u:f'<g filter="url(#f_{LS[0]})">'+H.canh_tay(S,E,W,NV[n]['da'],NV[n]['ao'],k)+'</g>'
def om(x,y,sc,lat=False,xoay=0,n='sang',di=None,dur=2.0,run=0):
    def f(t,u):
        X,Y=x,y
        if di:
            v=em(u/dur); X=di[0]+(di[2]-di[0])*v; Y=di[1]+(di[3]-di[1])*v
        return f'<g filter="url(#f_{LS[0]})">'+H.ban_om(X+run*math.sin(t*41),Y,sc,NV[n]['da'],lat=lat,xoay=xoay)+'</g>'
    return f
def luot(y=900):   # nước chảy
    return lambda t,u:''.join(ln(f'M{(i*173+t*260)%2100-100:.0f},{y+(i*47)%180} q45,-12 96,0',c='#D8E8D8',w=5,e='opacity=".55"') for i in range(34))
def khoi_(x,y,s=1.0,c='#C8C4BC',n=4,o=.5,nguoc=False): return lambda t,u:V_.khoi(t,x,y,s,c,n,o,nguoc)
def roi(x0,y0,y1,fn,v=.7,s=1.0):    # một vật rơi xuống
    return lambda t,u:f'<g transform="translate({x0},{y0+(y1-y0)*min(1,(u/v))**2:.0f}) scale({s})">{fn(t,u)}</g>'
def giot(x,y0,y1,T=1.4,pha=0.0,s=1.0):
    def f(t,u):
        k=((u+pha)%T)/T
        if k<.65: Y=y0+(y1-y0)*(k/.65)**2; return f'<path d="M{x},{Y-22*s:.0f} q{-12*s},{20*s} 0,{30*s} q{12*s},{-10*s} 0,{-30*s}Z" fill="#BFD8E8" opacity=".95"/>'
        r=(k-.65)/.35; return f'<ellipse cx="{x}" cy="{y1}" rx="{14+70*r:.0f}" ry="{4+16*r:.0f}" fill="none" stroke="#BFD8E8" stroke-width="{5*(1-r)+1:.1f}" opacity="{1-r:.2f}"/>'
    return f
