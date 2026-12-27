"""Đồ hù dùng chung: giật ống kính, đèn phụt tắt, dấu tay ướt, người không mặt, nụ cười rạn.
Cách dùng trong canh_cau: ('cụm chữ', giat(goc_may, tre=.4)) — tiếng 'giat' (hoặc 'tram') khai cùng mốc trong TIENG."""
import math,random
from dien import giu,nhieu,kep,em
from nhanvat import K,p,ln,el
import ron

def _boc(shot,sua):
    def f(t,a,b):
        bg,cam,d,than,o=shot(t,a,b); o=dict(o); o.setdefault('tren','')
        cam,than=sua(t,t-a,cam,than,o)
        return bg,cam,d,than,o
    f.bg=shot.bg; f.amb=getattr(shot,'amb',None); return f

def giat(shot,tre=0.0,k=.26,mau='#6E0A06',rung=26):
    """đúng lúc tre giây: ống kính chồm vào, khung rung, một nhịp đỏ sẫm"""
    def sua(t,u,cam,than,o):
        v=u-tre
        if v<0: return cam,than
        r=rung*math.exp(-v*5)
        z=cam[0]*(1+k*(1-math.exp(-v*28)))
        cam=giu(z,cam[1]+r*math.sin(t*83),cam[2]+r*math.cos(t*67))
        if v<.6: o['tren']+=f'<rect width="1920" height="1080" fill="{mau}" opacity="{.55*math.exp(-v*9):.3f}"/>'
        return cam,than
    return _boc(shot,sua)

def tat_den(shot,khoang=((0.6,.14),(1.0,.5)),o_=.97):
    """đèn chập chờn rồi tắt: khoang = các (bắt đầu, dài) tính từ đầu góc máy"""
    def sua(t,u,cam,than,o):
        toi=0
        for bd,dai in khoang:
            if bd<=u<bd+dai: toi=o_
            elif bd-.12<=u<bd or bd+dai<=u<bd+dai+.16: toi=max(toi,.45+.35*math.sin(t*90))
        if toi>0: o['tren']+=f'<rect width="1920" height="1080" fill="#020103" opacity="{kep(toi):.3f}"/>'
        return cam,than
    return _boc(shot,sua)

def dau_tay(x,y,s=1.0,goc=0,o=.8,mau='#1E1610',chay=False):
    """một dấu tay ướt (áp cả bàn): lòng bàn tay, năm ngón rời, viền nước loang, ánh ướt; chay: giọt chảy (chỉ trên vách đứng)"""
    R=random.Random(int(x*7+y))
    long_=['M-32,8 C-38,-22 -14,-32 4,-28 C26,-32 40,-16 36,12 C34,34 20,56 -2,56 C-24,56 -28,30 -32,8Z']
    ngon=((-25,-30,-37,-70,17),(-8,-37,-12,-90,18),(12,-37,15,-94,18),(29,-29,40,-76,16),(42,14,72,-8,20))
    def lop(them,m,op):
        g=''.join(f'<path d="{d}" fill="{m}" stroke="{m}" stroke-width="{them}" stroke-linejoin="round"/>' for d in long_)
        g+=''.join(f'<path d="M{a},{b} L{c},{d}" stroke="{m}" stroke-width="{w+them}" stroke-linecap="round" fill="none"/><circle cx="{c}" cy="{d}" r="{w*.56+them*.5:.1f}" fill="{m}"/>' for a,b,c,d,w in ngon)
        return f'<g opacity="{op}">{g}</g>'
    g=lop(13,mau,.22)+lop(0,mau,.6)
    g+='<path d="M-18,0 Q-8,-16 14,-12 M-34,-64 l3,10 M-10,-86 l1,12 M15,-90 l0,12 M38,-72 l-3,10" fill="none" stroke="#E4F2F8" stroke-width="4.5" stroke-linecap="round" opacity=".55"/>'
    if chay: g+=''.join(f'<path d="M{a},52 q{R.uniform(-5,5):.0f},{l*.5:.0f} 0,{l}" fill="none" stroke="{mau}" stroke-width="{w}" stroke-linecap="round" opacity=".55"/><circle cx="{a}" cy="{52+l}" r="{w*.8:.1f}" fill="{mau}" opacity=".6"/>' for a,l,w in((-12,R.randint(34,70),7),(14,R.randint(16,40),6)))
    return f'<g transform="translate({x},{y}) rotate({goc}) scale({s})" opacity="{o}">{g}</g>'

def loi_dau_tay(u,diem,moi=.55,tre=0.0,chay=False):
    """dấu tay hiện lần lượt, mỗi moi giây một dấu: diem = [(x,y,s,góc), …]"""
    s=''
    for i,(x,y,k,a) in enumerate(diem):
        v=u-tre-i*moi
        if v>0: s+=dau_tay(x,y,k,a,o=em(v/.12),chay=chay)
    return s

def dau_tron(t,seed=4,go=True,toc=True):
    """đầu không mặt: trơn, chỉ còn hai vết lõm và một đường nứt; tóc bết rủ"""
    R=random.Random(seed); mau,dam=('#9A7552','#4A2E1A') if go else ('#AEB6AE','#4A5755')
    s=el(0,4,86,118,mau,7)
    s+=''.join(f'<ellipse cx="{x}" cy="-14" rx="24" ry="19" fill="{dam}" opacity=".55" filter="url(#r_mo9)"/>' for x in(-33,33))
    s+=f'<ellipse cx="0" cy="54" rx="26" ry="11" fill="{dam}" opacity=".4" filter="url(#r_mo9)"/>'
    s+=ln(f'M{R.randint(-26,-8)},-110 l12,30 -16,24 14,26 -8,30',c=dam,w=4.5)
    if go: s+=''.join(ln(f'M{a},-104 C{a*1.45:.0f},-30 {a*.8:.0f},40 {a*.55:.0f},112',c=dam,w=2.4,e='opacity=".55"') for a in(-56,-24,26,58))
    if toc:
        s+=p('M-90,-18 C-100,-118 -48,-142 0,-140 C52,-142 102,-116 90,-16 C80,-60 62,-82 40,-90 C24,-62 18,-94 2,-96 C-16,-66 -24,-98 -40,-90 C-66,-80 -80,-58 -90,-18Z','#0C0E10',5)
        for i in range(30):
            x=R.choice((-1,1))*R.uniform(52,92); y=R.uniform(-96,-40); l=R.uniform(80,230)
            s+=ln(f'M{x:.0f},{y:.0f} q{R.uniform(-20,20)+x*.12:.0f},{l*.5:.0f} {R.uniform(-14,14)+x*.1+4*math.sin(t*1.3+i):.0f},{l:.0f}',c='#0C0E10',w=R.uniform(2,6))
    return s

def khong_mat(t,x,y,s=1.0,tay='buong',seed=5,flip=False,go=True,nghieng=0):
    """người không mặt: gầy gò, tay dài, đầu trơn nghiêng giật từng nấc; chân ở (x,y), cao chừng 640 lúc s=1"""
    R=random.Random(seed)
    nac=math.floor((t*1.7+seed)%7); goc=nghieng+(0,0,14,14,-9,22,22)[nac]
    return ron.ma_doi(x,y,s,tay,seed=seed,flip=flip,dau_=f'<g transform="rotate({goc},0,90)">{dau_tron(t,seed,go)}</g>')

def cuoi_ran(x,y,s=1.0,mo=1.0,nghieng=0,den=True):
    """đè lên một khuôn mặt người (đầu đặt tại (x,y), tỉ lệ s): hốc mắt đen, miệng rạn tới mang tai, vết nứt gỗ. mo 0→1"""
    if mo<=0: return ''
    g=''
    if den:
        for sx in(-1,1):
            g+=f'<ellipse cx="{sx*36}" cy="-14" rx="24" ry="{17*mo:.1f}" fill="#050103" stroke="{K}" stroke-width="4"/>'
            g+=f'<circle cx="{sx*36-sx*5}" cy="-12" r="{3.6*mo:.1f}" fill="#F2E8D0"/>'
    w=44+40*mo; h=8+30*mo
    g+=p(f'M{-w:.0f},{34-12*mo:.0f} Q0,{52+h*.3:.0f} {w:.0f},{34-12*mo:.0f} Q{w*.55:.0f},{46+h:.0f} 0,{50+h:.0f} Q{-w*.55:.0f},{46+h:.0f} {-w:.0f},{34-12*mo:.0f}Z','#0B0304',5)
    if mo>.4:
        for i in range(-5,6):
            xx=i*w*.14
            g+=p(f'M{xx-5:.0f},{42+h*.22-abs(i)*2.6*mo:.0f} l5,{11*mo:.0f} l5,-{11*mo:.0f}Z','#D8CBA0',1.5)
    g+=ln(f'M{-w:.0f},{34-12*mo:.0f} l{-16*mo:.0f},{-14*mo:.0f} M{w:.0f},{34-12*mo:.0f} l{16*mo:.0f},{-14*mo:.0f} M-18,-72 l10,22 -12,18 M40,-58 l-8,20 10,14 M-58,8 l14,10 -4,18',c='#1A0A06',w=4)
    return f'<g transform="translate({x},{y}) rotate({nghieng}) scale({s},{s*1.08:.3f})">{g}</g>'

def mat_trong_toi(t,x,y,s=1.0,mo=1.0,mau='#F2E8D0'):
    """hai đốm mắt trong bóng tối, chớp chậm"""
    nham=1 if (t*0.45)%1>.93 else 0; h=10*mo*(1-nham)
    return ''.join(f'<ellipse cx="{x+sx*34*s}" cy="{y}" rx="{13*s:.0f}" ry="{h*s:.1f}" fill="{mau}" opacity="{.9*mo:.2f}"/><circle cx="{x+sx*31*s}" cy="{y}" r="{4.5*s*(1-nham):.1f}" fill="#100604"/>' for sx in(-1,1))
