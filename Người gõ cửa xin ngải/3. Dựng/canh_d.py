"""Cảnh 179–249 (đoạn 41–55): tiếng gõ, con thú, mười ngón tay, ông Tư, làng vây."""
from kit import *
from canh_b import nam_chong
from canh_c import cho_,gia,mgia,dan_lang,khe,long_ga,mep_gao,mat_nguoc,nuoc_
from canh_cau import _go
K={}
C_='#140C0A'
def cua(rung=None,**k):
    def f(t,u):
        r=_go(u,rung) if rung else 0
        return H.cua_lip(t,rung=r,**k)
    return f
def CUA(*lop,z=(1.02,1.12),at=(960,540),to=None,amb='dem_lang',rung=None): return B('cua_lip',*lop,z=z,at=at,to=to,amb=amb,rung=rung)
def cam_cui(x=1330,y=1060,s=1.85,bieu='so',vai=None,**k):
    def f(t,u):
        return N('sang',x,y,s,bieu,vai,voi_trai=(x-200,y-330*s/1.4),**k)(t,u)+F('lua',O(lambda t2,u2:V_.cui_(t2,0,0,.62),x-230,y-330*s/1.4,1.0))(t,u)
    return f
# ---- đoạn 41: tiếng gõ đầu tiên ----
K[179]=[B('nha',O(lambda t,u:V_.g(0,0,1,den_(t,0,0,1.6,tat=max(.25,1-u/3))),420,900,1.0),lambda t,u:toi_(.45*kep(u/3)),z=(1.02,1.18),at=(960,640),amb='dem_lang')]
K[180]=[CUA(cua(rung=(.1,.55,1.5,1.95)),z=(1.25,1.45),at=(960,830))]
K[181]=[CUA(cua(thap=.4),cam_cui(),z=(1.02,1.14),at=(1000,620)),('Cho tao xin',B('toi',O(lambda t,u:H.mat_khe(t,u+.6),960,540,1.0,loc=False) if False else lambda t,u:H.mat_khe(t,u+.8),z=(1.0,1.14),amb='dem_lang'))]
K[182]=[CUA(M('sang','sung',x=960,y=430,s=3.7,chop_=False,run=2.4),lambda t,u:toi_(.14),z=(1.04,1.24),at=(960,420))]
def long_khe(t,u):
    f=26*math.sin(t*3.1)
    q=H.xu([(-520,200),(-420,-40-f),(-120,-150-f),(200,-120-f),(470,20),(540,210),(0,240)],34,40,91)
    return H._n(q,'#8FB0CC',9,.85)+H._m(q,'#0A0A10')+''.join(ln(f'M{a},{-60+abs(a)%70-f} q26,40 34,90',c='#34404E',w=5) for a in range(-380,420,52))
def khe_ngang(t,u): return '<path d="M-200,-200 H2120 V1280 H-200Z M180,320 C600,290 1300,300 1760,330 L1740,860 C1200,890 700,880 200,850Z" fill="#0A0604" fill-rule="evenodd"/>'+ln('M160,316 C600,284 1300,296 1770,326 M180,856 C700,886 1200,896 1750,864',c='#3A2814',w=30)+''.join(ln(f'M{x},300 V880',c='#1C120A',w=42) for x in(520,1380))
K[183]=[B('san_toi',O(long_khe,960,720,1.15),khe_ngang,z=(1.02,1.14),at=(960,600),amb='dem_lang'),('ông trên rừng',B('rung_dem',O(lambda t,u:V_.ho_dau(t),960,520,1.3),lambda t,u:toi_(.45),z=(1.0,1.2),at=(960,500)))]
def vung_lua(t,u):
    k=em(u/.45)
    return (F('dem',TH(560-420*em((u-.7)/1.2),800,1.25,quay=1.0))(t,u)+N('sang',1360,1060,2.0,'gian','SANG',nghieng=-14,voi_trai=(1240-420*k,330+330*k))(t,u)
        +F('lua',O(lambda t2,u2:V_.cui_(t2,0,0,.8),1210-420*k,360+340*k,1.0))(t,u)+V_.g(0,0,1,V_.tan_lua(t,820,720,70,460,max(0,u-.35))))
K[184]=[B('san_toi',vung_lua,z=(1.04,1.16),at=(900,640),rung=.45),('Cút về rừng',B('san_toi',M('sang','gian','SANG',x=960,y=440,s=3.3,run=4,nhai=.3),Q(520,800,700,500,.3,'#FF7A20'),z=(1.06,1.2),at=(960,440)))]
def mat_thu_to(cx=960,cy=470,sc=1.6,mo=1.0):
    return O(lambda t,u:H.mat_thu(t,0,0) if mo else '',cx,cy,sc)
K[185]=[B('san_toi',TH(900,780,1.3,quay=.2,q1=1.0,di=(900,620),dur=2.6),suong(880,.2),lambda t,u:toi_(.55*kep((u-2.0)/1.2)),z=(1.04,1.18),at=(800,680)),
        ('ngoái nhìn tôi',B('toi',O(lambda t,u:V_.mat_to(liec=-14,c='#4A2408',trang='#C8BCA8'),960,540,1.45,loc=False),lambda t,u:''.join(ln(f'M{x},{y} q30,{60 if y<300 else -60} {70},{130 if y<300 else -130}',c='#0C0C12',w=38) for y in(40,1040) for x in range(100,1900,70)),z=(1.0,1.14),amb='dem_lang'))]
# ---- đoạn 42: mẹ mở cửa ----
def then_go(k=0.0): return O(lambda t,u:p('M-330,-34 H330 V34 H-330Z','#8A5E32',11)+ln('M-300,-6 H300',c='#6A4420',w=9)+p('M-190,-60 h80 v120 h-80Z M120,-60 h80 v120 h-80Z','#4A3018',9),960,560,1.0)
K[186]=[CUA(cua(rung=(.15,.6)),N('me',1350,1060,2.0,'nham',flip=True,voi_phai=(1010,660),di=None,nghieng=12),z=(1.02,1.14),at=(1060,620)),
        ('Thằng Đắc gọi',CUA(M('me','buon','ME',x=960,y=450,s=3.2,rot=8),den(420,900,1.0),z=(1.04,1.14)))]
def tay_me(y=560,x0=1500,x1=1090,v=.8):
    return O(lambda t,u:H.canh_tay((560,-300),(250,60),(0,0),NV['me']['da'],NV['me']['ao'],4.6),x1,y,1.0,di=(x0,y-160,x1,y),dur=v)
def tay_sang(y=600): return O(lambda t,u:H.canh_tay((-620,-360),(-300,40),(0,0),NV['sang']['da'],NV['sang']['ao'],5.0),900,y,1.0,di=(470,y-300,880,y),dur=.45)
K[187]=[CUA(F('lua',then_go(),tay_me(),O(lambda t,u:V_.ban_tay(NV['me']['da'],NV['me']['ao'],cong=.7,tay=False),1060,580,.62,r=-80,di=(1470,420,1060,580),dur=.8),tay_sang(600),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.85,tay=False),940,620,.82,r=96,di=(560,330,930,620),dur=.45)),Q(960,580,600,360,.2),z=(1.04,1.2),at=(960,580),rung=.45)]
K[188]=[CUA(M('me','thuong','ME',x=960,y=450,s=3.5,chop_=False),den(360,880,1.0),lambda t,u:''.join(el(960+sx*130,424,16,9,'#FFF0C0',0,f'opacity="{.7*em((u-1.2)/1.0):.2f}" filter="url(#r_mo3)"') for sx in(-1,1)),z=(1.04,1.24),at=(960,440))]
K[189]=[CUA(lambda t,u:'<path d="M-200,-200 H2120 V1280 H-200Z" fill="#0C0806" opacity=".35"/>',O(lambda t,u:''.join(p(f'M{x},-700 h150 v1400 h-150Z','#22180E',12) for x in(-640,-440,300,500)),960,540,1.0),O(lambda t,u:V_.mui_thu(t),960,620,1.6,di=(960,760,960,600),dur=1.0),khoi_(960,520,1.0,'#C8D8E0',3,.5),z=(1.02,1.18),at=(960,600))]
# ---- đoạn 43: dấu quanh nhà ----
def vong_dau(t,u):
    s=''
    for k,(rx,ry,n) in enumerate(((760,300,34),(560,210,26))):
        for i in range(int(n*kep(u/2.0)+1)):
            a=i/n*6.283+k*.3; x=960+rx*math.cos(a); y=720+ry*math.sin(a)
            s+=V_.g(x,y,.3,V_.dau_chan(i%4==0,'#0E0A06'),math.degrees(a)+180)
    return s
K[190]=[B('san_ngay',F('am',I(lambda:p('M760,720 V520 H1160 V720Z','#2A2018',9)+p('M680,540 L820,380 H1100 L1240,540Z','#4A3A1E',9)+p('M920,590 h90 v130 h-90Z','#110B08',7),x=0,y=0,loc=False)),vong_dau,z=(1.0,1.14),at=(960,640))]
def ho_dat(t,u):
    s=el(0,0,520,150,'#2A1C10',0,'opacity=".85"')+el(20,10,300,90,'#120C06',9)
    s+=''.join(ln(f'M{x},{-50+i*14} q{120},{-10+i*6} {260},{40}',c='#0C0804',w=22)+ln(f'M{x},{-60+i*14} q120,-10 260,40',c='#8A7048',w=6) for x in(-330,60) for i in range(4))
    return s+''.join(el((i*83)%1100-550,((i*37)%300)-150,26,16,'#5A4428',4) for i in range(34))+''.join(V_.g(a,b,.55,V_.dau_chan(j==0),r) for j,(a,b,r) in enumerate(((-560,60,-20),(520,-40,24),(-200,170,6),(330,150,-12))))
K[191]=[B('san_ngay',F('am',I(lambda:p('M-700,-200 H700 V-640 H-700Z','#2A2018',11)+p('M-220,-260 h440 v-250 h-440Z','#181008',10)+''.join(ln(f'M{x},-500 V-266',c='#5A4024',w=18) for x in(-110,0,110)),x=960,y=640,loc=False)),O(ho_dat,960,800,1.0),z=(1.06,1.3),at=(960,700),to=(960,780))]
# ---- đoạn 44: nửa quả ổi ----
def bac_cua(*lop,z=(1.02,1.14),at=(960,700),to=None):
    return B('san_ngay',F('am',I(lambda:p('M0,560 H1920 V700 H0Z','#6E5030',11)+p('M0,700 H1920 V760 H0Z','#4A3418',10)+p('M560,-20 h90 v600 h-90Z M1270,-20 h90 v600 h-90Z','#3A2A14',10)+p('M650,-20 h620 v580 h-620Z','#140C08',9),x=0,y=0,loc=False)),*lop,lambda t,u:toi_(.1,'#1A2A3A'),z=z,at=at,to=to,amb='ban_ngay')
K[192]=[bac_cua(O(lambda t,u:V_.oi_nua(1.0),960,600,.85),z=(1.0,1.45),at=(960,560))]
K[193]=[bac_cua(O(lambda t,u:V_.oi_nua(1.2),960,600,2.1),Q(960,600,500,360,.2,'#FFE0A0'),z=(1.02,1.18),at=(960,600)),
        ('rồi đặt nửa',B('san_ngay',F('am',O(lambda t,u:V_.g(-90*em(u/.8),0,1,V_.oi_nua(.85),-14)+V_.g(90*em(u/.8)+40,0,1,V_.oi_nua(1.25),14),940,620,1.9)),z=(1.04,1.14),at=(960,620)))]
K[194]=[bac_cua(M('sang','sung',x=900,y=440,s=2.9,chop_=False),O(lambda t,u:V_.oi_nua(1.1),1190,780,.9,run=5),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.35),1200,880,.85,r=-6,run=5),z=(1.02,1.16),at=(980,600))]
K[195]=[B('ruong',ky_uc(N('sang_nho',800,900,1.9,'cuoi',dang='quy',bong=False,voi_phai=(990,660)),N('dac_nho',1150,900,1.9,'cuoi','DAC',dang='quy',flip=True,bong=False,voi_phai=(990,660)),I(V_.oi_qua,x=990,y=650,s=.45)),z=(1.04,1.18),at=(970,640))]
def dau_to(cut,x=960,y=640,s=2.4,*a): return O(lambda t,u:el(0,0,190,150,'#4A3620',0,'opacity=".85" filter="url(#r_mo9)"')+V_.dau_chan(cut),x,y,s)
K[196]=[B('san_ngay',F('am',dau_to(True,700,760,1.7),dau_to(False,1240,640,1.5),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.1),1560,860,1.15,r=-34,di=(1800,1100,1500,880),dur=1.0)),z=(1.0,1.14),at=(1000,720))]
K[197]=[B('san_ngay',F('am',dau_to(True,960,600,3.3)),lambda t,u:f'<circle cx="{690}" cy="{470}" r="{150+10*math.sin(t*5):.0f}" fill="none" stroke="#FFE0A0" stroke-width="10" opacity="{.75*em((u-1.0)/.6):.2f}"/>',z=(1.02,1.16),at=(900,560))]
# ---- đoạn 45: mười ngón tay ----
def che_cui(t,u):
    k=abs(math.sin(u*2.6)); return N('dacgia',960,1030,1.7,'nham',dang='quy',nghieng=-10,flip=True,voi_phai=(760,620+200*k))(t,u)+F('am',O(lambda t2,u2:V_.gay_(0,0,30,180,26)+p('M-10,-10 h120 l-10,56 h-116Z','#9AA0A4',8),730,620+210*k,1.0),O(lambda t2,u2:''.join(p(f'M{a},0 h60 v{b} h-60Z','#8A6034',8) for a,b in((-200,120),(-120,90),(-40,130))),560,850,1.0))(t,u)
K[198]=[B('san_ngay',che_cui,N('sang',1560,1070,1.9,'so',flip=True),z=(1.04,1.16),at=(1000,660))]
K[199]=[B('san_ngay',mgia(x=640,y=420,s=2.8,bieu='cuoi',vai='GIA'),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao']),1260,640,1.3,r=6,di=(1100,960,1260,640),dur=.9),z=(1.02,1.14),at=(980,560))]
K[200]=[B('san_ngay',O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao']),980,640,1.6),lambda t,u:toi_(.25),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],tay=False),980,640,1.6),
          lambda t,u:f'<circle cx="782" cy="368" r="{105+8*math.sin(t*6):.0f}" fill="none" stroke="#FFE0A0" stroke-width="10" opacity="{.85*em((u-1.4)/.5):.2f}"/>',z=(1.02,1.2),at=(940,500))]
K[201]=[B('san_ngay',F('am',O(lambda t,u:V_.cui_(t,0,0,.8),960,380,1.0,di=(900,200,1060,900),dur=.6,r=40),O(lambda t,u:V_.tan_lua(t,0,0,30,200,max(0,u-.6)),1060,900,1.0,loc=False)),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao']),700,500,1.0,r=-22,run=6),z=(1.04,1.14),at=(960,640),rung=.6)]
K[202]=[B('san_ngay',mgia(x=960,y=470,s=3.4,bieu='cuoi',vai='GIA',xanh=.0),lambda t,u:toi_(.2),z=(1.04,1.26),at=(960,460))]
K[203]=[B('san_ngay',F('am',I(lambda:p('M-260,-520 H260 V0 H-260Z','#0A0604',12),x=1300,y=900)),N('man',1300,900,1.3,'buon',dang='quy',o=.65,bong=False),N('bong',1350,880,1.1,'nham',bong=False),gia(760,1060,1.9,'cuoi',nghieng=6),
          O(lambda t,u:ln('M0,0 H600 M0,120 H600',c='#4A3418',w=26)+''.join(ln(f'M{x},-80 V230',c='#4A3418',w=30) for x in range(30,600,110)),0,900,1.0),z=(1.0,1.2),at=(960,620),to=(1180,620))]
def thu_mua(x,y,s,quay=1.0,mat=1.0): return O(lambda t,u:V_.thu_nam(t,quay,mat),x,y,s,ls='dem')
K[204]=[B('hang_rao',O(lambda t,u:p('M-110,-200 H110 V200 H-110Z','#E8A848',11)+ln('M0,-200 V200 M-110,0 H110',c='#4A3018',w=16),1420,540,1.0,loc=False),Q(1420,540,380,400,.4),thu_mua(640,900,.85),mua_(.3,140),z=(1.02,1.2),at=(900,700),to=(760,760),amb='mua_')]
# ---- đoạn 46: hũ trống ----
K[205]=[B('nha',O(lambda t,u:V_.hu_(t,.0,mo=True,rach=True,trong=True),960,720,2.2),M('sang','sung',x=330,y=460,s=1.8,rot=20,chop_=False),z=(1.02,1.18),at=(960,640)),
        ('Trong hũ trống',B('toi_do',O(lambda t,u:el(0,0,520,400,'#3A2A22',14)+el(0,0,420,310,'#0A0503',12)+el(0,40,240,150,'#000',0)+p('M-520,-60 l90,-60 l30,90Z M400,200 l100,-10 l-50,90Z','#8E2420',8),960,560,1.1),z=(1.02,1.22),amb='dem_lang'))]
def hai_dom(t,u): return mieng_2(t,u)
def mieng_2(t,u): return V_.mieng_ngai(t,1.0,dom=2,hong=False)
K[206]=[B('toi_do',O(mieng_2,960,500,1.2),khe(),z=(1.02,1.22),at=(960,580),amb='dem_lang')]
def nua_mat(u_bien,vai=None,s=3.7,x=960,y=440):
    def f(t,u):
        k=em((u-.4)/u_bien) if u_bien else 1.0
        jit=6*math.sin(t*37)*(1 if int(t*7)%3==0 else 0)
        a=M('dacgia','cuoi',vai,x=x+jit,y=y,s=s,chop_=False)(t,u); b=M('sang','hon',vai,x=x-jit,y=y,s=s,chop_=False)(t,u)
        return a+f'<clipPath id="cp_nua{int(x)}"><rect x="{x}" y="-100" width="1100" height="1300"/></clipPath><g clip-path="url(#cp_nua{int(x)})" opacity="{k:.2f}">{b}</g>'+f'<path d="M{x},{y-330} l12,110 -22,100 20,120 -18,130" fill="none" stroke="#1A0808" stroke-width="7" opacity="{.8*k:.2f}"/>'
    return f
K[207]=[B('nha',nua_mat(3.0),lambda t,u:toi_(.18),z=(1.02,1.2),at=(960,450),amb='dem_lang')]
K[208]=[B('nha',nua_mat(0,vai='GIA',s=4.3,y=470),lambda t,u:toi_(.3),z=(1.04,1.18),at=(960,520),amb='dem_lang',rung=.0)]
K[209]=[B('nha',M('sang','sung',x=960,y=520,s=3.0,di=None) if False else M('sang','sung',x=960,y=430,s=3.0,chop_=False,run=3),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.3),1000,740,.98,r=-18,run=3),lambda t,u:f'<g transform="translate(0,{240*em(u/3):.0f})"></g>'+toi_(.12),z=(1.06,1.22),at=(960,380),to=(960,620),amb='dem_lang')]
# ---- đoạn 47: mày vừa về ----
def ro_khoai(x,y): return F('lua',I(lambda:p('M-130,-30 C-110,80 110,80 130,-30Z','#8A6A34',10)+ln('M-118,6 Q0,40 118,6',c='#5A4420',w=9)+''.join(V_.g(a,b,.34,V_.khoai()) for a,b in((-56,-40),(40,-48),(-4,-72))),x=x,y=y))
K[210]=[B('nha',N('me',1180,1040,1.85,'sung','ME',dang='quy',flip=True,voi_phai=(960,720)),O(lambda t,u:V_.mam_com(True),1400,950,.55),N('sang',480,1060,1.9,'thuong',di=(200,480),dur=1.4),ro_khoai(610,720),z=(1.04,1.16),at=(900,640))]
K[211]=[B('nha',O(lambda t,u:V_.mam_com(True),960,720,1.7),Q(960,720,700,400,.2),z=(1.02,1.22),at=(900,700),to=(760,720))]
def cua_buong(*them):
    return [O(lambda t,u:p('M-330,-560 H330 V360 H-330Z','#050302',14)+p('M-360,-580 H360 V-540 H-360Z','#3A2814',9),960,640,1.0,loc=False),*them]
K[212]=[B('nha',*cua_buong(mat_(x=990,y=430,d=40,r=11,chop_=(1.4,)),mep_gao(985,520,.0)),z=(1.0,1.18),at=(960,520)),
        ('Mẹ ơi',B('nha',*cua_buong(O(lambda t,u:'',0,0),M('sang','cuoi','MUON',x=960,y=520,s=2.3,chop_=False,o=.5),mat_(x=960,y=505,d=85,r=13)),lambda t,u:toi_(.15),z=(1.04,1.2),at=(960,480)))]
K[213]=[B('nha',M('sang','sung',x=960,y=440,s=3.4,chop_=False,run=2.0),O(lambda t,u:V_.khoai(False),700,900,.6,di=(700,700,600,1100),dur=.7,r=40),z=(1.02,1.2),at=(960,420)),
        ('đuổi tôi đi',B('nha',M('me','so',x=640,y=470,s=2.6,liec=12),M('sang','sung',x=1340,y=470,s=2.6,liec=-12,chop_=False),lambda t,u:toi_(.15),z=(1.02,1.12)))]
def chieu_lom(t,u): return p('M-520,-90 H520 L600,110 H-600Z','#8A6A34',11)+''.join(ln(f'M{x},-86 L{x*1.14:.0f},104',c='#6E5428',w=8) for x in range(-460,500,70))+el(-40,14,330,64,'#4A3418',0,'opacity=".85" filter="url(#r_mo9)"')+el(-320,-6,90,50,'#3A2812',0,'opacity=".85" filter="url(#r_mo9)"')+khoi_hoi(t)
def khoi_hoi(t): return V_.khoi(t,-40,0,.6,'#D8D8D0',3,.3)
def cua_so_toang(x,y): return O(lambda t,u:p('M-190,-170 H190 V170 H-190Z','#14243A',12)+el(60,-80,40,40,'#C8D8CC',0)+p(f'M190,-170 l{120+20*math.sin(t*2):.0f},40 v330 l{-120-20*math.sin(t*2):.0f},-30Z','#3A2814',10),x,y,1.0)
K[214]=[B('nha',cua_so_toang(1360,420),O(chieu_lom,820,850,1.0),den(360,720,1.1),z=(1.02,1.18),at=(960,640),to=(1180,520),amb='dem_lang')]
# ---- đoạn 48: ông Tư ----
def tu_nam(vai=None,bieu='nham',x=900,y=740):
    return (M('tu',bieu,vai,x=x-300,y=y-40,s=2.1,rot=-72,than=False,chop_=False),O(lambda t,u:p(f'M-300,-60 C-120,{-130-14*math.sin(t*2.6):.0f} 180,-80 520,-30 L540,80 H-300Z','#4A4038',11),x+100,y+40,1.0))
K[215]=[B('nha_tu',*nam_chong('tu',y=800),den(1500,900,.8,.6),N('sang',1420,1050,1.6,'so',dang='quy',flip=True,voi_phai=(1150,760)),khoi_(520,620,.5,'#C8D0D0',3,.4),z=(1.02,1.16),at=(900,660))]
def nam_co_tay(n1,n2,cong=.8):
    return [O(lambda t,u:H.canh_tay((-700,260),(-360,0),(0,0),NV[n2]['da'],NV[n2]['ao'],5.0),900,620,1.0),
            O(lambda t,u:ln('M0,0 L220,-30',c=C_,w=100)+ln('M0,0 L220,-30',c=NV[n2]['da'],w=80),900,620,1.0),
            O(lambda t,u:H.canh_tay((720,-300),(420,-10),(0,0),NV[n1]['da'],NV[n1]['ao'],4.6),1040,640,1.0),
            *[O(lambda t,u:ln('M40,-90 Q-40,-20 -6,90',c=C_,w=56)+ln('M40,-90 Q-40,-20 -6,90',c=NV[n1]['da'],w=40)+V_.mong(-4,108,104,64,24,'#C0A04A'),920+i*66,615-i*8,1.0) for i in range(3)]]
K[216]=[B('nha_tu',M('tu','sung','TU',x=520,y=380,s=2.5,rot=14,chop_=False),*nam_co_tay('tu','sang'),z=(1.04,1.16),at=(960,560),rung=.1),
        ('ta cũng thấy',B('nha_tu',M('tu','thuong','TU',x=960,y=440,s=3.4,liec=6),lambda t,u:toi_(.2),z=(1.04,1.18)))]
def ke_bong(**k): return lambda t,u:V_.g(960,1080,1.5,V_.ke_gay(t,**k))
K[217]=[B('vach_toi',bong(ke_bong(mat=0),o=.82),den(230,900,1.0),z=(1.02,1.18),at=(960,480),amb='bep_dem')]
def lan_muc(x,y): return O(lambda t,u:p('M-330,-240 L60,-300 L340,-140 L310,-100 L40,-240 L-320,-180Z','#1A1410',9)+ln('M-290,-200 L-300,120 M250,-150 L280,120',c='#1A1410',w=34),x,y,1.0,loc=False)
def nhat_ngai(t,u):
    k=em((u-.5)/1.2); b=em((u-2.0)/.6)
    s=V_.g(960,1000,1.25,V_.ke_gay(t,'cui' if u<2.0 else 'dung',mieng=b*(1-b)*3))
    return s+V_.g(1080-120*b,940-320*em((u-1.4)/.9),.55,V_.ngai(t,1.0)) if u<2.6 else s
K[218]=[B('rung_dem',lan_muc(1500,900),nhat_ngai,lambda t,u:toi_(.1),z=(1.04,1.18),at=(1000,720),to=(960,600),amb='rung_khuya')]
K[219]=[B('nha_tu',M('tu','nham',x=1100,y=470,s=2.7,rot=14,run=7,nhai=.8),N('sang',520,1150,2.3,'so','SANG',voi_phai=(900,780)),z=(1.04,1.14))]
# ---- đoạn 49: đến nhà ông Tư ----
def vet_cao_vach(t,u):
    return ''.join(ln(f'M{x+i*34},{y} q{26},{150} {-8},{300}',c='#050302',w=18)+ln(f'M{x+i*34+8},{y} q26,150 -8,300',c='#C8A878',w=5) for x,y in((300,200),(1100,330),(1400,120)) for i in range(4))
K[220]=[B('nha_tu',vet_cao_vach,N('sang',300,1060,1.8,'so',di=(-60,520),dur=1.6),lambda t,u:toi_(.14),z=(1.02,1.2),at=(960,500),to=(1180,480),amb='dem_lang'),
        ('đầy vết cào',B('nha_tu',vet_cao_vach,z=(1.5,1.75),at=(1260,500),amb='dem_lang'))]
K[221]=[B('nha_tu',N('tu',1300,1040,2.1,'sung','TU',dang='quy',run=4,voi_trai=(1180,800),voi_phai=(1340,800)),O(lambda t,u:V_.ong_nua(),1250,850,.62,r=24,run=4),N('sang',420,1060,1.7,'so',dang='quy'),z=(1.02,1.16),at=(1140,700))]
K[222]=[B('nha_tu',O(lambda t,u:V_.ong_nua(),960,620,1.45,r=58),O(lambda t,u:V_.ban_tay(NV['tu']['da'],NV['tu']['ao'],cong=.85,mong_=.55),760,720,1.1,r=36,run=3),O(lambda t,u:V_.ban_tay(NV['tu']['da'],NV['tu']['ao'],cong=.85,mong_=.55),1180,760,1.1,r=-36,run=3),
          O(lambda t,u:p('M-14,-30 L14,-20 L0,34Z','#C0A04A',4),1010,700,2.0,di=(1010,640,1080,1000),dur=.7),z=(1.04,1.16),at=(960,640)),
        ('Nó có một củ',B('nha_tu',M('tu','sung','TU',x=960,y=440,s=3.5,chop_=False),z=(1.06,1.2)))]
# ---- đoạn 50: còn bốn đêm ----
def cua_so_trang(x=960,y=540,s=1.0,khuyet=True):
    def f(t,u):
        m=p('M-420,-340 H420 V340 H-420Z','#0E1A34',0)+el(60,-60,150,150,'#F4F4DC',0)+(el(160,-110,110,130,'#0E1A34',0) if khuyet=='nhieu' else (el(190,-110,80,100,'#0E1A34',0) if khuyet else ''))+el(10,-100,30,26,'#D8DCC4',0)+el(80,-10,22,18,'#D8DCC4',0)
        m+=p('M-420,340 L-200,100 L-60,240 L120,40 L420,300 V340Z','#05080F',0)
        m+=ln('M-420,-340 H420 V340 H-420Z M0,-340 V-300 M0,300 V340',c='#2A1C0E',w=44)+''.join(ln(f'M{a},-330 V330',c='#2A1C0E',w=22) for a in(-280,280))
        return m
    return O(f,x,y,s,loc=False)
K[223]=[B('nha_tu',cua_so_trang(960,480,1.15),z=(1.0,1.2),at=(960,440)),('Bốn đêm nữa',B('nha_tu',M('tu','thuong','TU',x=640,y=470,s=3.0,liec=8),cua_so_trang(1440,380,.62),z=(1.02,1.14)))]
K[224]=[B('nui_trang',bong(TH(0,0,1.0,di=None),o=1,x=0,y=0) if False else bong(lambda t,u:H.thu_bon_chan(t,1360-260*u,330,.62,0),o=1,mo=False),z=(1.02,1.18),at=(960,340)),
        ('quên tiếng người',B('rung_dem',O(lambda t,u:V_.thu_nam(t,1,1.0),960,780,1.45),lambda t,u:toi_(.2*kep(u/2)),z=(1.02,1.2),at=(860,740)))]
def sat_tai(vai='TU'):
    return [M('sang','sung',x=1200,y=460,s=2.8,chop_=False,liec=-14),M('tu','thuong',vai,x=600,y=500,s=2.6,rot=20,liec=16)]
K[225]=[B('nha_tu',*sat_tai(),lambda t,u:toi_(.14),z=(1.04,1.2),at=(960,460))]
def mieng_gia(t,u):
    k=min(1,1.8*am('TU',t))
    h=60+90*k
    s=p(f'M-420,0 C-240,{-h} 240,{-h} 420,0 C240,{h*1.1:.0f} -240,{h*1.1:.0f} -420,0Z','#150608',22)
    s+=''.join(p(f'M{x},{-h*.56:.0f} h{w} l{-w*.3:.0f},{h*.5:.0f} h{-w*.35:.0f}Z','#6A5A36',7) for x,w in((-250,70),(-60,56),(150,80)))+''.join(p(f'M{x},{h*.66:.0f} h{w} l{-w*.3:.0f},{-h*.4:.0f} h{-w*.35:.0f}Z','#3A2C18',7) for x,w in((-170,60),(70,70)))
    return ln(f'M-430,-6 C-240,{-h-26} 240,{-h-26} 430,-6',c='#7A4A40',w=54)+s+ln(f'M-430,8 C-240,{h*1.1+30:.0f} 240,{h*1.1+30:.0f} 430,8',c='#8A5248',w=64)+''.join(ln(f'M{x},{h*.9+30:.0f} l8,44',c='#4A2A24',w=8) for x in range(-260,300,80))+''.join(ln(f'M{x},{-h-90:.0f} q10,30 -6,60',c='#C8C4B8',w=7) for x in range(-300,320,46))
K[226]=[B('toi_do',O(mieng_gia,960,540,1.5),z=(1.02,1.14),amb='bep_dem')]
K[227]=[B('nha_tu',M('tu','thuong','TU',x=500,y=400,s=2.4,liec=18,rot=10),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao']),1240,680,1.25,r=-18),lambda t,u:toi_(.08),Q(1240,640,400,360,.26),z=(1.02,1.2),at=(1000,580),to=(1160,640))]
K[228]=[B('nha_tu',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.7),1240,680,1.25,r=-18,di=(1240,680,1700,1200),dur=1.0),M('sang','buon',x=760,y=470,s=2.9,rot=16,liec=-12),z=(1.02,1.12)),
        ('làm rơi ngải',B('nha_tu',M('tu','gian','TU',x=960,y=450,s=3.3,liec=0,chop_=False),z=(1.06,1.22)))]
K[229]=[B('nha_tu',giot(1420,0,900,1.5,0,1.8),M('sang','buon',x=760,y=460,s=3.1,rot=12,liec=-10,chop_=False),z=(1.02,1.14)),('lần thứ hai',B('nha_tu',M('sang','thuong',x=960,y=450,s=3.6,liec=-18,chop_=False),lambda t,u:toi_(.25*kep(u/2)),z=(1.04,1.2)))]
# ---- đoạn 51: ống ngải rỗng ----
K[230]=[B('nha_tu',O(lambda t,u:V_.ong_nua(),960,420,1.0,r=180,run=4),O(lambda t,u:V_.ban_tay(NV['tu']['da'],NV['tu']['ao'],cong=.7,mong_=.4),760,380,1.0,r=100,run=4),
          O(lambda t,u:''.join(el((i*37)%60-30,((u*200+i*67)%420),3,3,'#A89878',0) for i in range(14)),960,680,1.0),den(420,950,.7,.7),z=(1.04,1.18),at=(960,560)),
        ('Ta không đi',B('nha_tu',M('tu','khoc','TU',x=960,y=460,s=3.3,rot=14),z=(1.04,1.16)))]
def goi_muoi(x,y,s,**k): return O(lambda t,u:V_.muoi(.8),x,y,s,**k)
K[231]=[B('nha_tu',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.15),860,760,1.15,r=16),goi_muoi(880,640,1.35,di=(1360,520,880,630),dur=1.0),O(lambda t,u:V_.ban_tay(NV['tu']['da'],NV['tu']['ao'],cong=.55,mong_=.4),1280,560,.95,r=-104,di=(1700,460,1150,620),dur=1.0),z=(1.04,1.16),at=(960,640)),
        ('Ai không ăn được',B('nha_tu',goi_muoi(960,640,2.6),Q(960,620,520,340,.22,'#FFF0D0'),z=(1.02,1.2),at=(960,620)))]
# ---- đoạn 52: định ăn trộm ----
def bo_vao(t,u):
    return N('sang',700,1010,1.55,'so',dang='quy',nghieng=44,di=(300,860),dur=3.0,voi_phai=(900,900))(t,u)+F('dem',O(lambda t2,u2:V_.dua_(),0,0,.34))(t,u) if False else N('sang',700,1030,1.6,'so',dang='quy',nghieng=40,di=(330,880),dur=3.0)(t,u)
K[232]=[B('nha',*[F('lua',I(lambda:p('M200,760 H1720 V850 H200Z','#6E5832',10),x=0,y=0,loc=False))],M('dacgia','nham',x=1360,y=660,s=1.6,rot=72,than=False,chop_=False),I(lambda:p('M-200,-30 C0,-90 200,-70 330,-30 L340,70 H-220Z',NV['dacgia']['ao'],11),x=1080,y=750),
          bo_vao,lambda t,u:toi_(.2),z=(1.02,1.16),at=(900,720),amb='dem_lang'),('gắp trộm',B('nha',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.75),620,800,1.1,r=52,run=3),O(lambda t,u:V_.dua_(.6,t),1000,640,1.3,run=2),z=(1.04,1.16),at=(960,640),amb='dem_lang'))]
def mieng_dom(open_=1.0,x=960,y=520,s=1.2): return O(lambda t,u:V_.mieng_ngai(t,open_,hong=False),x,y,s)
K[233]=[B('toi_do',mieng_dom(1.0),z=(1.04,1.22),at=(960,620),amb='dem_lang')]
K[234]=[B('toi_do',mieng_dom(1.0,1180,520,1.05),O(lambda t,u:V_.dua_(1.0,t),860,640,1.2,di=(300,860,900,660),dur=2.2),z=(1.02,1.18),at=(1080,620),amb='dem_lang')]
K[235]=[B('nha',mgia(x=960,y=440,s=3.8,bieu='thuong',rot=-66,liec=0),lambda t,u:''.join(el(960+sx*128*math.cos(-1.15)+26*(1-em(u/1.0)),440+sx*128*math.sin(-1.15)-30*(1-em(u/1.0)),13,13,'#12080A',0) for sx in()) ,lambda t,u:toi_(.14),z=(1.04,1.24),at=(960,460),amb='dem_lang')]
def chup_tay(t,u):
    k=em(u/.25)
    return (O(lambda t2,u2:H.canh_tay((-700,260),(-360,0),(0,0),NV['sang']['da'],NV['sang']['ao'],5.0),860,620,1.0,run=4)(t,u)
          +O(lambda t2,u2:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.5+.35*k,mong_=.2+.8*em((u-.6)/1.6)),1340-420*k,690,1.05,r=-84,run=2)(t,u))
K[236]=[B('nha',chup_tay,Q(900,620,420,300,.2),lambda t,u:toi_(.1),z=(1.04,1.2),at=(920,620),amb='dem_lang',rung=.1)]
# ---- đoạn 53: tìm hộ tao ----
K[237]=[B('nha',mgia(x=560,y=480,s=3.0,bieu='cuoi',xanh=1.0),M('sang','sung',x=1420,y=470,s=2.6,chop_=False,run=3),Q(560,640,220,200,.5,'#40FF90'),lambda t,u:toi_(.12),z=(1.02,1.2),at=(940,500),to=(820,520),amb='dem_lang')]
K[238]=[B('toi_do',O(lambda t,u:V_.mieng_ngai(t,min(1,.2+1.6*am('GIA',t)),hong=True),960,560,1.35),z=(1.03,1.16),amb='dem_lang')]
K[239]=[B('nha',M('sang','sung',x=960,y=450,s=3.6,chop_=False,run=1.5),lambda t,u:''.join(el(960+a+4*math.sin(t*3+i),260+((u*260+i*173)%520),9,15,'#CFE4EA',3,'opacity=".9"') for i,a in enumerate((-260,-190,200,270,-120))),z=(1.04,1.2),at=(960,450),amb='dem_lang'),
        ('Chỉ tôi nghe',B('lan',N('dac',760,900,1.3,'buon',xoay=-90,bong=False),N('sang',1300,900,1.3,'nham',xoay=90,bong=False),mua_(.35,160),z=(1.05,1.16),at=(960,800),amb='mua_'))]
K[240]=[B('toi_do',O(lambda t,u:V_.mieng_ngai(t,.5+.6*em(u/1.2),rang=True,hong=False),960,540,1.3),z=(1.0,1.22),amb='dem_lang',rung=.0),
        ('Tao thấy mày',B('nha',mgia(x=960,y=450,s=3.7,bieu='cuoi',vai='GIA',xanh=1.0),lambda t,u:toi_(.25),z=(1.04,1.2),amb='dem_lang'))]
K[241]=[B('nha',N('sang',820,1000,1.6,'so',xoay=-38,di=(1100,560),dur=2.0,run=4),O(lambda t,u:p('M-200,-560 H200 V360 H-200Z','#050302',14),280,640,1.0,loc=False),mat_(x=1640,y=430,d=40,r=10),z=(1.04,1.16),at=(940,660),amb='dem_lang',rung=.0),
        ('đóng then',CUA(F('lua',then_go(),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.8),1060,620,.95,r=-70,di=(1460,700,1060,620),dur=.6,run=4)),z=(1.2,1.34),at=(960,580),rung=.7))]
# ---- đoạn 54: nửa nhỏ hơn ----
K[242]=[B('hang_rao_ngay',gia(1000,1040,1.9,'cuoi',voi_phai=(1130,640),nghieng=5),O(lambda t,u:V_.khoai(False),1150,640,.55),z=(1.02,1.2),at=(1040,600))]
def banh(x,y,to):
    return O(lambda t,u:p(f'M{-90*to},{-60*to} C{-20*to},{-100*to} {80*to},{-70*to} {96*to},0 C{70*to},{80*to} {-50*to},{84*to} {-96*to},{40*to}Z','#E8D4A0',10)+el(-10*to,-6*to,44*to,30*to,'#F4E4B8',0),x,y,1.0)
def be_banh(t,u):
    k=em(u/.9)
    return (banh(700-60*k,560,2.1)(t,u)+banh(1270+120*k,600,.62)(t,u)
          +O(lambda t2,u2:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.65),600-60*k,860,.95,r=30)(t,u)+O(lambda t2,u2:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.65),1320+120*k,860,.95,r=-30)(t,u))
K[243]=[B('hang_rao_ngay',be_banh,z=(1.02,1.14),at=(960,620)),('Của mày',B('hang_rao_ngay',mgia(x=960,y=430,s=3.2,bieu='cuoi',vai='GIA'),z=(1.04,1.18)))]
K[244]=[B('hang_rao_ngay',mgia(x=620,y=430,s=2.6,bieu='cuoi',liec=14),banh(1310,620,.8),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.45),1330,760,.95,r=-52,di=(1180,800,1330,760),dur=.7),
          banh(520,880,1.5),lambda t,u:'',z=(1.02,1.16),at=(960,560))]
def kien(t,u):
    R=random.Random(5); s=''
    for i in range(int(8+34*kep(u/2.5))):
        a=R.random()*6.28; r=R.uniform(40,420)*(1-.7*kep(u/3)); s+=el(960+r*math.cos(a)+6*math.sin(t*9+i),860+r*.4*math.sin(a),13,8,'#050302',0)+el(960+r*math.cos(a)+14+6*math.sin(t*9+i),858+r*.4*math.sin(a),8,7,'#050302',0)
    return s
K[245]=[B('hang_rao_ngay',F('am',banh(960,860,1.0),kien),z=(1.3,1.55),at=(960,840)),('chưa bao giờ',B('hang_rao_ngay',M('sang','sung',x=960,y=440,s=3.3,chop_=False),z=(1.02,1.16)))]
# ---- đoạn 55: dân làng ----
def nguoi_gay(x,y,s,n,duoc_=False,day=False,flip=False,bieu='gian',gio=0.0):
    def f(t,u):
        d=-1 if flip else 1; h=18*math.sin(t*4+x)*gio
        tx,ty=x+d*96*s,y-330*s+h
        r=N(n,x,y,s,bieu,flip=flip,voi_phai=(tx,ty))(t,u)
        if duoc_: r+=V_.g(tx,ty-70*s,.55*s,V_.duoc(t,0,0,1.0,x%7))
        else: r+=F(LS[0],lambda t2,u2:V_.gay_(tx+d*14*s,ty+50*s,tx-d*34*s,ty-190*s,int(12*s)))(t,u)
        return r
    return f
def trong(x,y): return F('am',O(lambda t,u:el(0,0,150,190,'#8A2A1A',11)+el(0,0,112,150,'#D8C8A0',9)+ln('M-130,-110 q-40,110 0,220',c='#5A1A10',w=18)+V_.gay_(150+40*abs(math.sin(t*6)),-90,60+90*abs(math.sin(t*6))*.3,-20,20),x,y,1.0))
def toan_lang(z,at): return [nguoi_gay(220,1010,1.35,'lang1',gio=1),nguoi_gay(520,980,1.3,'lang2',duoc_=True),nguoi_gay(820,1000,1.25,'lang1',gio=1),nguoi_gay(1180,990,1.3,'lang2',flip=True,gio=1),nguoi_gay(1500,985,1.3,'lang1',duoc_=True,flip=True),nguoi_gay(1760,1015,1.35,'lang2',flip=True,gio=1)]
K[246]=[B('san_chieu',trong(1000,640),*toan_lang(1,1),z=(1.0,1.16),at=(960,620))]
K[247]=[B('san_chieu',nguoi_gay(260,1020,1.35,'lang1',duoc_=True),nguoi_gay(520,990,1.3,'lang2'),gia(1000,1060,2.0,'gian','GIA',voi_phai=(1330,520)),nguoi_gay(1720,1020,1.35,'lang1',flip=True),z=(1.04,1.16),at=(1080,600))]
K[248]=[B('san_chieu',lambda t,u:toi_(.45,'#140808'),nguoi_gay(300,1150,2.0,'lang1',duoc_=True,gio=1),nguoi_gay(900,1180,2.0,'lang2',gio=2),nguoi_gay(1560,1160,2.05,'lang1',duoc_=True,flip=True),Q(960,500,900,500,.3,'#FF7A20'),z=(1.04,1.18),at=(960,540),rung=.0),
        ('không ai đòi',B('san_chieu',mgia(x=960,y=450,s=3.5,bieu='cuoi',liec=0),Q(300,700,500,400,.35,'#FF6A10'),lambda t,u:toi_(.2),z=(1.04,1.2)))]
K[249]=[B('bui_tre',N('sang',960,1040,1.7,'so',di=(200,1180),dur=1.7,nghieng=16),nguoi_gay(130,1070,1.5,'lang2',duoc_=True),nguoi_gay(330,1050,1.45,'lang1'),lambda t,u:toi_(.25,'#140A10'),z=(1.02,1.2),at=(1000,660),to=(1200,660))]
