"""Cảnh 119–178 (đoạn 27–40): "Đắc" trở về."""
from kit import *
from canh_b import nam_chong
K={}
C_='#140C0A'
def cho_(x,y,s=1.0,hu=True,run=0,cup=False,flip=False):
    """con chó vàng; hu=True: ngửa cổ tru; cup: nằm bẹp run"""
    def f(t,u):
        X=x+run*math.sin(t*43)
        than=el(0,30 if cup else 0,150,70 if cup else 80,'#B8813A',10)+''.join(ln(f'M{a},60 L{a},{104 if cup else 140}',c=C_,w=42)+ln(f'M{a},60 L{a},{104 if cup else 140}',c='#B8813A',w=28) for a in(-100,-40,50,100))
        than+=ln(f'M140,0 q{50 if not cup else 10},{-90 if not cup else 60} {20},{-130 if not cup else 100}',c=C_,w=34)+ln(f'M140,0 q{50 if not cup else 10},{-90 if not cup else 60} 20,{-130 if not cup else 100}',c='#B8813A',w=20)
        rot=-52-6*math.sin(t*5) if hu else (18 if cup else 0)
        dau=p('M-56,-30 C-60,-90 40,-96 56,-40 L60,10 C30,44 -30,44 -56,20Z','#B8813A',10)+p('M-50,-60 L-84,-116 L-20,-80Z M30,-74 L66,-120 L60,-52Z','#8A5A24',8)+p('M-56,-10 L-130,6 L-120,42 L-50,26Z','#C8955A',9)+el(-128,14,14,11,C_,0)+el(-20,-36,9,11,C_,0)+el(20,-38,9,11,C_,0)
        if hu: dau+=p('M-60,30 L-124,56 L-46,44Z','#5A1A18',6)
        s_=than+f'<g transform="translate(-140,{20 if cup else -30}) rotate({rot:.1f})">{dau}</g>'
        return f'<g filter="url(#f_{LS[0]})"><g transform="translate({X:.1f},{y}) scale({-s if flip else s},{s})">{el(0,142,210,24,"#000",0,"opacity=\".35\"")}{s_}</g></g>'
    return f
def gia(x,y=1050,s=1.8,bieu='cuoi',vai=None,**k):     # "Đắc" giả toàn thân
    return N('dacgia',x,y,s,bieu,vai,**k)
def mgia(x=960,y=440,s=3.3,bieu='cuoi',vai=None,xanh=0.0,**k):    # cận "Đắc" giả: không chớp mắt
    return M('dacgia',bieu,vai,x=x,y=y,s=s,chop_=False,xanh=xanh,**k)
def dan_lang(xs,y=1010,s=1.25,bieu='cuoi',vo=False,ns=('lang1','lang2','lang3')):
    def f(t,u):
        r=''
        for i,x in enumerate(xs):
            d=abs(math.sin(t*7+i))*40 if vo else 0
            r+=N(ns[i%len(ns)],x,y-(i%2)*24,s,bieu,flip=x>960,**({'voi_trai':(x-8-d,y-290*s),'voi_phai':(x+8+d,y-290*s)} if vo else {}))(t,u)
        return r
    return f
# ---- đoạn 27 ----
K[119]=[B('lang',cho_(1330,920,1.25),cho_(520,860,.75,flip=True),N('man',900,900,.9,'so',di=(760,900),dur=2),N('lang1',1080,880,.85,'so'),lambda t,u:toi_(.28,'#2A0A18'),z=(1.02,1.16),at=(1100,700),amb='dem_lang')]
K[120]=[B('cong_lang',gia(960,880,.95,di=(960,960),dur=4),O(lambda t,u:'',0,0),suong(720,.2),lambda t,u:V_.g(0,0,1,''),z=(1.05,1.55),at=(960,700),to=(960,640))]
K[120]=[B('cong_lang',lambda t,u:gia(960,830+200*em(u/5),.8+.75*em(u/5),di=None)(t,u),suong(900,.16),z=(1.02,1.12),at=(960,620))]
K[121]=[B('cong_lang',mgia(vai='GIA',bieu='cuoi'),z=(1.02,1.2),at=(960,470))]
K[122]=[B('cong_lang',dan_lang((230,480,1460,1710),vo=True),gia(1000,1050,1.75,'cuoi'),N('man',850,1050,1.75,'khoc',voi_phai=(1010,640),voi_trai=(990,700),nghieng=14),z=(1.02,1.14),at=(960,640))]
K[123]=[B('cong_lang',M('man','khoc',x=760,y=560,s=2.5,rot=20),mgia(x=1100,y=380,s=2.9,liec=14),O(lambda t,u:p('M-300,-1100 h90 v2200 h-90Z','#1A120A',9),300,540,1.0),z=(1.0,1.2),at=(1000,440),to=(1080,400))]
# ---- đoạn 28 ----
K[124]=[B('san_chieu',gia(760,1050,1.75,'cuoi','GIA',dang='quy',voi_phai=(1030,840),voi_trai=(960,900)),N('bong',1340,1020,1.75,'so'),z=(1.04,1.14),at=(1000,680))]
K[125]=[B('san_chieu',N('bong',900,1150,2.6,'so','BONG',liec=0),N('man',1190,1330,4.1,'so',bong=False),z=(1.06,1.2),at=(920,600))]
K[126]=[B('san_chieu',dan_lang((260,520,1500,1760),vo=False,s=1.35),gia(960,1060,1.9,'thuong'),z=(1.0,1.12),at=(960,560)),('Nó thì không',B('san_chieu',mgia(bieu='thuong',liec=0),lambda t,u:toi_(.3*em(u/1.5)),z=(1.06,1.3),at=(960,420)))]
# ---- đoạn 29 ----
def ngoeo(y=640,hit=0.0):
    def f(t,u):
        k=em(u/.9)
        return (O(lambda t2,u2:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.5),760-40*(1-k),y+80,1.0,r=64)(t,u)
               +O(lambda t2,u2:V_.ban_tay(NV['bong']['da'],NV['bong']['ao'],cong=.7),1150+160*(1-k),y+40,.68,r=-78)(t,u))
    return f
K[127]=[B('nha_dac',ngoeo(),Q(960,600,500,350,.2),z=(1.04,1.18),at=(960,620))]
K[128]=[B('nha_dac',mgia(x=820,y=430,s=3.0,bieu='nham',rot=16),O(lambda t,u:V_.ban_tay(NV['bong']['da'],NV['bong']['ao'],cong=.35),1300,800,.95,r=-62,di=(1500,940,1150,740),dur=1.2),
         lambda t,u:''.join(ln(f'M{1110-i*36},{660-i*40} q-40,-10 -70,-46',c='#E8F0F0',w=7,e=f'opacity="{.7*abs(math.sin(u*3+i)):.2f}"') for i in range(3)),z=(1.03,1.18),at=(960,560))]
K[129]=[B('nha_dac',N('man',760,1060,2.0,'cuoi',nghieng=-10,voi_trai=(950,720),voi_phai=(1020,760)),N('bong',930,1040,1.8,'khoc',di=(1230,930),dur=.8),gia(1500,1060,1.8,'thuong',dang='quy',flip=True),z=(1.05,1.16),at=(960,660))]
# ---- đoạn 30: giếng làng ----
def gieng_(t,u):
    return (p('M-330,0 C-320,200 320,200 330,0Z','#6A6258',12)+el(0,0,332,88,'#8A8478',11)+el(0,4,276,68,'#0A1418',9)+''.join(ln(f'M{x},40 v{90-abs(x)*.12:.0f}',c='#4A443C',w=7) for x in range(-270,280,90)))
def mat_nuoc(t,u): return el(0,0,900,500,'#0C1C24',0)+el(0,0,900,500,'#2A4A54',0,'opacity=".6"')
def gon(u,a=1.0): return ''.join(f'<ellipse cx="0" cy="0" rx="{120+((u*.5+i/4)%1)*800:.0f}" ry="{(120+((u*.5+i/4)%1)*800)*.55:.0f}" fill="none" stroke="#A8D0D8" stroke-width="7" opacity="{a*.5*(1-(u*.5+i/4)%1):.2f}"/>' for i in range(4))
def gau(t,u): return p('M-190,-60 L-150,190 H150 L190,-60Z','#7A5A34',12)+el(0,-60,190,56,'#2A4A58',11)+el(20*math.sin(t*3),-62,90,22,'#7AA8B8',0)+''.join(ln(f'M-186,{y} H186',c='#3A2A14',w=16) for y in(10,130))+ln('M-170,-70 Q0,-330 170,-70',c=C_,w=20)+ln('M0,-200 V-700',c='#B8A070',w=14)
K[130]=[B('gieng',O(gieng_,960,860,1.0),N('sang',640,1010,1.5,'thuong',voi_phai=(820,720),nghieng=14),gia(1330,1010,1.55,'cuoi',flip=True),O(gau,900,720,.45),suong(850,.24),z=(1.02,1.16),at=(960,700))]
def bong_nuoc(cua='sang',ke=False,hon_u=1.0):
    def f(t,u):
        w=8*math.sin(t*2.2)*max(0,1-u/hon_u)
        r=M('sang','so',x=640+w,y=560,s=2.0,ls='lanh',o=.85)(t,u)
        if ke: r+=O(lambda t2,u2:V_.ke_gay(t2),1350-w,1330,1.55,o=.95*em(u/.8),ls='lanh')(t,u)
        else: r+=M('dacgia','cuoi',x=1320-w,y=520,s=2.0,ls='lanh',o=.85*em((u-1.0)/.8),chop_=False)(t,u)
        return r
    return f
def nuoc_(*lop,a=1.0): return B('toi',O(mat_nuoc,960,560,1.2,loc=False),*lop,lambda t,u:V_.g(960,540,1.0,gon(u,a)),lambda t,u:toi_(.22,'#0C2430'),
        lambda t,u:'<ellipse cx="960" cy="540" rx="1120" ry="650" fill="none" stroke="#3A342C" stroke-width="240"/><ellipse cx="960" cy="540" rx="1000" ry="530" fill="none" stroke="#8A8478" stroke-width="34"/>',z=(1.02,1.14),at=(960,540),amb='dem_lang')
K[131]=[nuoc_(bong_nuoc(),a=1.0)]
K[132]=[nuoc_(bong_nuoc(ke=True),giot(960,0,620,1.6,0,2.0),a=.5),('không phải thằng Đắc',nuoc_(O(lambda t,u:V_.ke_gay(t,mat=1),960,1440,2.3,ls='lanh'),a=.6))]
K[133]=[B('gieng',mgia(x=960,y=440,s=3.3,bieu='cuoi'),suong(900,.24),z=(1.12,1.02),at=(960,450),rung=.0)]
# ---- đoạn 31: bữa rượu mừng ----
def mam_ruou(x=960,y=930):
    def f(t,u):
        s=V_.g(0,0,1.0,V_.mam_com())+''.join(V_.g(a,b,.22,V_.bat(False)) for a,b in((-260,40),(-60,80),(240,40),(90,-40)))+V_.g(330,-90,.7,V_.hu_(t,0) if False else p('M-40,-110 h80 l10,60 c60,40 50,120 -10,140 h-80 c-60,-20 -70,-100 -10,-140Z','#5A3A2A',9))
        return f'<g filter="url(#f_lua)">{V_.g(x,y,.85,s)}</g>'
    return f
def ban_ruou(*them,ng_gia='cuoi',vai_gia=None,bieu_s='thuong',vai_s=None):
    return [N('lang1',250,1010,1.45,'cuoi',dang='quy'),N('lang2',1720,1010,1.45,'cuoi',dang='quy',flip=True),N('lang3',540,900,1.2,'cuoi',dang='quy'),gia(800,960,1.55,ng_gia,vai_gia,dang='quy'),
            N('sang',1160,960,1.55,bieu_s,vai_s,dang='quy',flip=True),N('man',1420,900,1.2,'thuong',dang='quy',flip=True),mam_ruou(960,940),den(960,870,.55)]
K[134]=[B('nha_dac',*ban_ruou(),z=(1.0,1.16),at=(960,620))]
def diem_(t,u):
    k=kep((u-.3)/.2); return ''.join(ln(f'M0,0 l{60*math.cos(a)*k:.0f},{60*math.sin(a)*k-20:.0f}',c='#FFE090',w=7,e=f'opacity="{max(0,1-(u-.3)*1.2):.2f}"') for a in [i*.63 for i in range(10)])
K[135]=[B('nha_dac',mgia(x=960,y=430,s=3.1,bieu='nham'),O(lambda t,u:V_.thuoc(t,u>.6,.75),1090,690,1.1,r=-12),O(diem_,1200,660,1.6,loc=False),
         O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.6),960,960,.95,r=20),Q(1200,660,260,220,.45),z=(1.03,1.16),at=(1000,560))]
K[136]=[B('nha_dac',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.05),820,780,1.35,r=58,run=2),O(lambda t,u:V_.khoi(t,0,0,1.0,'#E8E4DC',5,.7),1500,800,1.0,loc=False),Q(820,720,500,360,.2),z=(1.02,1.18),at=(860,640)),
       ('hút trọn một điếu',B('nha_dac',M('sang','sung',x=960,y=440,s=3.3,liec=-12,chop_=False),khoi_(400,760,1.4),z=(1.04,1.18)))]
K[137]=[B('nha_dac',mgia(x=960,y=430,s=3.7,bieu='nham',vai='GIA'),z=(1.04,1.2),at=(960,620))]
K[138]=[B('nha_dac',M('sang','so',x=640,y=430,s=2.7),O(lambda t,u:V_.g(0,0,1,V_.bat(False))+el(30*math.sin(t*19),-24,110,20,'#C8D8E0',0,'opacity=".8"')+''.join(el(150+i*30,40+260*((u*1.1+i*.3)%1),9,14,'#C8D8E0',3) for i in range(3)),1240,760,1.1,run=7),
         O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.75),1280,940,.8,r=-20,run=7),z=(1.03,1.15),at=(1000,620))]
# ---- đoạn 32 ----
K[139]=[B('nha_dac',*ban_ruou(ng_gia='cuoi',vai_gia='GIA',bieu_s='so'),tay((900,620),(1010,560),(1130,645),'dacgia',3.6),z=(1.08,1.24),at=(980,680))]
def vach_bong(*n_):
    return B('nha_dac',*n_,den(960,1000,.8),lambda t,u:toi_(.2),z=(1.02,1.14),at=(960,520))
K[140]=[vach_bong(bong(gia(720,1150,2.4,'cuoi',nghieng=14),N('sang',1180,1150,2.4,'so',flip=True,nghieng=12),o=.7,x=0,y=0),M('sang','so','SANG',x=1180,y=620,s=1.9,liec=-10))]
def mong_vai(y=520):
    def f(t,u):
        k=em(u/1.0)
        return (O(lambda t2,u2:p('M-760,420 C-700,0 -300,-120 0,-110 C340,-120 700,40 760,420Z',NV['sang']['ao'],13),900,700,1.0)(t,u)
               +O(lambda t2,u2:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.45+.35*k,mong_=.3+.7*k),1000,y+40*k,1.15,r=196,run=1.5)(t,u))
    return f
K[141]=[B('nha_dac',mong_vai(),z=(1.03,1.2),at=(960,640)),('Nó cười rất hiền',B('nha_dac',mgia(x=960,y=430,s=3.3,bieu='cuoi'),Q(960,420,600,400,.2),z=(1.03,1.12))),
       ('Ngủ say',B('nha_dac',mgia(x=960,y=440,s=4.1,bieu='cuoi',vai='GIA'),lambda t,u:toi_(.3),z=(1.05,1.18),at=(960,440)))]
K[142]=[B('nha_dac',*ban_ruou(vai_gia=None,bieu_s='sung'),z=(1.14,1.0),at=(1080,640),to=(960,560))]
# ---- đoạn 33: bát cà muối ----
K[143]=[B('nha_dac',N('man',660,1050,1.8,'cuoi','MAN',dang='quy',voi_phai=(960,800)),gia(1330,1050,1.8,'cuoi',dang='quy',flip=True),mam_ruou(960,960),O(lambda t,u:V_.ca_muoi(),960,790,.55,di=(900,720,1060,830),dur=1.6),z=(1.08,1.2),at=(980,740))]
K[144]=[B('nha_dac',mgia(x=960,y=430,s=3.2,bieu='so',run=1.4),O(lambda t,u:V_.ca_muoi(),960,800,1.2,di=(960,960,960,740),dur=1.2,run=3),z=(1.03,1.2),at=(960,560))]
K[145]=[B('nha_dac',mgia(x=760,y=470,s=3.0,bieu='gian',rot=26,run=9,nhai=1.0),O(lambda t,u:V_.manh_bat()+V_.g(0,-60,1,''.join(el((i*61)%500-250,-30-240*em(u*1.8)*(.3+(i%5)/6)+200*u*u,9,7,'#F4F0E4',3) for i in range(30))),1330,860,1.1),O(lambda t,u:V_.ca_muoi(),1100,900,.6,di=(1000,660,1560,930),dur=.9,r=40),z=(1.06,1.16),at=(1000,620),rung=.0)]
K[146]=[B('nha_dac',O(lambda t,u:V_.ca_muoi(),960,620,3.6,r=0,di=(760,620,960,620),dur=1.2),Q(960,620,600,420,.25),z=(1.04,1.22),at=(960,620)),
       ('Đã ngậm ngải',B('nha_tu',lambda t,u:toi_(.3),M('tu','gian',x=960,y=440,s=3.4,ls='lanh',nhai=.4),z=(1.02,1.14),at=(960,440),amb='dem_lang'))]
def com_tay(t,u): return el(0,0,90,64,'#F4F0E4',10)+''.join(el((i*43)%130-65,(i*29)%90-45,10,6,'#D8D0B8',0) for i in range(14))
K[147]=[B('nha_dac',mgia(x=960,y=470,s=3.0,bieu='nham',rot=0,nhai=.9),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.7),780,900,1.05,r=44+10*0,run=6),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.7),1150,900,1.05,r=-44,run=6),
         O(com_tay,960,760,1.5,run=8),I(V_.bat,True,x=960,y=950,s=1.0),z=(1.04,1.2),at=(960,640))]
# ---- đoạn 34: Mận kể bên giếng ----
def chau(x,y): return O(lambda t,u:p('M-260,-20 C-230,130 230,130 260,-20Z','#8A7A5A',11)+el(0,-20,260,62,'#2A4A58',10)+p(f'M{-160+16*math.sin(t*6)},-30 C-60,-90 80,-80 180,-26 C80,20 -60,20 -160,-30Z',NV['dacgia']['ao'],8)+''.join(el((i*71)%480-240,-40-((i*13)%40),12,10,'#E8F0F4',3) for i in range(14)),x,y,1.0)
K[148]=[B('gieng',N('man',800,940,1.8,'buon','MAN',dang='quy',voi_phai=(980,780),voi_trai=(920,790),nghieng=16),chau(1000,900),N('sang',1540,1060,1.75,'buon',flip=True),z=(1.02,1.16),at=(960,660))]
K[149]=[B('gieng',O(lambda t,u:p(f'M-420,-80 C-200,{-190+20*math.sin(t*6):.0f} 200,-170 420,-60 L360,140 C100,80 -140,200 -400,120Z',NV['dacgia']['ao'],13)+ln('M-300,0 q200,-60 300,20 t300,-30',c='#1C2A24',w=15),960,720,1.0,run=3),
         O(lambda t,u:V_.ban_tay(NV['man']['da'],NV['man']['ao'],cong=.9),760,760,.95,r=132,run=7),O(lambda t,u:V_.ban_tay(NV['man']['da'],NV['man']['ao'],cong=.9),1180,760,.95,r=-132,run=7),z=(1.04,1.18),at=(960,700)),
       ('Đêm anh ấy không',B('nha',*nam_chong('man',y=800,chop_=False),mgia(x=1120,y=420,s=2.2,bieu='nham',rot=-24),z=(1.04,1.18),at=(860,580),amb='dem_lang'))]
K[150]=[B('gieng',M('man','khoc','MAN',x=960,y=440,s=3.3,liec=10),suong(900,.2),z=(1.03,1.18),at=(960,440))]
def vat_ao(t,u):
    w=8*math.sin(u*4)
    s=p(f'M620,{860+w} C720,790 800,930 900,{855-w} C1000,790 1090,930 1180,{850+w} L1200,{940+w} C1090,1010 1000,880 900,{945-w} C800,1010 720,880 610,{945+w}Z',NV['dacgia']['ao'],12)
    s+=ln(f'M700,{840+w} q60,60 -10,100 M860,{850-w} q70,50 0,100 M1040,{850-w} q70,50 0,100',c='#1C2A24',w=13)
    return s+''.join(el(760+i*78+((i*31)%40),960+120*((u*1.3+i*.29)%1),7,13,'#BFD8E8',3) for i in range(5))
K[151]=[B('gieng',M('sang','buon',x=960,y=380,s=2.5,liec=16,rot=12),F('am',vat_ao,O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.9),600,900,.72,r=98,run=4),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.9),1215,900,.72,r=-98,run=4)),z=(1.02,1.12),at=(940,640))]
# ---- đoạn 35: gà nhà Mận ----
def long_ga(u_off=0.0,n=40,roi_=True):
    def f(t,u):
        R=random.Random(23); s=''
        for i in range(n):
            x=R.randint(100,1820); y=R.randint(200,1000); r=R.randint(-80,80)
            if roi_: y=(y+u*(30+i%5*14))%1000; x+=20*math.sin(u*2+i)
            s+=f'<g transform="translate({x:.0f},{y:.0f}) rotate({r+20*math.sin(u*3+i):.0f})">'+p('M-34,0 C-10,-16 24,-12 38,0 C22,12 -8,14 -34,0Z','#F4F0E4',4)+ln('M-44,0 H30',c='#8A8478',w=3)+'</g>'
        return f'<g filter="url(#f_{LS[0]})">{s}</g>'
    return f
def chuong_ga(x,y): return F('am',O(lambda t,u:p('M-260,-190 H260 V150 H-260Z','#1A120A',11)+''.join(ln(f'M{a},-190 V150',c='#8A6A38',w=16) for a in range(-250,120,62))+p('M-300,-180 L0,-300 L300,-180Z','#5A4420',11)+f'<g transform="translate(130,-190) rotate({58+4*math.sin(u*2):.1f})">'+p('M0,0 H130 V330 H0Z','#3A2A14',9)+ln('M30,0 V330 M75,0 V330',c='#8A6A38',w=14)+'</g>',x,y,1.0))
K[152]=[B('san_ngay',chuong_ga(960,760),long_ga(),lambda t,u:toi_(.14,'#1A2A4A'),z=(1.02,1.18),at=(960,660))]
K[153]=[B('san_ngay',N('man',900,1050,1.85,'sung','MAN',voi_phai=(1010,700),voi_trai=(830,700)),I(lambda:p('M-150,-40 C-130,60 130,60 150,-40Z','#B89450',11)+el(0,-40,150,40,'#D8C080',9)+''.join(el((i*37)%220-110,-44+(i*11)%30-15,8,5,'#F0D870',0) for i in range(30)),x=930,y=720,r=18),long_ga(n=20),z=(1.04,1.16),at=(940,620))]
K[154]=[B('san_ngay',gia(1000,1060,1.95,'cuoi','GIA',dang='quy',voi_phai=(1010,640)),O(lambda t,u:ln('M-70,10 L80,-30',c=C_,w=12)+ln('M-70,10 L80,-30',c='#E8D070',w=6),1055,635,1.0),long_ga(n=14),z=(1.06,1.22),at=(1000,640))]
K[155]=[B('san_ngay',O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],mong_=.45),940,680,1.45,r=10),O(lambda t,u:p('M-60,0 C-20,-30 50,-24 90,-2 C40,18 -10,26 -60,0Z','#FFFFFF',5)+ln('M-80,4 H70',c='#8A8478',w=4),1010,330,1.0,r=-34),Q(1010,330,260,200,.3,'#FFF0D0'),z=(1.02,1.3),at=(980,420))]
# ---- đoạn 36: đêm ăn gạo sống ----
def bo4(x,y,s=1.6,quay=0.0,di=None,an=True):
    """"Đắc" bò bốn chân: thân người, chống hai tay"""
    def f(t,u):
        X=x if not di else di[0]+(di[1]-di[0])*em(u/2.0)
        c=NV['dacgia']; g_=abs(math.sin(t*6))*14 if an else 0
        s_=ron._ong('M120,-150 L190,-40 L150,40',62,C_)+ron._ong('M120,-150 L190,-40 L150,40',46,c['quan'])
        s_+=p('M-170,-170 C-60,-280 120,-270 180,-150 C140,-60 -40,-70 -170,-90Z',c['ao'],11)
        s_+=ron._ong('M-110,-150 Q-190,-70 -170,30',56,C_)+ron._ong('M-110,-150 Q-190,-70 -170,30',40,c['ao'])+el(-172,40,30,22,c['da'],7)
        s_+=ron._ong('M-60,-130 Q-90,-40 -60,40',56,C_)+ron._ong('M-60,-130 Q-90,-40 -60,40',40,c['ao'])+el(-58,50,30,22,c['da'],7)
        return f'<g filter="url(#f_{LS[0]})"><g transform="translate({X:.0f},{y}) scale({s})">{el(0,52,230,22,"#000",0,"opacity=\".4\"")}{s_}</g></g>'+M('dacgia','cuoi' if quay else 'nham',x=X-190*s,y=y-150*s+g_,s=.62*s,rot=-20*(1-quay)-8,than=False,chop_=False,nhai=.8 if an else 0)(t,u)
    return f
K[156]=[B('chum_gao',bo4(760,900,1.5,di=(420,900),an=False),lambda t,u:toi_(.3),z=(1.02,1.16),at=(960,700),amb='dem_lang')]
K[157]=[B('chum_gao',bo4(1030,900,1.6),lambda t,u:''.join(el(1230+(i*47)%200,520+360*((u*1.3+i*.17)%1),8,6,'#F4F0E4',0) for i in range(18)),O(lambda t,u:V_.lom_(-220,220,-30,20,90),1180,950,1.0),z=(1.04,1.18),at=(1000,680))]
def mep_gao(x,y,s):
    return O(lambda t,u:''.join(el(((i*53)%90-45)*1.1,((i*31)%36)-18+((i%7==0) and 70*((u*.8+i*.1)%1) or 0),6.5,4.5,'#FFFDF2',2) for i in range(34)),x,y,s)
K[158]=[B('chum_gao',mgia(x=960,y=420,s=3.5,bieu='cuoi',xanh=1.0),mep_gao(960,610,2.1),lambda t,u:toi_(.18),z=(1.02,1.2),at=(960,480))]
K[159]=[B('chum_gao',F('dem',O(lambda t,u:p('M-90,-700 H90 V700 H-90Z','#2A1C10',13),380,540,1.0)),M('sang','sung',x=600,y=520,s=2.1,chop_=False,liec=16),bo4(1500,930,1.1,quay=1.0,an=False),mat_(x=1291,y=765,d=16,r=7),
         lambda t,u:''.join(ln(f'M{1180-i*70},{720-i*14} q-60,-6 -110,-50',c='#C8D0D8',w=7,e=f'opacity="{.6*abs(math.sin(u*3+i)):.2f}"') for i in range(3)),z=(1.02,1.16),at=(900,620))]
# ---- đoạn 37: bé Bống ----
K[160]=[B('hang_rao_ngay',N('bong',820,880,1.7,'so','BONG',dang='quy',nghieng=10),N('sang',1300,1060,1.7,'thuong',dang='quy',flip=True),z=(1.05,1.18),at=(980,720))]
K[161]=[B('hang_rao_ngay',M('sang','sung','SANG',x=1150,y=450,s=2.9,liec=-12),O(lambda t,u:V_.ban_tay(NV['bong']['da'],NV['bong']['ao'],cong=.4),640,800,.8,r=56),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.75),800,840,1.0,r=-50),z=(1.04,1.14))]
K[162]=[B('hang_rao_ngay',N('bong',760,1140,2.6,'so','BONG',voi_phai=(1150,600)),O(lambda t,u:p('M-200,-330 H200 V330 H-200Z','#060404',14),1480,560,1.0,loc=False),z=(1.02,1.14),at=(1000,600))]
K[163]=[B('toi',O(lambda t,u:p('M-440,-560 H440 V600 H-440Z','#050304',26),960,540,1.0,loc=False),mat_(x=960,y=400,d=72,r=17,chop_=(1.5,)),lambda t,u:toi_(.9*kep((u-2.4)/.4)),z=(1.0,1.22),at=(960,440),amb='dem_lang')]
K[164]=[B('nha',N('me',1280,1050,1.8,'buon',voi_trai=(1040,640),flip=False),N('sang',700,1050,1.85,'so',voi_phai=(900,640),di=(560,760),dur=1.6),N('bong',960,830,1.5,'buon',bong=False,nghieng=12),z=(1.04,1.16),at=(960,620))]
# ---- đoạn 38: đi trên mái ----
def mai_lun(t,u):
    s=''
    for i,x in enumerate((420,860,1300,1680)):
        k=kep((u-.4-i*.7)/.12)
        if k: s+=el(x,170,200,60+90*k-40*kep((u-.6-i*.7)/.5),'#1A1208',0,'opacity=".92"')+''.join(ln(f'M{x+a},{210+60*k} l{a*.1:.0f},{70*k:.0f}',c='#6A5428',w=7) for a in range(-150,160,50))
        if u>.4+i*.7: s+=''.join(el(x+((j*47)%240-120),240+((u-.4-i*.7)*420+j*37)%760,4+j%4,8,'#8A7038',0,'opacity=".85"') for j in range(16))
    return s
K[165]=[B('nha',mai_lun,z=(1.14,1.04),at=(960,380),to=(1100,420),rung=1.0)]
K[166]=[B('nha',N('me',720,1010,1.8,'so','ME',dang='quy'),N('sang',1220,1010,1.8,'so',dang='quy',flip=True,liec=0,voi_phai=(960,720)),
         lambda t,u:''.join(el(300+(j*97)%1350,(u*360+j*61)%900,4+j%4,9,'#A8884A',0,'opacity=".85"') for j in range(44)),z=(1.05,1.18),at=(960,620))]
def lo_mai(x,y,tho_=0.0):
    return O(lambda t,u:p('M-420,-300 L-200,-230 L-40,-340 L150,-240 L400,-300 L330,-80 L440,120 L240,160 L260,320 L60,230 L-130,330 L-190,170 L-400,190 L-300,20 L-430,-90Z','#060A16',14),x,y,1.0,loc=False)
def mat_nguoc(x,y,s,bieu='cuoi',vai=None,xanh=1.0,di=None,toc=True):
    def f(t,u):
        Y=y if not di else di[0]+(di[1]-di[0])*em(u/di[2])
        toc_=''.join(ln(f'M{x+a*s},{Y+60*s} C{x+a*s*1.3+10*math.sin(t*2+a)},{Y+150*s} {x+a*s*.9},{Y+200*s} {x+a*s*1.1+14*math.sin(t*1.6+a)},{Y+(230+abs(a))*s}',c='#0B0808',w=5*s) for a in range(-60,70,15)) if toc else ''
        m=M('dacgia',bieu,vai,x=x,y=Y,s=s,than=False,chop_=False,xanh=xanh)(t,u)
        return toc_+f'<g transform="rotate(180 {x} {Y})">{m}</g>'
    return f
K[167]=[B('nha',lo_mai(960,240),mat_nguoc(960,300,2.3,di=(-260,330,2.2)),lambda t,u:toi_(.1),z=(1.02,1.14),at=(960,420))]
K[168]=[B('nha',mat_nguoc(960,370,3.7,vai='GIA'),M('sang','sung',x=960,y=1060,s=2.0,than=False,chop_=False),z=(1.02,1.12),at=(960,500))]
K[169]=[B('nha',M('sang','so',x=760,y=480,s=2.5,run=3),O(lambda t,u:V_.hu_(t,1.0),1060,820,1.25,di=(1500,900,1040,800),dur=.7),
         O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.75),880,900,.8,r=60),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.75),1240,900,.8,r=-60),
         mat_nguoc(1520,200,1.6,di=(200,-320,2.6),toc=True),z=(1.02,1.14),at=(960,580))]
# ---- đoạn 39: nhìn qua vách ----
def khe(x=960,y=540):
    """khung nhìn qua khe vách nứa"""
    return lambda t,u:('<path d="M-200,-200 H2120 V1280 H-200Z M300,110 C700,60 1300,70 1620,130 L1600,960 C1200,1010 700,1000 320,950Z" fill="#0A0604" fill-rule="evenodd"/>'
        +''.join(ln(f'M{x_},-20 V1100',c='#1C120A',w=w) for x_,w in((90,90),(230,70),(1690,70),(1830,90)))+ln('M290,100 L320,960 M1630,120 L1610,970',c='#3A2814',w=22))
K[170]=[B('nha',M('sang','thuong',x=1100,y=450,s=3.2,liec=-14,rot=-10),F('lua',O(lambda t,u:''.join(p(f'M{x},-600 h70 v1200 h-70Z','#3A2814',10) for x in(-400,-290))+p('M-190,-600 h70 v1200 h-70Z','#2E1E10',10),820,540,1.0)),z=(1.03,1.2),at=(960,440),amb='dem_lang'),
       ('áp mắt vào khe',B('toi',O(lambda t,u:V_.mat_to(liec=20*math.sin(t*1.4)),960,540,1.5,loc=False),O(lambda t,u:''.join(p(f'M{x},-700 h{w} v1400 h{-w}Z','#160E06',12) for x,w in((-820,440),(380,440))),960,540,1.0,loc=False),z=(1.02,1.16),amb='dem_lang'))]
def buong(mo_mat=False,xoay=0.0,ngai_=0.0,quay_=0.0):
    ds=[F('lua',I(lambda:p('M200,760 H1720 V850 H200Z','#6E5832',10),x=0,y=0,loc=False)),
        M('man','nham',x=1400,y=690,s=1.7,rot=70,than=False,chop_=False),I(lambda:p('M-300,-70 C-100,-150 120,-150 300,-60 L320,90 H-300Z','#5A4650',11),x=1240,y=760),
        M('dacgia','cuoi' if mo_mat else 'nham',x=520,y=660,s=1.9,rot=-72,than=False,chop_=False),I(lambda:p('M-200,-20 C0,-80 200,-60 330,-20 L340,70 H-220Z',NV['dacgia']['ao'],11),x=820,y=740),den(1700,720,.55,.7)]
    return ds
K[171]=[B('nha',*buong(True),khe(),z=(1.02,1.14),at=(900,620))]
K[172]=[B('nha',mgia(x=960,y=440,s=3.9,bieu='thuong',rot=-64),khe(),lambda t,u:toi_(.14),z=(1.04,1.2),at=(960,460))]
K[173]=[B('toi_do',O(lambda t,u:V_.mieng_ngai(t,em(u/2.2),hong=False),960,520,1.25),khe(),z=(1.02,1.2),at=(960,560),amb='dem_lang')]
K[174]=[B('nha',M('sang','sung',x=960,y=430,s=3.3,chop_=False,run=1.6),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.3),1000,760,1.05,r=-20,run=2),z=(1.18,1.0),at=(960,480),amb='dem_lang')]
def quay_dau(t,u):
    k=em((u-.5)/2.2)
    return (mgia(x=960,y=460,s=3.4,bieu='thuong' if k<.85 else 'cuoi',rot=-72*(1-k),liec=26*(1-k),xanh=max(.01,k-.5)*2)(t,u))
K[175]=[B('nha',quay_dau,khe(),z=(1.04,1.22),at=(960,440))]
# ---- đoạn 40: chó nhà ông Bảo ----
K[176]=[B('san_ngay',F('am',I(lambda:p('M-430,-150 H430 V-90 H-430Z','#6E5832',10)+p('M-380,-90 h60 v230 h-60Z M320,-90 h60 v230 h-60Z','#35200F',9),x=620,y=780,loc=False)),cho_(640,860,1.05,hu=False,cup=True,run=5),
         gia(1500,1050,1.9,'cuoi',di=(1900,1350),dur=3,flip=True),z=(1.04,1.16),at=(860,760))]
K[177]=[B('san_ngay',cho_(620,880,1.25,hu=False,cup=True,run=8),gia(1260,1040,1.95,'cuoi',dang='quy',flip=False,voi_trai=(830,850),nghieng=-14),
         lambda t,u:f'<ellipse cx="700" cy="1050" rx="{60+200*em(u/3):.0f}" ry="{14+34*em(u/3):.0f}" fill="#8A7A2A" opacity=".8"/>',z=(1.06,1.2),at=(900,800))]
K[178]=[B('san_ngay',N('lang1',420,1000,1.5,'so'),N('lang3',640,990,1.45,'so',flip=True,voi_trai=(560,600)),N('lang2',860,1010,1.5,'thuong',flip=True),gia(1560,860,.85,'cuoi'),z=(1.04,1.14),at=(820,640))]
