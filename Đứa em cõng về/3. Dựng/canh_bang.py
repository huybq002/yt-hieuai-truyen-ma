"""Góc máy cho từng cảnh (số cảnh theo kich-ban.md)."""
from dao_dien import *
from dao_dien import _gan,_den,_as
_dau=dau
def dau(n,nghieng=0,**q):
    s,*con=_dau(n,**q); return (f'<g transform="rotate({nghieng:.1f})">{s}</g>',*con)
# ============ ĐỒ VẬT, CON VẬT ============
def cho_(x,y,s=1,kieu='dung',lat=1,t=0,mau='#17151A'): # con Mực; gốc = chân
    q=f'<g transform="translate({x},{y}) scale({s*lat},{s})">'+el(0,2,130,14,'#000',0,'opacity=".35"')
    if kieu=='nam':
        q+=p('M-130,0 C-140,-60 -60,-84 40,-74 C110,-64 130,-30 120,0Z',mau,8)+p('M70,-40 C80,-100 160,-104 170,-56 L210,-38 C212,-10 180,-6 150,-10 L96,-6Z',mau,8)
        q+=p('M92,-86 L84,-134 L126,-98Z',mau,7)+el(148,-62,7,7,'#FFE9C0')+el(206,-36,9,8,'#050506',4)
    else:
        ha=30 if kieu=='cup' else 0
        for a in(-90,-52,42,78): q+=p(f'M{a},{-66+ha*(a<0)} L{a-6},0 H{a+20} L{a+22},{-66+ha*(a<0)}Z',mau,7)
        q+=p(f'M-112,{-90+ha} C-130,{-140+ha} -40,-150 40,-140 C100,-132 108,-90 90,-64 C30,-44 -70,{-50+ha} -112,{-90+ha}Z',mau,8)
        duoi=f'M-108,{-108+ha} q-60,{10} -50,{60}' if kieu=='cup' else f'M-108,-112 q-66,{-20+10*math.sin(t*(9 if kieu=="vay" else 1.4)):.0f} -30,-80'
        q+=ln(duoi,w=28)+ln(duoi,c=mau,w=16)
        q+=p('M52,-130 C56,-220 148,-226 156,-168 L204,-150 C206,-118 170,-112 140,-118 L84,-104Z',mau,8)
        q+=p('M72,-196 L58,-256 L106,-212Z',mau,7)+el(130,-176,8,9,'#FFE9C0')+el(130,-176,3,4,'#000')+el(202,-148,10,9,'#050506',4)
        if kieu=='gru': q+=p('M146,-126 L200,-128 L188,-108 L152,-106Z','#7E1F22',5)+ln('M152,-124 l8,12 10,-12 10,12 10,-12',c='#F4EBD6',w=5)+''.join(ln(f'M{a},-146 l-10,-28',w=7) for a in range(-80,60,24))
    return q+'</g>'
def de_(x,y,s=1,lat=1): return f'<g transform="translate({x},{y}) scale({s*lat},{s})">'+''.join(p(f'M{a},-60 v60 h16 v-60Z','#8A7F72',6) for a in(-70,-40,30,56))+p('M-90,-80 C-96,-132 60,-140 84,-104 C90,-60 40,-46 -30,-50 C-70,-52 -88,-60 -90,-80Z','#D8D0C0',7)+p('M64,-116 C70,-170 140,-170 146,-126 L176,-104 C170,-86 130,-88 108,-96Z','#D8D0C0',7)+ln('M96,-160 q-8,-40 -34,-44 M118,-160 q8,-40 34,-40',w=8)+el(120,-134,5,6,K)+'</g>'
def ga_(x,y,s=1,chet=0,trong=1): # gà; chet 0..1 đổ xuống
    q=f'<g transform="translate({x},{y}) rotate({-86*chet:.0f}) scale({s})">'+ln('M-10,-20 L-14,10 M14,-20 L18,10',c='#D9A93F',w=8)
    q+=p('M-64,-70 C-70,-10 40,-4 56,-48 L70,-96 C40,-86 20,-80 0,-80 C-10,-108 -50,-110 -64,-70Z','#8A4A2A' if trong else '#B08A5A',7)
    if trong: q+=p('M-60,-78 C-120,-130 -110,-30 -70,-44 C-120,-10 -60,-4 -40,-34Z','#1F3A34',6)
    q+=p('M36,-84 C30,-140 92,-146 92,-106 L86,-70Z','#C9793A',7)+p('M62,-136 q6,-30 18,-8 q14,-22 16,4Z','#C9433F',5)+el(74,-112,5,6,K)
    q+=p('M90,-112 L120,-118 L94,-102Z','#D9A93F',4)+(p('M90,-100 L116,-86 L88,-92Z','#D9A93F',4) if chet>.1 else '')
    return q+'</g>'
def keo_(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">'+''.join(p(f'M{a-44},{b} q44,-44 88,0 q-44,44 -88,0Z','#D98A2B',7)+ln(f'M{a-20},{b-8} q20,-12 40,0',c='#FFD98A',w=5) for a,b in((-52,0),(56,12)))+'</g>'
def tay_ngua(x,y,s=1,da='#F2CDAA',chi=False,lat=1): # bàn tay ngửa
    q=f'<g transform="translate({x},{y}) scale({s*lat},{s})">'+p('M-60,260 L-70,80 C-130,40 -150,-20 -124,-30 C-100,-36 -80,0 -66,14 L-60,-90 C-56,-120 -26,-118 -28,-86 L-22,-20 L-12,-118 C-6,-148 24,-144 22,-112 L20,-22 L38,-104 C46,-132 74,-124 68,-94 L58,-10 L82,-64 C94,-88 120,-74 108,-48 C90,10 92,60 66,110 L60,260Z',da,9)
    q+=ln('M-30,40 q40,20 76,-6',c='#A77B5A',w=4)
    if chi: q+=ln('M-68,150 q64,26 132,0',c='#B9685F',w=14)+ln('M4,164 l-18,34 M4,164 l22,30',c='#B9685F',w=8)
    return q+'</g>'
def chi_(x,y,s=1,nguoc=False,mau='#C9433F'): # vòng chỉ có nút
    d=-1 if nguoc else 1
    return f'<g transform="translate({x},{y}) scale({s})">'+f'<ellipse cx="0" cy="0" rx="120" ry="44" fill="none" stroke="{K}" stroke-width="34"/><ellipse cx="0" cy="0" rx="120" ry="44" fill="none" stroke="{mau}" stroke-width="18"/>'+f'<g transform="translate(0,44) scale({d},1)">'+el(0,0,20,18,mau,7)+ln('M4,10 q20,40 58,50 M-4,12 q-6,40 8,70',c=mau,w=14)+'</g></g>'
def chan_(t,x=960,y=560,dep=(0,0),chi=0,da='#F2CDAA',quan='#232535',lac=0): # hai bàn chân trần buông (nhìn gần)
    q=''
    for i,s in((0,-1),(1,1)):
        a=x+s*170+lac*math.sin(t*4+i*3)
        q+=p(f'M{a-90},-40 L{a-60},{y-90} L{a+60},{y-90} L{a+90},-40Z',quan,10)+p(f'M{a-50},{y-90} L{a-56},{y+120} C{a-80},{y+240} {a+80},{y+240} {a+56},{y+120} L{a+50},{y-90}Z',da,10)
        q+=''.join(el(a+o,y+206,15,19,da,7) for o in(-38,-13,13,38))
        if chi and i==1: q+=chi_(a,y+20,.55,chi<0)
        if dep[i]: q+=p(f'M{a-80},{y+150} C{a-90},{y+260} {a+90},{y+260} {a+80},{y+150}Z','#4C6B57',9)+ln(f'M{a-60},{y+160} L{a},{y+200} L{a+60},{y+160}',c='#1F3A34',w=18)
    q+=p(f'M{x-520},-420 H{x+520} L{x+440},-40 Q{x+300},30 {x+170},-10 Q{x},50 {x-170},-10 Q{x-300},30 {x-440},-40Z','#3F5F78',12)+ln(f'M{x-420},-90 Q{x},{-30} {x+420},-90',c='#8FA6B8',w=14)+ln(f'M{x-440},-180 Q{x},{-130} {x+440},-180',c='#2E475C',w=10)
    return q
def den_bao(x,y,s=1,xanh=False,t=0,nho=1):
    l='#7BE3CF' if xanh else '#FFC445'; h=nho*(1+.12*math.sin(t*13))
    return f'<g transform="translate({x},{y}) scale({s})">'+ln('M-34,-120 q34,-60 68,0',w=10)+p('M-46,-120 h92 v22 h-92Z','#59615F',7)+p('M-40,-98 L-48,20 H48 L40,-98Z','#E8D9A8' if not xanh else '#9FD8CC',8)+f'<path d="M0,{6-80*h:.0f} q28,{40*h:.0f} 0,{70*h:.0f} q-28,-{30*h:.0f} 0,-{70*h:.0f}Z" fill="{l}"/>'+p('M-60,20 h120 v34 h-120Z','#59615F',8)+'</g>'
def bong(x,y,s=1,o=.85,mat=True): # bóng thấp đứng trong sương
    q=f'<g transform="translate({x},{y}) scale({s})" opacity="{o:.2f}">'+p('M-46,0 C-60,-70 -40,-130 -20,-140 C-60,-170 -46,-236 0,-236 C46,-236 60,-170 20,-140 C40,-130 60,-70 46,0Z','#0B1119',5)
    if mat: q+='<circle cx="-14" cy="-188" r="6" fill="#CFF3EA"/><circle cx="14" cy="-188" r="6" fill="#CFF3EA"/>'
    return q+'</g>'
def cay_truc(x,y,s): return f'<g transform="translate({x},{y}) scale({s})">'+''.join(p(f'M{a},0 L{a+b},-900 h26 L{a+30},0Z','#3F6A45',7)+''.join(ln(f'M{a},{-h} h32',c='#22402A',w=8) for h in(160,360,560,740)) for a,b in((-200,-20),(-60,30),(120,-10),(240,40)))+'</g>'
def la_(t,x,y,n=40,r=240,seed=5):
    R=random.Random(seed); return ''.join(f'<path d="M-30,0 Q0,-18 30,0 Q0,18 -30,0Z" fill="{R.choice(["#2A2A18","#3A3020","#1E2414"])}" stroke="{K}" stroke-width="4" transform="translate({x+R.randint(-r,r)},{y+R.randint(-r//5,r//5)}) rotate({R.randint(-80,80)})"/>' for _ in range(n))
def coc(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">'+p('M-90,-60 h180 L60,30 h-120Z','#8A5B35',8)+el(0,-60,90,18,'#E3C56A',7)+'</g>'
def chau(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">'+p('M-190,-80 L-160,90 H160 L190,-80Z','#7A4E2C',10)+ln('M-180,-30 H180 M-168,50 H168',c='#4A2E1C',w=12)+el(0,-80,190,30,'#4C7A6A',9)+'</g>'
def dien_thoai(t,u): return p('M-190,-340 h380 q40,0 40,40 v600 q0,40 -40,40 h-380 q-40,0 -40,-40 v-600 q0,-40 40,-40Z','#22242A',12)+f'<rect x="-190" y="-290" width="380" height="540" fill="#DDE9EE" opacity="{em(u/.8):.2f}"/>'+f'<g opacity="{em((u-.6)/.7):.2f}">'+rect(-170,-240,340,400,'#7A5A40')+f'<g transform="translate(-10,-60) scale(1.15)">{dau("maylon",mat_="nham",mieng_="thuong",nghieng=0)[0] if False else dau("maylon",mat_="nham",mieng_="thuong")[0]}</g>'+el(90,110,60,56,'#F6D8C0',7)+ln('M60,100 q10,8 20,0 M100,100 q10,8 20,0',w=5)+ln('M-150,210 h200 M-150,235 h120',c='#4A5563',w=10)+'</g>'
def cua_then(t,u,mo=0,tay=False,sang=False):
    q=p('M-300,-480 H300 V520 H-300Z','#4A2F1C',12)+''.join(ln(f'M{a},-470 V510',c='#2F1D10',w=7) for a in(-180,-60,60,180))+p('M-330,-20 H330 V60 H-330Z','#7A5030',10)+ln('M-310,10 H310',c='#A2744A',w=6)
    if sang: q+=rect(-300,470,600,50,'#FFD08A')
    if tay: q+=f'<g transform="translate({260-170*em(u/1.2):.0f},40) rotate(-78) scale(1.3)">'+tay_ngua(0,0,1,'#C9A184')+'</g>'
    return q
def ruot_bep(t,u): return el(0,160,330,60,'#1A100A',9)+''.join(p(f'M{a},{150+b} l110,-34 30,30 -120,40Z','#3A2014',7)+el(a+70,b+140,46,14,'#F0802E',0,f'opacity="{.6+.4*math.sin(t*5+a):.2f}"') for a,b in((-220,0),(-90,30),(40,-8),(-30,-30),(110,24)))+luadong(t,0,120,1.6)
def mam_cung(t,u,ga_do=0,khoi_be=0):
    q=p('M-430,120 H430 L470,200 H-470Z','#96643C',10)+p('M-440,200 h70 v180 h-70Z M370,200 h70 v180 h-70Z','#6A4326',9)+coc(-260,110,1.1)
    for i,a in enumerate((-280,-250,-225)): 
        q+=ln(f'M{a},60 v-170',c='#8A3A2A',w=8)+el(a,-112,6,9,'#FF7A2A')
        y0=-120; path=f'M{a},{y0} q-18,-50 6,-96 q22,-44 -4,-92' if khoi_be<.5 else f'M{a},{y0} q-6,-44 40,-58 q120,-20 420,-30'
        q+=ln(path,c='#E8E4DA',w=7,e=f'opacity="{.5+.2*math.sin(t*2+i):.2f}" stroke-dasharray="60 14" stroke-dashoffset="{t*60:.0f}"')
    q+=el(-40,104,44,54,'#F4EBD6',8)+ga_(200,110,1.5,ga_do)
    return q

# ============ GÓC MÁY RIÊNG ============
def SV(bg,ve,c0=(1.02,960,560),c1=(1.12,960,570),fog=None,L=None,chars=(),mo=0):
    """cảnh toàn có đồ vật/con vật vẽ tay: ve(t,u) theo toạ độ khung; chars như T_"""
    def f(t,a,b):
        d0,s0=_den(t,bg); d=DD+d0+anh('sv',L or _as(bg))
        if chars:
            ds=[]
            for q in chars:
                n,x,y,s=q[:4]; face=q[4] if len(q)>4 else 'thuong'; dang=q[5] if len(q)>5 else 'dung'; o=dict(nv=n,x=x,y=y,s=s,dang=dang,anh=L or _as(bg,960),noi=NOI.get(n)); o.update(F[face]); o.update(q[6] if len(q)>6 else {}); ds.append(o)
            dd,ss=dat_nguoi(t,ds); d+=dd; s0+=ss
        s0+=f'<g filter="url(#sv)">{ve(t,t-a)}</g>'
        if fog: s0+=troisuong(t,fog[0],fog[1])+troisuong(t+31,fog[0]+170,fog[1]*.7)
        return bg,may((t-a)/(b-a),c0,c1),d,s0,{}
    return _gan(f,bg)
def CONG(bg='doc',mat_='tro',noi_=True,buon=False,den=True,c0=(1.02,960,560),c1=(1.18,960,520),di=True,face='thuong',bong_=False,x=960,s=2.0,tho_=False):
    """Páo cõng em (nhìn thẳng)"""
    def f(t,a,b):
        L=_as(bg); d=DD+anh('c1','trang' if L=='trang' else L)+anh('c2','trang' if L=='trang' else L)+quangdong('dl',x+260,820,560,'#FFA23E',.20+.05*nhieu(t,2,3))
        buoc=abs(math.sin(t*4.4))*14 if di else 0; Y=1010-buoc; q=dict(F[face]); q.pop('chop',None)
        s0=''
        if bong_: s0+=bong(300,900,.9,.75)+bong(520,860,.7,.6)+bong(1600,890,.85,.7)+bong(1420,850,.65,.55)
        v=NOI.get('may'); mq=dict(F[mat_]); 
        if am('GIA',t)>.04: m,sy=moi('GIA',t,'thuong'); mq.update(mieng_=m,msy=sy)
        s0+=rect(0,0,W,H,'url(#dl)') if den else ''
        s0+=f'<g filter="url(#c2)"><g transform="translate({x+92*s},{Y-270*s}) scale({s*.92})">{dau("may",chop=chop(t,88) if mat_=="nham" else 0,nghieng=-12+3*nhieu(t,.4,1),**mq)[0]}</g></g>'
        pq=dict(q); 
        if am('PAO',t)>.04: m,sy=moi('PAO',t,pq.get('mieng_','thuong')); pq.update(mieng_=m,msy=sy)
        s0+=f'<g filter="url(#c1)"><g transform="translate({x},{Y-170*s}) scale({s})">{nv("pao",chop=chop(t,12),nghieng=4+2*nhieu(t,.5,2),tt=(10,-30),tp=(-10,30),**pq)}</g></g>'
        s0+=f'<g filter="url(#c1)">'+ln(f'M{x+120*s},{Y-168*s} Q{x+40*s},{Y-112*s} {x-24*s},{Y-132*s}',w=42*s/2+10)+ln(f'M{x+120*s},{Y-168*s} Q{x+40*s},{Y-112*s} {x-24*s},{Y-132*s}',c='#34406A',w=42*s/2)+el(x-28*s,Y-133*s,14*s,13*s,'#F2CDAA',7)+'</g>'
        if den: s0+=den_bao(x+150*s,Y-10*s,s*.55,False,t)
        s0+=troisuong(t,780,.18)+troisuong(t+40,900,.14)
        return bg,may((t-a)/(b-a),c0,c1),d,s0,{}
    return _gan(f,bg)
def HOC(nv_,face='khoc',cx=470,cy=420,z=2.3,L=((.62,.68,.78),50,.5),ry=190):
    """khuôn mặt ló ra từ hốc đá"""
    def f(t,a,b):
        u=(t-a)/(b-a); q=dict(F[face]); q.pop('chop',None)
        if am('GIA',t)>.04: m,sy=moi('GIA',t,q.get('mieng_','thuong')); q.update(mieng_=m,msy=sy)
        R_=ry*.82; d=DD+anh('hc',L)+f'<clipPath id="lo"><ellipse cx="960" cy="540" rx="{R_*1.15}" ry="{ry}"/></clipPath>'
        s0=rect(0,0,W,H,'#05070C','opacity=".45"')+el(960,540,R_*1.15+14,ry+14,'#05060A',16)+f'<g clip-path="url(#lo)"><g filter="url(#hc)"><g transform="translate({960+6*nhieu(t,.3,2)},{590-40*em(u*2)}) scale({z*.62})">{dau(nv_,chop=chop(t,5),nghieng=8*nhieu(t,.2,3),**q)[0]}</g></g></g>'
        return 'khemo',may(u,(1.05,960,540),(1.25,960,540)),d,s0,{}
    return _gan(f,'khemo')
def NAM(nv_='may',face='nham',bg='nhamongmo',x=900,y=800,s=2.3,them=None,L=None,z=((1.02,960,560),(1.14,920,590)),chars=()):
    """nằm trên phản đắp mền"""
    def f(t,a,b):
        d0,s0=_den(t,bg); d=DD+d0+anh('nm',L or _as(bg,x))
        if chars:
            ds=[dict(dict(nv=n,x=X,y=Y,s=S,dang=dg,anh=_as(bg,X),noi=NOI.get(n)),**F[fc]) for n,X,Y,S,fc,dg in chars]; dd,ss=dat_nguoi(t,ds); d+=dd; s0+=ss
        q=dict(F[face]); q.pop('chop',None); v=NOI.get(nv_)
        if v and am(v,t)>.04: m,sy=moi(v,t,q.get('mieng_','thuong')); q.update(mieng_=m,msy=sy)
        s0+=f'<g filter="url(#nm)">{nam(t,nv_,x,y,s,chop=chop(t,41),**q)}</g>'+(them(t,a) if them else '')
        return bg,may((t-a)/(b-a),*z),d,s0,{}
    return _gan(f,bg)
def MO_(f,k=.55):
    """phủ màu hồi tưởng (nhạt, ngả nâu)"""
    def g(t,a,b):
        n,c,d,s,o=f(t,a,b); return n,c,d,s+rect(-100,-100,W+200,H+200,'#C9B89A',f'opacity="{.22*k/.55:.2f}" style="mix-blend-mode:color"')+rect(-100,-100,W+200,H+200,'#EDE4D0','opacity=".07"'),o
    g.bg=f.bg; return g

# ============ BẢNG ============
I,Im,SN,SNm,SD,SDm,NN,NNm,ND,NDm='nhamong','nhamongmo','sanngay','sanngaymo','sandem','sandemmo','nuongn','nuongnmo','nuongd','nuongdmo'
DC,DCm,GC,NH,KH,KHm,HD,MD,MDm,CH,CHm,NG='doc','docmo','goccay','nhahoang','khe','khemo','hocda','moda','modamo','cho','chomo','nuong'
may_ngoi=('may',760,940,1.7)
def muc(x,y,s,kieu='dung',lat=1): return lambda t,u: cho_(x,y,s,kieu,lat,t)
def ve(*fs): return lambda t,u:''.join(f(t,u) for f in fs)
D2={
 9:[T_(SN,[('ban',520,960,.9,'thuong'),('banu',640,975,.85)],c0=(1.02,960,540),c1=(1.2,1000,520),sau=lambda t,a:khoidong(t,1100,300,1.3,.4),fog=(560,.2))],
 10:[SV(SN,muc(1230,900,1.2,'nam'),fog=(600,.14)),T_(SN,[('me',900,975,1.15),('ba',1500,950,1.2,'thuong','ngoi'),('pao',520,985,1.15),('may',690,990,1.15,'cuoi')],c0=(1.15,960,640),c1=(1.3,900,660)),SV(SN,muc(960,930,1.8,'nam'),c0=(1.3,960,700),c1=(1.5,980,720))],
 11:[T_(I,[('ba',1420,850,1.6,'thuong','ngoi')],c0=(1.02,960,560),c1=(1.16,1060,580)),C('ba',bg=Im,s=2.7,x=1080),T_(I,c0=(1.2,940,420),c1=(1.4,940,480)),C('ba','mim',bg=Im,s=3.2)],
 12:[C('may','huyt',bg=SNm,s=3.1),T_(SN,[('may',960,970,2.0,'huyt')],c0=(1.05,960,600),c1=(1.25,960,620)),C('may','vui',bg=SNm,s=3.6),NAM('may','mim',Im,them=None),C('may','huyt',bg=SNm,s=4.2)],
 13:[T_(I,[('me',780,940,1.55,'cuoi','quy'),('may',1180,950,1.55,'huyt','ngoi')],sau=lambda t,a:coc(970,900,1.0),c0=(1.08,960,640),c1=(1.22,960,660)),C('may','huyt',s=3.3),C('me','cuoi',s=2.9),C('may','vui',s=3.3,x=800),C('pao','vui',s=3.0,x=1120)],
 14:[C('may','huyt',bg=SNm,s=5.0,y=620,them=lambda t,a:khoidong(t,960,760,1.5,.55)),C('may','buon',bg=SNm,s=3.4)],
 15:[T_(SN,[('pao',800,940,1.7,'huyt','ngoi'),('may',1120,950,1.7,'huyt','ngoi')],c0=(1.1,960,640),c1=(1.25,960,660)),C('pao','vui',bg=SNm,x=880),C('may','cuoi',bg=SNm,x=1040),T_(SN,[('pao',900,960,1.8,'vui','ngoi'),('may',1040,965,1.75,'cuoi')],c0=(1.25,960,660),c1=(1.45,960,650))],
 16:[T_(I,[('ba',1350,860,1.55,'thuong','ngoi'),('pao',950,930,1.45,'thuong','ngoi')],c0=(1.08,1100,620),c1=(1.22,1140,640)),C('ba',s=2.9,x=1040,glow=(600,800,700,'#FF8A2E',.2)),C('pao','lo',s=2.9,x=900),C('ba','gian',s=3.3)],
 17:[V(ruot_bep,s=1.0,y=640,glow=('#FF8A2E',.3)),C('ba','mim',s=3.6,y=640,L=((.95,.62,.45),0,.4)),C('pao','lo',s=3.3),B('ba',x=960,s=2.6),C('ba',s=2.8,x=1100),C('pao','buon',s=2.8,x=840)],
}
D3={
 18:[SV(DC,ve(lambda t,u:de_(420,880,1.1)+de_(1460,930,1.3,-1)+de_(1700,840,.9,-1),lambda t,u:cho_(700+260*math.sin(t*1.3),960,.9,'vay',1 if math.cos(t*1.3)>0 else -1,t)),chars=[('may',1100,720,1.4,'huyt')],L='ngay',fog=(800,.2)),C('may','huyt',bg=DCm,s=3.0,L='ngay'),SV(SN,ve(muc(1350,960,1.0,'vay')),chars=[('may',800,900,1.4,'huyt')],fog=(640,.35)),T_(DC,[('pao',760,960,1.4,'vui')],fog=(620,.55),c1=(1.25,800,620))],
 19:[T_(I,[('pao',820,920,1.5,'vui','ngoi'),('may',1010,925,1.5,'huyt','ngoi')],c0=(1.2,930,660),c1=(1.4,930,650)),C('may','huyt',s=3.2,x=1120),C('pao','gian',s=3.0,x=860),NAM('pao','mim',Im,them=lambda t,a:f'<g transform="translate(1180,640) scale(1.7)">{dau("may",mat_="nham",mieng_="noi3")[0]}</g>')],
 20:[T_(NH,c0=(1.02,960,540),c1=(1.3,975,640)),T_(NH,c0=(1.6,780,520),c1=(1.5,1150,560),fog=(700,.2)),C('ba',bg=Im,s=2.9)],
 21:[MO_(T_(DC,[('lu',760,960,1.35,'huyt')],fog=(640,.45),sau=lambda t,a:bong(1350,940,1.3,.85*em((t-a-1.2)/1.2),False))),MO_(C('trai','cuoi',bg=DCm,s=3.0,L='trang')),C('pao','lo',s=3.0)],
 22:[C('ba','gian',s=3.0),V(ruot_bep,y=640,s=1.1),C('ba','mim',s=3.4),C('ba',s=2.8,x=1100)],
 23:[NAM('me','ngu',Im,s=2.5,them=lambda t,a:f'<g transform="translate({1000-60*em((t-a)/3):.0f},660) rotate(115) scale(.7)">{tay_ngua(0,0,1)}</g>'),C('me','ngu',s=4.0,y=640),C('pao','so',s=3.0),C('ba',s=3.0)],
 24:[SV(NH,lambda t,u:lung_(t,900,812,.34,'lu')+lung_(t,975,815,.32,'me')+lung_(t,1050,815,.24,'may'),c0=(1.7,975,700),c1=(2.3,975,720),fog=(860,.14)),T_(NH,c0=(1.05,960,540),c1=(1.3,975,640),fog=(760,.3)),B('lu',bg=Im,L='trang',s=2.2),B('me',bg=Im,L='trang',s=2.2),C('pao','lo',s=3.0)],
 25:[C('pao','so',s=3.6,y=660,glow=(1400,900,800,'#FF8A2E',.2)),E('pao',do=False,uot=False,face='tro',L=((.75,.6,.5),0,0),s=8.0)],
}
D4={
 26:[NAM('may','ngu',Im,chars=[('me',560,930,1.5,'lo','quy')]),NAM('may','khoc',Im,s=2.8,z=((1.1,900,640),(1.3,880,660))),C('me','buon',s=2.8),T_(I,c0=(1.3,500,420),c1=(1.5,420,380),fog=(360,.2)),C('me','nham',s=3.3,x=860)],
 27:[NAM('may','khoc',Im,chars=[('pao',1560,930,1.5,'lo','ngoi')]),C('pao','lo',s=3.0,x=1100),V(lambda t,u:chan_(t,0,0,quan='#34406A'),s=1.0,y=520),C('me','buon',s=2.9,x=860),C('pao','huyt',s=3.0)],
 28:[C('may','mim',s=4.2,y=660,moc=(1.2,'huyt'),L=((.9,.75,.7),50,.4)),E('may',do=False,face='tro',L=((.7,.55,.5),0,0),s=8.0),C('me','khoc',s=3.0)],
 29:[T_(I,[('ba',1620,900,1.35,'gian','ngoi',dict(L=((.45,.42,.45),0,.4)))],c0=(1.2,1400,640),c1=(1.45,1520,660)),C('ba','gian',s=3.0,L=((.5,.45,.5),60,.5))],
 30:[SV(SN,lambda t,u:'',chars=[('pao',1180,960,1.55,'cuoi'),('may',760,970,1.55,'huyt')]),C('may','huyt',bg=SNm,x=820),C('pao','cuoi',bg=SNm,x=1100),T_(NN,[('pao',1100,970,1.4,'vui'),('may',820,975,1.4,'huyt')],c0=(1.1,960,640),c1=(1.25,960,660))],
 31:[T_(CH,[('pao',920,985,1.7,'thuong'),('may',1085,990,1.65,'lo'),('banu',300,930,1.1,'vui'),('ban',1650,930,1.15,'vui')],c0=(1.05,960,620),c1=(1.2,980,660),truoc=lambda t,a:el(1500,330,70,84,'#C9433F',8)+ln('M1500,414 q20,90 -10,200',w=5)),C('may','lo',bg=CHm,s=3.3),NAM('pao','ngu',Im,them=lambda t,a:f'<g transform="translate(1150,700) scale(1.6)">{dau("may",mat_="nham")[0]}</g>'),C('may','tro',s=3.6,L=((.6,.65,.8),50,.5))],
}
D5={
 32:[T_(CH,[('ban',350,940,1.15,'vui'),('banu',700,970,1.2,'cuoi'),('sung',1120,980,1.2,'vui'),('banu',1500,950,1.15,'vui')]),C('sung','cuoi',bg=CHm),C('pao','vui',bg=NNm),V(lambda t,u:tay_ngua(0,0,1)+''.join(el(a,b,40,40,'#C9A24A',7) for a,b in((-30,40),(30,70),(10,0))),bg=NNm,s=1.3)],
 33:[T_(SN,[('me',960,980,1.5,'thuong'),('pao',520,990,1.4)],c0=(1.1,900,660),c1=(1.22,900,660)),C('me',bg=SNm,s=2.9)],
 34:[C('pao','gian',bg=SNm,x=860),T_(SN,[('pao',800,980,1.7,'gian'),('may',1150,985,1.7,'cuoi',"dung",dict(tp=(-80,-10)))],c0=(1.15,960,660),c1=(1.3,960,660)),C('may','vui',bg=SNm,x=1060)],
 35:[T_(NN,c0=(1.02,960,540),c1=(1.2,1060,600),fog=(520,.3)),SV(NN,lambda t,u:'',chars=[('pao',760,980,1.35,'thuong'),('may',960,990,1.35,'vui')],fog=(560,.25)),T_(NN,[('sung',560,990,1.3,'cuoi')],c0=(1.25,620,700),c1=(1.4,600,690),fog=(600,.3)),C('sung','vui',bg=NNm,s=2.8)],
 36:[T_(NN,[('pao',860,980,1.6,'gian'),('may',1070,990,1.6,'lo',"dung",dict(tt=(84,8)))],c0=(1.1,960,660),c1=(1.25,960,660)),C('may','buon',bg=NNm,x=1050),C('pao','gian',bg=NNm,x=880),SV(NN,lambda t,u:'',chars=[('pao',lambda t:700,990,1.5,'gian'),('may',1050,995,1.5,'khoc')])],
 37:[C('may','khoc',bg=NNm,s=3.4),T_(NN,[('may',960,990,1.9,'khoc')],c0=(1.15,960,660),c1=(1.35,960,660),fog=(760,.2)),C('may','huyt',bg=NNm,s=4.0,y=660)],
 38:[C('sung','cuoi',bg=NNm,s=3.2),T_(NN,[('sung',960,980,1.7,'cuoi',"dung",dict(tt=(-150,-30),tp=(150,30)))],c0=(1.1,960,640),c1=(1.25,960,640))],
 39:[C('pao','gian',bg=NNm,s=3.8,y=660,z=(1.1,1.3)),V(lambda t,u:f'<g transform="rotate(-35)">{tay_ngua(0,0,1.3)}</g>',bg=NNm,z=(1.2,1.35))],
 40:[T_(NN,[('may',960,940,2.1,'so','ngoi',dict(mat_='to',mieng_='noi3'))],c0=(1.05,960,620),c1=(1.2,960,640)),C('may','tro',bg=NNm,s=3.6,them=lambda t,a:el(1120,760,70,46,'#E0473A',0,'opacity=".55"')),C('pao','gian',bg=NNm,s=3.0)],
 41:[E('may',do=False,uot=True,face='tro',L=((.85,.82,.8),0,0),bg=NNm),C('may','mim',bg=NNm,s=4.4,y=640)],
 42:[SV(NN,lambda t,u:f'<g transform="translate({1100+180*u:.0f},{900-28*u:.0f}) scale({max(.5,1.4-.17*u):.2f})">{lung_(t,0,0,1,"pao")}</g>',fog=(640,.3)),SV(NG if False else NN,lambda t,u:'',chars=[('may',1500,880,.9,'mim','ngoi')],fog=(620,.55),c0=(1.3,1400,660),c1=(1.6,1470,700)),C('may','mim',bg=NNm,s=3.0),Dn(NN,.55)],
 43:[T_(CH,[('pao',960,990,1.6,'lo'),('ban',420,950,1.2,'vui'),('banu',1500,950,1.2,'cuoi'),('sung',1180,975,1.4,'vui')],c0=(1.05,960,600),c1=(1.22,960,640),sau=lambda t,a:rect(0,0,W,H,'#1A2440',f'opacity="{.55*em((t-a)/6):.2f}"')),C('pao','lo',bg=CHm,s=3.0),V(lambda t,u:tay_ngua(0,0,1)+keo_(0,20,1.0),bg=CHm,s=1.3)],
 44:[SV(DC,lambda t,u:'',chars=[('pao',lambda t:500+(t*170)%900,960,1.5,'lo')],fog=(700,.3),L='trang'),V(lambda t,u:tay_ngua(0,0,1)+keo_(0,30,1.1),bg=DCm,s=1.4,glow=('#8FB4D0',.15))],
 45:[SV(ND,lambda t,u:p('M560,940 l60,110 150,-40 -40,-110Z','#A7743C',9)+''.join(ln(f'M{880+i*8},{1010+i*26} l210,{-12}',c='#5A3B24',w=20) for i in range(3)),fog=(560,.25),c0=(1.2,960,720),c1=(1.45,960,760)),T_(ND,c0=(1.02,960,540),c1=(1.3,1400,620),fog=(560,.35)),C('pao','so',bg=NDm,s=3.0)],
}
duoc=lambda x,y,s,t: ln(f'M{x},{y} v{-150*s:.0f}',c='#5A3B24',w=14*s)+luadong(t,x,y-140*s,s*.7)
def hang_duoc(t,u):
    q=''
    for i in range(14):
        x=120+i*128+30*math.sin(t*.8+i); y=640+110*math.sin(i*.9)+(i%3)*40; q+=bong(x,y+120,.45,.9,False)+duoc(x+30,y+60,.55,t+i)
    return q
D6={
 46:[SV(DC,hang_duoc,fog=(700,.25)),SV(ND,hang_duoc,c0=(1.3,700,700),c1=(1.45,1200,700),fog=(620,.3)),C('me','so',bg=DCm,s=2.9,glow=(600,500,700,'#FF8A2E',.3))],
 47:[C('me','khoc',bg=DCm,s=3.6,y=660,L=((.95,.68,.5),60,.4),glow=(1400,500,700,'#FF8A2E',.3)),E('me',do=False,uot=True,face='buon',bg=DCm,L=((.85,.6,.45),0,0),s=8.0),C('pao','mim',bg=NDm)],
 48:[T_(ND,[('pao',760,990,1.6,'mim'),('me',1300,980,1.4,'khoc')],c0=(1.1,900,660),c1=(1.3,800,660),sau=lambda t,a:duoc(900,900,1.2,t),fog=(600,.3)),C('pao','buon',bg=NDm,s=3.2,glow=(1300,700,600,'#FF8A2E',.25))],
 49:[T_(I,[('me',520,930,1.5,'nham','ngoi',dict(nghieng=14)),('ba',1380,860,1.55,'gian','ngoi'),('pao',960,940,1.4,'lo')],c0=(1.05,960,600),c1=(1.15,900,620)),C('ba','gian',s=3.0)],
 50:[C('ba','gian',s=3.5,y=660,L=((.95,.6,.42),0,.5),glow=(960,1000,700,'#FF8A2E',.3)),C('pao','so',s=3.0,x=880),E('ba',do=False,face='tro',L=((.8,.55,.4),0,0),s=7.5),C('pao','mim',s=3.0),C('ba',s=2.9,x=1100)],
 51:[SV(SD,ve(muc(1150,980,1.2,'dung',-1),lambda t,u:den_bao(700,850,1.0,False,t)),chars=[('pao',850,980,1.55,'lo')]),SV(SD,muc(960,940,1.9,'vay'),c0=(1.3,960,700),c1=(1.45,960,700)),C('pao','lo',bg=SDm)],
 52:[T_(ND,c0=(1.02,960,540),c1=(1.25,960,560),fog=(480,.6)),SV(NG,lambda t,u:lung_(t,960,1000,1.6,'pao')+den_bao(1230,990,1.0,False,t),fog=(520,.4)),C('pao','buon',bg=NDm)],
 53:[C('pao','huyt',bg=NDm,s=4.2,y=640,them=lambda t,a:khoidong(t,980,760,1.2,.5)),T_(ND,c0=(1.15,900,560),c1=(1.35,1100,560),fog=(560,.45)),Dn(ND,.72),C('pao','lo',bg=NDm,s=3.0)],
 54:[SV(ND,muc(960,960,2.4,'gru'),c0=(1.05,960,640),c1=(1.2,1000,660),fog=(700,.2)),SV(ND,muc(700,960,1.8,'cup'),fog=(640,.35)),T_(DC,c0=(1.3,1400,560),c1=(1.6,1560,540),fog=(560,.4)),C('pao','so',bg=NDm)],
 55:[C('pao','la',bg=NDm,s=3.0),SV(NG,ve(muc(820,990,1.3,'gru')),chars=[('pao',1100,930,1.6,'gian')],fog=(640,.3)),C('pao','so',bg=NDm,s=3.4,x=1100)],
 56:[T_(SD,[('ba',960,985,1.75,'gian')],c0=(1.2,960,640),c1=(1.45,960,640),sau=lambda t,a:ln('M850,985 L880,690',c='#5A3B24',w=18)+ln('M1090,780 l80,-70',c='#3A2014',w=22)+el(1176,704,22,18,'#FF7A2A')),C('ba','gian',bg=SDm,s=3.2,glow=(1300,500,600,'#FF6A2E',.3))],
 57:[V(lambda t,u:cua_then(t,u)+ln('M230,520 L250,300',c='#3A2014',w=40)+luadong(t,250,310,.9),s=1.0,y=540),SV(I,lambda t,u:'',chars=[('ba',1000,930,1.7,'nham','ngoi')],c0=(1.15,1000,640),c1=(1.3,1000,660)),NAM('pao','lo',Im,L=((.55,.6,.75),50,.5)),T_(I,c0=(1.5,300,700),c1=(1.8,300,760),mo=None),E('pao',do=False,face='tro',L=((.5,.55,.7),0,0),s=8.0)],
}
def vet(t,u): return rect(0,0,W,H,'#8E7040')+''.join(ln(f'M{560+i*190},{180+25*(i%2)} q{30},{320} {-20},{620}',c='#3A2A18',w=34)+ln(f'M{545+i*190},{200+25*(i%2)} q{30},{320} {-20},{600}',c='#C9A664',w=9) for i in range(4))+p('M0,860 H1920 V1080 H0Z','#5A4330',9)+''.join(el(500+i*97%900,870+i*31%80,14,8,'#8E7040',4) for i in range(30))
D7={
 58:[T_(SN,[('su',820,980,1.55,'thuong'),('me',1250,975,1.4,'lo')],fog=(600,.3)),C('su',bg=SNm,s=2.8),T_(SN,[('su',520,960,1.6,'mim','quy')],c0=(1.2,700,700),c1=(1.45,620,720))],
 59:[SV(SN,vet,c0=(1.0,960,540),c1=(1.2,960,600)),C('su','gian',bg=SNm,s=3.2),SV(SN,vet,c0=(1.4,800,520),c1=(1.7,860,560))],
 60:[C('me','gian',bg=Im,x=1100),C('ba','mim',s=3.0,x=860),C('pao','mim',s=3.0,y=730,nghieng=14),C('su',s=2.9),C('ba',s=3.2),T_(I,[('me',560,940,1.5,'lo'),('ba',1350,860,1.55,'thuong','ngoi'),('su',980,945,1.55,'gian'),('pao',1650,935,1.3,'mim')])],
 61:[V(lambda t,u:mam_cung(t,u),s=1.0,y=600),SV(I,lambda t,u:mam_cung(t,u) and f'<g transform="translate(960,790) scale(.62)">{mam_cung(t,u)}</g>',chars=[('su',480,930,1.55,'thuong'),('me',1520,920,1.45,'lo','quy')]),C('su','thuong',s=2.9)],
 62:[V(lambda t,u:mam_cung(t,u,0,em((u-.8)/.5)),s=1.05,y=640),C('su','so',s=2.9,x=840),V(lambda t,u:mam_cung(t,u,0,1),x=700,s=1.3,y=700)],
 63:[V(lambda t,u:mam_cung(t,u,em((u-1.0)/.4),1),x=700,s=1.5,y=620),V(lambda t,u:el(0,190,330,50,'#96643C',9)+ga_(0,150,3.2,1),s=1.0,y=620),C('me','so',s=3.0)],
 64:[C('su','so',s=3.2,L=((.8,.8,.85),50,.4)),T_(I,[('su',900,950,1.8,'so'),('me',1350,940,1.45,'khoc','quy')],c0=(1.05,960,600),c1=(1.2,960,620)),C('me','so',s=3.0)],
 65:[SV(SD if False else SN,lambda t,u:lung_(t,960,1000,1.8,'lu'),fog=(600,.35)),T_(SN,[('su',960,975,1.8,'gian')],c0=(1.15,960,640),c1=(1.4,960,620)),C('me','khoc',s=3.0),C('ba','nham',s=3.0),C('pao','mim',s=3.0),C('pao','gian',s=3.6)],
}
D8={
 66:[T_(SN,[('ban',420,950,1.3,'buon','ngoi'),('banu',820,970,1.35,'buon','ngoi'),('ban',1150,955,1.25,'mim','ngoi'),('me',1520,975,1.45,'nham','ngoi')],sau=lambda t,a:''.join(ln(f'M{x},990 l90,-26',c='#3A2014',w=16) for x in(560,980))),C('ban','buon',bg=SNm,s=2.8),C('me','nham',bg=SNm,s=3.0)],
 67:[C('me','nham',s=3.0,y=640,them=lambda t,a:p('M760,860 q200,-90 400,0 l60,240 h-520Z','#34406A',10)+ln('M820,900 q140,60 280,0',c='#B8453C',w=14)),E('me',do=False,face='tro',L=((.6,.55,.55),0,0),s=8.0),C('me','khoc',s=3.3)],
 68:[T_(I,[('pao',940,930,1.6,'so')],c0=(1.4,940,620),c1=(1.6,940,600),sau=lambda t,a:p('M1000,80 h130 v900 h-130Z','#3A261C',9)),V(lambda t,u:tay_ngua(0,0,1,'#C9A184')+keo_(0,30,1.0)+''.join(f'<path d="M{a},{80+((u*.3+i*.4)%1)*200:.0f} q-12,20 0,30 q12,-10 0,-30z" fill="#D98A2B" stroke="{K}" stroke-width="4"/>' for i,a in enumerate((-70,20,80))),s=1.3),C('pao','khoc',s=3.2)],
 69:[T_(I,[('ba',1300,860,1.55,'ngu','ngoi',dict(nghieng=16)),('pao',560,940,1.45,'lo','quy')],c0=(1.05,900,600),c1=(1.2,640,640)),V(cua_then,s=.9),SV(I,muc(1500,930,1.2,'nam',-1),chars=[('pao',900,940,1.45,'mim','quy')]),C('pao','mim',s=3.0)],
 70:[SV(DC,lambda t,u:den_bao(1040,800,.9,False,t),chars=[('pao',lambda t:700+(t*30)%400,940,1.4,'lo')],fog=(720,.4),L='trang'),SV(DC,lambda t,u:chan_(t,960,780,lac=30),c0=(1.0,960,540),c1=(1.1,960,560),fog=(860,.35)),T_(GC,[('pao',600,980,1.3,'lo')],fog=(720,.45)),T_(GC,[('pao',1600,970,1.2,'so')],fog=(700,.55),c0=(1.15,1100,600),c1=(1.3,1300,620))],
 71:[SV(GC,lambda t,u:''.join(el(1180+360*math.cos(i*.52),965+80*math.sin(i*.52),20,9,'#14120F',0,'opacity=".9"')+''.join(el(1180+360*math.cos(i*.52)+o,965+80*math.sin(i*.52)-12,5,4,'#14120F') for o in(-12,0,12)) for i in range(12)),c0=(1.35,1180,780),c1=(1.6,1180,830)),C('pao','so',bg=DCm,s=3.0),V(lambda t,u:p('M-160,0 C-180,-90 180,-90 160,0Z','#4C6B57',10)+ln('M-100,-40 L0,0 L100,-40',c='#1F3A34',w=22),bg=Im,s=1.3)],
 72:[C('pao','buon',bg=DCm,s=3.3),T_(GC,[('pao',760,975,1.5,'huyt')],fog=(720,.4),c1=(1.25,800,640)),C('pao','huyt',bg=DCm,s=4.0,y=640,them=lambda t,a:khoidong(t,980,760,1.2,.5)),C('pao','khoc',bg=DCm,s=3.6)],
 73:[V(lambda t,u:den_bao(0,80,3.0,u>.8,t,max(.18,1-.3*u)),bg=DCm,glow=('#7BE3CF',.18)),C('pao','so',bg=DCm,s=3.0,L=((.45,.8,.75),0,.4)),V(lambda t,u:den_bao(0,80,2.4,True,t,.18),bg=DCm,glow=('#7BE3CF',.1))],
 74:[Dn(GC,.45),T_(GC,fog=(520,.75),c0=(1.1,960,560),c1=(1.3,900,560)),C('pao','so',bg=DCm,s=3.4,L=((.55,.62,.8),0,.4)),E('pao',do=False,face='tro',bg=DCm,L=((.55,.62,.8),0,0),s=8.0)],
 75:[SV(GC,lambda t,u:lung_(t,1400,985,1.0,'may'),fog=(900,.2),c0=(1.05,1000,600),c1=(1.5,1350,800)),B('may',bg=DCm,L='trang',s=1.9,cui=30),V(lambda t,u:chan_(t,0,0,chi=1,quan='#34406A'),bg=DCm,s=.95,y=480,glow=('#8FB4D0',.12)),C('pao','khoc',bg=DCm,s=3.0)],
 76:[C('may','vui',bg=DCm,s=3.4,L=((1.0,.86,.82),0,.3),y=680,moc=(0,'vui')),C('may','cuoi',bg=DCm,s=4.4,y=640,L=((1.0,.86,.82),0,.3)),E('may',do=False,face='tro',bg=DCm,L=((.95,.8,.75),0,0),s=8.0),C('pao','vui',bg=DCm,s=3.0)],
 77:[T_(GC,[('may',960,985,2.0,'cuoi',"dung",dict(tt=(150,20),tp=(-150,-20)))],fog=(780,.25),c0=(1.15,960,660),c1=(1.3,960,660)),SV(GC,lambda t,u:lung_(t,960,1000,1.7,'pao'),fog=(780,.3)),CONG(DC,mat_='nham',di=False,c0=(1.3,960,500),c1=(1.5,960,480))],
}
D9={
 78:[CONG(DC,mat_='nham',face='vui',c0=(1.02,960,560),c1=(1.14,960,540)),SV(DC,lambda t,u:den_bao(1100-60*u,830,.7,False,t),chars=[('pao',lambda t:1000-(t*22)%300,920,1.1,'vui')],fog=(700,.45),L='trang'),CONG(DC,mat_='nham',face='vui',c0=(1.3,960,500),c1=(1.4,900,480))],
 79:[CONG(DC,mat_='tro',c0=(1.7,1120,450),c1=(1.95,1140,440)),CONG(DC,mat_='tro',face='lo'),C('pao','lo',bg=DCm,s=3.2)],
 80:[SV(DC,lambda t,u:chan_(t,960,480,quan='#34406A',lac=26),c0=(1.0,960,540),c1=(1.15,960,620)),C('pao','lo',bg=DCm,s=3.0),CONG(DC,mat_='nham',c0=(1.8,1100,440),c1=(2.0,1120,430),face='so')],
 81:[CONG(DC,mat_='tro',bong_=True,face='lo',c0=(1.0,960,560),c1=(1.08,960,560)),SV(DC,lambda t,u:''.join(bong(260+i*350,920-(i%2)*60,1.0-(i%2)*.2,.8) for i in range(5)),fog=(800,.4),c0=(1.02,960,600),c1=(1.3,700,700)),CONG(DC,mat_='tro',face='mim',bong_=True,c0=(1.6,1080,460),c1=(1.9,1120,440))],
 82:[CONG(DC,mat_='tro',face='so',di=False,c0=(1.35,960,500),c1=(1.6,960,470)),C('pao','so',bg=DCm,s=3.8,y=660,L=((.55,.6,.8),0,.4))],
 83:[SV(DC,hang_duoc,fog=(720,.2),c0=(1.3,960,660),c1=(1.5,960,700)),T_(DC,[('me',960,990,1.7,'khoc',"dung",dict(tt=(140,20),tp=(-140,-20))),('ban',420,950,1.2,'la'),('banu',1500,950,1.2,'la')],sau=lambda t,a:duoc(720,900,1.0,t)+duoc(1300,900,1.0,t+2),c0=(1.05,960,620),c1=(1.25,960,620)),C('me','khoc',bg=DCm,s=3.2,glow=(600,500,700,'#FF8A2E',.3))],
 84:[T_(SD,[('me',900,940,1.8,'khoc','quy'),('may',1060,945,1.7,'nham'),('ban',420,950,1.2,'vui'),('banu',1550,955,1.2,'cuoi')],c0=(1.1,960,660),c1=(1.3,960,660)),C('me','khoc',bg=SDm,s=3.0),C('may','tro',bg=SDm,s=3.0),C('pao','nham',bg=SDm,s=3.0)],
 85:[T_(SD,[('ba',1300,930,1.7,'gian',"dung",dict(tt=(96,0),tp=(-96,0)))],c0=(1.4,1250,660),c1=(1.6,1300,660),glow=(1300,780,500,'#FFA23E',.35)),C('ba','gian',bg=SDm,s=3.2,L=((.85,.7,.55),0,.4)),C('me','gian',bg=SDm,s=3.0),C('may','cuoi',bg=SDm,s=3.0,L=((.6,.68,.85),50,.5))],
 86:[SV(SD,muc(700,990,2.0,'vay'),c0=(1.15,800,700),c1=(1.3,820,720)),SV(I,muc(960,940,2.0,'cup',-1),c0=(1.15,960,700),c1=(1.3,900,720)),SV(I,lambda t,u:cho_(1500,862,.7,'nam',-1,t)+el(1500,740,200,24,'#000',0,'opacity=".3"'),c0=(1.5,1450,780),c1=(1.9,1500,810)),C('may','cuoi',s=3.2,L=((.6,.68,.85),50,.5))],
 87:[T_(SD,[('me',960,930,1.75,'vui'),('may',1070,890,1.3,'cuoi'),('ba',660,940,1.6,'so')],c0=(1.25,900,640),c1=(1.45,940,620),glow=(960,760,500,'#FFA23E',.3)),V(lambda t,u:p('M-700,240 H700 V300 H-700Z','#7A5030',10)+f'<g transform="translate({-260+420*em(u/1.6):.0f},{-90*math.sin(3.14*kep(u/1.6)):.0f})">'+p('M-90,-420 L-50,80 H70 L110,-420Z','#1E1B24',10)+p('M-70,80 C-90,200 140,220 150,150 L60,80Z','#F2CDAA',10)+'</g>',bg=SDm,y=640,s=1.0,glow=('#FFA23E',.3))],
 88:[C('ba','nham',bg=SDm,s=3.3,y=720,nghieng=12,L=((.8,.68,.55),0,.4)),SV(SD,lambda t,u:f'<g transform="translate(1180,{960}) rotate({-84*em((u-.6)/.6):.0f})">{ln("M0,0 v-280",w=30)}{ln("M0,0 v-280",c="#7A5030",w=18)}</g>',chars=[('ba',920,975,1.7,'buon')],c0=(1.3,1000,700),c1=(1.45,1040,720))],
}
def la_toc(t,a): return la_(t,960,900,int(8+min(60,(t-a)*14)),330)
D10={
 89:[T_(I,[('me',820,930,1.6,'vui','quy'),('may',1120,935,1.65,'cuoi','ngoi')],sau=la_toc,c0=(1.12,960,660),c1=(1.3,960,680)),V(lambda t,u:la_(t,0,0,int(10+min(70,u*16)),300),s=1.2,y=640),C('me','vui',s=3.0),C('may','vui',s=3.2,them=lambda t,a:la_(t,960,420,9,150,11))],
 90:[T_(I,[('may',960,930,1.9,'vui','ngoi')],sau=lambda t,a:coc(960,930,1.5),c0=(1.15,960,660),c1=(1.3,960,660)),C('may','cuoi',s=3.2),V(lambda t,u:f'<g transform="rotate({-64*em((u-.5)/.7):.0f})">{coc(0,0,2.6)}</g>'+''.join(el(60+i*26%90,(u*300+i*47)%240+20,14,12,'#E3C56A',4) for i in range(12) if u>1.0)+f'<g transform="translate(0,360) scale(.8)">{ruot_bep(t,u)}</g>',s=.85,y=440,glow=('#FF8A2E',.3)),C('pao','so',s=3.0)],
 91:[C('may','cuoi',s=3.4,L=((.7,.6,.6),0,.4),them=lambda t,a:f'<g transform="translate(975,{1200-430*em((t-a)/.9):.0f}) scale(.62)">{tay_ngua(0,0,1,"#C9A184")}</g>'),E('may',do=True,bg=Im,s=8.5)],
}
D11={
 92:[T_(SN,[('sung',420,980,1.45,'cuoi')],c0=(1.2,560,680),c1=(1.35,540,690),fog=(560,.4)),C('sung','vui',bg=SNm,s=2.9,L=((.8,.82,.86),0,0))],
 93:[T_(SN,[('may',1150,975,1.6,'vui',"dung",dict(nghieng=18))],c0=(1.25,1100,680),c1=(1.45,1100,680),fog=(560,.35)),C('may','cuoi',bg=SNm,nghieng=16),T_(SN,[('sung',600,980,1.5,'lo'),('may',1150,975,1.5,'cuoi')]),C('may','cuoi',bg=SNm,s=3.6,L=((.7,.74,.84),0,0))],
 94:[C('sung','so',bg=SNm,s=3.4),SV(SN,lambda t,u:f'<g transform="translate({560-90*em(u/1.5):.0f},{960}) rotate({-34*em((u-.6)/.5):.0f}) scale(1.5)"><g transform="translate(0,-180)">{nv("sung",mat_="to",may_="lo",mieng_="so",tt=(150,20),tp=(-150,-20))}</g></g>'+el(470,975,60,26,'#6A6F76',7),c0=(1.25,620,700),c1=(1.4,520,700),L='ngay')],
 95:[C('may','huyt',bg=SNm,s=4.4,y=640,L=((.66,.7,.84),50,.5)),C('sung','khoc',bg=SNm,s=3.4),SV(SN,lambda t,u:el(520,960,60,22,'#5A3B24',8),chars=[('sung',lambda t:900-(t*260)%500,960,1.2,'khoc')],L='ngay'),C('may','cuoi',bg=SNm,s=3.0)],
 96:[T_(SD,c0=(1.9,330,560),c1=(2.4,330,560),fog=(620,.3),sau=lambda t,a:rect(338,575,26,22,'#FFB04A')),C('pao','so',bg=SDm,s=3.0)],
 97:[SV(ND,lambda t,u:duoc(520+40*math.sin(t*3),900,1.2,t)+duoc(1500-50*math.sin(t*2.6),880,1.0,t+1),chars=[('banu',700,985,1.35,'so'),('sung',1000,975,1.5,'huyt',"dung",dict(mat_='nham'))],fog=(620,.3)),C('banu','so',bg=NDm,s=2.9,glow=(600,500,700,'#FF8A2E',.3)),C('sung','huyt',bg=NDm,s=3.6,moc=None),C('sung','ngu',bg=NDm,s=3.0)],
 98:[T_(SD,[('ban',lambda t:250+(t*60)%500,980,1.25,'so',"dung",dict(nghieng=-14)),('banu',1650,975,1.2,'mim')],fog=(640,.25)),SV(SD,lambda t,u:p('M430,780 h24 v230 h-24Z','#5A3B24',8)+''.join(f'<path d="M-44,0 Q0,-30 44,0 Q0,30 -44,0Z" fill="#4C7A3A" stroke="{K}" stroke-width="6" transform="translate({442+a},{790+b}) rotate({r+5*math.sin(t*2+a)})"/>' for a,b,r in((-30,0,30),(30,10,-30),(0,30,90),(-14,-24,-10),(22,-18,40))),c0=(1.5,520,800),c1=(1.9,470,800))],
}
D12={
 99:[T_(SN,[('may',960,975,1.9,'tro','ngoi',dict(nghieng=18))],c0=(1.1,960,660),c1=(1.3,960,670),L_=None) if False else T_(SN,[('may',960,975,1.9,'tro','ngoi',dict(nghieng=18))],c0=(1.1,960,660),c1=(1.3,960,670)),C('may','tro',bg=SNm,nghieng=18,L=((.8,.84,.9),0,0)),SV(SN,lambda t,u:ln('M1180,930 l40,-20',w=8),chars=[('me',500,960,1.35,'thuong','quy'),('ba',960,930,1.35,'thuong','ngoi'),('pao',1430,975,1.3,'lo')],L='ngay_mua'),C('may','cuoi',bg=SNm,s=3.8,nghieng=22)],
 100:[C('ba','khoc',s=2.9,x=1100),T_(I,[('may',420,920,1.3,'tro','ngoi',dict(L=((.4,.4,.5),0,.4),nghieng=12))],c0=(1.4,460,680),c1=(1.7,420,680)),C('ba','so',s=3.2,x=900),V(lambda t,u:f'<g transform="rotate(176)">{tay_ngua(0,0,1.3,"#D9AE8E")}</g>',bg=Im,s=1.1),C('may','huyt',s=3.2,L=((.45,.45,.6),0,.4))],
 101:[T_(I,[('me',560,930,1.6,'lo','quy'),('may',1000,900,1.8,'tro')],sau=lambda t,a:chau(1000,900,1.3)+khoidong(t,900,780,1.3,.5)+khoidong(t+2,1120,780,1.2,.5),c0=(1.1,940,640),c1=(1.28,960,640)),C('may','tro',s=3.2,them=lambda t,a:khoidong(t,720,1000,1.6,.4)+khoidong(t+3,1220,1000,1.6,.4)),C('me','lo',s=3.0),C('pao','so',s=3.0)],
 102:[V(lambda t,u:chan_(t,0,0,chi=-1,quan='#34406A'),s=1.0,y=500),V(lambda t,u:chi_(0,0,2.2,False),s=1.0,y=540),V(lambda t,u:chi_(0,0,2.2,True),s=1.0,y=540)],
 103:[T_(SN,[('pao',760,975,1.6,'thuong','quy')],sau=lambda t,a:p('M960,930 h160 v60 h-160Z','#8A5B35',8)+ln(f'M900,{800+90*abs(math.sin(t*2.4)):.0f} l110,90',c='#59615F',w=20),c0=(1.15,900,660),c1=(1.3,900,660)),C('pao','tro',bg=SNm)],
 104:[T_(I,[],c0=(1.02,960,560),c1=(1.2,1500,660),sau=lambda t,a:f'<g filter="url(#lq)"></g>'+lung_(t,1530,800,1.0,'may')),B('may',L=((.7,.66,.66),0,.4),s=2.0),C('pao','so',s=3.0),B('may',z=(1.2,1.45),s=2.4)],
 105:[C('may','cuoi',s=3.4,nghieng=20,L=((.75,.7,.75),60,.5)),C('pao','so',s=3.6),E('may',do=True,s=8.0),C('may','vui',s=4.0,y=640,L=((.75,.7,.75),60,.5)),C('pao','khoc',s=3.0)],
 106:[NAM('me','cuoi',Im,s=2.5,L=((.62,.68,.82),50,.5),them=lambda t,a:f'<g transform="translate(560,640) scale(1.75)">{dau("may",mat_="mo",mieng_="noi1" if int(t*6)%2 else "noi3",nghieng=30)[0]}</g>'),C('me','nham',s=3.4,L=((.62,.68,.82),50,.5)),C('me','la',s=3.4)],
 107:[C('me','vui',s=3.8,y=660,them=lambda t,a:''.join(el(960+i*150,640,74,56,'#3A2430',0,'opacity=".28"') for i in(-1,1))),C('pao','lo',s=3.0),C('me','cuoi',s=3.2)],
 108:[NAM('pao','tro',Im,L=((.5,.55,.72),50,.5)),NAM('me','ngu',Im,s=2.5,L=((.55,.6,.78),50,.5),them=lambda t,a:f'<g transform="translate(560,600) scale(1.7)">{dau("may",mat_="mo",mieng_="noi1" if int(t*3)%2 else "thuong",nghieng=34)[0]}</g>'+f'<g transform="translate(850,640) rotate(100) scale(.55)">{tay_ngua(0,0,1,"#C9D2D0")}</g>'),E('may',do=True,s=8.0),E('pao',do=False,face='tro',L=((.45,.5,.68),0,0),s=8.0)],
}
D13={
 109:[B('may',L='lua_phai',rung=.6),NAM('me','ngu',Im,L=((.55,.6,.78),50,.5)),T_(I,[],sau=lambda t,a:lung_(t,520,930,1.15,'may'),c0=(1.04,960,560),c1=(1.25,700,660))],
 110:[T_(DC,c0=(1.5,1600,560),c1=(1.8,1660,540),fog=(560,.3),sau=lambda t,a:bong(1690,600,.6,.8)),T_(ND,c0=(1.25,900,600),c1=(1.45,900,620),sau=lambda t,a:bong(960,760,.9,.85),fog=(640,.3)),T_(SD,sau=lambda t,a:bong(430,900,1.25,.9),c0=(1.3,600,720),c1=(1.5,520,740),fog=(700,.25)),SV(SD,lambda t,u:''.join(el(360+i*130,1000-(i%2)*24,24,13,'#14120F')+''.join(el(360+i*130+o,983-(i%2)*24,6,5,'#14120F') for o in(-14,0,14)) for i in range(int(min(10,2+u*4)))),c0=(1.4,960,820),c1=(1.6,1000,840)),C('pao','so',bg=SDm,s=3.0,glow=(1400,800,600,'#FFA23E',.3))],
 111:[SV(SD,lambda t,u:ga_(760,990,1.5,1,0)+ga_(1150,1010,1.3,1,0)+ga_(960,940,1.2,1,0),c0=(1.6,960,850),c1=(1.9,900,880)),V(lambda t,u:ga_(0,120,3.4,1,0),bg=SDm,s=1.0,glow=('#8FB4D0',.15))],
 112:[T_(SD,[('ba',760,980,1.65,'lo',"dung",dict(tp=(-86,0))),('me',1120,975,1.55,'gian',"dung",dict(nghieng=14))],c0=(1.2,940,660),c1=(1.4,940,660),glow=(960,760,500,'#FFA23E',.25)),C('ba','lo',bg=SDm,x=860,L=((.8,.68,.55),0,.4)),C('me','gian',bg=SDm,x=1060,L=((.8,.68,.55),0,.4))],
 113:[T_(I,[('may',1130,930,1.5,'tro'),('me',960,950,1.75,'mim'),('ba',480,940,1.6,'lo')],c0=(1.15,960,640),c1=(1.3,1040,620)),E('may',do=True,s=8.0),C('me','buon',s=3.0)],
 114:[T_(I,[('ba',1320,860,1.55,'thuong','ngoi'),('pao',920,930,1.5,'khoc','quy')],c0=(1.15,1100,660),c1=(1.3,1100,660),sau=lambda t,a:el(1180,860,34,42,'#F4EBD6',7)+coc(1500,880,.9)),C('ba','gian',s=3.0),C('pao','khoc',s=3.3),MO_(C('may','khoc',bg=NNm,s=3.2))],
 115:[C('ba','nham',s=3.4,L=((.8,.58,.42),0,.5),glow=(960,1100,700,'#FF8A2E',.22)),V(lambda t,u:ruot_bep(t,u),y=680,s=.8,toi='#000'),C('ba','mim',s=3.2),C('pao','so',s=3.0)],
 116:[C('pao','so',s=3.8,y=660,z=(1.05,1.3)),C('ba',s=3.0,x=1080),C('ba','gian',s=3.3),C('pao','khoc',s=3.0)],
 117:[MO_(SV(HD,lambda t,u:'',chars=[('may',960,880,1.9,'khoc','ngoi',dict(tt=(160,-90),tp=(-160,90)))],L='trang',c0=(1.1,960,620),c1=(1.35,960,660))),MO_(C('may','khoc',bg=KHm,s=3.6,L='trang',them=lambda t,a:f'<g transform="translate(900,860) rotate(30) scale(.8)">{tay_ngua(0,0,1)}</g><g transform="translate(1040,860) rotate(-30) scale(.8)">{tay_ngua(0,0,1,lat=-1)}</g>')),C('pao','khoc',s=3.0,y=800,nghieng=22)],
 118:[T_(I,[('ba',1080,880,1.75,'thuong','ngoi',dict(tt=(70,30))),('pao',900,950,1.55,'khoc','quy')],c0=(1.25,960,660),c1=(1.45,940,660)),C('ba',s=3.0,x=1060),C('pao','lo',s=3.0,x=860),C('ba','gian',s=3.3),C('pao','so',s=3.2),V(ruot_bep,y=640,s=1.0)],
}
D14={
 119:[C('ba','buon',s=3.0,them=lambda t,a:chi_(960,900,.8,mau='#B9887F')),V(lambda t,u:tay_ngua(0,0,1,'#D9AE8E')+chi_(0,40,.8,mau='#B9887F'),s=1.3),C('ba','thuong',s=3.3)],
 120:[MO_(T_(NN,[('bebe',760,985,1.8,'gian',"dung",dict(tp=(-150,-20))),('beem',1180,990,1.8,'khoc')])),MO_(C('beem','vui',bg=NNm)),C('ba','buon',s=3.0),MO_(SV(NN,lambda t,u:cay_truc(1500,1000,1.0)+cay_truc(300,1000,.9),chars=[('beem',960,980,1.4,'so')],c0=(1.1,960,620),c1=(1.3,960,640),fog=(700,.35),L='ngay_mua')),V(lambda t,u:tay_ngua(0,0,1,'#D9AE8E'),s=1.2),MO_(C('beem','cuoi',bg=NNm,s=3.6))],
 121:[MO_(T_(I,[],sau=lambda t,a:lung_(t,560,930,1.15,'may')+nam(t,'bebe',1500,800,1.15,mat_='to',mieng_='buon'))),MO_(B('may',L='lua_phai',s=2.1)),C('ba','khoc',s=3.0),V(ruot_bep,y=660,s=.9),MO_(C('bebe','so',bg=Im,s=3.2)),C('ba','nham',s=3.4)],
 122:[MO_(NAM('bebe','so',Im,s=2.6,L=((.6,.66,.82),50,.5),them=lambda t,a:p('M600,640 C700,520 1150,520 1330,720 L1360,900 H560Z','#3F5F78',10))),C('ba','khoc',s=3.0),V(ruot_bep,y=660,s=.9),C('pao','buon',s=3.0),C('ba','buon',s=3.3),MO_(E('beem',do=True,s=8.0))],
 123:[V(lambda t,u:tay_ngua(0,0,1.1,'#F2CDAA',True)+f'<g transform="translate(-260,250) rotate(60) scale(.8)">{tay_ngua(0,0,1,"#D9AE8E")}</g>',s=1.1,y=460),C('ba','thuong',s=3.0),C('pao','so',s=3.0),T_(I,[('ba',1100,880,1.7,'buon','ngoi'),('pao',880,940,1.55,'lo','quy')],c0=(1.25,980,660),c1=(1.45,980,660))],
}
D15={
 124:[T_(I,[('ba',940,880,1.65,'nham','ngoi'),('pao',520,950,1.4,'lo','quy')],sau=lambda t,a:cho_(300,960,.9,'dung',1,t),c0=(1.02,900,600),c1=(1.18,900,620)),C('ba','mim',s=3.0),C('ba','thuong',s=3.3),C('pao','so',s=3.0),SV(I,muc(960,960,1.8,'dung'),c0=(1.3,960,720),c1=(1.45,1000,720))],
 125:[C('ba','huyt',s=4.6,y=640,L=((.9,.66,.5),0,.4)),T_(I,[('ba',940,880,1.65,'huyt','ngoi')],c0=(1.2,940,640),c1=(1.5,940,620)),C('pao','so',s=3.0)],
 126:[NAM('me','ngu',Im,s=2.5,L=((.55,.6,.78),50,.5),them=lambda t,a:f'<g transform="translate(610,620) rotate({-64*em((t-a)/1.6):.0f}) scale(1.75)">{dau("may",mat_="ma" if t-a>.7 else "nham",mieng_="thuong",giot=False)[0]}</g>'),E('may',do=True,s=8.5),C('may','tro',s=3.6,nghieng=64,L=((.55,.6,.8),0,.4)),SV(SD,lambda t,u:''.join(bong(x,y,s,.85*em((u-i*.2)/.6)) for i,(x,y,s) in enumerate(((220,900,1.0),(520,860,.8),(1500,880,1.1),(1760,940,1.3),(960,620,.5),(1230,610,.5),(760,640,.45))))),T_(SD,c0=(1.2,1230,560),c1=(1.4,1230,500),sau=lambda t,a:bong(1100,380,.7,.9)+bong(1420,360,.6,.8),fog=(700,.3))],
 127:[SV(SD,lambda t,u:''.join(bong(1700-((u*260+i*330)%1500),960-(i%2)*70,.9,.8) for i in range(5))+cho_(560-u*30,985,1.0,'vay',-1,t)+lung_(t,330,985,1.0,'pao'),fog=(760,.3),c0=(1.02,900,600),c1=(1.12,800,620)),SV(DC,lambda t,u:cho_(1100+u*40,960,1.0,'dung',1,t),chars=[('pao',lambda t:760+(t*50)%200,955,1.4,'so')],fog=(740,.3),L='trang'),C('pao','so',bg=DCm,s=3.0)],
}
ba_bong=lambda t,u:lung_(t,900,812,.34,'lu')+lung_(t,975,815,.32,'me')+lung_(t,1050,815,.24,'may')
def quay_dau(t,u):
    q=''
    for n,x,k in(('lu',420,2.2),('banu',960,2.2),('trai',1500,2.1)):
        q+=lung_(t,x,1150,k,'lu' if n!='banu' else 'me') if u<1.0 else lung_(t,x,1150,k,'lu' if n!='banu' else 'me').split(f'<g transform="translate(0,-232)')[0]+'</g>'+f'<g transform="translate({x},{1150-232*k}) scale({k*.95})">{dau(n,mat_="ma",mieng_="thuong",giot=False)[0]}</g>'
    return q
D16={
 128:[SV(NH,lambda t,u:ba_bong(t,u)+cho_(560,880,.5,'cup',1,t),chars=[('pao',450,900,.8,'lo')],fog=(860,.25),c0=(1.05,900,600),c1=(1.35,950,680),L='trang'),SV(DC,muc(1080,960,1.3,'cup'),chars=[('pao',960,950,1.6,'so')],L='trang',fog=(760,.35)),SV(NH,ba_bong,c0=(2.0,975,720),c1=(2.8,975,730))],
 129:[SV(NH,quay_dau,c0=(1.0,960,540),c1=(1.1,960,560),L='trang'),C('pao','so',bg=DCm,s=3.4),SV(NH,quay_dau,c0=(1.3,960,620),c1=(1.45,960,640),L='trang')],
 130:[C('lu','huyt',bg=DCm,s=3.6,L=((.5,.6,.7),0,.3),moc=None),C('banu','huyt',bg=DCm,s=3.6,L=((.5,.6,.7),0,.3)),C('trai','huyt',bg=DCm,s=3.6,L=((.5,.6,.7),0,.3))],
 131:[C('pao','mim',bg=DCm,s=4.0,y=640,them=lambda t,a:f'<path d="M975,{770+30*em((t-a)/2):.0f} q-12,20 0,30 q12,-10 0,-30z" fill="#B8332A" stroke="{K}" stroke-width="4"/>'),V(lambda t,u:tay_ngua(0,0,1,'#F2CDAA',True),bg=DCm,s=1.2,glow=('#8FB4D0',.15)),SV(DC,lambda t,u:den_bao(1220,920,.8,False,t)+bong(330,900,.8,.75*em(u/1.5)),chars=[('pao',960,960,1.4,'so')],L='trang',fog=(760,.3)),C('pao','so',bg=DCm,s=3.0)],
 132:[T_(SD,c0=(1.5,1230,620),c1=(1.8,1230,640),glow=(1230,700,400,'#FFA23E',.3),fog=(640,.35)),SV(DC,lambda t,u:''.join(bong(420+i*180-u*90,920-(i%2)*50,.8,.75) for i in range(3)),L='trang',fog=(780,.4)),C('ba','huyt',s=4.0,y=660,L=((.8,.55,.4),0,.5)),C('pao','lo',bg=DCm,s=3.0),C('ba','khoc',s=3.3,L=((.7,.5,.4),0,.5),moc=None)],
 133:[SV(DC,lambda t,u:cho_(700+min(500,u*130),970,1.5,'vay',1,t),L='trang',fog=(760,.3)),SV(GC,lambda t,u:cho_(1300+min(350,u*110),990,1.0,'vay',1,t),chars=[('pao',760,975,1.3,'thuong')],fog=(780,.35)),SV(KH,muc(960,930,1.8,'vay'),c0=(1.15,960,700),c1=(1.3,960,700),L='trang')],
}
D17={
 134:[SV(KH,lambda t,u:den_bao(1060,900,.8,False,t),chars=[('pao',930,940,1.0,'so')],L='trang',c0=(1.0,960,540),c1=(1.1,960,560)),T_(KH,c0=(1.5,420,420),c1=(1.5,1500,420)),C('pao','so',bg=KHm,s=3.2),T_(KH,c0=(1.3,960,360),c1=(1.6,1600,420))],
 135:[HOC('me','khoc'),HOC('me','khoc',z=2.8,ry=230),C('pao','la',bg=KHm,s=3.0)],
 136:[C('pao','so',bg=KHm,s=3.2),SV(KH,lambda t,u:cho_(700,950,1.3,'gru',1,t),chars=[('pao',1000,945,1.5,'so',"dung",dict(tt=(150,20)))],L='trang',c0=(1.2,880,700),c1=(1.35,880,700)),V(lambda t,u:p('M-90,300 L-100,80 C-150,30 -160,-40 -120,-40 L-66,14 L-60,-100 C-50,-130 -26,-118 -28,-86 L-22,-20 L-12,-128 C-6,-158 24,-154 22,-122 L20,-22 L38,-114 C46,-142 74,-134 68,-104 L58,-10 L82,-74 C94,-98 120,-84 108,-58 C90,10 92,60 66,110 L60,300Z','#DCE6E2',9),bg=KHm,s=1.4,glow=('#7BE3CF',.16))],
 137:[HOC('ba','buon',cx=1500),HOC('ba','nham',ry=230,z=2.8),C('pao','khoc',bg=KHm,s=3.3,y=760,nghieng=16),V(lambda t,u:f'<g transform="rotate(64)">{den_bao(0,60,2.0,False,t)}</g>'+''.join(el(120+i*40+u*20,150+i*14,26-i*3,10,'#D9A93F',4) for i in range(5)),bg=KHm)],
 138:[V(lambda t,u:tay_ngua(0,0,1.2,'#F2CDAA',True),bg=KHm,s=1.3,glow=('#FFB24A',.35)),C('pao','lo',bg=KHm,s=3.0,glow=(1300,800,600,'#FFA23E',.3))],
 139:[SV(KH,lambda t,u:cho_(830,930,1.3,'dung',1,t),L='trang',c0=(1.6,930,780),c1=(2.0,940,800)),SV(KH,muc(960,940,2.0,'dung'),c0=(1.0,960,600),c1=(1.15,960,620),L='trang'),C('pao','tro',bg=KHm,s=3.0),T_(KH,c0=(2.2,930,840),c1=(3.0,930,840))],
 140:[SV(HD,lambda t,u:p('M640,930 C620,860 800,860 790,930Z','#4C6B57',10)+ln('M660,900 L715,925 L770,900',c='#1F3A34',w=18),c0=(1.02,960,600),c1=(1.3,800,800),L='trang'),V(lambda t,u:p('M-160,0 C-180,-90 180,-90 160,0Z','#4C6B57',10)+ln('M-100,-40 L0,0 L100,-40',c='#1F3A34',w=22),bg=KHm,s=1.5),T_(HD,c0=(1.1,960,520),c1=(1.6,960,520)),Dn(HD,.5)],
 141:[C('may','vui',bg=KHm,s=3.2,L=((.95,.82,.8),0,.3)),SV(KH,lambda t,u:lung_(t,620,1000,1.6,'pao'),chars=[('may',1260,945,1.45,'cuoi',"dung",dict(tt=(150,20),tp=(-150,-20)))],L='trang',fog=(800,.25)),C('pao','mim',bg=KHm,s=3.6)],
 142:[SV(HD,lambda t,u:'',chars=[('pao',760,975,1.8,'khoc','quy')],L='trang',c0=(1.1,860,700),c1=(1.3,860,700)),C('pao','khoc',bg=KHm,s=3.4),C('pao','khoc',bg=KHm,s=4.2,y=660)],
 143:[T_(HD,c0=(1.3,960,540),c1=(1.9,960,540)),Dn(HD,.45)],
 144:[C('pao','huyt',bg=KHm,s=4.2,y=640,them=lambda t,a:khoidong(t,980,760,1.2,.5)),C('pao','nham',bg=KHm,s=3.2),T_(HD,c0=(1.5,960,540),c1=(2.0,960,540))],
 145:[SV(HD,lambda t,u:''.join(f'<g transform="translate({960+s*150},{900-120*em(u/2.5):.0f}) scale({.75*s},.75)">{tay_ngua(0,0,1,"#D9B89C")}</g>' for s in(-1,1)),c0=(1.15,960,640),c1=(1.35,960,660),L='trang'),C('may','khoc',bg=KHm,s=3.6,L=((.62,.64,.82),40,.4),them=lambda t,a:''.join(ln(f'M{a_},{b_} l40,18',c='#7A3A34',w=8) for a_,b_ in((760,720),(1100,650),(900,820)))),C('pao','khoc',bg=KHm,s=3.2),C('may','huyt',bg=KHm,s=4.4,y=640,L=((.62,.64,.82),40,.4))],
 146:[T_(HD,[('pao',880,940,1.8,'khoc','ngoi'),('may',1070,945,1.6,'mim','ngoi')],c0=(1.15,960,660),c1=(1.35,960,660),sau=lambda t,a:p('M820,880 q170,-60 360,0 l20,90 h-400Z','#2F3550',10)),C('may','lo',bg=KHm,s=3.3,L=((.66,.64,.8),40,.4)),V(lambda t,u:chan_(t,0,0,dep=(1,0),chi=1,quan='#34406A')+''.join(ln(f'M{a},{b} l30,14',c='#A8332A',w=7) for a,b in((-190,40),(150,90),(200,-10))),bg=KHm,s=.95,y=480),C('may','mim',bg=KHm,s=3.4,them=lambda t,a:f'<g transform="translate(975,860) scale(.62)">{tay_ngua(0,0,1,"#D9B89C")}</g>'),C('pao','vui',bg=KHm,s=3.2),C('may','vui',bg=KHm,s=3.4)],
}
D18={
 147:[SV(SN,lambda t,u:p('M1160,760 h150 v-200 h-150Z','#120B08',9),chars=[('pao',520,975,1.2,'lo')],L='ngay_mua',fog=(600,.3)),CONG(SN,mat_='nham',den=False,face='lo',c0=(1.1,960,560),c1=(1.3,960,520)),T_(I,[('me',1380,840,1.65,'nham','ngoi')],sau=lambda t,a:la_(t,1380,800,50,130),c0=(1.3,1340,640),c1=(1.5,1360,650))],
 148:[C('me','so',s=3.2,x=1060),V(lambda t,u:la_(t,0,0,60,300),s=1.2,y=640),C('me','khoc',s=3.6),T_(I,[('me',780,950,1.7,'khoc','quy'),('pao',1180,945,1.5,'khoc'),('may',1060,860,1.2,'lo')])],
 149:[B('ba',L=((.7,.72,.8),0,.4),s=2.3),T_(I,[],sau=lambda t,a:lung_(t,430,930,1.3,'ba'),c0=(1.1,700,620),c1=(1.45,430,720)),B('ba',z=(1.15,1.4),s=2.6,L=((.6,.62,.75),0,.4)),C('ba','huyt',s=3.4,L=((.55,.58,.72),0,.4)),C('pao','buon',s=3.0)],
}
D19={
 150:[NAM('may','khoc',Im,chars=[('me',520,930,1.55,'lo','quy')],them=lambda t,a:cho_(1560,860,.75,'nam',-1,t)+coc(760,870,.6)),C('me','lo',s=2.9),V(lambda t,u:chan_(t,0,0,quan='#34406A')+el(110,206,18,22,'#2A1A20',7)+el(246,206,18,22,'#2A1A20',7),s=.95,y=480),NAM('me','tro',Im,L=((.55,.6,.78),50,.5),them=lambda t,a:f'<g transform="translate(830,800) rotate(20) scale(.6)">{tay_ngua(0,0,1)}</g>')],
 151:[T_(I,[('may',760,940,1.6,'lo','quy')],sau=lambda t,a:lung_(t,470,930,1.3,'ba'),c0=(1.2,640,700),c1=(1.45,590,700)),C('may','huyt',s=3.2,x=1000),B('ba',them=lambda t,a:f'<g transform="translate(1150,760) rotate(-24) scale(1.9)">{dau("may",mat_="nham",mieng_="noi3")[0]}</g>')],
 152:[B('ba',s=2.3,rung=.35),V(lambda t,u:el(0,200,380,60,'#C9B17E',9)+(f'<path d="M0,{-260+430*kep(u/1.4)**2:.0f} q-30,50 0,70 q30,-20 0,-70z" fill="#BFE8F0" stroke="{K}" stroke-width="7"/>' if u<1.4 else f'<ellipse cx="0" cy="190" rx="{30+80*kep(u-1.4):.0f}" ry="{8+18*kep(u-1.4):.0f}" fill="#7FA8B8" opacity=".8"/>'),s=1.0,y=600),C('may','buon',s=3.2)],
 153:[T_(I,[('ba',1000,900,1.7,'huyt','ngoi'),('may',800,945,1.6,'lo','quy',dict(tp=(-110,0)))],c0=(1.25,900,660),c1=(1.45,900,650)),C('ba','nham',s=3.6,them=lambda t,a:f'<g transform="translate(990,800) rotate(-70) scale(.6)">{tay_ngua(0,0,1)}</g>')],
 154:[T_(SD,[('pao',720,980,1.6,'buon')],c0=(1.2,800,660),c1=(1.4,700,670),fog=(620,.35)),T_(NH,c0=(1.3,960,600),c1=(1.6,975,660),fog=(760,.35)),V(lambda t,u:tay_ngua(0,0,1.2,'#F2CDAA',True),bg=SDm,s=1.2,glow=('#8FB4D0',.15)),C('pao','mim',bg=SDm,s=3.2),C('may','huyt',bg=SNm,s=3.2),MO_(C('may','vui',bg=NNm,s=3.2))],
}
D20={155:[T_(MD,[('pao',620,990,1.45,'buon'),('may',420,995,1.35,'buon')],c0=(1.02,960,560),c1=(1.2,820,680),fog=(620,.3)),C('pao','buon',bg=MDm,s=3.0),SV(MD,lambda t,u:el(960,700-40*abs(math.sin(u*1.6)),64,38,'#8A8E92',9),chars=[('pao',560,990,1.5,'mim')],c0=(1.3,900,760),c1=(1.5,940,760))]}
D21={
 156:[T_(MD,c0=(1.1,960,560),c1=(1.2,1060,540),fog=(660,.3),sau=lambda t,a:''),SV(SN,lambda t,u:'',chars=[('maylon',lambda t:960,975,1.8,'cuoi')],c0=(1.15,960,640),c1=(1.3,960,640)),C('maylon','vui',bg=SNm,s=3.0),C('maylon','huyt',bg=SNm,s=3.2),SV(DC,lambda t,u:f'<g transform="translate({900+u*70:.0f},{860+u*14:.0f})">{lung_(t,0,0,.9,"may")}</g>',L='ngay',fog=(720,.35))],
 157:[T_(I,[('paogia',1180,900,1.7,'buon','ngoi')],c0=(1.05,1000,600),c1=(1.25,1150,640)),C('paogia','buon',s=2.8),T_(SD,c0=(1.02,960,560),c1=(1.25,1230,620),fog=(600,.45)),C('paogia','thuong',s=3.0,L='trang')],
 158:[C('paogia','la',s=3.2),T_(I,[('paogia',900,930,1.75,'la')],c0=(1.15,900,620),c1=(1.3,800,620)),C('paogia','huyt',s=3.8,y=660)],
 159:[V(lambda t,u:cua_then(t,u,tay=True),s=.95,y=540),V(dien_thoai,s=1.15,y=540,glow=('#BFE0F0',.25),toi='#05060A'),C('paogia','so',s=3.0,L=((.6,.75,.9),0,.4))],
 160:[C('paogia','so',s=3.8,y=660,L=((.55,.6,.8),0,.4)),E('paogia',do=False,face='tro',L=((.55,.6,.8),0,0),s=8.0),V(cua_then,s=1.1,toi='#000'),C('paogia','so',s=3.0,L=((.5,.55,.72),0,.4))],
 161:[V(lambda t,u:cua_then(t,u,sang=True),s=1.0,y=380,toi='#000'),V(lambda t,u:rect(-1100,-700,2200,1500,'#030305')+rect(-700,150,1400,190,'#8FA6B8')+p('M-700,330 H700 V360 H-700Z','#2A2018',6)+''.join(p(f'M{a-44},150 L{a-40},250 C{a-70},330 {a+70},330 {a+40},250 L{a+44},150Z','#C9D2D0',9)+''.join(el(a+o,296,9,11,'#C9D2D0',5) for o in(-30,-10,10,30)) for a in(-90,90)),s=1.0,y=560,toi='#000',z=(1.02,1.3),glow=('#7BE3CF',.05))],
}
BANG={2:D2,3:D3,4:D4,5:D5,6:D6,7:D7,8:D8,9:D9,10:D10,11:D11,12:D12,13:D13,14:D14,15:D15,16:D16,17:D17,18:D18,19:D19,20:D20,21:D21}
