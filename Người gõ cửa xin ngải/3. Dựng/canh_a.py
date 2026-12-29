"""Cảnh 7–59 (đoạn 2–12): làng, đói, ông Tư, lên rừng."""
from kit import *
K={}
# ---- đoạn 2: hai thằng cùng làng ----
def trau(x,y,sc=1.0):
    def f(t,u):
        d=8*math.sin(t*2)
        s=el(0,110,330,38,'#000',0,'opacity=".3"')
        for a in(-190,-90,90,190): s+=ln(f'M{a},0 L{a+(6 if a<0 else -6)},105',c=K_NET,w=58)+ln(f'M{a},0 L{a+(6 if a<0 else -6)},105',c='#3E3A38',w=44)
        s+=el(0,-20,270,110,'#4A4644',11)+ln(f'M250,-50 q60,40 {40+d:.0f},120',c=K_NET,w=16)
        s+=p('M-240,-90 C-340,-110 -420,-60 -410,30 C-400,80 -330,84 -280,40 C-240,20 -210,-20 -200,-60Z','#545050',11)
        s+=ln('M-300,-96 C-330,-190 -420,-200 -470,-150 M-260,-96 C-240,-190 -160,-200 -110,-150',c=K_NET,w=34)+ln('M-300,-96 C-330,-190 -420,-200 -470,-150 M-260,-96 C-240,-190 -160,-200 -110,-150',c='#C8B89A',w=20)
        s+=el(-330,-34,12,9,'#120A08',0)+el(-372,44,9,12,'#1A1210',0)+el(-330,48,9,12,'#1A1210',0)
        return f'<g transform="translate({x},{y}) scale({sc})"><g filter="url(#f_{LS[0]})">{s}</g></g>'
    return f
K_NET='#140C0A'
K[7]=[B('lang',suong(700,.1),z=(1.0,1.12),at=(960,500),to=(880,560))]
K[8]=[B('ruong',trau(960,800,1.15),N('sang_nho',860,790,1.45,'cuoi',dang='quy',bong=False),N('dac_nho',1120,800,1.45,'cuoi',dang='quy',flip=True,bong=False,tt=(60,-70),voi_trai=(990,650)),
         I(V_.oi_qua,x=985,y=640,s=.34),z=(1.05,1.18),at=(970,640))]
K[9]=[B('ruong',O(lambda t,u:V_.g(-150*em(u/.9),0,1.0,V_.oi_nua(.9),-18*em(u/.9))+V_.g(150*em(u/.9)+10,0,1.0,V_.oi_nua(1.25),24*em(u/.9)),960,520,1.5),
         O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.55),700,790,1.05,r=38,di=(700,790,560,790),dur=.9),
         O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.55),1230,790,1.05,r=-34,di=(1230,790,1370,790),dur=.9),Q(960,520,700,500,.2),z=(1.04,1.16))]
K[10]=[B('ruong',N('dac',780,1060,1.75,'cuoi',dang='quy',tp=(-70,-40)),N('sang',1200,1060,1.75,'thuong',dang='quy',flip=True,tp=(-60,-30)),I(V_.thuoc,0,dai=.55,x=975,y=740,s=.8,chay=True) if False else O(lambda t,u:V_.thuoc(t,True,.5),968,742,.75,r=-6),z=(1.08,1.2),at=(970,690)),
       ('cả nắm cơm',B('ruong',I(V_.la_chuoi,x=960,y=700,s=1.2),O(lambda t,u:p(f'M{-250-70*em(u/.8)},40 C{-240-70*em(u/.8)},-150 {-60-70*em(u/.8)},-200 {-20-70*em(u/.8)},-150 L{-30-70*em(u/.8)},70Z','#EDE6D2',9)+p(f'M{20+70*em(u/.8)},-150 C{80+70*em(u/.8)},-200 {260+70*em(u/.8)},-130 {260+70*em(u/.8)},40 L{30+70*em(u/.8)},70Z','#EDE6D2',9)+''.join(el((s_*(60+(i*37)%180+70*em(u/.8))),-120+(i*53)%150,8,5,('#FFFDF4' if i%2 else '#CFC6AC'),0,f'transform="rotate({(i*41)%180} {s_*(60+(i*37)%180+70*em(u/.8))} {-120+(i*53)%150})"') for s_ in(-1,1) for i in range(46)),960,620,1.15),z=(1.05,1.2),at=(960,620)))]
K[11]=[B('ruong',Q(960,460,520,420,.3),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False),960,620,1.45,r=4),z=(1.02,1.2),at=(940,500),to=(820,430))]
K[12]=[B('ruong',M('dac','cuoi','DAC',x=700,y=470,s=2.9),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.0),1200,600,.95,r=-8+3*0),M('sang','buon',x=1640,y=620,s=2.0,rot=14),z=(1.02,1.1),at=(960,540))]
# ---- đoạn 3: một đốt ngón ----
def tre_do(t,u):
    a=min(1,(u/1.6))**2*64
    s=ln('M0,0 L0,-760',c=K_NET,w=54)+ln('M0,0 L0,-760',c='#6A8A3A',w=38)+''.join(ln(f'M-24,{y} h48',c='#3A5A22',w=10) for y in range(-120,-760,-130))
    s+=''.join(p(f'M{a_},{b} q40,-30 96,-6 q-40,34 -96,6Z','#4E7A30',3) for a_,b in((-10,-750),(-60,-690),(0,-640),(-90,-760),(20,-720)))
    return f'<g transform="rotate({a:.1f})">{s}</g>'
K[13]=[B('bui_tre',ky_uc(O(tre_do,620,900,1.0),N('sang_nho',1180,1000,1.55,'so',tt=(120,-30),tp=(-120,30)),N('dac_nho',960,1000,1.6,'so',voi_phai=(1050,480),tt=(40,0))),z=(1.02,1.14),at=(960,620),rung=1.55)]
K[14]=[B('bui_tre',ky_uc(M('dac_nho','cuoi',x=520,y=520,s=2.6,liec=12),
             O(lambda t,u:V_.ban_tay(NV['dac_nho']['da'],NV['dac_nho']['ao'],ut=False,cong=.0),1240,660,1.4),
             O(lambda t,u:p('M-30,-6 q30,-20 60,0 l-4,54 q-26,12 -52,0Z','#5A7A32',8)+ln('M-28,20 q28,12 56,0',c='#8AA85A',w=6)+el(0,-6,20,11,'#8A1E1A',0,'opacity=".85"'),1094,510,1.4)),
             lambda t,u:f'<circle cx="1094" cy="516" r="{96+8*math.sin(t*5):.0f}" fill="none" stroke="#FFE0A0" stroke-width="9" opacity="{.8*em((u-.8)/.6):.2f}"/>',z=(1.02,1.16),at=(1000,520))]
K[15]=[B('bui_tre',ky_uc(M('sang_nho','khoc',x=520,y=520,s=2.7,nhai=.3),M('dac_nho','cuoi','DAC',x=1390,y=500,s=2.7),I(V_.oi_qua,x=960,y=720,s=.75),
         O(lambda t,u:V_.ban_tay(NV['dac_nho']['da'],NV['dac_nho']['ao'],cong=.45,tay=True),1010,800,.62,r=-28)),z=(1.02,1.1))]
K[16]=[B('bep',N('sang_gia',760,1030,1.75,'buon',dang='quy',tt=(50,-60),tp=(-40,-80)),I(V_.bep_than,1.0,x=1220,y=930,s=.7),z=(1.1,1.22),at=(860,640)),
       ('Tôi cứ tưởng',B('bep',O(lambda t,u:V_.ban_tay(NV['sang_gia']['da'],NV['sang_gia']['ao'],ba=True),960,600,1.45,r=6),Q(960,500,600,420,.3),z=(1.05,1.18),at=(960,480)))]
# ---- đoạn 4: năm đói ----
def noi_tro(t,u):
    s=p('M-360,-60 C-340,220 340,220 360,-60Z','#1E1A18',12)+el(0,-60,362,96,'#0C0A08',11)+el(0,-44,300,66,'#3A2E20',0)
    R=random.Random(6); s+=''.join(f'<rect x="{R.randint(-230,200)}" y="{R.randint(-70,-20)}" width="{R.randint(26,60)}" height="{R.randint(14,26)}" fill="#C8B070" stroke="#140C0A" stroke-width="4" transform="rotate({R.randint(-30,30)})"/>' for _ in range(7))
    return s+''.join(el(R.randint(-200,200),R.randint(-60,-16),7,5,'#E8E0C8',0) for _ in range(12))
K[17]=[B('bep',O(noi_tro,960,660,1.15),Q(960,900,500,200,.3,'#FF8A2A'),z=(1.05,1.22),at=(960,650)),
       ('Mẹ tôi ho',B('bep',N('me',900,1040,1.8,'khoc',dang='quy',nghieng=14,voi_phai=(960,640),run=2.4),I(V_.bep_than,.7,x=1350,y=940,s=.55),z=(1.14,1.26),at=(900,620)))]
K[18]=[B('san_chieu',N('man',860,1040,1.75,'buon',dang='quy',tt=(70,-90),voi_phai=(1010,760)),N('bong',1060,1030,1.75,'buon',dang='quy'),I(V_.bat,False,x=990,y=800,s=.5),z=(1.1,1.2),at=(930,680)),
       ('nuôi con bé',B('san_chieu',I(V_.bat,False,x=960,y=620,s=2.1),O(lambda t,u:el(0,-46,250,56,'#B8C0A0',0,'opacity=".75"')+el(30*math.sin(t),-40,26,9,'#F0EED8',0)+el(-90,-52,14,6,'#F0EED8',0),960,620,1.0),Q(960,560,600,420,.2),z=(1.05,1.2),at=(960,580)))]
K[19]=[B('san_dem',N('dac',780,1050,1.6,'thuong','DAC',dang='quy'),N('sang',1180,1050,1.6,'buon',dang='quy',flip=True),z=(1.04,1.14),at=(980,660))]
K[20]=[B('nui_trang',suong(380,.22),suong(470,.14),M('sang','thuong',x=420,y=640,s=2.0,rot=-12,liec=8),z=(1.0,1.12),at=(960,520),to=(1020,400)),
       ('mười người',B('nui_trang',F('dem',*[N('lang1',260+i*155,930-18*(i%2),.62,bong=False,o=(1 if i<7 else 0)) for i in range(10)]),
                *[O(lambda t,u:p('M-30,-150 C-60,-60 -30,0 0,0 C30,0 60,-60 30,-150 C20,-190 -20,-190 -30,-150Z','#C8E0F0',0),260+i*155,860,.9,o=.3,loc=False) for i in range(7,10)],z=(1.02,1.14),at=(960,620),to=(1100,640)))]
K[21]=[B('san_dem',M('sang','thuong',x=1150,y=450,s=3.0),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.42,tay=True),820,760,1.0,r=52,di=(640,820,830,760),dur=.7),z=(1.04,1.16),at=(960,600))]
K[22]=[B('san_dem',M('sang','thuong',x=960,y=440,s=3.2),lambda t,u:f'<path d="M960,-20 H1940 V1100 H960Z" fill="#02040C" opacity="{.62*em(u/.8):.2f}"/>',z=(1.02,1.16),at=(960,430))]
# ---- đoạn 5: cái áo hoa đỏ ----
K[23]=[B('cho',O(lambda t,u:V_.ao_hoa()+ln('M-200,-214 H200',c='#4A3418',w=16)+ln('M0,-214 V-190',c='#4A3418',w=8),1180,500,1.1,r=2),N('bong',720,1030,2.0,'sung','BONG',voi_phai=(1010,620),fx=10),z=(1.03,1.16),at=(950,580))]
K[24]=[B('cho',M('dac','buon','DAC',x=700,y=440,s=2.8),O(lambda t,u:p('M-260,-120 L260,-120 L230,60 C120,140 -120,140 -230,60Z','#2E4A40',12)+p('M-90,60 h180 l-14,150 h-150Z','#22382F',10)+''.join(el(20*i-40+6*math.sin(t*3+i),230+((t*140+i*60)%200),7,4,'#8A6A2A',0) for i in range(5)),1360,620,1.0),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.3),1550,880,.62,r=-44),z=(1.02,1.12))]
K[25]=[B('cho',lambda t,u:f'<g filter="url(#f_am)">'+H.ong_tay((900,560),huong(90),1.7,NV['dac']['da'],ao=NV['dac']['ao'],tu=(120,760),khuyu=(420,820),w=60)+'</g>',
         O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.15,tay=False),880,560,1.0,r=84),
         O(lambda t,u:V_.ban_tay(NV['bong']['da'],NV['bong']['ao'],cong=.6),1330,600+0,.66,r=-96,di=(1560,610,1285,590),dur=.8),Q(1040,520,420,320,.3),z=(1.05,1.22),at=(1040,540))]
# ---- đoạn 6: mẹ dặn ----
K[26]=[B('nha',N('sang',1330,1050,1.75,'buon',dang='quy',flip=True),F('lua',I(lambda:p('M240,830 H1140 V900 H240Z','#6E5832',9)+p('M300,900 h50 v180 h-50Z M1040,900 h50 v180 h-50Z','#35200F',8),x=0,y=0,loc=False)),
             M('me','buon','ME',x=520,y=600,s=2.1,rot=-24),O(lambda t,u:p('M-330,-40 C-200,-110 200,-90 330,-10 L330,90 H-330Z','#5A4650',11)+ln('M-280,0 q260,-40 560,20',c='#3A2E38',w=10),660,850,1.0),
             tay((700,880),(930,960),(1190,850),'me',3.4),z=(1.04,1.16),at=(900,680))]
K[27]=[B('nha',M('sang','thuong',x=960,y=520,s=3.0,liec=0,rot=-12,chop_=True),z=(1.04,1.18),at=(960,460))]
K[28]=[B('trang_lo',giot(1010,520,880,2.2,0,2.0),z=(1.0,1.22),at=(990,480)),
       ('tôi chỉ mong',B('lang',O(lambda t,u:p('M-420,0 V-260 H420 V0Z','#D8C8A8',12)+p('M-500,-250 L-330,-470 H330 L500,-250Z','#A83A22',12)+''.join(ln(f'M{x},-260 L{x*.68:.0f},-465',c='#7A2414',w=8) for x in range(-440,460,62))+p('M-70,-160 h140 V0 h-140Z','#5A3418',9)+p('M-300,-180 h130 v100 h-130Z M170,-180 h130 v100 h-130Z','#4A6A7A',9),960,900,1.0,o=.9),mo_(.0,.01,0),Q(960,500,800,500,.3,'#FFD870'),z=(1.02,1.14),at=(960,660)))]
# ---- đoạn 7: ông Tư ngải ----
K[29]=[B('nha_tu',z=(1.0,1.18),at=(960,460),to=(960,420)),('Trẻ con',B('lang',I(lambda:p('M1180,900 V560 H1760 V900Z','#181008',10)+p('M1090,570 L1270,360 H1680 L1850,570Z','#2A1E0C',10)+p('M1400,660 h140 v240 h-140Z','#050302',8)+''.join(ln(f'M{x},900 v90',c='#20140A',w=26) for x in(1220,1400,1560,1720)),x=0,y=0,loc=False),
         toi(.24),N('sang_nho',420,1000,1.4,'so',di=(720,260),dur=2.8,flip=True),N('dac_nho',560,1010,1.4,'so',di=(860,400),dur=2.8,flip=True),z=(1.02,1.1)))]
K[30]=[B('nha_tu',N('tu',960,1050,1.9,'thuong','TU',dang='quy',voi_trai=(860,760),voi_phai=(1070,760)),O(lambda t,u:V_.ong_nua(),960,780,.55,r=84),z=(1.06,1.18),at=(960,660))]
K[31]=[B('nha_tu',I(V_.la_chuoi,x=960,y=650,s=1.6),O(lambda t,u:V_.ngai(t,.7),760,610,1.5),O(lambda t,u:V_.ngai(t+1.3,.7),1190,630,1.45,r=14),z=(1.04,1.2),at=(960,630))]
K[32]=[B('nha_tu',I(V_.la_chuoi,x=960,y=700,s=2.2),O(lambda t,u:V_.ngai(t,.9,cua=kep((u-.9)/.5)),960,600,2.9,r=0,run=0),z=(1.02,1.24),at=(960,580))]
K[33]=[B('nha_tu',M('dac','gian','DAC',x=960,y=450,s=3.2,run=0),O(lambda t,u:V_.ngai(t,.6),960,880,.8),z=(1.02,1.12),to=(960,470))]
K[34]=[B('nha_tu',M('tu','thuong','TU',x=1060,y=440,s=3.2),O(lambda t,u:V_.ban_tay(NV['tu']['da'],NV['tu']['ao'],cong=.0)if False else H.canh_tay((0,520),(-30,200),(0,0),NV['tu']['da'],NV['tu']['ao'],5.0),430,540,1.0),
         O(lambda t,u:ln('M0,0 V-230',c='#140C0A',w=74)+ln('M0,0 V-230',c=NV['tu']['da'],w=56)+V_.mong(0,-244,-90,80,40,'#B89A4A'),430,520,1.0),z=(1.02,1.14),at=(860,520))]
# ---- đoạn 8: luật của ngải ----
K[35]=[B('nha_tu',O(lambda t,u:H.ong_tay((0,0),huong(180),1.9,NV['tu']['da'],ao=NV['tu']['ao'],tu=(-560,-330),khuyu=(-300,-60),w=60),880,420,1.0),
         O(lambda t,u:''.join(f'<rect x="{(i*37)%70-35+((i*13)%9)*kep(u)*5:.0f}" y="{(u*700+i*47)%430:.0f}" width="11" height="11" fill="#F0F4F4"/>' for i in range(40)),900,470,1.0),
         O(lambda t,u:V_.lom_(-190,190,-40,30,150),900,900,1.1),z=(1.04,1.16),at=(900,640)),
       ('Ăn là nôn',B('nha_tu',M('tu','gian','TU',x=960,y=440,s=3.3),z=(1.05,1.15),at=(960,420)))]
def bong_bien(t,u):
    k=em((u-.4)/2.2)
    if k<.55: return N('dac',960,960,1.55+0,'thuong',nghieng=k*40,dang='dung' if k<.3 else 'quy',bong=False,ls='dem')(t,u)
    return TH(960,720,1.35)(t,u)
K[36]=[B('vach_toi',bong(bong_bien,o=.85),den(260,900,.9),z=(1.02,1.16),at=(960,560))]
K[37]=[B('nha_tu',M('sang','so','SANG',x=760,y=450,s=3.1,run=1.2,liec=12),bong(TH(1500,660,1.0),o=.75),z=(1.03,1.15),at=(900,500))]
K[38]=[B('nha_tu',Q(960,460,700,500,.2),N('tu',960,1010,2.1,'gian','TU',dang='quy',nghieng=0,voi_trai=(760,1010),voi_phai=(1160,1010)),z=(1.02,1.22),at=(960,700),to=(960,600))]
K[39]=[B('nha_tu',O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.2),1080,800,1.05,r=-26),O(lambda t,u:V_.giay_do(),930,500,1.3,di=(720,300,930,500),dur=1.0),O(lambda t,u:V_.ngai(t,.6),930,500,.8,di=(720,300,930,500),dur=1.0),
         O(lambda t,u:H.ong_tay((0,0),huong(10),1.5,NV['tu']['da'],ao=NV['tu']['ao'],tu=(-600,-420),khuyu=(-330,-90),w=60),750,380,1.0,di=(540,180,750,380),dur=1.0),z=(1.04,1.16),at=(960,560))]
def doi_hinh(t,u):
    k=em((u-.4)/1.8)
    a=bong(TH(960,820,1.45,quay=.5),o=.85*(1-k),mo=False)(t,u); b=bong(N('sang',960,1060,2.1,'thuong',bong=False),o=.9*k,mo=False)(t,u)
    return a+b
K[40]=[B('vach_toi',doi_hinh,den(230,900,1.0),lambda t,u:''.join(el(960+sx*50,430,9,7,'#8CFFC0',0,f'opacity="{em((u-2.0)/.5):.2f}"') for sx in(-1,1)),z=(1.02,1.16),at=(960,600),amb='dem_lang')]
K[41]=[B('nha_tu',O(lambda t,u:p('M-190,-330 H190 V250 H-190Z','#14242A',14)+''.join(ln(f'M{x},-320 q{w},280 {w*.4:.0f},560',c='#04090A',w=r) for x,w,r in((-130,14,40),(-30,-10,26),(120,8,48)))+el(70,-200,34,34,'#C8D8CC',0),1380,520,1.0),
         O(lambda t,u:V_.ke_gay(t,mat=kep((u-.8)/.5)),1420,780,.82,o=.92),M('tu','thuong','TU',x=520,y=520,s=2.6),z=(1.0,1.2),at=(960,520),to=(1180,480))]
# ---- đoạn 9: người đàn bà mở cửa ----
def nha_khoi(t,u):
    s=p('M-300,60 V-90 H300 V60Z','#C8C0B8',0)+p('M-370,-80 L-200,-270 H200 L370,-80Z','#D8D0C8',0)+p('M-60,-50 h120 V60 h-120Z','#3A3238',0)
    return s+el(-260,-300,44,44,'#F0ECE0',0)
K[42]=[B('bep',I(V_.bep_than,1.0,x=960,y=930,s=.8),khoi_(960,820,1.3,'#D8D0C8',6,.7),O(nha_khoi,960,420,1.0,o=.55),khoi_(760,700,.9,'#C8C0B8',4,.5),khoi_(1170,700,.9,'#C8C0B8',4,.5),z=(1.02,1.16),at=(960,480))]
K[43]=[B('cua_lip',N('man',1180,1070,2.0,'so',dang='dung',nghieng=-16,flip=True,voi_phai=(880,620)),den(820,800,1.1),z=(1.06,1.2),at=(1050,600)),
       ('Đúng giọng chồng',B('cua_lip',M('man','thuong',x=1000,y=450,s=3.2,rot=-18,liec=-14),den(420,900,1.0),z=(1.06,1.2),at=(960,440)))]
def chan_nguoc(t,u):
    s=''
    for x in(-110,110):
        s+=ln(f'M{x},-620 L{x},-60',c='#140C0A',w=104)+ln(f'M{x},-620 L{x},-60',c='#7E8A88',w=84)
        s+=p(f'M{x-52},-66 C{x-58},-20 {x-50},0 {x-30},14 L{x+30},14 C{x+50},0 {x+58},-20 {x+52},-66Z','#7E8A88',10)+p(f'M{x-40},-10 C{x-52},60 {x-30},110 {x},112 C{x+30},110 {x+52},60 {x+40},-10Z','#8E9A98',9)
    return s
K[44]=[B('nha',bong(N('sang',1360,1060,2.1,'nham',dang='quy',flip=True,bong=False),o=.95,mo=False),mat_(x=1340,y=520,d=30,r=9,chop_=(2.2,)),
             N('man',520,1060,1.9,'cuoi',dang='quy',voi_phai=(850,800),voi_trai=(700,830)),I(V_.mam_com,x=920,y=900,s=.8),den(150,900,1.0),z=(1.02,1.16),at=(960,640),amb='dem_lang')]
def vet_dai(t,u):
    return ''.join(ln(f'M{x+i*42},{y} q{18},{220} {-6},{480*em(u/1.4+.3):.0f}',c='#1A0E08',w=15)+ln(f'M{x+i*42+7},{y} q18,220 -6,{480*em(u/1.4+.3):.0f}',c='#D8C0A0',w=4) for x,y in((520,200),(1200,240)) for i in range(4))
def cua_toang(t,u):
    s=p('M-420,-620 H420 V330 H-420Z','#B8CCD8',16)+p('M-420,60 L-230,-120 L-60,20 L150,-190 L420,40 V330 H-420Z','#5A7468',0)+p('M-420,200 C-200,150 200,190 420,160 V330 H-420Z','#8A6E48',0)
    s+=p(f'M420,-620 L{640+14*math.sin(t*1.6):.0f},-560 V420 L420,330Z','#4A3418',14)+ln('M520,-560 V360',c='#2A1C0C',w=9)
    s+=ln('M-60,590 C-20,500 -10,420 -30,300 M110,600 C90,500 70,420 60,300',c='#3A2410',w=30,e='opacity=".75"')
    return s
K[45]=[B('nha_ngay',O(cua_toang,900,620,1.0),z=(1.0,1.18),at=(940,520)),('Người chẳng thấy',B('nha_ngay',I(V_.mam_com,x=760,y=840,s=.9),I(V_.dep,x=1350,y=900,s=1.1),z=(1.04,1.18),at=(1060,780)))]
K[46]=[B('nha_tu',N('dac',520,1060,1.7,'thuong',dang='quy'),N('sang',850,1070,1.7,'so',dang='quy'),N('tu',1420,1050,1.8,'thuong',dang='quy',flip=True),I(V_.bep_than,1.0,x=1130,y=970,s=.55),lambda t,u:V_.g(1130,960,.5,V_.duoc(t,0,0)),z=(1.04,1.16),at=(960,680))]
# ---- đoạn 10: đi vào rừng ----
K[47]=[B('cong_lang',N('man',960,1050,1.8,'buon',voi_phai=(1110,640),tp=(-40,-60)),N('bong',1085,780,1.25,'buon',bong=False),O(lambda t,u:p('M-40,-10 h80 v60 h-80Z','#8A6A2A',7)+f'<path d="M-14,-14 C-26,-50 4,-60 0,-90 C16,-60 30,-44 14,-14Z" fill="#FFB040"/>',780,720,1.0,loc=False),Q(780,690,300,260,.35,'#FF9A32'),suong(820,.14),z=(1.03,1.18),at=(940,620))]
K[48]=[B('cong_lang',M('man','khoc','MAN',x=1360,y=470,s=2.5),O(lambda t,u:V_.g(-40-60*em(u/.8),0,1,V_.khoai(True,t,.95),-8)+V_.g(120+60*em(u/.8),10,-1,V_.khoai(True,None,.95),8),620,720,1.15),
         O(lambda t,u:V_.ban_tay(NV['bong']['da'],NV['bong']['ao'],cong=.3),860,920,.6,r=-40),z=(1.03,1.14))]
K[49]=[B('cong_lang',N('dac',900,1030,1.65,'cuoi','DAC',voi_phai=(1120,520),di=None,flip=False,tt=(20,0)),suong(760,.12),z=(1.06,1.14),at=(960,620)),
       ('Mang cho con Bống',B('cong_lang',O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False),960,640,1.15,r=14*math.sin(1) if False else 0,run=5),Q(960,520,500,380,.3),z=(1.02,1.18),at=(960,520)))]
K[50]=[B('nui_ngay',N('dac',910,820,.9,di=(930,950),dur=4.5),N('sang',1040,860,.95,di=(1060,1000),dur=4.5),O(lambda t,u:V_.gui(),942,640,.2,di=(942,645,968,590),dur=4.5),suong(560,.3),suong(700,.3+0),z=(1.02,1.3),at=(960,560),to=(960,520))]
K[51]=[B('suoi',O(lambda t,u:V_.g(0,0,1,V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.55),0)+V_.g(40,-200,.6,V_.ngai(t,.8)),960,720,1.1,r=-16),luot(880),z=(1.02,1.2),at=(960,560))]
K[50]=[B('nui_ngay',N('dac',910,820,.9,di=(930,950),dur=4.5),N('sang',1040,860,.95,di=(1060,1000),dur=4.5),O(lambda t,u:V_.gui(),942,640,.2,di=(942,645,968,590),dur=4.5),suong(560,.3),suong(700,.3),z=(1.02,1.3),at=(960,560),to=(960,520)),
       ('đầu nguồn',B('suoi',N('dac',760,900,1.3,'thuong',voi_phai=(870,590)),N('sang',1160,910,1.3,'thuong',flip=True,voi_phai=(1050,600)),luot(860),I(V_.gui,x=640,y=640,s=.6),I(V_.gui,x=1290,y=650,s=.6),z=(1.03,1.16),at=(960,640))),
       ('chúng tôi bỏ',B('suoi',O(lambda t,u:V_.g(0,0,1,V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.35),0)+V_.g(20,-250,.7,V_.ngai(t,.9)),960,740,1.15,r=-12),luot(900),z=(1.02,1.22),at=(960,520)))]
# cảnh 51 (nói "Nó lạnh buốt"): môi khép, mắt mở to
K[51]=[B('suoi',M('sang','sung',x=960,y=450,s=3.4,run=1.6,chop_=False),lambda t,u:f'<ellipse cx="960" cy="430" rx="600" ry="520" fill="#8CD0FF" opacity="{.3*em(u/1.2):.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>',z=(1.02,1.22),at=(960,520))]
# ---- đoạn 11: qua suối ----
K[52]=[B('suoi',N('dac',760,900,1.35,'gian',voi_phai=(1010,640),di=(560,780),dur=3.0,nghieng=8),N('sang',1060,910,1.35,'so',voi_trai=(1010,640),di=(860,1080),dur=3.0,nghieng=-6),luot(830),luot(900),z=(1.02,1.16),at=(960,660))]
K[53]=[B('suoi',N('sang',1180,1120,1.5,'so',xoay=68,run=3,di=(900,1420),dur=3.0),I(V_.gui,x=1600,y=900,s=.7,di=(1300,840,1960,900),dur=2.6),luot(860),luot(940),
         N('dac',520,950,1.55,'so',voi_phai=(1050,800),nghieng=20,di=(360,860),dur=1.6),luot(980),z=(1.04,1.14),at=(980,680),rung=.1),
       ('Nó lao theo',B('suoi',M('sang','so',x=1230,y=640,s=2.3,rot=38,run=6,nhai=.5),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.8),880,520,1.0,r=112,run=4),luot(820),luot(880),luot(960),z=(1.05,1.2),at=(1060,620),rung=.0))]
def cong_(x,y,s,bieu_d='gian',bieu_s='nham'):
    def f(t,u):
        nhun=abs(math.sin(t*3.2))*10
        return (N('sang',x+40,y-150+nhun,s*.92,bieu_s,dang='quy',nghieng=20,bong=False,tt=(100,-40),tp=(-100,40))(t,u)
               +N('dac',x-30,y+nhun*.4,s,bieu_d,nghieng=14,tt=(-30,-70),tp=(30,70))(t,u))
    return f
K[54]=[B('suoi',cong_(900,1000,1.45),luot(930),luot(980),z=(1.04,1.18),at=(940,640)),('môi mím chặt',B('suoi',M('dac','gian',x=900,y=470,s=3.3,run=1.0,chop_=False),luot(960),z=(1.08,1.2),at=(960,500)))]
K[55]=[B('suoi',N('dac',760,1040,1.7,'thuong','DAC',dang='quy',voi_phai=(1040,930)),N('sang',1300,1040,1.7,'buon',dang='quy',flip=True),
         O(lambda t,u:ln('M-80,0 H120',c='#140C0A',w=92)+ln('M-80,0 H120',c=NV['sang']['da'],w=74)+p('M-30,-52 h90 v104 h-90Z','#4A7A32',9)+ln('M-30,-20 l90,24 M-30,16 l90,24',c='#8AB060',w=8),1070,935,1.0),z=(1.06,1.18),at=(1000,760))]
# ---- đoạn 12: luật của rừng ----
def ran(t,u):
    d=f'M-700,{-20} C-500,{-90+20*math.sin(t*2)} -300,60 -100,0 C60,{-60} 220,{40+14*math.sin(t*2+1)} 360,10'
    s=ln('M-980,40 L980,-30',c='#140C0A',w=78)+ln('M-980,40 L980,-30',c='#3A2A18',w=58)
    s+=ln(d,c='#050406',w=74)+ln(d,c='#14141C',w=56)+ln(d,c='#3A4250',w=10,e='stroke-dasharray="6 30"')
    s+=ln('M430,10 q50,60 10,210',c='#050406',w=60)+ln('M430,10 q50,60 10,210',c='#14141C',w=44)+el(438,240,44,62,'#14141C',9)+el(422,252,8,10,'#E8C030',0)+el(456,252,8,10,'#E8C030',0)
    return s+(ln('M440,300 v50 l-18,24 M440,350 l18,24',c='#C0282A',w=7) if int(t*3)%2 else '')
K[56]=[B('rung_ngay',N('dac',820,960,.62),N('sang',930,965,.62),suong(720,.16),z=(1.02,1.2),at=(960,560),to=(900,640)),
       ('Con rắn',B('rung_ngay',O(ran,900,300,1.0),N('dac',620,1060,1.6,'so',nghieng=18),N('sang',920,1070,1.6,'so',nghieng=18),z=(1.02,1.14),at=(960,540),to=(900,620)))]
K[57]=[B('rung_dem',O(lambda t,u:V_.ho_dau(t),960,520,1.15),lambda t,u:toi_(.7*(1-kep((u-.1)/1.2))),z=(1.0,1.18),at=(960,480),amb='rung_khuya'),
       ('Gọi tên thật',B('rung_ngay',N('dac',620,1070,1.6,'so',liec=22),N('sang',930,1070,1.6,'so',liec=22),mat_(x=1560,y=560,d=48,r=12,chop_=(1.6,)),lambda t,u:toi_(.2),z=(1.02,1.16),at=(1080,620)))]
K[58]=[B('rung_ngay',M('dac','cuoi','DAC',x=960,y=440,s=3.2),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False),1030,880,.82,r=-24,di=(1400,1200,1030,840),dur=.6),z=(1.03,1.12))]
K[59]=[B('lan',N('dac',690,900,1.15,'nham',xoay=-90),N('sang',1240,900,1.15,'nham',xoay=90),I(V_.bep_than,.8,x=960,y=930,s=.5),lambda t,u:V_.g(960,900,.75,V_.duoc(t,0,0)),z=(1.04,1.2),at=(960,720))]
