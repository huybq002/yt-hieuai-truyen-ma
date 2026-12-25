"""Hình riêng của tập “Hai cái vía”: người đàn bà quay lưng chải tóc, lược gỗ, chậu nước soi mặt, bóng người sau cửa, chân trần nhỏ nước."""
import math,random
from dien import *
import ron
from nhanvat import K,p,ln,el,C as NV
DA='#E8C8B0'; TOC='#0D0B0D'
def g(x,y,s=1.0,r=0,than=''): return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({s})">{than}</g>'
def kep(v,a=0.0,b=1.0): return max(a,min(b,v))
def _ong(d,mau,w): return ln(d,c=K,w=w+13)+ln(d,c=mau,w=w)
def luoc(x=0,y=0,s=1.0,r=0):
    """lược gỗ răng thưa, sống lược cong"""
    t=''.join(p(f'M{a},0 l3,52 l5,0 l3,-52Z','#7A5230',3) for a in range(-60,56,12))
    return g(x,y,s,r,t+p('M-70,4 C-74,-34 -40,-50 0,-50 C40,-50 74,-34 70,4Z','#8A5E36',6)+ln('M-48,-26 Q0,-42 48,-26',c='#C08C54',w=5))
def nhip(t,ky=3.4):
    """một lượt chải: 0 = trên đỉnh, 1 = hết ngọn; kéo xuống chậm, đưa lên nhanh"""
    v=(t%ky)/ky; return em(v/.76) if v<.76 else 1-em((v-.76)/.24)
def ngoi_chai(t,x,y,s,v=0.5,ao='#2B3350',vien='#171C30',vay='#14151F',nghieng=0.0,bong_=True):
    """người đàn bà ngồi bệt quay lưng, tóc xoã chấm sàn. (x,y) = chỗ ngồi; v = vị trí lược 0..1"""
    m=el(0,6,250,30,'#000',0,'opacity=".45"') if bong_ else ''
    m+=p('M-170,4 C-196,-34 -130,-70 -70,-86 L70,-86 C130,-70 196,-34 170,4 Q0,34 -170,4Z',vay,9)+ln('M-120,-20 Q-60,-44 -40,-70 M120,-20 Q70,-40 46,-68',c='#262838',w=6)+ln('M-166,0 Q0,28 166,0',c='#6A2A34',w=10)
    th=2.2*tho(t)
    m+=f'<g transform="translate(0,{th:.1f}) rotate({nghieng:.2f} 0 -80)">'
    # cánh tay trái buông trên đùi
    m+=_ong('M-74,-226 Q-122,-160 -104,-84',ao,34)+el(-100,-74,17,14,DA,6)
    m+=p('M-34,-262 C-84,-250 -98,-200 -88,-60 Q0,-34 88,-60 C98,-200 84,-250 34,-262Z',ao,9)+ln('M-84,-76 Q0,-50 84,-76',c=vien,w=9)
    m+=p('M-22,-296 h44 v40 h-44Z',DA,6)
    # tóc xoã: sau đầu phủ lưng, chấm sàn, loang ra
    toc=f'M-60,-352 C-74,-400 -40,-424 0,-424 C40,-424 74,-400 60,-352 C78,-250 80,-150 74,-70 C82,-30 128,-16 150,6 C96,20 60,14 30,22 C6,28 -20,14 -46,20 C-80,26 -120,18 -140,8 C-108,-14 -84,-34 -76,-74 C-82,-150 -78,-250 -60,-352Z'
    m+=p(toc,TOC,9)
    R=random.Random(5)
    for i in range(13):
        a=-54+i*9+R.randint(-3,3); m+=ln(f'M{a*.55:.0f},-404 C{a*1.02:.0f},-330 {a*1.2+R.randint(-4,4):.0f},-190 {a*1.15:.0f},-70 Q{a*1.3:.0f},-20 {a*2.0+R.randint(-8,8):.0f},{R.randint(2,16)}',c=R.choice(('#1E191C','#2A2326','#171315')),w=R.choice((3,4)))
    m+=ln('M-30,-408 C-60,-360 -62,-280 -58,-190',c='#8C5A3A',w=6,e='opacity=".75"')+ln('M22,-412 C50,-370 58,-300 60,-220',c='#6E8C9C',w=5,e='opacity=".55"')
    # tay phải đưa lược
    hx=44+18*v; hy=-372+276*v; ex,ey=158+22*math.sin(math.pi*v),-296+176*v
    m+=luoc(hx-6,hy,.82,-8+10*v)
    m+=_ong(f'M76,-232 L{ex:.0f},{ey:.0f} L{(ex+hx+44)/2:.0f},{(ey+hy)/2:.0f}',ao,34)+_ong(f'M{(ex+hx+44)/2:.0f},{(ey+hy)/2:.0f} L{hx+44:.0f},{hy-8:.0f}',DA,20)
    m+=g(hx+30,hy-16,1,-14,p('M-26,-10 C-26,-26 20,-30 26,-10 C30,8 10,18 -8,14 C-22,12 -28,4 -26,-10Z',DA,6)+ln('M-20,-4 l-14,6 M-18,6 l-12,8',c=DA,w=12)+ln('M-12,-14 l0,14 M0,-16 l1,14',c='#9A6A4E',w=3))
    return g(x,y,s,0,m+'</g>')
def bong_vach(t,x,y,s,o=.5,cao=1.0):
    """bóng người ngồi hắt lên vách: cao và gầy hơn người thật"""
    d=f'M-150,0 C-120,-190 -96,-330 -74,-420 C-96,-520 -60,-600 0,-600 C60,-600 96,-520 74,-420 C96,-330 120,-190 150,0Z'
    return f'<g transform="translate({x+4*math.sin(t*2.3)},{y}) scale({s},{s*cao}) skewX({-7+1.2*math.sin(t*1.7):.2f})" opacity="{o+.05*nhieu(t,3,2):.2f}" filter="url(#r_mo9)"><path d="{d}" fill="#050304"/></g>'
def bong_cua(t,x,y,s,o=.85,run=0.0):
    """bóng một người đàn bà đứng sát ngoài liếp, trăng sau lưng; (x,y)=chân cửa"""
    dx=run*math.sin(t*37)
    d='M-58,0 C-64,-150 -92,-230 -90,-330 C-88,-388 -50,-402 -26,-410 L-24,-436 C-66,-456 -64,-540 -14,-552 C-14,-588 34,-592 36,-556 C76,-532 60,-456 24,-436 L26,-410 C54,-402 88,-388 90,-330 C92,-230 64,-150 58,0Z'
    return f'<g transform="translate({x+dx:.1f},{y}) scale({s})" opacity="{o}" filter="url(#r_mo3)"><path d="{d}" fill="#030406"/></g>'
def bong_san(t,x,y,s,o=.62):
    """bóng ấy đổ dài vào sàn nhà, về phía người xem"""
    return f'<g transform="translate({x+3*math.sin(t*1.9):.1f},{y}) scale({s})" opacity="{o}" filter="url(#r_mo3)"><path d="M-60,0 L60,0 C76,60 116,110 120,170 C120,210 70,222 44,226 L46,240 C104,252 100,316 20,322 C-70,318 -80,256 -30,240 L-32,226 C-62,220 -120,206 -118,166 C-108,108 -76,58 -60,0Z" fill="#020204"/></g>'
def giot(t,x,y0,y1,ky=1.6,pha=0.0,s=1.0):
    """giọt nước: đọng lại, rơi, toé vòng"""
    v=((t+pha)%ky)/ky; roi=.22
    if v<.55: k=v/.55; return g(x,y0,s*(.4+.6*k),0,p('M0,-14 C10,0 10,14 0,16 C-10,14 -10,0 0,-14Z','#BFE0EA',3))
    if v<.55+roi: k=(v-.55)/roi; return g(x,y0+(y1-y0)*k*k,s,0,p('M0,-22 C9,0 10,12 0,15 C-10,12 -9,0 0,-22Z','#CFEAF2',3))
    k=(v-.55-roi)/(1-.55-roi); return f'<ellipse cx="{x}" cy="{y1}" rx="{8+46*k*s:.0f}" ry="{3+11*k*s:.0f}" fill="none" stroke="#BFE0EA" stroke-width="4" opacity="{1-k:.2f}"/>'
def chau(t,vai=None,bieu='sung',n='trong'):
    """chậu nước nhìn chếch từ trên, trong nước là khuôn mặt cô ấy nhìn thẳng ra; cỡ khung 1920×1080"""
    mm=min(1.0,1.7*am(vai,t)) if vai else 0
    ds=(f'<filter id="nuoc" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".006 .03" numOctaves="2" seed="{3+int(t*8)%4*0}" result="n"/><feOffset in="n" dy="{(t*16)%60:.1f}" result="m"/><feDisplacementMap in="SourceGraphic" in2="m" scale="{13+5*math.sin(t*2.1):.1f}"/></filter>'
        '<clipPath id="lc"><ellipse cx="960" cy="560" rx="640" ry="430"/></clipPath><radialGradient id="ngc" gradientUnits="userSpaceOnUse" cx="960" cy="520" r="700"><stop offset="0" stop-color="#22363E"/><stop offset=".7" stop-color="#0C171D"/><stop offset="1" stop-color="#04080B"/></radialGradient>')
    from dao_dien import vai_ao
    s=el(960,600,770,540,'#000',0,'opacity=".5"')+el(960,572,740,505,'#5A3A22',14)+el(960,560,690,466,'#3A2416',9)+''.join(ln(f'M{960+712*math.cos(a):.0f},{568+482*math.sin(a):.0f} l{34*math.cos(a):.0f},{26*math.sin(a):.0f}',c='#24150C',w=6) for a in[i*.262 for i in range(24)])
    s+='<ellipse cx="960" cy="560" rx="640" ry="430" fill="url(#ngc)"/><g clip-path="url(#lc)"><g filter="url(#nuoc)"><g filter="url(#f_lanh2)" opacity=".94">'
    s+=vai_ao(n,960,500,2.7)+f'<g transform="translate(960,{486+3*tho(t):.1f}) scale(2.7,2.9)">{ron.mat_nguoi(n,bieu=bieu,mo_mieng=mm,liec=0,chop=0)}</g>'
    s+='</g></g>'+''.join(f'<ellipse cx="960" cy="560" rx="{r}" ry="{r*.66:.0f}" fill="none" stroke="#BFE0EA" stroke-width="4" opacity="{.34*(1-(r-120)/560):.2f}"/>' for r in[120+((t*70+k*187)%560) for k in range(3)])
    s+='<path d="M420,360 Q620,190 900,160" fill="none" stroke="#DFF2F6" stroke-width="12" opacity=".22" filter="url(#r_mo3)"/></g>'
    return ds,s
def toc_ru(t,x=1600,y=-20):
    """mấy lọn tóc thật rủ xuống cạnh chậu (người soi ngồi ngay đó)"""
    R=random.Random(3)
    return ''.join(ln(f'M{x+i*17},{y} C{x+i*15-20},{y+190} {x+i*13+18+5*math.sin(t*1.2+i):.0f},{y+330} {x+i*12-26+7*math.sin(t*1.1+i*.7):.0f},{y+R.randint(430,560)}',c=R.choice(('#0E0A0A','#171112','#231A1C')),w=22) for i in range(17))
def vay_uot(x,y,s,mau_='#0E0F18'):
    """váy đen dài và búi tóc lệch, vẽ đè lên người đứng quay lưng (hinh_ron.dung_lung)"""
    m=p('M-66,-150 C-72,-100 -66,-50 -58,-26 Q0,-14 58,-26 C66,-50 72,-100 66,-150Z',mau_,7)+ln('M-57,-38 Q0,-26 57,-38',c='#5A2630',w=7)+ln('M-24,-130 L-28,-40 M20,-132 L26,-40',c='#1C1E2C',w=5)
    m+=p('M-8,-462 C-14,-500 22,-520 44,-504 C64,-488 52,-458 26,-452Z',TOC,7)+ln('M4,-486 Q24,-500 42,-484',c='#4A4650',w=4)+ln('M-46,-376 q-8,34 2,66 M-38,-364 q-2,30 6,48 M48,-374 q8,40 -2,72',c=TOC,w=6)
    return g(x,y,s,0,m)
