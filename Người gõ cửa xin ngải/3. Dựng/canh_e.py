"""Cảnh 250–316 (đoạn 56–70): chuồng trâu, đêm mưa thật, món hời, quả ổi nhận bạn, trưa rằm."""
from kit import *
from canh_cau import _go
from canh_c import gia,mgia,cho_
from canh_d import nguoi_gay,CUA,cua,then_go,cua_so_trang,thu_mua,mieng_dom
K={}
C_='#140C0A'
def rom(y=900,cao=220,seed=8,n=420,o=1):
    """lớp rơm phủ phía trước"""
    def f(t,u):
        R=random.Random(seed); s=''
        for i in range(n):
            x=R.randint(-40,1960); yy=y+R.randint(0,cao)-int(70*math.exp(-((x-960)/380)**2))
            s+=ln(f'M{x},{yy} l{R.randint(-90,90)},{R.randint(-30,30)}',c=R.choice(('#8A6E30','#6A5424','#A88A40','#4A3A18','#B89A50')),w=R.choice((5,7,9)))
        return f'<g filter="url(#f_dem)" opacity="{o}">{s}</g>'
    return f
def thu(x,y,s,quay=1.0,mat=1.0,tho_=1.0,run=0): return O(lambda t,u:V_.thu_nam(t,quay,mat,tho_),x,y,s,run=run)
def anh_duoc(t,u): return f'<ellipse cx="{(u*520)%2300-200:.0f}" cy="560" rx="260" ry="520" fill="#FF8A24" opacity=".24" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def vach_khe(gay_vao=False):
    def f(t,u):
        s=''.join(f'<path d="M{x},-20 h150 v1120 h-150Z" fill="#160E06" stroke="#080502" stroke-width="10"/>' for x in(-30,250,520,1240,1520,1790))
        if gay_vao:
            k=abs(math.sin(u*2.4)); s+=V_.gay_(1780,200,1780-700*k,200+430*k,34)
        return s
    return f
# ---- đoạn 56: chuồng trâu ----
K[250]=[B('chuong',thu(1010,860,1.05),N('sang',520,1040,1.7,'so',dang='quy',nghieng=18,voi_phai=(880,760)),lambda t,u:''.join(ln(f'M{760+(i*67)%520},{600+((u*300+i*91)%300)} l60,{(i%3)*14-14}',c='#A88A40',w=7) for i in range(14)),rom(880,240,o=1),z=(1.02,1.18),at=(960,760))]
K[251]=[B('chuong',Q(960,500,900,600,.2,'#FF7A20'),thu(960,880,.9),rom(900,240),anh_duoc,vach_khe(False),z=(1.02,1.14),at=(960,620)),
        ('Gậy chọc',B('chuong',thu(820,880,1.25,run=1.5),vach_khe(True),anh_duoc,rom(960,220),z=(1.04,1.18),at=(960,680)))]
K[252]=[B('chuong',O(lambda t,u:el(0,0,620,420,'#0C0C12',0)+''.join(ln(f'M{(i*131)%1100-550},{-340+(i*67)%640} q24,30 30,80',c='#2A303C',w=7) for i in range(60)),960,540,1.25),O(lambda t,u:V_.mat_to(liec=-20+8*math.sin(t),c='#4A2408',trang='#C8BCA8'),960,520,1.25,loc=False),rom(860,300,n=300),lambda t,u:toi_(.25),z=(1.02,1.2),at=(960,520))]
K[253]=[B('chuong',N('sang',960,1080,2.2,'so','SANG',voi_trai=(540,520),voi_phai=(1390,520)),anh_duoc,nguoi_gay(180,1090,1.5,'lang1',duoc_=True),nguoi_gay(1760,1090,1.5,'lang2',duoc_=True,flip=True),z=(1.04,1.14),at=(960,600))]
# ---- đoạn 57: nhà ông Tư trống ----
def nha_tu_tung(*lop,z=(1.02,1.16),at=(960,640),to=None): return B('nha_tu_sang',F('som',I(lambda:p('M-420,-40 L260,-130 L420,30 L-260,110Z','#8A6A38',10)+ln('M-330,-20 L330,-80 M-300,30 L370,-30 M-270,80 L390,20',c='#5A4420',w=9),x=720,y=900),O(lambda t,u:V_.ong_nua(),1250,940,.42,r=80)),*lop,z=z,at=at,to=to,amb='ban_ngay')
K[254]=[nha_tu_tung(suong(900,.2),to=(1100,760))]
def gay_khan(t,u): return V_.gay_(0,240,0,-420,30)+p(f'M-6,-420 C40,-440 90,-400 {110+26*math.sin(t*2.2):.0f},-300 C{96+20*math.sin(t*2.2):.0f},-250 60,-240 {70+30*math.sin(t*2.6):.0f},-190 C20,-230 10,-320 -6,-380Z','#8A2A1A',9)+el(0,-424,28,22,'#4A3018',8)
K[255]=[B('nui_ngay',O(gay_khan,860,860,1.15),suong(620,.3),z=(1.04,1.24),at=(940,560))]
K[256]=[B('nui_ngay',N('sang',960,980,1.3,'buon',bong=True),suong(520,.45),suong(640,.4),suong(760,.0),z=(1.4,1.05),at=(960,720),to=(960,560))]
# ---- đoạn 58: đêm trong lán ----
K[257]=[B('bep',N('sang_gia',760,1030,1.8,'buon',dang='quy',nghieng=8),I(V_.bep_than,1.0,x=1340,y=930,s=.7),z=(1.04,1.2),at=(840,640)),
        ('Lần này kể',B('bep',O(lambda t,u:V_.ban_tay(NV['sang_gia']['da'],NV['sang_gia']['ao'],ba=True),960,620,1.55,r=80),Q(1400,800,500,400,.35),z=(1.05,1.2),at=(960,560)))]
def lan_dat(*lop,z=(1.02,1.16),at=(960,640),to=None,rung=None,mua=.45): return B('lan',*lop,mua_(mua,190),z=z,at=at,to=to,rung=rung,amb='mua_')
def la_nen(t,u):
    R=random.Random(14); return ''.join(p(f'M{(x:=R.randint(-800,800))},{(y:=R.randint(-150,200))} q60,-44 130,-6 q-50,46 -130,6Z',R.choice(('#2E4422','#3A522A','#1C2C14','#4A5A22')),5) for _ in range(90))
def dac_om(vai=None,x=640,y=720,s=2.0,bieu='nham',rot=-70,run=2.0): return (M('dac',bieu,vai,x=x,y=y,s=s,rot=rot,than=False,chop_=False,run=run),O(lambda t,u:p(f'M-300,-90 C-60,{-160-14*math.sin(t*3):.0f} 260,-100 620,-40 L640,120 H-300Z','#5A4A52',11),x+340,y+60,1.0))
K[258]=[lan_dat(*dac_om(run=4),F('lanh',O(la_nen,960,900,1.0)),O(lambda t,u:V_.ngai(t,.9),900,840,.8,di=(880,700,1140,930),dur=.9),z=(1.04,1.18),at=(900,760))]
K[259]=[lan_dat(F('lanh',O(la_nen,960,760,1.35)),O(lambda t,u:V_.ngai(t,1.0,cua=.4),760,700,1.7),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.12),1450,760,1.15,r=-82),z=(1.02,1.2),at=(1000,720),mua=.25)]
K[260]=[lan_dat(F('lanh',O(la_nen,960,900,1.0)),M('dac','nham','DAC',x=820,y=470,s=3.0,rot=-24,run=2.4,chop_=False),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.3+.3*abs(math.sin(t*2))),1420+70*0,820,1.05,r=-58,run=6),mua=.3)]
def sang_nam(bieu='nham',x=1100,y=520,s=3.0,liec=0.0,ti=0.0,rot=64):
    def f(t,u):
        b=bieu
        if ti: b='thuong' if u<ti else 'nham'
        return M('sang',b,x=x,y=y,s=s,rot=rot,than=False,chop_=False,liec=liec)(t,u)
    return f
def goi_la(x,y): return F('lanh',O(la_nen,x,y,.9))
K[261]=[lan_dat(goi_la(1000,800),sang_nam(ti=1.4,liec=-18),lambda t,u:toi_(.2*kep((u-1.4)/.6)),at=(1040,520),to=(1100,520),z=(1.04,1.24),mua=.3)]
# ---- đoạn 59: một người khiêng cũng được ----
def tu_tuong(*lop,z=(1.02,1.14),at=(960,560)):
    """trong đầu: khung tròn sáng giữa màn tối"""
    return B('toi',sang_nam('nham',x=420,y=880,s=1.7,rot=40),lambda t,u:'<clipPath id="cp_ngh"><ellipse cx="1140" cy="460" rx="690" ry="400"/></clipPath><ellipse cx="1140" cy="460" rx="716" ry="424" fill="#E8D8A0" opacity=".5" filter="url(#r_mo30)"/><g clip-path="url(#cp_ngh)"><rect x="400" y="0" width="1500" height="900" fill="#8A6020"/>'+''.join(x(t,u) for x in lop)+'</g>'+el(640,800,44,34,'#E8D8A0',0,'opacity=".4"')+el(720,730,62,46,'#E8D8A0',0,'opacity=".4"'),z=z,at=at,amb='mua_')
def nha_ngoi(x,y,s): return O(lambda t,u:p('M-420,0 V-260 H420 V0Z','#D8C8A8',12)+p('M-500,-250 L-330,-470 H330 L500,-250Z','#A83A22',12)+''.join(ln(f'M{a},-260 L{a*.68:.0f},-465',c='#7A2414',w=8) for a in range(-440,460,62))+p('M-70,-160 h140 V0 h-140Z','#5A3418',9)+p('M-300,-180 h130 v100 h-130Z M170,-180 h130 v100 h-130Z','#4A6A7A',9),x,y,s,loc=False)
def thang_thuoc(x,y,s): return O(lambda t,u:p('M-110,-90 L110,-100 L120,90 L-104,100Z','#D8C8A0',9)+ln('M-108,0 L116,-6 M0,-94 L6,96',c='#8A2A1A',w=10)+V_.g(0,-150,.5,V_.khoi(t,0,0,1,'#F0F0E8',3,.6)),x,y,s,loc=False)
K[262]=[tu_tuong(nha_ngoi(1220,720,1.0),thang_thuoc(720,640,1.2))]
def chia_doi(t,u):
    o=max(0,1-em((u-1.2)/1.4))
    return V_.tram(t,.9,dai=1.4)+ln('M0,-200 L0,200',c='#FFF8C0',w=18,e=f'opacity="{o:.2f}"')+ln('M0,-200 L0,200',c='#FFD860',w=54,e=f'opacity="{.4*o:.2f}" filter="url(#r_mo9)"')
K[263]=[tu_tuong(O(chia_doi,1140,480,1.0,loc=False),z=(1.04,1.22),at=(1100,480))]
K[264]=[lan_dat(goi_la(960,940),sang_nam('nham',x=1280,y=520,s=2.7,rot=70),O(lambda t,u:V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.2),700,760,1.1,r=66,di=(350,880,780,700),dur=1.4,run=3),mua=.3,at=(1040,560))]
def lung_ao(t,u): return p('M-520,520 C-560,0 -340,-420 0,-440 C340,-420 560,0 520,520Z',NV['sang']['ao'],14)+ln('M0,-420 V520 M-300,-200 q60,300 10,600 M320,-180 q-80,300 -20,600',c=NV['sang']['ao2'],w=20)
def tay_truot(t,u):
    k=em((u-1.2)/2.2)
    return V_.g(-80,-160+420*k,1.0,V_.ban_tay(NV['dac']['da'],NV['dac']['ao'],ut=False,cong=.75-.45*k),22)+''.join(ln(f'M{-190+i*70},{-260} q6,{200*k:.0f} 0,{360*k:.0f}',c='#241A14',w=14) for i in range(4) if k>0)
def dau_sau(t,u): return el(960,150,215,200,NV['sang']['toc'],12)+ln('M800,100 q160,-90 320,0 M780,180 q70,90 40,150 M1120,170 q-60,100 -20,160',c='#000',w=9)
K[265]=[B('lan',F('dem',O(lung_ao,1000,620,1.05),dau_sau,O(tay_truot,960,620,1.0)),mua_(.25,120),z=(1.04,1.2),at=(940,600),amb='mua_')]
# ---- đoạn 60: bàn tay trong đêm ----
def man_mua(t,u): return mua(t,.75,240)+mua(t+3,.4,160)
K[266]=[B('rung_dem',man_mua,O(lambda t,u:V_.tay_dai(t,u,ngai_=False),700,760,1.15,di=(2000,330,860,720),dur=2.4),lambda t,u:'<path d="M-40,-40 H1960 V150 L1500,230 L960,120 L420,240 L-40,160Z" fill="#141E0C"/>',z=(1.02,1.16),at=(960,620),amb='mua_')]
def tay_be(t,u):
    x=300+40*math.sin(u*3); d=f'M1900,-60 L1460,780 L{1000},{420} L{x+260},{800+20*math.sin(u*6):.0f}'
    s=V_.ron._ong(d,96,C_)+V_.ron._ong(d,74,'#6E6D62')+el(1460,780,54,48,'#77766A',0)+el(1000,420,48,44,'#77766A',0)
    return s+''.join(V_.ron._ong(f'M{x+260},800 L{x+260+dx},{860+dy}',44,C_)+V_.ron._ong(f'M{x+260},800 L{x+260+dx},{860+dy}',28,'#77766A')+mong(x+260+dx,866+dy,110+i*14,100,22,'#C8B888') for i,(dx,dy) in enumerate(((-110,10),(-70,50),(-20,60))))
from hinh import mong
K[267]=[B('lan',F('dem',goi_la(960,960),tay_be),mua_(.4,160),z=(1.02,1.16),at=(900,640),to=(780,740),amb='mua_')]
K[268]=[B('lan',goi_la(960,900),O(lambda t,u:V_.tay_dai(t,u,kep_=True),760,720,1.6,di=(760,720,1900,330),dur=2.6),mua_(.3,140),z=(1.02,1.14),at=(960,640),amb='mua_')]
def nuot(t,u):
    hon=em((u-1.4)/2.0)
    k=V_.ke_gay(t,hon=hon,mieng=max(0,1-abs(u-.8)*2),khuon='dac' if u>2.4 else None)
    return k+(V_.g(30,-475+0,.28,V_.ngai(t,1.0)) if u<1.0 else '')
K[269]=[B('rung_dem',man_mua,O(nuot,960,1150,1.6),sam_((.15,.3,2.35)),z=(1.04,1.2),at=(960,480),amb='mua_'),
        ('Mặt nó đổi',B('rung_dem',mgia(x=960,y=440,s=3.5,bieu='cuoi'),man_mua,sam_((.1,.4)),lambda t,u:toi_(.2),z=(1.02,1.2),amb='mua_'))]
def chay_(x,y,s,di,dur,bieu='so',tram_=True,nga=0.0):
    def f(t,u):
        X=di[0]+(di[1]-di[0])*kep(u/dur); h=abs(math.sin(t*8))*24
        r=F(LS[0],lambda t2,u2:V_.g(X-10*s,y-245*s-h,.42*s,V_.tram(t2,0),22))(t,u) if tram_ else ''
        r+=N('sang',X,y-h,s,bieu,nghieng=26+nga,tt=(60*math.sin(t*8),-20),tp=(-60*math.sin(t*8),20))(t,u)
        return r
    return f
K[270]=[B('lan',M('sang','sung',x=960,y=440,s=3.2,chop_=False,run=3),mua_(.4,160),z=(1.02,1.2),amb='mua_'),
        ('Tôi ôm trầm',B('rung_dem',chay_(960,1040,1.5,(500,1750),2.6),man_mua,z=(1.02,1.14),at=(960,640),amb='mua_',rung=.0))]
# ---- đoạn 61: tiếng gọi thấp dần ----
def doc(*lop): return lambda t,u:'<path d="M-40,560 L1960,1000 V1140 H-40Z" fill="#10160E"/>'+''.join(x(t,u) for x in lop)
K[271]=[B('rung_dem',doc(),chay_(960,900,1.45,(300,1250),3.2,nga=20),man_mua,z=(1.02,1.16),at=(960,640),rung=.0,amb='mua_'),
        ('Sang ơi',B('rung_dem',N('dac',520,900,1.05,'so','DAC',o=.6,voi_phai=(720,540),bong=False),man_mua,z=(1.0,1.2),at=(600,600),amb='mua_'))]
def cui_dan(t,u):
    k=em(u/3.0)
    if k<.5: return N('dac',960,1000,1.5,'so',o=.75,nghieng=60*k,dang='dung' if k<.28 else 'quy',bong=False)(t,u)
    return F('dem',TH(960,760,1.3,quay=1.0))(t,u)
K[272]=[B('rung_dem',cui_dan,man_mua,lambda t,u:toi_(.2),z=(1.02,1.18),at=(960,700),amb='mua_')]
K[273]=[B('rung_dem',lambda t,u:toi_(.6),mat_(x=960,y=900,d=54,r=14),man_mua,z=(1.0,1.2),at=(960,720),amb='mua_'),
        ('ang',B('rung_dem',O(lambda t,u:V_.mieng_ngai(t,.3+min(1,2*am('THU',t)),dom=0,rang=True,hong=False),960,560,.9),lambda t,u:toi_(.45),man_mua,z=(1.02,1.25),rung=.0,amb='mua_'))]
K[274]=[B('rung_dem',M('sang','khoc',x=960,y=460,s=3.0,run=3),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.1),590,560,1.05,r=12,run=3),O(lambda t,u:f'<g transform="scale(-1,1)">{V_.ban_tay(NV["sang"]["da"],NV["sang"]["ao"],cong=.1)}</g>',1330,560,1.05,r=-12,run=3),man_mua,z=(1.04,1.18),amb='mua_'),
        ('không còn là tiếng',B('rung_dem',O(lambda t,u:V_.thu_nam(t,1,1),960,760,1.2),man_mua,lambda t,u:toi_(.25*kep(u/2)),z=(1.02,1.2),at=(860,700),amb='mua_'))]
# ---- đoạn 62: món hời ----
def rao(*lop,z=(1.02,1.14),at=(960,600),to=None): return B('hang_rao_ngay',*lop,z=z,at=at,to=to)
K[275]=[rao(gia(960,1060,1.95,'cuoi',voi_trai=(930,700),voi_phai=(990,700)),z=(1.0,1.14)),('Mày giữ trầm',rao(mgia(x=960,y=440,s=3.4,bieu='cuoi',vai='GIA'),lambda t,u:toi_(.14),z=(1.04,1.2),at=(960,460)))]
def phoi_ao(x,y): return F('am',O(lambda t,u:ln('M-320,-260 H320',c='#4A3418',w=12)+p(f'M-190,-260 H-10 l20,{250+16*math.sin(t*2):.0f} H-200Z','#6A4438',9)+p(f'M40,-260 H230 l-14,{220+12*math.sin(t*2+1):.0f} H50Z',NV['dacgia']['ao'],9),x,y,1.0))
K[276]=[rao(mgia(x=470,y=430,s=2.7,bieu='cuoi',vai='GIA'),phoi_ao(1340,560),N('man',1380,1040,1.35,'cuoi',voi_trai=(1250,420),voi_phai=(1400,420)),z=(1.0,1.14),at=(960,560),to=(1120,560))]
K[277]=[rao(F('am',O(lambda t,u:p('M-90,-600 L0,-690 L90,-600 V600 H-90Z','#6A5030',13),960,620,1.0)),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.95),900,520,1.3,r=88,run=2.5),Q(960,520,400,340,.2,'#FFF0D0'),z=(1.05,1.24),at=(960,520))]
def nha_sang(*lop,z=(1.02,1.14),at=(960,620),to=None): return B('nha',*lop,z=z,at=at,to=to,amb='dem_lang')
def tram_bao(x,y,s): return F('lua',O(lambda t,u:V_.tram(t,.3)+''.join(p(f'M{a},-120 q70,60 16,250 q-84,-60 -16,-250Z','#7A6A44',9) for a in(-300,-90,120,300)),x,y,s))
K[278]=[nha_sang(tram_bao(560,860,.8),M('me','nham',x=1400,y=690,s=1.9,rot=70,than=False,chop_=False),F('lua',I(lambda:p('M-330,-60 C-100,-140 160,-100 330,-40 L340,80 H-330Z','#5A4650',11),x=1140,y=780)),thang_thuoc(1020,640,.8),z=(1.02,1.18),at=(860,720),to=(1180,700))]
K[279]=[nha_sang(N('sang',700,1050,1.85,'buon',dang='quy',nghieng=26,voi_trai=(640,560),voi_phai=(800,560)),tram_bao(1320,900,.95),den(1700,800,.9,.8),z=(1.06,1.22),at=(860,700))]
# ---- đoạn 63: mẹ không uống thuốc ----
def bat_thuoc(x,y,s,**k): return O(lambda t,u:V_.bat(False)+el(0,-24,120,26,'#3A2410',0)+V_.khoi(t,0,-60,.7,'#E8E0D0',3,.45),x,y,s,**k)
K[280]=[nha_sang(M('me','buon',x=640,y=450,s=2.7,liec=16),bat_thuoc(900,790,.9),O(lambda t,u:V_.ban_tay(NV['me']['da'],NV['me']['ao'],cong=.6),780,900,.75,r=40),tram_bao(1560,780,.6),z=(1.02,1.14),at=(1000,560)),
        ('Cái khúc kia',nha_sang(M('me','thuong','ME',x=960,y=450,s=3.3,liec=14),den(300,900,1.0),z=(1.04,1.16),at=(960,460)))]
K[281]=[nha_sang(M('sang','buon',x=960,y=520,s=3.2,rot=20),lambda t,u:toi_(.25*kep(u/2)),z=(1.02,1.16),at=(960,540))]
K[282]=[nha_sang(bat_thuoc(700,940,.9,di=(900,740,700,940),dur=.8),M('me','nham','ME',x=1180,y=470,s=2.7,rot=26),F('lua',O(lambda t,u:p('M-200,-600 H200 V600 H-200Z','#2E2010',12),1620,540,1.0)),z=(1.02,1.16),at=(1000,600))]
# ---- đoạn 64: giấc mơ mái ngói ----
def giau(*lop,z=(1.02,1.12),at=(960,600),amb='dem_lang'): return B('mo_vang',mo_mong(*lop),z=z,at=at,amb=amb)
def mam_day(x=960,y=900): return lambda t,u:V_.g(x,y,1.25,V_.mam_com()+el(-20,-10,110,56,'#8A3A1A',9)+el(-20,-22,86,36,'#A85A2A',0)+el(240,60,90,44,'#C8782A',9)+''.join(el(-260+(i*23)%70,80-(i*11)%30,16,10,'#B86A3A',5) for i in range(12)))
def sang_map(vai=None,bieu='cuoi',x=960): return N('sang',x,1030,2.1,bieu,dang='quy',voi_phai=(x+200,800),voi_trai=(x-200,800))
K[283]=[giau(nha_ngoi(960,640,.9),sang_map(),mam_day(),Q(960,500,900,500,.3,'#FFD870'),z=(1.0,1.18),at=(960,720))]
def cua_lim(x=960,y=540,rung_moc=(.3,.75,1.7,2.15)):
    def f(t,u):
        k=_go(u,rung_moc); s=p('M-430,-600 H430 V520 H-430Z','#3A1A10',16)+ln('M0,-600 V520',c='#1C0A06',w=20)+''.join(p(f'M{a},{b} h300 v220 h-300Z','#4A2214',10) for a in(-370,70) for b in(-520,-240))+el(-60,-40,26,26,'#C8A23A',9)+el(60,-40,26,26,'#C8A23A',9)
        s+=f'<g transform="translate({6*k*math.sin(t*60):.1f},0)">'+''.join(p(f'M{a},60 h300 v420 h-300Z','#4A2214',10) for a in(-370,70))+'</g>'
        s+=''.join(f'<ellipse cx="0" cy="330" rx="{90+340*(1-k)+i*70:.0f}" ry="{40+140*(1-k)+i*30:.0f}" fill="none" stroke="#FFF0C0" stroke-width="7" opacity="{.6*k/(i+1):.2f}"/>' for i in range(3))
        return f'<g transform="translate({x},{y})">{s}</g>'
    return f
K[284]=[giau(cua_lim(960,500),z=(1.0,1.2),at=(960,700))]
K[285]=[giau(cua_lim(1640,420,()),mam_day(820,900),sang_map(x=420),z=(1.0,1.12)),('người ngồi ăn',B('mo_vang',mo_mong(M('sang','cuoi',x=960,y=450,s=3.5,chop_=False,xanh=0)),mam_day(960,1180),lambda t,u:toi_(.35*em(u/1.4)),z=(1.02,1.26),at=(960,450),amb='dem_lang'))]
K[286]=[nha_sang(M('sang','sung',x=800,y=440,s=3.0,chop_=False,run=2),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.8),1330,840,.9,r=-30,run=3),*[giot(x,0,1000,1.3,i*.5,1.4) for i,x in enumerate((240,1600))],z=(1.02,1.16),at=(960,520))]
# ---- đoạn 65: đêm không gõ ----
K[287]=[CUA(F('dem',N('sang',520,1060,1.9,'buon',dang='quy',liec=14)),den(960,940,.9),lambda t,u:toi_(.14),z=(1.02,1.18),at=(960,660))]
def den_tay(x,y): return F('lua',O(lambda t,u:den_(t,0,0,.9),x,y,1.0))
def rao_dem(*lop,z=(1.02,1.14),at=(960,700),to=None,mua=.35): return B('hang_rao',*lop,mua_(mua,150),z=z,at=at,to=to,amb='mua_')
K[288]=[rao_dem(thu(1220,880,.9,quay=.3,mat=.4),N('sang',360,1070,1.8,'so',di=(80,520),dur=2.0,voi_phai=(700,640)),den_tay(700,700),lambda t,u:toi_(.1),to=(1100,780))]
K[289]=[rao_dem(thu(1000,720,2.0,mat=.8,tho_=1.5),den_tay(220,900),z=(1.04,1.18),at=(780,700),mua=.25),('Ngải',B('rung_dem',O(lambda t,u:V_.mieng_ngai(t,.2+min(1,2.2*am('THU',t)),dom=0,rang=True,hong=False),960,560,.95),lambda t,u:toi_(.3),mua_(.3,140),z=(1.02,1.18),amb='mua_'))]
K[290]=[rao_dem(M('sang','buon',x=760,y=470,s=2.9),O(lambda t,u:den_(t,0,0,1.2,tat=.7+.3*abs(math.sin(t*9))),1420,900,1.0,run=4),mua=.3,at=(960,560))]
# ---- đoạn 66: củ khoai ----
def khoai_doi(x,y,s,t_=True):
    def f(t,u):
        k=em((u-.5)/.9)
        return F('lua',O(lambda t2,u2:V_.g(-70*k,0,1,V_.khoai(True,t2),-8*k),x,y,s),O(lambda t2,u2:V_.g(90*k+40,0,-1,V_.khoai(True),8*k),x,y,s),
                 O(lambda t2,u2:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.55),x-290-70*k*s,y+250,.85,r=32),O(lambda t2,u2:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.55),x+290+90*k*s,y+250,.85,r=-32))(t,u)
    return f
K[291]=[rao_dem(khoai_doi(960,620,1.3),Q(960,620,520,340,.24),mua=.2,at=(960,640))]
def co_(x,y): return F('dem',O(lambda t,u:''.join(ln(f'M{(i*47)%560-280},60 q{(i%5)*8-16},-60 {(i%7)*10-30},{-90-(i%4)*26}',c=('#2A4628' if i%2 else '#3E5A36'),w=9) for i in range(46)),x,y,1.0))
K[292]=[rao_dem(thu(1380,800,1.05,quay=.8),O(lambda t,u:H.ong_tay((0,0),huong(0),1.0,NV['sang']['da'],ao=NV['sang']['ao'],tu=(-700,-420),khuyu=(-420,-60),w=60),600,840,1.0,di=(420,560,620,860),dur=1.2),
          O(lambda t,u:V_.khoai(True,t),700,900,1.0,di=(520,600,720,900),dur=1.2),co_(720,1000),mua=.2,at=(900,800)),
        ('Của mày',rao_dem(M('sang','khoc','SANG',x=960,y=440,s=3.2,rot=14,liec=12),mua=.3,at=(960,480)))]
def mat_uot(t,u): return V_.mat_to(liec=10*math.sin(t*.8),mo=1.0,c='#4A2408',trang='#C8BCA8')
def mat_thu_can(lop_them=None,z=(1.04,1.22),amb='mua_'):
    return B('toi',O(lambda t,u:el(0,0,900,640,'#0C0C12',0)+''.join(ln(f'M{(i*131)%1700-850},{-520+(i*67)%1000} q24,30 30,90',c='#2A303C',w=8) for i in range(130)),960,540,1.0),
             O(mat_uot,960,480,1.2,loc=False),*(lop_them or []),mua_(.2,100),z=z,at=(960,500),amb=amb)
K[293]=[mat_thu_can([O(lambda t,u:V_.khoai(True),960,940,.85,o=.7)])]
def khoai_day(t,u):
    k=em((u-.6)/1.6)
    return V_.g(860-420*k,900,1.25,V_.khoai(True,t))+V_.g(1100,930,.6,V_.khoai(True),0)
K[294]=[rao_dem(thu(1340,740,1.3,quay=1.0),F('lua',O(khoai_day,0,0,1.0),O(lambda t,u:'',0,0)),co_(900,1040),mua=.2,at=(900,780),z=(1.04,1.16))]
def om_thu(*lop,z=(1.04,1.18),at=(960,640),mua=.3,x=760):
    return rao_dem(thu(1040,860,1.25,mat=.5),N('sang',x,1060,1.95,'khoc',dang='quy',nghieng=28,voi_phai=(940,860),voi_trai=(780,900)),*lop,mua=mua,z=z,at=at)
K[295]=[om_thu(z=(1.02,1.2),at=(880,700))]
def goi(t,u): return p('M-520,300 C-420,-40 -120,-130 220,-90 C440,-60 540,120 560,300Z',NV['sang']['quan'],14)+ln('M-440,200 q340,-200 940,-20',c='#141210',w=14)
K[296]=[B('chuong',F('dem',O(goi,900,840,1.25),O(lambda t,u:V_.chan_dat(t,True),960,720,1.15,di=(1400,420,940,710),dur=1.1)),Q(880,780,420,260,.18,'#9CC4E0'),
          lambda t,u:f'<circle cx="{830}" cy="{775}" r="{96+8*math.sin(t*5):.0f}" fill="none" stroke="#FFE0A0" stroke-width="9" opacity="{.7*em((u-1.6)/.6):.2f}"/>',rom(980,200,n=240),z=(1.02,1.2),at=(920,720))]
def diu(t,u):
    X=1500-800*kep(u/4.0)
    return F('dem',TH(X+260,790,1.1,quay=.2,di=None))(t,u)+N('sang',X-40,1040,1.75,'buon',nghieng=-22,voi_phai=(X+220,720),dang='dung')(t,u)
K[297]=[rao_dem(diu,mua=.2,at=(960,700))]
# ---- đoạn 67: mảng lông cháy ----
def long_vai(t,u):
    s=H._m(H.xu([(-760,420),(-640,-120),(-240,-330),(260,-300),(660,-80),(760,420)],44,48,95),'#0C0C12')
    s+=''.join(ln(f'M{(i*137)%1200-600},{-220+(i*71)%560} q30,50 40,120',c='#2A303C',w=8) for i in range(80))
    s+=el(40,-40,270,170,'#3A1E14',0,'filter="url(#r_mo9)"')+el(40,-40,190,110,'#6A3428',0,'opacity=".9"')+''.join(ln(f'M{-130+i*38},{-90+(i*29)%90} q{(i%3)*14-14},-44 {(i%5)*9-18},-70',c=('#8A5A2A' if i%2 else '#1A0C06'),w=9) for i in range(10))
    return s
def vuot(x,y): 
    return lambda t,u:F('dem',O(lambda t2,u2:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.2),x-260*em(u/2.2),y+60*em(u/2.2),1.0,r=-60))(t,u)
K[298]=[B('chuong',F('dem',O(long_vai,960,680,1.0)),vuot(1360,720),z=(1.04,1.2),at=(960,620))]
K[299]=[CUA(ky_uc(M('sang','gian',x=1430,y=480,s=2.4,run=3),O(lambda t,u:V_.cui_(t,0,0,1.0),900,520,1.0,di=(1250,200,760,720),dur=.7,r=-30),O(lambda t,u:V_.g(0,0,1,V_.tan_lua(t,0,0,70,420,max(0,u-.6))),760,720,1.0,loc=False),
          F('dem',TH(560,780,1.05,quay=.6,di=(700,420),dur=1.6))),z=(1.04,1.16),at=(960,640),rung=.65)]
K[300]=[om_thu(z=(1.05,1.18),x=720),('Tao xin lỗi',B('chuong',M('sang','khoc','SANG',x=960,y=440,s=3.3,rot=12),rom(1000,160,n=160),z=(1.04,1.16)))]
K[301]=[mat_thu_can([lambda t,u:'<ellipse cx="1090" cy="430" rx="20" ry="20" fill="#E8F4FF" opacity=".95"/><ellipse cx="1090" cy="430" rx="48" ry="48" fill="#A8C8FF" opacity=".45" filter="url(#r_mo9)"/>'],amb='dem_lang')]
# ---- đoạn 68: tên gì ----
def goi_dau(*lop,z=(1.02,1.14),at=(960,700),to=None,quay=1.0,mat=.6):
    return B('chuong',N('sang',640,1020,1.9,'buon',dang='quy',nghieng=10,voi_phai=(960,780)),thu(1120,860,1.1,quay=quay,mat=mat),*lop,rom(980,180,n=200),z=z,at=at,to=to,amb='dem_lang')
K[302]=[goi_dau(cua_so_trang(1520,340,.42,khuyet=True),z=(1.02,1.18))]
K[303]=[mat_thu_can([O(lambda t,u:V_.mieng_ngai(t,min(1,1.9*am('THU',t)),dom=0,rang=True,hong=False),960,900,.42)],z=(1.02,1.16),amb='dem_lang')]
K[304]=[B('chuong',M('sang','khoc','SANG',x=860,y=420,s=3.0,rot=22),F('dem',O(lambda t,u:V_.thu_nam(t,1,.5),1100,940,1.0)),lambda t,u:''.join(el(1010+i*44,560+360*((u*.9+i*.37)%1),9,15,'#CFE4EA',3) for i in range(3)),z=(1.02,1.14))]
K[305]=[mat_thu_can([lambda t,u:toi_(.7*em((u-.7)/1.0))],amb='dem_lang')]
def sang_dan(t,u): return f'<rect x="-200" y="-200" width="2320" height="1480" fill="#E8A860" opacity="{.3*em(u/4.0):.2f}" style="mix-blend-mode:screen"/>'
K[306]=[goi_dau(sang_dan,z=(1.16,1.0),at=(980,680),mat=0)]
# ---- đoạn 69: sắp đặt ----
K[307]=[B('cong_lang',N('man',760,940,1.35,'so',di=(880,620),dur=4.0),N('bong',880,880,1.15,'buon',di=(1000,740),dur=4.0),N('me',1060,930,1.3,'buon',di=(1200,860),dur=4.0),N('sang',1420,1050,1.8,'buon',voi_trai=(1250,620),flip=False),lambda t,u:sang_dan(t,9),z=(1.02,1.14),at=(980,640))]
K[308]=[B('cong_lang',O(lambda t,u:V_.ban_tay(NV['me']['da'],NV['me']['ao'],cong=.2),1140,760,1.05,r=-24),O(lambda t,u:V_.muoi(.8),960,610,1.5,di=(680,520,1080,640),dur=1.1),
          O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.6),760,760,1.05,r=58,di=(430,720,880,800),dur=1.1),z=(1.04,1.16),at=(960,640))]
K[309]=[B('cong_lang',M('man','buon','MAN',x=760,y=450,s=2.9,liec=14),M('bong','nham',x=1090,y=690,s=1.5,rot=-20),lambda t,u:toi_(.1),z=(1.02,1.18),at=(900,500))]
K[310]=[B('cong_lang',M('man','khoc','MAN',x=960,y=430,s=3.4,rot=16),O(lambda t,u:p('M-190,40 C-180,-130 180,-130 190,40Z',NV['bong']['toc'],10),1140,900,1.2),lambda t,u:f'<path d="M1080,{540+330*em((u-.8)/.9):.0f} q-16,28 0,42 q16,-14 0,-42Z" fill="#CFE4EA"/>',z=(1.04,1.2),at=(1000,600))]
K[311]=[B('cong_lang',M('sang','buon',x=960,y=450,s=3.2,rot=0,liec=0,run=0),lambda t,u:'',z=(1.02,1.16),at=(960,480))]
K[312]=[B('cong_lang',N('man',1000,940,1.45,'gian',di=(760,1150),dur=4.0),N('bong',1090,820,1.0,'nham',di=(850,1210),dur=4.0,bong=False),F('som',O(lambda t,u:'',0,0)),N('sang',300,1090,2.1,'buon'),z=(1.02,1.14),at=(900,620)),
        ('đem chồng em về',B('cong_lang',M('man','gian','MAN',x=960,y=440,s=3.4,liec=0,chop_=False),z=(1.06,1.24),at=(960,440)))]
# ---- đoạn 70: nó đi tìm con bé ----
def nga_toi(t,u): return f'<rect x="-200" y="-200" width="2320" height="1480" fill="#2A0A14" opacity=".32"/>'
K[313]=[B('san_chieu',gia(960,1060,2.0,'nham',nghieng=-6),nga_toi,khoi_(960,500,.7,'#D8D8D0',3,.3),z=(1.02,1.16),at=(960,560)),('quay về phía',B('san_chieu',mgia(x=960,y=440,s=3.4,bieu='cuoi',liec=30,xanh=1.0),nga_toi,z=(1.04,1.18),at=(1060,440)))]
def tay_dai_gia(x,y,s,dai=1.0,vung=True):
    """Đắc giả đi, hai tay dài quá gối"""
    def f(t,u):
        k=math.sin(t*5.2)*26 if vung else 0; c=NV['dacgia']
        tay_=''.join(V_.ron._ong(f'M{x+d*46*s},{y-318*s} Q{x+d*(96*s)+k*d*s},{y-190*s} {x+d*88*s+k*s},{y-40*s+(1-dai)*-150*s}',26*s,C_)+V_.ron._ong(f'M{x+d*46*s},{y-318*s} Q{x+d*(96*s)+k*d*s},{y-190*s} {x+d*88*s+k*s},{y-40*s+(1-dai)*-150*s}',19*s,c['ao'])
                     +el(x+d*88*s+k*s,y-30*s+(1-dai)*-150*s,16*s,20*s,c['da'],7)+''.join(mong(x+d*88*s+k*s+a*s,y-16*s+(1-dai)*-150*s,90+a*2,44*s*dai,7*s) for a in(-9,0,9)) for d in(-1,1))
        return N('dacgia',x,y,s,'cuoi',tt=(2,0),tp=(-2,0))(t,u)+F(LS[0],lambda t2,u2:tay_)(t,u)
    return f
from hinh import mong
K[314]=[B('lang_dem',lambda t,u:tay_dai_gia(960,880+170*kep(u/4),1.1+.55*kep(u/4))(t,u),z=(1.02,1.12),at=(960,640),rung=.0),('Bố đến đón',B('lang_dem',mgia(x=960,y=440,s=3.5,bieu='cuoi',vai='GIA',xanh=1.0),lambda t,u:toi_(.18),z=(1.04,1.22)))]
K[315]=[B('nha',N('man',420,1040,1.75,'so',dang='quy',voi_phai=(560,760),nghieng=-8),N('bong',560,1040,1.6,'khoc'),N('me',1150,1060,1.95,'gian',voi_trai=(960,620),voi_phai=(1330,560)),
          F('lua',O(lambda t,u:V_.don_ganh(-290,90,290,-40),1150,610,1.0)),den(1760,900,.9),z=(1.02,1.16),at=(900,640),amb='dem_lang')]
K[316]=[CUA(F('dem',O(lambda t,u:H.ong_tay((0,0),huong(10),1.0,NV['dacgia']['da'],ao=NV['dacgia']['ao'],tu=(900,500),khuyu=(520,260),w=62),960,560,1.0)),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],mong_=1.0,tay=False),920,540,1.25,r=-14,di=(1500,900,920,540),dur=1.1),z=(1.04,1.2),at=(960,560),rung=1.2)]
