"""Cảnh 60–118 (đoạn 13–26): ông hổ, kẻ trong bụi, lán cũ, trầm, mất bạn, về làng."""
from kit import *
K={}
def lua_lan(x=960,y=930,s=.5):
    def f(t,u): return V_.g(x,y,s,V_.bep_than(t,1.0))+V_.g(x,y-20,s*1.5,V_.duoc(t,0,0))
    return f
def nam_(n,x,y=900,s=1.25,r=90,bieu='nham',**k): return N(n,x,y,s,bieu,xoay=r,bong=False,**k)
# ---- đoạn 13: ông đi ngang ----
K[60]=[B('lan',nam_('dac',720,900,r=-90),nam_('sang',1220,905),lambda t,u:V_.g(-900+2500*em(u/3.0),690+12*math.sin(t*6),1.15,V_.ho_than(t)),lambda t,u:toi_(.18),z=(1.04,1.14),at=(960,640),rung=1.0,amb='rung_khuya')]
K[61]=[B('lan',M('dac','sung',x=520,y=720,s=2.3,rot=-74,chop_=False),O(lambda t,u:V_.ho_dau(t,hit=1),1340,430,1.3,r=-16,di=(1900,200,1330,420),dur=1.6),z=(1.04,1.14),at=(960,560),to=(900,600)),
       ('rồi lại hít',B('lan',O(lambda t,u:V_.ho_dau(t,hit=1),960,520,1.75),Q(960,500,500,300,.14,'#E8A040'),z=(1.06,1.3),at=(960,640)))]
K[62]=[B('lan',M('dac','sung',x=960,y=430,s=3.9,chop_=False,run=.8),lambda t,u:f'<path d="M{1186},{250+260*em(u/2.6):.0f} q-18,34 0,52 q18,-18 0,-52Z" fill="#CFE4EA" stroke="#4A6A7A" stroke-width="3"/>',
         O(lambda t,u:''.join(ln(f'M-420,{-40+i*34} q{220},{-20+i*22} {430},{10+i*50}',c='#E8E4D8',w=4,e='opacity=".8"') for i in range(3)),1900,500,1.0,o=.8,run=2),z=(1.0,1.16),at=(960,420))]
def duoi_(t,u):
    a=30*math.sin(u*3)
    return ln(f'M0,0 C{200+a},-40 {260+a},-260 {430},{-300+a}',c=K_,w=96)+ln(f'M0,0 C{200+a},-40 {260+a},-260 {430},{-300+a}',c='#C8761C',w=76)+ln(f'M0,0 C{200+a},-40 {260+a},-260 {430},{-300+a}',c='#140A06',w=78,e='stroke-dasharray="22 74"')
K_='#140C0A'
K[63]=[B('lan',lua_lan(820,940,.7),lambda t,u:V_.g(1000+1300*em(u/2.6),720,.9,V_.ho_than(t)+V_.g(-720,-60,-1.0,'')+f'<g transform="translate(-720,-60) scale(-1,1)">{duoi_(t,u)}</g>'),
         lambda t,u:V_.tan_lua(t,820,900,40,240,u*.4),nam_('dac',520,890,r=-90,bieu='sung'),z=(1.02,1.14),at=(960,680),to=(1100,640))]
K[64]=[B('lan',M('sang','so','SANG',x=960,y=450,s=3.2,run=2.2),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.25),1420,880,.8,r=-18,run=7),z=(1.03,1.13))]
# ---- đoạn 14: đôi mắt ngang tầm người ----
K[65]=[B('rung_dem',N('sang',420,1080,1.5,'so',dang='quy'),lambda t,u:V_.g(760,980,.55,V_.bep_than(t,max(0,1-u/2))),mo_(0,3,.45),mat_(x=1330,y=520,d=52,r=13,o=1,chop_=(2.0,)),z=(1.02,1.18),at=(960,600),to=(1180,560))]
K[66]=[B('rung_dem',toi(.5),mat_(x=960,y=430,d=130,r=30,nghieng=26),z=(1.0,1.1)),
       ('Hổ không đứng',B('rung_dem',toi(.45),F('dem',O(lambda t,u:V_.ho_than(t),480,900,.45)),mat_(x=1400,y=420,d=52,r=13),N('dac',1100,1040,1.2,'thuong',o=.22,bong=False),z=(1.0,1.1),at=(960,560))),
       ('Cái ấy đứng',B('rung_dem',O(lambda t,u:V_.ke_gay(t,mat=1),960,1040,1.35,o=1),lambda t,u:toi_(.72*(1-em(u/2.0))),mat_(x=960,y=338,d=33,r=10),z=(1.0,1.14),at=(960,520)))]
K[67]=[B('rung_dem',Q(960,900,520,360,.4,'#D0601A'),O(lambda t,u:V_.ke_gay(t),960,1120,1.3),z=(1.02,1.12),at=(960,620),to=(960,460)),
       ('Tay dài quá gối',B('rung_dem',Q(960,900,520,360,.35,'#D0601A'),O(lambda t,u:V_.ke_gay(t),960,800,1.95),z=(1.05,1.18),at=(960,760))),
       ('Móng cong',B('rung_dem',O(lambda t,u:V_.tay_dai(t,u),620,820,1.25),lambda t,u:toi_(.14),z=(1.02,1.2),at=(900,760)))]
def go_moi(t,u):
    g_=abs(math.sin(u*5.2))
    d=f'M60,-330 L190,-290 L{26+40*g_:.0f},{-484+0}'
    return V_.ke_gay(t,mieng=.1)+V_.ron._ong(d,42,K_)+V_.ron._ong(d,28,'#77766A')+V_.mong(14+40*g_,-488,190,46,12,'#C8B888')
K[68]=[B('rung_dem',O(go_moi,960,1330,1.8),lambda t,u:toi_(.08),z=(1.02,1.16),at=(960,380)),
       ('Rồi chỉ vào',B('rung_dem',O(lambda t,u:V_.ke_gay(t),1360,1040,1.15),O(lambda t,u:V_.tay_dai(t,u,ngai_=False),760,720,1.25,di=(1100,560,700,740),dur=.8),z=(1.04,1.2),at=(900,640)))]
K[69]=[B('lan',nam_('dac',760,930,1.45,r=-90,bieu='gian',vai='DAC'),nam_('sang',1260,940,1.45,r=90,bieu='sung'),mat_(x=1560,y=300,d=36,r=9,chop_=(1.6,2.6)),z=(1.04,1.16),at=(960,740)),
       ('Nó ngửi thấy',B('lan',M('sang','so',x=960,y=470,s=3.6,chop_=False,run=2.2),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.15),1000,640,1.15,r=-74,di=(1600,760,1000,640),dur=.5,run=2),
                lambda t,u:toi_(.12),z=(1.04,1.2),at=(960,520)))]
# ---- đoạn 15: tiếng gọi tên ----
def goi(x,y,c='#C8E0F0'):
    return lambda t,u:''.join(f'<ellipse cx="{x}" cy="{y}" rx="{60+280*((u*.6+i/3)%1):.0f}" ry="{(60+280*((u*.6+i/3)%1))*.62:.0f}" fill="none" stroke="{c}" stroke-width="{9*(1-(u*.6+i/3)%1)+1:.1f}" opacity="{.55*(1-(u*.6+i/3)%1):.2f}"/>' for i in range(3))
K[70]=[B('rung_dem',suong(640,.3),suong(820,.24),goi(1350,500),N('man',1360,880,1.1,'cuoi','MAN_G',o=.2,bong=False),z=(1.0,1.2),at=(960,540),to=(1180,520))]
K[71]=[B('lan',M('dac','sung','DAC',x=960,y=450,s=3.3,nhai=.25),Q(960,400,500,400,.12,'#9CC4E0'),z=(1.02,1.2),at=(960,480)),
       ('cách làng',B('nui_trang',suong(600,.3),goi(1500,700),*[F('dem',O(lambda t,u:p('M-46,0 V-30 H46 V0Z M-60,-26 L-20,-66 H20 L60,-26Z','#05080C',0)+el(0,-14,7,10,'#FFB040',0),x,y,.9)) for x,y in((250,880),(350,900),(180,920))],z=(1.02,1.14),at=(900,640),to=(820,680)))]
K[72]=[B('lan',N('dac',820,1000,1.5,'sung',xoay=-52,run=4,di=(960,760),dur=.7),N('sang',1000,940,1.5,'gian',xoay=-40,di=(1360,940),dur=.7,voi_trai=(690,560),run=3),z=(1.05,1.16),at=(900,640),rung=.3),
       ('Nó giãy',B('lan',M('dac','so',x=960,y=470,s=3.5,rot=-16,run=7),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.1),1010,700,1.15,r=-78,run=4),z=(1.04,1.15),rung=.2))]
K[73]=[B('rung_dem',suong(560,.35),goi(520,480,'#D8D0C0'),N('me',500,900,1.25,'khoc','ME_G',o=.3,bong=False),suong(760,.3),z=(1.0,1.2),at=(960,540),to=(700,500))]
K[74]=[B('lan',M('sang','nham',x=960,y=450,s=3.5,chop_=False,run=1.0),O(lambda t,u:p('M-60,-6 Q0,14 60,-6 Q40,26 0,28 Q-40,26 -60,-6Z','#E8E0D0',5),958,668,1.0),
         lambda t,u:f'<path d="M1000,680 q-10,{20+60*em(u/1.6):.0f} 6,{30+80*em(u/1.6):.0f}" fill="none" stroke="#8A1E1A" stroke-width="9" stroke-linecap="round" opacity="{kep(u-.6):.2f}"/>',z=(1.02,1.2),at=(960,520))]
# ---- đoạn 16: lán cũ ----
K[75]=[B('lan_cu',suong(820,.2),N('dac',260,1050,1.1,'so',di=(60,300),dur=3),N('sang',420,1060,1.1,'so',di=(220,470),dur=3),z=(1.0,1.18),at=(960,540),to=(1100,500))]
def cot_cao(t,u):
    s=p('M-190,-800 H190 V420 H-190Z','#4A3A26',13)+''.join(ln(f'M{x},-780 q20,500 -10,1180',c='#2E2214',w=8) for x in(-120,30,140))
    for i,(x,y) in enumerate(((-90,260),(40,210),(-70,20),(60,-90),(-80,-230),(30,-330),(-60,-440),(50,-520))):
        s+=''.join(ln(f'M{x+k*34},{y} q10,50 -4,{110:.0f}',c='#120A04',w=17)+ln(f'M{x+k*34+8},{y} q10,50 -4,110',c='#C8A878',w=4) for k in range(3))
    return s
K[76]=[B('lan_cu',F('som',O(cot_cao,960,640,1.0)),z=(1.3,1.18),at=(960,800),to=(960,640)),
       ('Thấp nhất',B('lan_cu',O(cot_cao,760,640,1.0),N('sang',1300,1150,2.1,'sung',flip=False),z=(1.0,1.12),at=(960,620),to=(960,460)))]
K[77]=[B('lan_cu',F('som',I(V_.gui,x=760,y=800,s=1.25,r=-10),I(lambda:p('M-190,-90 C-90,-150 90,-140 210,-70 L260,100 C140,60 100,110 40,80 C-20,130 -90,60 -200,110 C-160,40 -230,-30 -190,-90Z','#5A3A22',10),x=1080,y=840,s=1.2),
         I(V_.hop_thiec,False,x=1340,y=860,s=.75,r=8)),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.3),600,760,.7,r=50,di=(330,960,620,760),dur=1.0),z=(1.04,1.18),at=(960,780))]
K[78]=[B('lan_cu',O(lambda t,u:V_.hop_thiec(True),960,720,1.45),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.45),340,840,.8,r=64),Q(960,700,520,360,.2),z=(1.02,1.2),at=(960,640)),
       ('Loại giấy',B('lan_cu',O(lambda t,u:V_.giay_do(0),960,560,3.0),z=(1.04,1.2),at=(960,540)))]
K[79]=[B('lan_cu',M('dac','buon','DAC',x=960,y=440,s=3.2,liec=0),z=(1.04,1.14))]
def vet_nam(t,u):
    s=el(0,0,520,170,'#14200E',0,'opacity=".8"')
    R=random.Random(33)
    s+=''.join(ln(f'M{(x:=R.randint(-640,640))},{(y:=R.randint(-200,220))} q{R.choice((-1,1))*60},-6 {R.choice((-1,1))*130},{R.randint(-10,24)}',c=R.choice(('#5A7A36','#3A5A26','#7A9A4A')),w=R.choice((6,8))) for _ in range(150))
    s+=p('M-420,-20 C-360,-130 -200,-120 -160,-60 C40,-130 260,-110 330,-30 C420,0 420,80 330,90 C180,130 -100,110 -200,70 C-330,100 -440,60 -420,-20Z','#0A1208',0)
    return s+''.join(ln(f'M{x},{-60} q20,-60 -6,-120',c='#E8F0E8',w=16,e=f'opacity="{.3*abs(math.sin(u*1.6+x)):.2f}" filter="url(#r_mo9)"') for x in(-220,-20,180))
K[80]=[B('lan_cu',O(vet_nam,960,900,1.0),z=(1.1,1.34),at=(960,780),to=(960,840))]
# ---- đoạn 17: ngải cựa ----
K[81]=[B('lan',M('sang','sung',x=960,y=420,s=3.0,chop_=False,run=1.2),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.55,tay=False),770,800,.9,r=48),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.55,tay=False),1150,800,.9,r=-48),lambda t,u:toi_(.12),z=(1.04,1.18),at=(960,520))]
def co_(t,u):
    da=NV['sang']['da']
    s=p('M-420,-560 C-330,-330 -250,-260 -240,0 C-240,190 -300,300 -520,390 H520 C300,300 240,190 240,0 C250,-260 330,-330 420,-560Z',da,12)
    s+=p('M-430,-560 C-360,-350 -200,-240 0,-220 C200,-240 360,-350 430,-560Z',da,10)+ln('M-170,-430 Q0,-350 170,-430',c='#5A2A22',w=16)
    s+=ln('M-150,-190 q40,200 20,380 M150,-190 q-40,200 -20,380',c='#8A5A44',w=9,e='opacity=".6"')
    y=-180+260*kep(u/3.2); r=46+8*math.sin(t*9)
    s+=el(8*math.sin(t*5),y,r*1.25,r,'#8A5A48',0,'filter="url(#r_mo9)" opacity=".95"')+el(8*math.sin(t*5)-10,y-12,r*.6,r*.4,'#EAB898',0,'filter="url(#r_mo3)"')+el(8*math.sin(t*5),y+r*.7,r,r*.35,'#4A2A24',0,'filter="url(#r_mo9)" opacity=".7"')
    return s
K[82]=[B('lan',O(co_,960,640,1.0),lambda t,u:toi_(.14),z=(1.05,1.22),at=(960,640))]
K[83]=[B('lan',N('sang',1180,1030,1.7,'so',dang='quy',nghieng=18,run=4),N('dac',760,1030,1.7,'gian','DAC',dang='quy',voi_phai=(1170,620)),z=(1.05,1.18),at=(990,640))]
def chan_vong(x,y):
    def f(t,u):
        i=int(u*1.6)%4; X=x+[0,120,260,420][i]
        return el(X,y,44,20,'#000',0,'opacity=".7"')+el(X,y,90,40,'#8AB0C0',0,f'opacity="{.18*(1-(u*1.6)%1):.2f}" filter="url(#r_mo9)"')
    return f
K[84]=[B('lan',N('dac',800,900,1.2,'so',dang='quy',voi_phai=(850,640)),N('sang',1130,900,1.2,'so',dang='quy',flip=True,voi_phai=(1080,640)),
         chan_vong(120,940),chan_vong(1420,960),lambda t,u:V_.g(-200+2300*((u/4.2)%1),600,.5,f'<g opacity=".65" filter="url(#f_bong)">{H.thu_bon_chan(t,0,0,1.0,0)}</g>'),z=(1.02,1.12),at=(960,650))]
# ---- đoạn 18: bãi trầm ----
def go_do(t,u):
    s=p('M-640,-90 C-300,-170 300,-140 640,-90 L660,60 C300,130 -300,140 -660,80Z','#5A4432',13)+''.join(ln(f'M-600,{y} C-200,{y-20} 200,{y+24} 610,{y}',c='#33261A',w=10) for y in(-60,0,54))
    s+=p('M-200,-90 C-60,-128 140,-120 250,-86 L230,30 C60,60 -100,50 -210,26Z','#120A06',8)+''.join(ln(f'M-190,{y} q200,-30 410,-4',c='#6A4A2A',w=7) for y in(-60,-24,8))
    return s+el(20,-40,150,40,'#C8A060',0,f'opacity="{.18+.14*math.sin(t*2)}" filter="url(#r_mo9)"')
K[85]=[B('khe_tram',F('som',O(go_do,1000,800,1.0,r=-7)),luot(900),N('dac',300,1010,1.1,'sung'),N('sang',450,1015,1.1,'sung'),z=(1.02,1.2),at=(960,620),to=(1040,760))]
def riu(t,u):
    k=(u*1.25)%1; a=-70+95*min(1,k*2.6)
    return f'<g transform="rotate({a:.1f})">'+V_.gay_(0,0,0,-360,30)+p('M-10,-380 C80,-420 130,-380 140,-300 L20,-320Z','#B8C0C4',9)+'</g>'
def khoi_thom(x,y,s): return lambda t,u:V_.khoi(t,x,y,s,'#F0D878',6,.75)
K[86]=[B('khe_tram',F('som',O(go_do,1100,880,1.0),N('dac',560,1020,1.7,'gian',voi_phai=(760,620),nghieng=14),O(riu,780,700,1.0)),khoi_thom(1100,800,1.1),
         lambda t,u:''.join(p(f'M0,0 l30,-10 l-6,22Z','#8A6034',3).replace('M0,0',f'M{1000+((i*97)%220)},{820-260*((u*1.4+i*.21)%1):.0f}') for i in range(9)),z=(1.04,1.16),at=(900,720)),
       ('Thơm đến mức',B('khe_tram',khoi_thom(960,1150,2.2),F('som',O(lambda t,u:ln('M-700,0 C-300,30 200,-20 700,10',c='#33261A',w=30)+''.join(el(x,-44,46,38,c,8)+el(x+34,-70,26,24,c,8)+p(f'M{x+56},{-72} l30,8 l-30,10Z','#D89A2A',5)+el(x+40,-76,5,5,'#140C0A',0) for x,c in((-260,'#8A4A2A'),(0,'#3A6A7A'),(250,'#7A6A2A'))),960,520,1.1)),z=(1.0,1.14),at=(960,500)))]
K[87]=[B('khe_tram',F('som',O(go_do,960,960,1.05)),M('dac','khoc','DAC',x=640,y=500,s=2.5,rot=6),M('sang','sung',x=1300,y=520,s=2.5,rot=-6),khoi_thom(960,960,.9),Q(960,800,700,400,.32,'#E8B040'),z=(1.04,1.14))]
K[88]=[B('khe_tram',O(lambda t,u:V_.tram(t,.9,dai=1.5),960,820,1.35),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.05),860,560,1.0,r=132,di=(560,360,860,570),dur=1.0),z=(1.06,1.2),at=(940,680))]
K[89]=[B('khe_tram',M('sang','thuong',x=900,y=440,s=3.3,liec=6,chop_=False),lambda t,u:toi_(.45*em(u/2.4)),O(lambda t,u:V_.tram(t,.8),960,910,.8),z=(1.0,1.2),at=(940,440))]
# ---- đoạn 19: cúng tạ ----
def le_(x=960,y=940):
    return lambda t,u:(V_.g(x,y,1.0,V_.la_chuoi())+V_.g(x-130,y-30,.75,V_.khoai(True))+V_.g(x+100,y-20,.75,V_.khoai(True))
        +''.join(ln(f'M{x+a},{y-10} L{x+a*1.2},{y-230}',c='#8A2A1A',w=10)+el(x+a*1.2,y-232,8,9,'#FF8A2A',0)+V_.khoi(t+a,x+a*1.2,y-240,.55,n=3) for a in(-20,6,32)))
K[90]=[B('cay_gio',F('som',N('dac',600,1040,1.65,'thuong',dang='quy',voi_phai=(760,880)),N('sang',1340,1040,1.65,'thuong',dang='quy',flip=True),le_(970,960)),z=(1.02,1.14),at=(960,680))]
K[91]=[B('cay_gio',O(lambda t,u:V_.g(-30-80*em(u/.8),0,1,V_.khoai(True,t),-10)+V_.g(40+80*em(u/.8),0,-1,V_.khoai(True),10),960,560,1.25),
         O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.55),680,840,.9,r=34),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],cong=.55),1250,840,.9,r=-34),z=(1.03,1.14),at=(960,600)),
       ('Cho anh em tôi',B('cay_gio',M('dac','nham','DAC',x=760,y=480,s=2.8,rot=10,chop_=False),le_(1430,930),z=(1.04,1.14)))]
def nhang_tat(t,u):
    s=''
    for a in(-70,0,70):
        s+=ln(f'M{a},200 L{a*1.3},-90',c='#8A2A1A',w=15)
        if u<1.1: s+=el(a*1.3,-94,12,13,'#FF8A2A',0)+V_.khoi(t+a,a*1.3,-104,.7,n=3)
        else:
            s+=el(a*1.3,-94,9,9,'#3A3430',0)
            for i in range(5):
                k=((u-1.1)*.55+i/5)%1; s+=ln(f'M{a*1.3+520*k:.0f},{-104+150*k+30*math.sin(k*9+a):.0f} q30,-20 60,0',c='#C8C4BC',w=16,e=f'opacity="{.6*(1-k):.2f}" filter="url(#r_mo9)"')
    return s
K[92]=[B('cay_gio',O(nhang_tat,860,660,1.6),lambda t,u:toi_(.3*kep((u-1.0)/.4)),z=(1.04,1.18),at=(960,600),to=(1100,560))]
# ---- đoạn 20: lời gửi ----
K[93]=[B('lan',N('dac',640,1010,1.55,'cuoi',dang='quy',voi_phai=(850,840)),N('sang',1330,1010,1.55,'cuoi',dang='quy',flip=True),lua_lan(960,950,.75),F('lua',O(lambda t,u:ln('M-190,0 L40,-10',c=K_,w=18)+V_.g(70,-16,.45,V_.khoai(False,t)),850,840,1.0)),
         O(lambda t,u:V_.tram(t,.4),1640,960,.45),Q(960,880,520,360,.3),z=(1.03,1.14),at=(960,720))]
K[94]=[B('lan',khoi_(720,900,1.2),M('dac','cuoi','DAC',x=1000,y=440,s=3.1,liec=-6,rot=-6),O(lambda t,u:V_.khoai(True,t,.8),640,830,1.1),Q(960,900,600,300,.3),z=(1.03,1.14))]
K[95]=[B('lan',M('dac','thuong','DAC',x=960,y=420,s=3.3,chop_=False),O(lambda t,u:V_.khoai(True,t,1.25),960,870,1.15,di=(960,1000,960,840),dur=1.0),Q(960,900,600,300,.3),z=(1.02,1.18),at=(960,480))]
K[96]=[B('lan',M('sang','cuoi','SANG',x=960,y=440,s=3.1,liec=-10,rot=8),khoi_(700,1100,1.9,'#D8D0C4',6,.6),khoi_(1200,1120,1.6,'#D8D0C4',5,.5),O(lambda t,u:V_.khoai(True,t,.8),1340,860,1.0),z=(1.03,1.14))]
def may(t,u):
    s=''
    for i,(x,y,r) in enumerate(((-520,-30,210),(-260,30,260),(40,-20,300),(330,30,230))): s+=el(x+860*(1-em(u/2.8)),y,r,r*.52,'#05070E',0,'filter="url(#r_mo9)"')
    return s
K[97]=[B('nui_trang',O(may,960,300,1.0,loc=False),lambda t,u:toi_(.35*em(u/3)),z=(1.0,1.16),at=(960,400))]
# ---- đoạn 21: cơn sốt ----
def tram_boc(x,y,s): return lambda t,u:V_.g(x,y,s,V_.tram(t,0)+''.join(p(f'M{a},-110 q60,60 10,220 q-70,-60 -10,-220Z','#2E4A22',6) for a in(-270,-60,150,290)))
K[98]=[B('lan',N('dac',480,930,1.25,'nham',dang='quy'),N('sang',1440,930,1.25,'thuong',dang='quy',flip=True),tram_boc(960,950,.6),mua_(.45,200),*[giot(x,260,930,1.1+i*.13,i*.4) for i,x in enumerate((420,700,1210,1500))],z=(1.02,1.16),at=(960,640),amb='mua_')]
def chan_rach(y=640):
    return lambda t,u:(p(f'M240,{y+20*math.sin(t*2.2)} C500,{y-90} 900,{y+30} 1200,{y-40} C1450,{y-90} 1650,{y} 1720,{y+40} L1800,1180 H160Z','#5A4A52',11)+p(f'M560,{y+90} l60,40 l-30,60 l-60,-30Z M1280,{y+60} l80,20 l-20,70 l-50,-20Z','#1A1014',6)+ln(f'M300,{y+100} q300,60 700,-10 t700,40',c='#3E323A',w=12))
K[99]=[B('lan',M('dac','nham','DAC',x=960,y=430,s=2.9,rot=-20,than=False,run=2.6,chop_=False),chan_rach(650),lambda t,u:''.join(el(880+i*80,250+(i*13)%40+40*((u*.6+i*.3)%1),9,13,'#CFE4EA',3,'opacity=".9"') for i in range(4)),mua_(.2,90),z=(1.04,1.18),at=(960,520),amb='mua_')]
K[100]=[B('lan',F('dem',N('sang',1180,1020,1.6,'thuong',dang='quy',flip=True,voi_phai=(880,800))),tram_boc(760,900,.85),F('dem',nam_('dac',250,900,1.2,r=-90)),mua_(.3,140),z=(1.04,1.2),at=(900,760),amb='mua_')]
# ---- đoạn 22: một mình ----
def bun_keo(t,u):
    s=ln('M0,0 C220,30 420,-60 640,-150 C760,-200 860,-190 960,-230',c='#1A1008',w=120,e='opacity=".92"')+ln('M20,-18 C240,0 430,-90 650,-176',c='#4A3018',w=22)
    return s+''.join(el(x,y,20,14,'#1A1008',0) for x,y in((150,80),(330,-90),(520,-20),(690,-230),(780,-120)))
def chan_trong(t,u):
    s=p('M330,880 C460,800 620,860 760,830 C880,810 960,900 900,980 C760,1020 620,960 500,1010 C400,1030 300,970 330,880Z','#6A5466',11)
    s+=ln('M390,900 q150,40 300,-10 t200,40 M420,970 q120,-30 260,0',c='#4A3A4A',w=12)+p('M560,880 l80,6 l-30,60 l-26,-30Z M760,930 l60,-20 l0,50Z','#120A10',5)
    s+=ln('M880,940 C1100,920 1200,860 1340,780 C1420,730 1500,700 1640,640',c='#2A1C12',w=70,e='opacity=".75"')
    for i in range(int(2+6*kep(u/2.5))):
        k=i/7; x=1000+640*k; y=920-270*k+(44 if i%2 else -44)
        s+=V_.g(x,y,.42*(1-.45*k),V_.dau_chan(False,'#140C08'),62)
    return s
K[101]=[B('lan',F('som',chan_trong),lambda t,u:toi_(.05),loc='som',z=(1.04,1.2),at=(820,800),to=(1180,720),amb='rung_ngay')]
def vac(n,x,y,s=1.5,bieu='so',di=None,dur=4.0,nghieng=16):
    def f(t,u):
        X=x if not di else di[0]+(di[1]-di[0])*kep(u/dur)
        nhun=abs(math.sin(t*4.6))*10
        return (N(n,X,y-nhun,s,bieu,nghieng=nghieng,voi_phai=(X+50*s,y-290*s-nhun),voi_trai=(X-70*s,y-260*s-nhun))(t,u)
                +F(LS[0],lambda t2,u2:V_.g(X-10*s,y-320*s-nhun,.42*s,V_.tram(t2,0),-14))(t,u))
    return f
K[102]=[B('rung_ngay',vac('sang',800,1040,1.5,di=(620,1100)),suong(860,.2),z=(1.02,1.14),at=(960,640),rung=1.6)]
K[103]=[B('bep',N('sang_gia',820,1040,1.8,'buon',dang='quy',nghieng=8),I(V_.bep_than,.5,x=1240,y=930,s=.7),khoi_(1240,900,.8),lambda t,u:toi_(.3*em(u/3)),z=(1.04,1.3),at=(880,560))]
# ---- đoạn 23: đường xuống ----
K[104]=[B('rung_dem',vac('sang',900,1050,1.45,di=(720,1180)),mat_(x=330,y=640,d=34,r=9,chop_=(1.5,)),z=(1.02,1.16),at=(900,620),to=(820,620))]
def than_go(t,u):
    s=p('M-230,-900 H230 L260,500 H-260Z','#3A2E20',13)+''.join(ln(f'M{x},-880 q30,600 -10,1350',c='#20180E',w=12) for x in(-170,-40,90,180))
    k=_go(u,(1.0,1.5))
    s+=p('M-60,60 L40,30 L90,110 L30,190 L-50,160Z','#C8A878',8)+''.join(p(f'M{a+120*k*(1 if a>0 else -1):.0f},{100+200*max(0,u-1):.0f} l30,-12 l-6,34Z','#A88A5A',4) for a in(-60,0,70))
    return s+(el(10,100,90+90*k,90+90*k,'#FFF0D0',0,f'opacity="{.6*k:.2f}" filter="url(#r_mo9)"'))
def _go(u,moc): return max([0]+[math.exp(-(u-m)*7) for m in moc if u>=m])
K[105]=[B('rung_dem',F('dem',O(than_go,760,660,1.0)),O(lambda t,u:V_.tay_dai(t,u,ngai_=False),860,760,.95,di=(1350,640,860,760),dur=1.0),z=(1.04,1.18),at=(900,700),rung=1.0)]
K[106]=[B('rung_dem',nam_('sang',1330,990,1.75,r=90,bieu='sung'),O(lambda t,u:V_.tram(t,0),860,900,.7),mat_(x=1640,y=300,d=34,r=9),suong(880,.2),z=(1.06,1.2),at=(960,780))]
# ---- đoạn 24: về làng ----
K[107]=[B('cong_lang',vac('sang',960,1060,1.5,di=(960,960),nghieng=20),suong(820,.16),z=(1.0,1.2),at=(960,600))]
K[108]=[B('cong_lang',N('man',860,1060,1.9,'so','MAN',di=(380,760),dur=1.0,voi_phai=(1050,620)),N('sang',1330,1060,1.9,'buon',flip=True,nghieng=14),z=(1.04,1.14),at=(1040,620))]
K[109]=[B('cong_lang',M('sang','buon','SANG',x=960,y=460,s=3.2,rot=14,liec=-10),z=(1.02,1.14),at=(960,520))]
K[110]=[B('cong_lang',N('man',900,1010,1.9,'buon',dang='quy',nghieng=18,voi_trai=(1040,760),voi_phai=(1110,700)),N('bong',1070,1010,1.9,'so'),z=(1.05,1.2),at=(960,700))]
def hu_o(x,y,s,sang=1.0,rung=0.0,**k): return O(lambda t,u:V_.hu_(t,sang,rung,**k),x,y,s)
K[111]=[B('nha',M('sang','thuong',x=600,y=470,s=2.5,rot=16,chop_=False),hu_o(1260,780,1.5,1.0,mo=True,trong=True),
         O(lambda t,u:V_.ngai(t,1.0),1260,590,.9,di=(820,620,1260,598),dur=1.6),z=(1.04,1.16),at=(960,620))]
# ---- đoạn 25: cất trầm ----
def ho_nen(t,u):
    s=el(0,0,470,170,'#120A06',11)+el(0,14,400,130,'#050302',0)
    s+=V_.g(0,-30+60*em(u/1.6),.8,V_.tram(t,.3))
    return s+''.join(el((i*83)%900-450,120+(i*29)%90,40,24,'#4A3420',5) for i in range(14))+''.join(el((i*97)%640-320,-170+340*((u*.9+i*.13)%1),9,7,'#B8B0A8',0,'opacity=".9"') for i in range(30))
K[112]=[B('bep',O(ho_nen,1000,820,1.0),N('sang',420,1000,1.6,'so',dang='quy',voi_phai=(660,760),liec=8),O(lambda t,u:V_.gay_(0,0,190,110,26)+p('M180,90 l90,20 l-40,80 l-70,-60Z','#8A8E90',9),640,720,1.0,r=18*0,run=0),z=(1.04,1.16),at=(860,760))]
K[113]=[B('bep',O(lambda t,u:V_.tram(t,.4,dai=.45),960,760,1.5),O(lambda t,u:p('M-60,-200 L90,-30 L40,10 L-100,-150Z','#C0C8CC',9)+V_.gay_(-90,-190,-190,-290,30),1150,640,1.0,r=0,run=5),z=(1.04,1.16),at=(960,700)),
       ('Đủ thuốc',B('cho',M('sang','thuong',x=640,y=480,s=2.3,liec=10),N('lang2',1340,1060,1.8,'cuoi',flip=True,voi_phai=(1010,640)),O(lambda t,u:p('M-90,-40 L90,-52 L100,44 L-84,52Z','#8A9A7A',7)+el(0,0,26,24,'#5A6A4A',4),960,650,1.0),z=(1.03,1.12),at=(960,560)))]
K[114]=[B('hang_rao_ngay',N('man',600,1050,1.8,'buon','MAN',voi_phai=(760,720)),N('bong',720,760,1.3,'thuong',bong=False),N('sang',1360,1050,1.8,'buon','SANG',flip=False,nghieng=12,liec=10),z=(1.04,1.14),at=(980,620))]
# ---- đoạn 26: đêm nằm mơ ----
def nam_chong(n,x=820,y=760,s=2.3,bieu='nham',chop_=False):
    return (F('lua',I(lambda:p('M-640,60 H700 V130 H-640Z','#6E5832',10)+''.join(p(f'M{a},130 h70 v200 h-70Z','#35200F',9) for a in(-580,560)),x=960,y=790,loc=False)),
            M(n,bieu,x=x-260,y=y-70,s=s*.95,rot=-78,than=False,chop_=chop_),
            O(lambda t,u:p(f'M-300,-70 C-120,{-150-10*math.sin(t*1.8):.0f} 180,-90 560,-40 L580,60 H-300Z','#4E3E52',11)+ln('M-240,-20 q300,-50 760,30',c='#3A2E40',w=12),x+120,y+40,1.0))
K[115]=[B('nha',*nam_chong('sang'),hu_o(215,800,.62,.7),z=(1.02,1.2),at=(880,640))]
K[116]=[B('rung_dem',mo_mong(N('dac',960,1070,1.55,'buon','DAC',nghieng=18,o=.95),mua_(.5,220)),z=(1.0,1.18),at=(960,560),amb='mua_')]
K[117]=[B('rung_dem',mo_mong(M('dac','hon',x=960,y=430,s=3.4,chop_=False,xanh=0),lambda t,u:''.join(el(960+sx*118,410,44,30,'#8CFFC0',0,f'opacity="{.7*em((u-.5)/.6):.2f}" filter="url(#r_mo9)"')+el(960+sx*118,408,13,13,'#F0FFF8',0,f'opacity="{em((u-.5)/.6):.2f}"') for sx in(-1,1))),
         O(lambda t,u:el(0,0,44+40*em((u-.8)/.7),30+80*em((u-.8)/.7),'#030102',8),958,610,1.0),mua_(.4,180),sam_((.3,.6)),z=(1.02,1.3),at=(960,500),amb='mua_')]
K[118]=[B('nha',M('sang','sung',x=800,y=430,s=2.9,run=3),hu_o(1010,830,1.35,1.0,rung=.6,mo=False),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.7),830,900,.8,r=56,run=3),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.7),1200,900,.8,r=-56,run=3),z=(1.03,1.13),at=(960,560)),
       ('Trong hũ',B('nha',hu_o(960,660,2.3,1.0,rung=1.0),Q(960,640,500,400,.3,'#40FF90'),z=(1.02,1.24),at=(960,640)))]
