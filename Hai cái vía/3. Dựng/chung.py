"""Lệnh tắt dùng chung cho canh_2, canh_3, canh_4."""
from dao_dien import *
from dao_dien import _mieng,_ve
import hinh_tap as H,hinh_ron as R,hinh_via as VI,do_vat as D,ron
from do_vat import g,xung,_ong
from nen_tap import mang,tre
def VR(bg,ve,**k): k.setdefault('loc',''); k.setdefault('c0',(1.02,960,540)); k.setdefault('c1',(1.1,960,540)); return V(bg,ve,**k)
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
def ho(x,y,rx=420,ry=300,o=.34,c='#E8742A'): return lambda t,a,b:ho_(t,x,y,rx,ry,o,c)
def ho_(t,x,y,rx=420,ry=300,o=.34,c='#E8742A'): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def N_(n,x,y,s=1.2,**k): return dict(n=n,x=x,y=y,s=s,**k)
def ve_ng(n,x,y,s,t,ls='dem',**k):
    k.setdefault('bieu','thuong'); return mau(ls,ron.nguoi(n,x,y,s,chop=chop(t,int(abs(x))%50+7),**k)) if ls else ron.nguoi(n,x,y,s,**k)
def lung(n,x,y,s,di=0,ls='dem',**k): return lambda t,a,b:lung_(t,n,x,y,s,di,ls,**k)
def lung_(t,n,x,y,s,di=0,ls='dem',**k):
    m=R.dung_lung(n,x,y,s,t,di=di,**k)
    if NV[n].get('com'): m+=VI.vay_uot(x,y,s,NV[n]['quan'])
    return mau(ls,m)
def chong(*fs): return lambda t,a,b:''.join(f(t,a,b) if callable(f) else f for f in fs)
def u_(t,a,b): return kep((t-a)/max(.1,b-a))
# bàn chân nhìn từ sau, bước lên thang
def bchan(x,y,s,da='#E8C4A2',uot=False,t=0,bun=False):
    m=p('M-30,-330 C-40,-220 -22,-120 -22,-60 C-30,-30 -34,-6 -26,8 Q0,20 26,8 C34,-6 30,-30 22,-60 C22,-120 40,-220 30,-330Z',da,8)+ln('M-14,-52 Q0,-40 14,-52',c='#A8765A',w=5)
    if bun: m+=ron._mo('M-24,-70 q24,-20 46,0 l6,70 q-28,16 -54,0Z','#4A3420',.6,3)
    if uot: m+=ln('M-12,-250 q-6,60 2,110 M12,-200 q6,50 0,120',c='#CFEAF2',w=5,e='opacity=".7"')
    return g(x,y,s,0,el(0,10,60,12,'#000',0,'opacity=".35"')+m)
def buoc_thang(t,a,b,i0,i1,da='#E8C4A2',quan='#14151F',uot=False,vay=True,ls='som'):
    """hai bàn chân leo từ bậc i0 lên bậc i1 (số bậc đếm từ trên, 8 = dưới cùng)"""
    u=u_(t,a,b)*(i0-i1); k=min(int(u),i0-i1-1); f=em((u-k)*1.5)
    cu,moi_=(k-1 if k else 0),k+1          # chân sau đang nhấc: từ bậc k-1 lên k+1; chân trụ ở bậc k
    A,B=(i0-(cu+(moi_-cu)*f),i0-k) if k%2==0 else (i0-k,i0-(cu+(moi_-cu)*f))
    ya,yb=D.bac_y(max(0,A))+14,D.bac_y(max(0,B))+14; s=1.0+.14*max(A,B)/2
    m=(bchan(880,ya,s,da,uot)+bchan(1040,yb,s,da,uot))
    hem=min(ya,yb)-190*s
    m+=p(f'M{800-30*s:.0f},{hem-900:.0f} L{1120+30*s:.0f},{hem-900:.0f} L{1130+20*s:.0f},{hem:.0f} Q960,{hem+40:.0f} {790-20*s:.0f},{hem:.0f}Z',quan,10)+(ln(f'M{796-20*s:.0f},{hem-24:.0f} Q960,{hem+14:.0f} {1124+20*s:.0f},{hem-24:.0f}',c='#6A2A34',w=13) if vay else ln(f'M960,{hem-880:.0f} L960,{hem+16:.0f}',c=K,w=16))
    return mau(ls,m)
def ngoi_se(t,x,y,s,n='me',dut=False,chi=True,nghieng=0,ls='am',**k):
    """mẹ ngồi se chỉ (quỳ gối), sợi chỉ giữa hai tay"""
    k.setdefault('bieu','thuong')
    m=ron.nguoi(n,x,y,s,dang='quy',tt=(34,-70),tp=(-34,70),nghieng=nghieng+1.4*math.sin(t*1.3),**k)
    if chi:
        if dut: m+=ln(f'M{x-58*s},{y-150*s} q{10*s},{60*s} {-8*s},{100*s} M{x+58*s},{y-150*s} q{-14*s},{50*s} {6*s},{90*s}',c='#14101A',w=6)
        else: m+=ln(f'M{x-58*s},{y-150*s} Q{x},{y-(136+6*math.sin(t*5))*s:.0f} {x+58*s},{y-150*s}',c='#14101A',w=6)
    return mau(ls,m)
def ngoi_t(n,x,y,s=1.2,**k): return N_(n,x,y,s,dang='quy',**k)
def dong(ds,x0,x1,y,s,buoc=0,**k):
    """một hàng người"""
    r=random.Random(len(ds)+int(x0)); return [N_(n,x0+(x1-x0)*i/max(1,len(ds)-1),y+r.randint(-14,14)*s,s*r.uniform(.94,1.06),**k) for i,n in enumerate(ds)]
DAN=('nam2','chi','bacu2','nam3','nu3','lang')
def giot_ao(t,x,y,y1,ky=1.5,s=1.0): return VI.giot(t,x,y,y1,ky,0,s)
def tran(o,c='#000'): return f'<rect width="1920" height="1080" fill="{c}" opacity="{kep(o):.2f}"/>'
def trang(t,o=.6): return tran(o*.6,'#D8E4DE')+suong_(t,300,.5*o)+suong_(t+9,640,.6*o)+suong_(t+20,920,.6*o)
def chu(t,s,x,y,co,mau_='#F0E4C8',a=0,b=99): return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="{co}" font-weight="800" fill="{mau_}" stroke="#14100E" stroke-width="{co*.12:.0f}" paint-order="stroke" opacity="{em((t-a)/.25)*(1-em((t-b)/.3)):.2f}">{s}</text>'
LANH2='<filter id="f_lanh2" color-interpolation-filters="sRGB"><feColorMatrix values=".62 .1 0 0 0  0 .78 .06 0 .01  0 .1 .86 0 .05  0 0 0 1 0"/></filter>'
__all__=[n for n in dir() if not n.startswith('__')]
