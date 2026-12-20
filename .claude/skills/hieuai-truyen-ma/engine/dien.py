"""Bộ cử động + các KIỂU GÓC MÁY dùng lại cho mọi tập.
Mỗi góc máy là một hàm f(t,a,b) → (tên nền, (phóng,x,y), defs, svg, tuỳ chọn). t = giây, a–b = lúc bắt đầu/kết thúc góc máy.
Các hàm viết HOA chữ đầu (Toan, Can, …) là "xưởng": gọi với thông số thì trả về một hàm góc máy."""
import math,random,re
import nhanvat,canh
from nhanvat import *
from canh import D,W,H,rg,lg,den_nv,gc,rect,lua,caran,denbao,gon,khoi,xuong,nguoixom,manh,kenh,phude,quang,suong
LUA0=canh.lua; canh.lua=lambda *a:''; CARAN=caran(900,826,.82); canh.lua=LUA0
def kep(x,a=0,b=1): return max(a,min(b,x))
def em(x): x=kep(x); return x*x*(3-2*x)
def noi(t,a,b,x,y): return x+(y-x)*em((t-a)/(b-a))
def nhieu(t,f,seed=0): # nhiễu trơn -1..1
    s=0
    for i,(k,a) in enumerate(((1,.5),(2.13,.3),(4.7,.2))): s+=a*math.sin(t*f*k*6.283+seed*2.1+i*1.7)
    return s
ENV={}; PD=[]; T={}   # khung.py nạp dữ liệu của đoạn đang dựng vào đây
def am(v,t): # độ to giọng 0..1
    e=ENV.get(v,[]); i=int((t+.03)*60); return kep((e[i] if 0<=i<len(e) else 0)/.17)
def moi(v,t,nghi='thuong',to='noi2'):
    """miệng đổi 12 lần/giây theo độ to của giọng"""
    q=math.floor(t*12)/12; a=max(am(v,q),am(v,q+.04)); k=int(q*12)
    if a<.10: return nghi,1
    if a<.34: return 'noi1',.8+a
    return (('noi3' if k%3==1 else 'noi1') if a<.6 else (to if k%2 else 'noi3')),.85+.35*a
def chop(t,seed,lan=()):
    """chớp mắt: chu kỳ không đều, có thể thêm mốc riêng"""
    R=random.Random(seed); x=R.uniform(.6,1.6); moc=list(lan)
    while x<t+6: moc.append(x); x+=R.uniform(2.2,4.2)
    c=0
    for m in moc:
        d=t-m
        if 0<=d<.2: c=max(c,min(d/.06,1) if d<.1 else 1-(d-.1)/.1)
    return c
def tho(t,seed=0,b=3.6): return math.sin(t*6.283/b+seed)
def domdom(t,ds,seed,c='#F4F59A'):
    R=random.Random(seed); s=''
    for i,(x,y,w,h) in enumerate(ds):
        f=R.uniform(.05,.11); p_=R.uniform(0,6.28); X=x+w*math.sin(t*f*6.28+p_)+14*math.sin(t*.9+i); Y=y+h*math.sin(t*f*1.7*6.28+p_*2)+9*math.cos(t*1.3+i)
        o=kep(.5+.75*math.sin(t*R.uniform(1.6,2.8)+p_))
        if o>.02: s+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="22" fill="url(#dd)" opacity="{o*.8:.2f}"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="3.6" fill="#FBFFC9" opacity="{o:.2f}"/>'
    return s
DD=rg('dd',0,0,1,[(0,c:='#E9F27A',.75),(1,c,0)]).replace('gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1"','cx=".5" cy=".5" r=".5"')
def luadong(t,x,y,s):
    f=(1+.10*nhieu(t,1.6,1),1+.14*nhieu(t,2.1,2),1+.2*nhieu(t,2.9,3)); o='<g transform="translate(%s,%s) scale(%s)">'%(x,y,s)
    L=(('M-48,0 C-66,-40 -40,-60 -38,-96 C-18,-74 -16,-56 -14,-44 C-8,-82 2,-104 8,-132 C30,-98 32,-70 30,-50 C38,-62 40,-72 42,-84 C62,-52 62,-22 48,0Z','#F5862A','#D9541C'),('M-30,0 C-40,-28 -26,-42 -24,-60 C-12,-44 -8,-34 -6,-26 C0,-50 4,-66 8,-82 C22,-56 22,-40 20,-28 C26,-34 28,-40 30,-48 C42,-28 40,-12 32,0Z','#FFC445','none'),('M-12,0 C-16,-16 -6,-24 2,-42 C12,-24 18,-14 12,0Z','#FFF0B0','none'))
    for i,(d,c,k) in enumerate(L): o+=f'<path d="{d}" fill="{c}" stroke="{k}" stroke-width="4" stroke-linejoin="round" transform="skewX({7*nhieu(t,1.3+.5*i,5+i):.2f}) scale({1+.05*nhieu(t,1.9,9+i):.3f},{f[i]:.3f})"/>'
    return o+'</g>'
def tan(t,x,y,n=7,seed=3): # tàn lửa bay lên
    R=random.Random(seed); s=''
    for i in range(n):
        T_=R.uniform(1.8,3); ph=R.uniform(0,3); u=((t+ph)%T_)/T_; X=x+R.uniform(-30,30)+36*math.sin(u*5+i)*u; Y=y-u*R.uniform(220,340)
        s+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{3.8*(1-u*.6):.1f}" fill="#FFB54A" opacity="{(1-u)*.95:.2f}"/>'
    return s
def khoidong(t,x,y,s,o=.28):
    g_=''
    for i in range(6):
        u=((t*.16+i/6)%1); g_+=f'<circle cx="{26*math.sin(u*7+i*.6+t*.5):.1f}" cy="{-u*330:.1f}" r="{9+u*26:.1f}" fill="#fff" opacity="{o*math.sin(u*3.14):.2f}"/>'
    return f'<g transform="translate({x},{y}) scale({s})" filter="url(#mo8)">{g_}</g>'
def gonno(t,x,y,r,n=3,T_=3.2,o=.5,c='#CFE8E2'):
    s=''
    for i in range(n):
        u=((t/T_+i/n)%1); s+=f'<ellipse cx="{x}" cy="{y}" rx="{r*(.5+u):.1f}" ry="{r*(.5+u)*.17:.1f}" fill="none" stroke="{c}" stroke-width="{4-2.4*u:.1f}" opacity="{o*math.sin(u*3.14):.2f}"/>'
    return s
def lanuoc(t,ds,c='#DCEBE6',o=.5):
    return ''.join(f'<path d="M{x+16*math.sin(t*.7+i*1.3):.1f},{y} h{l*(.8+.2*math.sin(t*.9+i)):.0f}" stroke="{c}" stroke-width="3.4" stroke-linecap="round" opacity="{o*(.5+.5*math.sin(t*1.1+i*2.4)):.2f}"/>' for i,(x,y,l) in enumerate(ds))
def mua(t,o=.3,n=90):
    R=random.Random(8); s=''
    for i in range(n):
        v=R.uniform(1500,2100); x0=R.uniform(-100,2100); y0=R.uniform(0,1300); y=(y0+v*t)%1300-120; l=R.uniform(34,62); s+=f'M{x0-y*.12:.0f},{y:.0f} l{-l*.12:.1f},{l:.0f} '
    return f'<path d="{s}" stroke="#E6EEF0" stroke-width="2.6" stroke-linecap="round" opacity="{o}" fill="none"/>'
def quangdong(i,x,y,r,c,o): return rg(i,x,y,r,[(0,c,o),(.5,c,o*.3),(1,c,0)])
def cam(s,x,y,xoay=0): # phóng s lần quanh điểm (x,y) đưa về giữa khung
    return f'translate({W/2:.2f}px,{H/2:.2f}px) rotate({xoay:.3f}deg) scale({s:.4f}) translate({-x:.2f}px,{-y:.2f}px)'
def giu(s,x,y): # không để lộ mép nền
    a,b=W/2/s+min(8,(W-W/s)/2),H/2/s+min(8,(H-H/s)/2); return s,kep(x,a,W-a),kep(y,b,H-b)
def den_bong(t): return .06+.05*nhieu(t,2.3,4)
def xuongnguoi(t,x,y,k,ng,i=0): return f'<g transform="translate({x+5*math.sin(t*.6+i):.1f},{y+3*math.sin(t*1.3+i):.1f}) scale({k}) rotate({1.2*math.sin(t*1.3+i+.8):.2f})">{xuong(0,0,1,ng)}</g>'
def madong(t,ngua,mo,mieng,sc,x,y,sang,nt='m',ten='dua',nuoc=True,dang='dung'):
    """con ma: ngua 0→1 ngước mặt; mo 0→1 mắt ma mở. nuoc=True: nửa người chìm dưới mặt nước ở y; False: đứng trên đất, chân ở y"""
    hd=mo>.02; k=.30+.63*sang
    d=den_nv('nv'+nt,(k,k*1.04,k*1.05),0,16,.5,'#04141A',20)+f'<clipPath id="cat{nt}"><path d="M0,-600 H1920 V{y} Q{x+95*sc},{y} {x+75*sc},{y} Q{x},{y+12*sc} {x-75*sc},{y} L0,{y}Z"/></clipPath>'
    ml,msy=mieng
    if not nuoc:
        d=den_nv('nv'+nt,(k,k*1.04,k*1.05),0,16,.5,'#04141A',20)
        return d,f'<ellipse cx="{x}" cy="{y}" rx="{80*sc:.0f}" ry="{11*sc:.0f}" fill="#000" opacity=".4"/><g filter="url(#nv{nt})">'+dat(ten,x,y+2*tho(t),sc,dang=dang,tt=(10,-4),tp=(-18-30*ngua,-24*ngua),nghieng=-3-7*ngua+1.2*nhieu(t,.6,3),mat_='mo' if hd else 'nham',chop=1-mo if hd else 0,mieng_='ma' if ngua>.75 else 'buon',msy=msy,fy=24*(1-ngua)-3*ngua,phai_tren=True)+'</g>'
    m=dat(ten,x,y+56*sc+2*tho(t),sc,dang=dang,tt=(10,-4),tp=(-18-46*ngua,-30*ngua),nghieng=-3-7*ngua+1.2*nhieu(t,.6,3),mat_='mo' if hd else 'nham',chop=1-mo if hd else 0,mieng_='ma' if ngua>.75 else 'buon',msy=msy,fy=24*(1-ngua)-3*ngua,fx=-3*(1-ngua),phai_tren=True)
    s=f'<g transform="translate(0,{y*1.24:.1f}) scale(1,-.24)" opacity="{.12+.16*sang:.2f}" filter="url(#mo4)"><g clip-path="url(#cat{nt})">{m}</g></g><g filter="url(#nv{nt})"><g clip-path="url(#cat{nt})">{m}</g></g>'
    s+=f'<path d="M{x-73*sc:.0f},{y} Q{x},{y+13*sc:.0f} {x+73*sc:.0f},{y}" fill="none" stroke="#CFF3EA" stroke-width="{3*sc:.1f}" stroke-linecap="round" opacity="{.35+.6*sang:.2f}"/>'+gonno(t,x,y+4,92*sc,4,3.6,.55,'#BFEDE2')
    return d,s

def nam(t,ten="mot",x=1395,y=816,s=1.30,**k):
    """một người nằm trên chiếu, đắp mền, ngóc đầu (nói được). tay= svg cánh tay thò ra"""
    b=2.2*tho(t,1); m=f'<g transform="translate({x},{y}) scale({s})">'
    m+=p('M-120,44 L330,44 L350,70 L-140,70Z','#A7743C',6)+''.join(ln(f'M{a},46 l{(a-100)*.05:.0f},22',c='#7F3B2A',w=5) for a in range(-90,330,42))
    m+=p('M-112,42 C-128,10 -104,-6 -60,-2 L40,0 C66,6 66,38 50,46 L-100,48Z','#D9CDB4',7)
    tay_=k.pop('tay',''); ng_=k.pop('nghieng',0)
    m+=tay_
    men=f'M18,{-6-b:.1f} C60,{-44-b:.1f} 120,{-58-b:.1f} 180,{-46-b*.6:.1f} C250,-34 310,-10 322,50 C240,62 80,62 14,52 C2,30 4,10 18,{-6-b:.1f}Z'
    m+=f'<g transform="translate(-28,{-38-b*.6:.1f}) rotate({-34+ng_:.1f}) scale(.86)">{dau(ten,**k)[0]}</g>'
    m+=p(men,'#3F5F78',8)+ln(f'M60,{-28-b:.1f} Q78,14 70,54 M130,{-48-b:.1f} Q150,6 146,58 M214,{-36-b*.5:.1f} Q232,14 226,58',c='#2C4558',w=6)+ln(f'M22,{4-b:.1f} Q44,{-18-b:.1f} 70,{-28-b:.1f}',c='#9DB4C2',w=7)
    return m+'</g>'
# ---------- công cụ nhỏ ----------
def gia(x,t): return x(t) if callable(x) else x
def doi(moc,t):
    """trạng thái theo mốc: [(0,dict(...)),(12.3,dict(...))] → gộp các dict có mốc ≤ t"""
    r={}
    for m,k in moc:
        if t>=m: r.update(k)
    return {k:gia(v,t) for k,v in r.items()}
ANH={ # ánh sáng lên người: (độ sáng r,g,b), bóng đổ dx, độ đậm bóng
 'lua_phai':((.93,.89,.84),70,.4),'lua_trai':((.93,.89,.84),-70,.4),'lua_xa':((.84,.79,.73),46,.42),
 'trang':((.70,.76,.84),-40,.5),'ngay':((1,1,1),0,0),'ngay_mua':((.80,.83,.89),0,0),'ma':((.95,1,1),0,.5)}
def anh(i,k,bl=44):
    c,dx,o=ANH[k] if isinstance(k,str) else k; return den_nv(i,c,dx,30 if k=='ma' else 0,o,'#04141A' if k in('ma','trang') else '#060409',bl)
HIEU=dict(  # lớp hiệu ứng gọi bằng tên trong lop=[('tên',thông số…)]
 lua=lambda t,x,y,s=.84:luadong(t,x,y,s), khoi=lambda t,x,y,s=.8,o=.3:khoidong(t,x,y,s,o), tan=lambda t,x,y:tan(t,x,y),
 domdom=lambda t,ds,seed=4:domdom(t,ds,seed), gon=lambda t,x,y,r,n=3,T_=3.4,o=.45:gonno(t,x,y,r,n,T_,o), nuoc=lambda t,ds,c='#DCEBE6',o=.5:lanuoc(t,ds,c,o),
 suong=lambda t,y=700,o=.18:troisuong(t,y,o), la=lambda t,n=10:laroi(t,n), den=lambda t,x,y,s=1:dendau(t,x,y,s))
def troisuong(t,y,o=.18): return f'<g filter="url(#mo22)" opacity="{o}">'+''.join(f'<ellipse cx="{(i*640+t*(14+5*i))%2600-340:.0f}" cy="{y+i*46}" rx="{380+40*i}" ry="{26+6*i}" fill="#fff"/>' for i in range(4))+'</g>'
def laroi(t,n=10):
    R=random.Random(17); s=''
    for i in range(n):
        v=R.uniform(60,110); x0=R.uniform(0,2000); u=(R.uniform(0,1200)+v*t)%1240-80; x=x0-u*.25+40*math.sin(t*1.3+i); s+=f'<path d="M-13,0 Q0,-9 13,0 Q0,9 -13,0Z" fill="#8C8A3C" stroke="{K}" stroke-width="2.4" transform="translate({x:.0f},{u:.0f}) rotate({60*math.sin(t*1.7+i*2):.0f})"/>'
    return s
def dendau(t,x,y,s=1): # đèn dầu để bàn, ngọn lửa động
    q=denbao(x,y,s,True); f=1+.12*nhieu(t,2.4,3); return q.replace('<path d="M0,-44',f'<path transform="translate(0,-4) scale(1,{f:.3f}) translate(0,4)" d="M0,-44')
def ve_lop(t,lop): return ''.join(x(t) if callable(x) else HIEU[x[0]](t,*x[1:]) for x in (lop or ()))
def may(u,tu,den): # nội suy máy quay (phóng,x,y)
    e=em(u); return giu(*(p_+(q-p_)*e for p_,q in zip(tu,den)))
def rung_(t,m,k=7): return k*math.exp(-max(0,t-m)*7)*(t>m) if m is not None else 0
# ---------- XƯỞNG GÓC MÁY ----------
def Toan(nen,tu=(1.03,980,560),den=(1.12,1080,590),lop=None,nguoi=None,sau=None,tren=None,vang=None,phu=None):
    """toàn/trung cảnh. nguoi(t) → (defs, svg) hoặc danh sách dict cho dat_nguoi; lop trước người, sau = lớp đè lên người; tren = lớp không theo máy (mưa); vang=(x,y,r,màu,độ) quầng sáng thở"""
    def f(t,a,b):
        d=DD; s=''
        if vang: x,y,r,c,o=vang; d+=quangdong('vg',x,y,r,c,o*(1+.18*nhieu(t,2,3))); s+=rect(0,0,W,H,'url(#vg)')
        s+=ve_lop(t,lop)
        if nguoi: dd,ss=nguoi(t) if callable(nguoi) else dat_nguoi(t,nguoi); d+=dd; s+=ss
        s+=ve_lop(t,sau); o={}
        if tren: o['tren']=tren(t)
        if phu: o['phu']=phu(t) if callable(phu) else phu
        return nen,may((t-a)/(b-a),tu,den),d,s,o
    return f
def dat_nguoi(t,ds):
    """ds: [dict(nv='thanh',x=,y=,s=,anh='lua_xa',noi='THANH' (vai đang nói → mấp máy môi),flip=False, moc=[(giây,dict(mat_=…))], …thông số nv)]. y = chỗ bàn chân/mông chạm đất"""
    d=s=''
    for i,o in enumerate(ds):
        o=dict(o); n,x,y,k=o.pop('nv'),gia(o.pop('x'),t),gia(o.pop('y'),t),o.pop('s',1); L=o.pop('anh','lua_xa'); v=o.pop('noi',None); fl=o.pop('flip',False); mc=o.pop('moc',[]); bong=o.pop('bong',True); th=o.pop('tho',1)
        q=dict(chop=chop(t,11+12*i)); q.update({a:gia(b,t) for a,b in o.items()}); q.update(doi(mc,t))
        if v: m,sy=moi(v,t,q.get('mieng_','thuong')); q.update(mieng_=m,msy=sy); q['nghieng']=q.get('nghieng',0)+2.5*am(v,t)*math.sin(t*3)
        else: q['nghieng']=q.get('nghieng',0)+1.3*math.sin(t*1.75+i)
        d+=anh(f'ng{i}',L,26); rx=(150 if q.get('dang','dung')!='dung' else 80)*k*C[n]['cao']
        if bong: s+=f'<ellipse cx="{x}" cy="{y}" rx="{rx:.0f}" ry="{rx*.11:.0f}" fill="#000" opacity=".42"/>'
        s+=dat(n,x,y+1.5*tho(t,i)*th,k,flip=fl,e=f'filter="url(#ng{i})"',**q)
    return d,s
def Can(nen,nv_,vai=None,moc=((0,{}),),x=860,y=690,s=2.8,L='lua_trai',tu=1.05,den=1.13,quang_=None,lop=None,sau=None,run=0):
    """cận cảnh một người trên nền mờ. vai = ai đang nói (môi theo giọng). moc = đổi nét mặt theo giây: [(0,dict(mat_='buon')),(T['x'],dict(mat_='to',may_='lo',mieng_='noi3'))]"""
    def f(t,a,b):
        q=dict(chop=chop(t,31+len(nv_)),fx=6+3*nhieu(t,.5,2),fy=3); q.update(doi(moc,t)); z=am(vai,t) if vai else 0
        if vai: m,sy=moi(vai,t,q.get('mieng_','thuong')); q.update(mieng_=m,msy=sy)
        q['nghieng']=q.get('nghieng',0)+1.5*nhieu(t,.3,2)+2*z
        d=DD+anh('can',L)+(quangdong('q',*quang_) if quang_ else ''); s0=(rect(0,0,W,H,'url(#q)') if quang_ else '')+ve_lop(t,lop)
        s0+=f'<g transform="translate({x+run*math.sin(t*31)*z:.1f},{y+3*tho(t):.1f}) scale({s})" filter="url(#can)">{nv(nv_,**q)}</g>'+ve_lop(t,sau)
        return nen,may((t-a)/(b-a),(tu,960,540),(den,960,530)),d,s0,{}
    return f
def MaHien(nen,nguoc,mo,ten='dua',x=900,y=800,s=1.95,nuoc=True,tu=1.06,den=1.20,lop=None,dom=None):
    """con ma cúi đầu → ngước lên lúc `nguoc` → mở mắt đúng lúc `mo` (nên trùng chữ báo hiệu trong lời kể). Đom đóm tắt hết 0,1 s trước khi mở mắt."""
    def f(t,a,b):
        ng=em((t-nguoc)/1.15); m_=kep((t-mo)/.14); sg=.12+.12*ng+.6*em((t-mo)/.25); u=(t-a)/(b-a)
        d,s0=madong(t,ng,m_,(None,1),s,x,y,sg,ten=ten,nuoc=nuoc); d+=DD+quangdong('gm',x,y-240,520,'#7BE3CF',.13*m_); tat=1-em((t-mo+.5)/.4)
        s0=rect(0,0,W,H,'url(#gm)')+ve_lop(t,lop)+s0+(f'<g opacity="{tat:.2f}">{domdom(t,dom,6)}</g>' if dom and tat>0 else ''); r=rung_(t,mo)
        return nen,giu(tu+(den-tu)*em(u)+.07*m_,x+r*math.sin(t*90),y-240+r*math.cos(t*77)),d,s0,{}
    return f
def MaXa(nen,x,y,s=.92,ten='dua',nuoc=True,tu=(1.04,960,540),den=(1.46,810,650),lop=None,dom=None,sang=.22):
    """bóng ma nhỏ ở xa, mặt cúi, chưa thấy rõ"""
    def f(t,a,b):
        d,s0=madong(t,0,0,(None,1),s,x,y,sang,ten=ten,nuoc=nuoc); return nen,may((t-a)/(b-a),tu,den),d+DD,ve_lop(t,lop)+s0+(domdom(t,dom,6) if dom else ''),{}
    return f
def MaCan(nen,vai='MA',ten='dua',s=3.5):
    """cận mặt ma khi nó cất tiếng: rung theo giọng, miệng méo"""
    def f(t,a,b):
        u=(t-a)/(b-a); z=am(vai,t); d=anh('nvz','ma',34)+quangdong('gz',960,520,900,'#7BE3CF',.10+.10*z); r=2.4*z
        return nen,giu(1.06+.06*u,960,540),d,rect(0,0,W,H,'url(#gz)')+f'<g transform="translate({960+r*math.sin(t*83):.1f},{560+r*math.cos(t*71)+4*tho(t):.1f}) scale({s+.25*u:.3f}) rotate({-6+2*nhieu(t,.5,4):.2f})" filter="url(#nvz)">{dau(ten,ma=True,mat_="mo",mieng_="ma",msy=1+1.5*z,fy=-3,giot=False)[0]}</g>',{}
    return f
def CanVat(nen,ve,x=960,y=560,s=3,mau=('#FFB24A',.3),tu=1.05,den=1.15,lop=None,lac=0):
    """cận một đồ vật quan trọng (đèn, khăn, nồi…). ve(t) → svg vẽ quanh gốc 0,0"""
    def f(t,a,b):
        d=DD+quangdong('gc',x,y,900,mau[0],mau[1]*(1+.14*nhieu(t,2.4,3)))
        return nen,may((t-a)/(b-a),(tu,960,540),(den,960,540)),d,rect(0,0,W,H,'url(#gc)')+f'<g transform="translate({x},{y}) rotate({lac*math.sin(t*1.7):.2f}) scale({s})">{ve(t)}</g>'+ve_lop(t,lop),{}
    return f
def NguoiKe(nen='ongmo',vai='KE',ten='ongke',den_=True):
    """người kể lúc già, ngồi cạnh đèn dầu: dùng khi kể về hiện tại"""
    def f(t,a,b):
        m,sy=moi(vai,t); d=den_nv('nvo',(.92,.87,.80),70,0,.45,'#060409',40)+quangdong('go',1500,800,820,'#FFA23E',.30+.05*nhieu(t,1.9,2))
        s=rect(0,0,W,H,'url(#go)')+f'<g transform="translate(790,{690+3*tho(t):.1f}) scale(2.7)" filter="url(#nvo)">'+nv(ten,mieng_=m,msy=sy,mat_='gia',fx=noi(t,a+1.6,a+2.1,15,4),fy=noi(t,a+1.6,a+2.1,8,2),nghieng=3+1.5*nhieu(t,.3,2)+2*am(vai,t),chop=chop(t,57))+'</g>'
        if den_: s+=p('M1130,962 H2050 V1010 H1130Z','#4A2E1C',8)+ln('M1150,978 H2000',c='#8A5A34',w=5)+rect(1180,1012,900,120,'#140C08')+dendau(t,1500,900,2.5)
        return nen,giu(1.05+.07*em((t-a)/(b-a)),960,540),d,s,{}
    return f
def Cat(*phan):
    """nối nhiều góc máy nhỏ trong một cảnh dài: Cat((0,f1),(giây,f2))"""
    def f(t,a,b):
        i=max(i for i,(m,_) in enumerate(phan) if i==0 or t>=m); m0=a if i==0 else phan[i][0]; m1=phan[i+1][0] if i+1<len(phan) else b; return phan[i][1](t,m0,m1)
    return f

MAT_GIENG=(960,500,760,440)   # cx,cy,rx,ry mặt nước của nền matgieng
def Soi(bong,dau=(1.02,960,520),cuoi=(1.12,960,520),nen='matgieng',phu=None):
    """Bóng người dưới mặt giếng. bong=[dict(nv=,x=,y=,s=,ro=1 | hàm(t)→0–1,loc='lanh'|'thuong'|'am',chim=True,mo=giây mở mắt,noi='VAI',moc=[(giây,dict)],…như nv)]; vẽ theo thứ tự xa → gần"""
    cx,cy,rx,ry=MAT_GIENG; L=dict(lanh=(.66,.80,.86),thuong=(.84,.91,.92),am=(.96,.92,.82))
    def f(t,a,b):
        d=D+f'<clipPath id="long"><ellipse cx="{cx}" cy="{cy}" rx="{rx-6}" ry="{ry-6}"/></clipPath><filter id="gonsong" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0035 .03" numOctaves="1" seed="4" result="n"/><feOffset in="n" dy="{18*math.sin(t*.9):.1f}" result="m"/><feDisplacementMap in="SourceGraphic" in2="m" scale="{20+5*math.sin(t*1.4):.1f}" xChannelSelector="R" yChannelSelector="G"/></filter>'
        d+=lg('mogr',[(0,'#fff'),(.60,'#fff'),(.80,'#000'),(1,'#000')],'gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1000"')+'<mask id="chim" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><rect width="1920" height="1080" fill="url(#mogr)"/></mask>'; s=''
        for i,q in enumerate(bong):
            k=dict(q); n=k.pop('nv'); x,y,c=k.pop('x'),k.pop('y'),k.pop('s',1.8); ro=k.pop('ro',1); ro=ro(t) if callable(ro) else ro; lo=k.pop('loc','thuong'); ch=k.pop('chim',True); mo=k.pop('mo',None); v=k.pop('noi',None)
            for g,u in k.pop('moc',()):
                if t>=g: k.update(u)
            if ro<=0: continue
            r,gg,bl=L[lo]; m=1
            if 'mo' in q:
                m=kep((t-mo)/.35) if mo is not None else 0; k.update(mat_='mo' if m>.02 else 'nham',chop=1-m if m>.02 else 0); r,gg,bl=r+.22*m,gg+.16*m,bl+.12*m
            else: k.setdefault('chop',chop(t,20+9*i))
            if v:
                w,sy=moi(v,t)
                if am(v,t)>.05: k.update(mieng_=w,msy=sy)
            k['nghieng']=k.get('nghieng',0)+1.5*nhieu(t,.3,3+i); d+=den_nv(f'sb{i}',(round(r,2),round(gg,2),round(bl,2)),0,0,0)
            z=f'<g opacity="{ro:.2f}" filter="url(#sb{i})"><g transform="translate({x},{y+4*tho(t,i):.1f}) scale({c})">{nv(n,**k)}</g></g>'; s+=f'<g mask="url(#chim)">{z}</g>' if ch else z
        s=f'<g clip-path="url(#long)"><g filter="url(#gonsong)">{s}</g><rect x="0" y="0" width="{W}" height="{H}" fill="#1F5266" opacity=".17"/>'+gonno(t,960,520,560,4,4.2,.42,'#CFE8EE')+lanuoc(t,[(420,330,150),(1250,250,130),(900,850,170),(1380,700,120),(380,700,110)],'#DCEFF2',.6)+'</g>'
        u=em((t-a)/(b-a)); return nen,giu(*(p0+(p1-p0)*u for p0,p1 in zip(dau,cuoi))),d,s,({'phu':phu} if phu else {})
    return f
