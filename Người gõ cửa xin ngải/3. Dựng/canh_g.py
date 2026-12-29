"""Cảnh 317–384 (đoạn 71–84): hai giọng, đốt trầm, tiếng tru, trả ngải, nói thật, tiếng gõ còn lại."""
from kit import *
from canh_cau import _go,_cua_dau
from canh_c import gia,mgia
from canh_d import nguoi_gay,CUA,cua,then_go,mieng_dom,ro_khoai
from canh_e import rom,thu,nha_tu_tung
from hinh import mong
K={}
C_='#140C0A'
def muoi_bay(x0,y0,x1,y1,n=130,v=.45):
    def f(t,u):
        R=random.Random(31); s=''
        for i in range(n):
            k=min(1,u/v)*R.uniform(.5,1.15); a=R.uniform(-160,160); b=R.uniform(-200,160)
            X=x0+(x1-x0+a)*k; Y=y0+(y1-y0+b)*k+420*max(0,u-v)**2*R.uniform(.5,1)
            s+=f'<rect x="{X:.0f}" y="{Y:.0f}" width="{R.randint(9,18)}" height="{R.randint(9,18)}" fill="#F4F8FA" transform="rotate({R.randint(-30,30)} {X:.0f} {Y:.0f})"/>'
        return s
    return f
def ru(*lop,z=(1.0,1.18),at=(960,500),rung=.0,amb=None,bg='san_ram'): return B(bg,*lop,z=z,at=at,rung=rung,amb=amb)
def khung_cua(*lop):
    """khe cửa nhìn ra: hai tấm ván hai bên"""
    return lambda t,u:''.join(x(t,u) for x in lop)+''.join(f'<path d="M{a},-40 H{a+560} V1120 H{a}Z" fill="#1C1208" stroke="#0A0604" stroke-width="14"/>'+''.join(f'<path d="M{a+q},-40 V1120" stroke="#0E0904" stroke-width="9"/>' for q in(140,300,430)) for a in(-200,1560))
# ---- đoạn 71: hai giọng ----
def doi_mat_nguoi(t,u):
    k=em((u-.2)/1.6); jit=14*math.sin(t*41)*max(0,1-abs(k-.5)*2)
    a=mgia(x=960+jit,y=440,s=3.4,bieu='cuoi')(t,u); b=M('sang','cuoi','MUON',x=960-jit,y=440,s=3.4,chop_=False)(t,u)
    return a+f'<g opacity="{k:.2f}">{b}</g>'
K[317]=[B('san_toi',doi_mat_nguoi,khung_cua(),z=(1.02,1.18),at=(960,450),amb='dem_lang'),('Mẹ ơi',B('san_toi',M('sang','cuoi','MUON',x=960,y=440,s=3.7,chop_=False,liec=0),khung_cua(),lambda t,u:toi_(.14),z=(1.03,1.16),at=(960,440),amb='dem_lang'))]
K[318]=[CUA(F('lua',then_go(),O(lambda t,u:H.canh_tay((560,-300),(250,60),(0,0),NV['me']['da'],NV['me']['ao'],4.6),1100,570,1.0,run=5),O(lambda t,u:V_.ban_tay(NV['me']['da'],NV['me']['ao'],cong=.7,tay=False),1060,580,.62,r=-80,run=5)),Q(960,580,500,320,.2),z=(1.08,1.24),at=(1000,580)),
        ('Con tôi thì',CUA(M('me','so','ME',x=960,y=450,s=3.3),den(300,900,1.0),z=(1.04,1.16)))]
K[319]=[B('san_toi',M('sang','cuoi','MUON',x=960,y=450,s=3.3,chop_=False,rot=-30,liec=0),lambda t,u:''.join(el(960+sx*118+34*math.sin(t*9),440-sx*62,9,9,'#140808',0) for sx in()),khung_cua(),lambda t,u:toi_(.2),z=(1.04,1.2),at=(960,450),amb='dem_lang')]
K[320]=[CUA(F('lua',O(lambda t,u:V_.ban_tay(NV['me']['da'],NV['me']['ao'],cong=.05),560,760,1.05,r=58,di=(300,900,620,720),dur=.35)),F('som',muoi_bay(700,640,1400,430)),z=(1.04,1.14),at=(980,600)),
        ('Ngoài kia rú',B('san_toi',M('sang','so',x=960,y=460,s=3.4,run=14,nhai=1.2,chop_=False),muoi_bay(200,900,960,400,160,.3),khung_cua(),lambda t,u:'<rect x="-200" y="-200" width="2320" height="1480" fill="#8A1010" opacity=".28" style="mix-blend-mode:multiply"/>',z=(1.06,1.22),rung=.0,amb='dem_lang'))]
# ---- đoạn 72: đốt trầm ----
def than_tram(x=960,y=870,s=1.0,lua=1.0,tr=True): return lambda t,u:V_.g(x,y,s,V_.bep_than(t,lua))+(V_.g(x,y-30*s,.62*s,V_.tram(t,0,lua*kep(u/1.2+.15))) if tr else '')
K[321]=[ru(suong(880,.16),z=(1.0,1.22),at=(700,360))]
K[322]=[ru(N('sang',640,1050,1.8,'buon',dang='quy',nghieng=14,voi_phai=(960,800),voi_trai=(860,830)),O(lambda t,u:V_.bep_than(t,1.0),1100,900,.9),O(lambda t,u:V_.tram(t,0),1100,880,.6,di=(960,620,1100,875),dur=1.4),Q(1100,880,520,320,.3,'#FF7A1A'),z=(1.04,1.16),at=(960,720))]
K[323]=[ru(O(than_tram(0,0,1.0,1.0),960,800,1.7),khoi_(960,620,2.0,'#D8C8A0',8,.8),Q(960,800,800,500,.35,'#FF7A1A'),z=(1.02,1.2),at=(960,700)),
        ('cả đời khá giả',ru(M('sang','thuong',x=660,y=450,s=2.8,liec=14),khoi_(1400,1000,2.6,'#D8C8A0',8,.75),
             O(lambda t,u:p('M-420,0 V-260 H420 V0Z','#D8C8A8',12)+p('M-500,-250 L-330,-470 H330 L500,-250Z','#A83A22',12),1400,720,.62,o=.7,loc=False),Q(960,1000,700,300,.35,'#FF7A1A'),z=(1.02,1.14)))]
def khoi_rung(t,u):
    k=em(u/2.6); s=''
    for x,h in((140,620),(420,760),(760,560),(1150,700),(1520,640),(1800,780)):
        s+=ln(f'M{x},1100 q{-60+30*math.sin(t+x)},{-h*.5*k:.0f} {20*math.sin(t*1.3+x):.0f},{-h*k-200:.0f}',c='#B8C8A0',w=60,e='opacity=".34" filter="url(#r_mo9)"')+''.join(el(x+90*math.sin(i*2+t),1100-h*k-200+i*46,110-i*9,44,'#A8BC90',0,f'opacity="{.3*k:.2f}" filter="url(#r_mo9)"') for i in range(4))
    return s+''.join(ln(f'M{x},{-20} q{40*math.sin(t+i):.0f},{240*k:.0f} {-30},{460*k:.0f}',c='#8AA070',w=14,e='opacity=".45" filter="url(#r_mo3)"') for i,x in enumerate((300,620,980,1340,1660)))
K[324]=[ru(than_tram(960,930,.7),khoi_rung,khoi_(960,760,2.0,'#C8C8A8',7,.6),z=(1.12,1.0),at=(960,600))]
# ---- đoạn 73: kẻ bước ra ----
def cong_go(*lop):
    return [F('dem',I(lambda:p('M-40,-640 h80 v640 h-80Z','#33261A',11),x=1250,y=1060),I(lambda:p('M-40,-640 h80 v640 h-80Z','#33261A',11),x=1800,y=1060),I(lambda:p('M1210,440 H1840 V500 H1210Z','#33261A',11),x=0,y=0)),*lop]
K[325]=[ru(*cong_go(gia(1520,1050,1.95,'gian',di=(1900,1400),dur=1.6,nghieng=-16,tt=(60,-30),tp=(-60,30))),z=(1.04,1.18),at=(1240,620)),
        ('hít khói',ru(mgia(x=960,y=440,s=3.5,bieu='gian',xanh=1.0,liec=0),khoi_(700,1100,2.2,'#D8C8A0',6,.55),khoi_(1220,1100,2.0,'#D8C8A0',6,.55),z=(1.04,1.2)))]
K[326]=[ru(O(than_tram(0,0,1.0),380,900,.85),mgia(x=1100,y=450,s=3.2,bieu='gian',vai='GIA',xanh=1.0,run=4),Q(380,880,500,400,.4,'#FF7A1A'),z=(1.02,1.2),at=(1040,460))]
def sang_ganh(x=960,y=1060,s=1.9,bieu='gian',vai=None,**k):
    def f(t,u):
        return (N('sang',x,y,s,bieu,vai,voi_trai=(x-90*s,y-230*s),voi_phai=(x+80*s,y-290*s),**k)(t,u)
                +F(LS[0],lambda t2,u2:V_.don_ganh(x-190*s,y-196*s,x+200*s,y-322*s))(t,u))
    return f
K[327]=[ru(than_tram(1500,940,.65),sang_ganh(900,1060,1.95,vai='SANG'),Q(1500,900,520,340,.3,'#FF7A1A'),z=(1.04,1.18),at=(940,620))]
def cui_toi(x0=1550,x1=1080,dai0=1.0,dai1=2.2):
    def f(t,u):
        k=kep(u/4.0); x=x0+(x1-x0)*k; s=1.75+.35*k; c=NV['dacgia']; y=1060
        d=dai0+(dai1-dai0)*k; sw=math.sin(t*4.6)*22
        tay_=''.join(V_.ron._ong(f'M{x+a*44*s},{y-300*s} Q{x+a*120*s+sw},{y-180*s} {x+a*70*s+sw*a-60*s*d},{y-190*s+90*s*(d-1)}',26*s,C_)+V_.ron._ong(f'M{x+a*44*s},{y-300*s} Q{x+a*120*s+sw},{y-180*s} {x+a*70*s+sw*a-60*s*d},{y-190*s+90*s*(d-1)}',19*s,c['ao'])
                     +el(x+a*70*s+sw*a-60*s*d,y-184*s+90*s*(d-1),16*s,20*s,c['da'],7)+''.join(mong(x+a*70*s+sw*a-60*s*d+q*s,y-168*s+90*s*(d-1),100+q*2,52*s,7*s) for q in(-9,0,9)) for a in(-1,1))
        return N('dacgia',x,y,s,'cuoi',nghieng=-18,tt=(2,0),tp=(-2,0),dang='quy' if k>.55 else 'dung')(t,u)+F(LS[0],lambda t2,u2:tay_)(t,u)
    return f
K[328]=[ru(sang_ganh(420,1070,1.7,'so'),cui_toi(),lambda t,u:toi_(.14),z=(1.02,1.16),at=(960,640),rung=.0)]
# ---- đoạn 74: tiếng gọi của rừng ----
K[329]=[ru(O(lambda t,u:V_.thu_nam(t,1,1.0,1.4),760,930,1.15),*cong_go(),z=(1.04,1.2),at=(760,760),amb='dem_lang')]
def thu_tru(x,y,s=1.4):
    def f(t,u):
        k=em(u/.7); rung=4*math.sin(t*31)*k
        body=H.thu_bon_chan(t,0,0,1.0,0)
        dau=(H._n(H.xu([(-60,-60),(-20,-200),(40,-230),(90,-150),(70,-40),(0,20),(-50,0)],30,24,45),'#9CC4E0',7,.8)+H._m(H.xu([(-60,-60),(-20,-200),(40,-230),(90,-150),(70,-40),(0,20),(-50,0)],30,24,45),'#0A0A10')
             +p(f'M-30,-196 L{-96},{-300-26*k:.0f} L{-20},{-280-20*k:.0f} L4,-226Z','#0A0A10',5)+p(f'M-20,-224 L{-28},{-318-30*k:.0f} L{22},{-286} L22,-230Z','#14121C',5)+el(38,-156,13,9,'#D9E0CE',0)+el(40,-156,5,5,'#2A140A',0))
        return f'<g filter="url(#f_dem)"><g transform="translate({x+rung},{y}) scale({s})"><g transform="rotate(-14)">{body}</g><g transform="translate(-200,-30) rotate({-6-8*k:.1f})">{dau}</g>'+''.join(f'<path d="M{-290},{-330} q{-40-i*40},{-30-i*26} {-20-i*24},{-90-i*52}" fill="none" stroke="#C8D8E8" stroke-width="8" opacity="{max(0,.7-((u*1.1+i*.3)%1)):.2f}"/>' for i in range(3))+'</g></g>'
    return f
K[330]=[ru(thu_tru(960,800,1.45),suong(900,.16),z=(1.0,1.2),at=(700,420),rung=.0,amb='dem_lang')]
def bit_mieng(x=960,y=440,s=3.2,run=5.0,bieu='sung',do_=0.0):
    return (mgia(x=x,y=y,s=s,bieu=bieu,run=run),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.25),x-110,y+330,1.0,r=34,run=run),O(lambda t,u:V_.ban_tay(NV['dacgia']['da'],NV['dacgia']['ao'],cong=.25),x+150,y+340,1.0,r=-34,run=run))
K[331]=[ru(*bit_mieng(),z=(1.02,1.18),at=(960,520),amb='dem_lang')]
def co_gan(t,u):
    da=NV['dacgia']['da']; r=5*math.sin(t*33)
    s=p('M-420,-560 C-330,-320 -250,-260 -240,0 C-240,190 -300,300 -520,390 H520 C300,300 240,190 240,0 C250,-260 330,-320 420,-560Z',da,12)+p('M-430,-560 C-360,-340 -200,-230 0,-210 C200,-230 360,-340 430,-560Z',da,10)
    k=em(u/1.6)
    s+=''.join(ln(f'M{x},-190 q{x*.14+r:.0f},200 {x*.4:.0f},440',c='#7A2A22',w=10+26*k) for x in(-160,-60,70,170))+''.join(ln(f'M{x},-60 q{40},40 {20},130',c='#5A2A5A',w=8*k) for x in(-190,-20,120))
    s+=p(f'M-190,{-440+r:.0f} C-60,{-500-50*k:.0f} 60,{-500-50*k:.0f} 190,{-440-r:.0f} C60,{-400+40*k:.0f} -60,{-400+40*k:.0f} -190,{-440+r:.0f}Z','#5A1A18',12)
    return s
def co_noi_gan(t,u):
    k=em(u/1.6); r=4*math.sin(t*33)
    return mgia(x=960,y=330,s=3.4,bieu='nham')(t,u)+''.join(ln(f'M{x+r:.0f},690 q{(x-960)*.12:.0f},150 {(x-960)*.4:.0f},330',c='#7A2A22',w=8+18*k) for x in(840,915,1010,1085))+''.join(ln(f'M{x},760 q30,40 14,120',c='#5A2A5A',w=7*k) for x in(790,955,1140))
K[332]=[ru(co_noi_gan,lambda t,u:toi_(.14),z=(1.04,1.24),at=(960,500),amb='dem_lang',rung=.0),('Nó không nín',ru(*bit_mieng(s=4.0,y=420,run=10),z=(1.04,1.2),rung=.0,amb='dem_lang'))]
def nguc_ngang(t,u):
    k=em(u/.5)
    return mgia(x=960,y=470-60*k,s=3.3,bieu='nham')(t,u)+V_.g(960,610-60*k,.5+.3*k,V_.mieng_ngai(t,.2+.9*k,dom=2,rang=True,hong=False))
K[333]=[ru(nguc_ngang,z=(1.02,1.16),at=(960,470),rung=.0,amb='dem_lang')]
def hai_ngai(t,u):
    s=''
    for i,d in enumerate((-1,1)):
        k=min(1,u/.9); x=960+d*(80+380*k); y=300+620*k*k-120*abs(math.sin(min(u,2.4)*5.5))*max(0,1-u/2.4)*(k>=1)
        s+=V_.g(x,y,1.3,f'<g transform="rotate({d*u*220 if u<1.6 else d*352:.0f})">{V_.ngai(t+i,1.0)}</g>')
    return s
K[334]=[ru(mgia(x=960,y=260,s=2.2,bieu='sung'),hai_ngai,z=(1.04,1.16),at=(960,620),amb='dem_lang',rung=.0)]
def nem_than(t,u):
    k=min(1,u/1.0); chay=em((u-1.0)/1.2)
    s=V_.g(1100,860,1.0,V_.bep_than(t,1.0))+V_.g(1100,800,.7,V_.tram(t,0,1.0))
    x=520+580*k; y=560+230*k-260*math.sin(k*3.14)
    s+=V_.g(x,y,1.2*(1-.55*chay),V_.ngai(t,1.0))
    if chay: s+=V_.khoi(t,1100,770,1.7,'#50FF90',7,.8*chay)+f'<ellipse cx="1100" cy="780" rx="420" ry="300" fill="#40FF80" opacity="{.35*chay:.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    return s
K[335]=[ru(F('dem',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.15),360,620,1.0,r=72,di=(200,840,420,580),dur=.45)),nem_than,z=(1.02,1.18),at=(1000,700))]
# ---- đoạn 75: không còn là Đắc ----
def vach_san(*lop,z=(1.02,1.16),at=(960,540),rung=None): return B('vach_toi',*lop,lambda t,u:'<rect x="-200" y="-200" width="2320" height="1480" fill="#4A6A9A" opacity=".26" style="mix-blend-mode:multiply"/>',z=z,at=at,rung=rung,amb='dem_lang')
def bien_bong(t,u):
    k=em((u-.3)/2.0); w=math.sin(t*13)*18*(1-k)
    a=N('dacgia',960+w,1080,2.2,'thuong',bong=False,nghieng=w*.4)(t,u); b=V_.g(960-w,1090,1.55+.15*k,V_.ke_gay(t,mat=0))
    return f'<g opacity="{.85*(1-k):.2f}"><g filter="url(#f_bong)">{a}</g></g><g opacity="{.88*k:.2f}"><g filter="url(#f_bong)">{b}</g></g>'
def khan_tuot(t,u):
    k=em((u-.5)/1.8)
    return V_.g(960+420*k,440+700*k*k,3.4*(1-.2*k),f'<g transform="rotate({50*k:.0f})" opacity="{1-.4*k:.2f}">{ron.mat_nguoi("dacgia",bieu="nham")}</g>')
K[336]=[vach_san(bien_bong,den(230,900,1.0)),('tuột khỏi nó',B('san_toi',O(lambda t,u:V_.g(0,0,1.9,V_.ron._ong('M0,0 L0,30',44,'#77766A'))+'',0,-200,1.0),O(lambda t,u:V_.ke_gay(t,mat=1.0),960,1520,2.2),khan_tuot,z=(1.02,1.14),at=(960,500),amb='dem_lang'))]
def ke_lao(x0,x1,y,s,dur,pose='cui'):
    def f(t,u):
        k=kep(u/dur); X=x0+(x1-x0)*k; h=abs(math.sin(t*11))*26
        return F(LS[0],lambda t2,u2:V_.g(X,y-h,s,V_.ke_gay(t2,pose=pose,mieng=1.0)))(t,u)
    return f
K[337]=[ru(ke_lao(520,1040,1120,1.45,2.6),O(lambda t,u:V_.ngai(t,1.0),1520,960,.8),suong(940,.14),z=(1.02,1.18),at=(1100,700),rung=.6),
        ('lao vào củ ngải',ru(O(lambda t,u:V_.ke_gay(t,mieng=1.0),960,1500,2.5),O(lambda t,u:V_.tay_dai(t,u,ngai_=False),760,900,1.0,di=(1500,600,720,930),dur=1.0),z=(1.04,1.2),at=(960,500),rung=.0))]
def nga_de(t,u):
    r=4*math.sin(t*27)
    return (N('sang',1060,900,1.8,'so',xoay=-84,run=3,bong=False)(t,u)
            +F('dem',lambda t2,u2:V_.g(900+r,1020,1.25,V_.ke_gay(t2,pose='bo',mieng=abs(math.sin(t2*5)))))(t,u))
def rit_tai(vai='MUON'):
    return [M('sang','so',x=820,y=640,s=2.9,rot=72,chop_=False,run=4),O(lambda t,u:V_.ke_gay(t,mieng=min(1,.2+2*am(vai,t))),1500,1560,2.3,r=-34,run=2)]
K[338]=[ru(nga_de,z=(1.04,1.16),at=(960,760),rung=.4,amb='dem_lang'),('rít vào tai',ru(*rit_tai(),lambda t,u:toi_(.14),z=(1.02,1.2),at=(1040,520),amb='dem_lang'))]
def phong(t,u):
    k=kep(u/.55)
    s=F('dem',lambda t2,u2:V_.g(760-520*kep((u-.55)/1.0),1090-260*math.sin(kep((u-.55)/1.0)*3.14),1.4,f'<g transform="rotate({-70*kep((u-.55)/1.0):.0f})">{V_.ke_gay(t2,pose="cui",mieng=1.0)}</g>'))(t,u)
    X=2100-1150*k; Y=800-300*math.sin(k*2.6)
    return s+F('dem',TH(X,Y,1.55,quay=1.0))(t,u)+f'<ellipse cx="900" cy="760" rx="{300*k:.0f}" ry="{220*k:.0f}" fill="#FFF0D0" opacity="{max(0,1-abs(u-.6)*3):.2f}" filter="url(#r_mo9)"/>'
K[339]=[ru(phong,z=(1.04,1.14),at=(960,660),rung=.55,amb='dem_lang')]
def quan(t,u):
    a=t*5.2; s=''
    s+=V_.g(960+240*math.cos(a),1000+90*math.sin(a),1.3,V_.ke_gay(t,pose='cui',mat=0,mieng=1.0))
    s+=TH(960-260*math.cos(a),740-90*math.sin(a),1.35,quay=.5,lat=math.sin(a)>0)(t,u)
    return s
K[340]=[vach_san(bong(quan,o=.85,mo=False),den(200,920,.9),rung=.0)]
# ---- đoạn 76: tự tay đặt lại ----
K[341]=[ru(thu(960,900,1.3,mat=.35,tho_=2.4),suong(940,.18),z=(1.12,1.0),at=(960,720),amb='dem_lang')]
def thu_gu(t,u):
    k=em(u/.8); r=5*math.sin(t*29)*k
    return V_.g(960+r,620,2.4,H.mat_thu(t,0,0))
K[342]=[B('san_toi',lambda t,u:toi_(.3),O(lambda t,u:V_.thu_nam(t,1,0.01),960,620,2.3),O(lambda t,u:''.join(el(-200+sx*102-30,-40,26,18,'#FFF4D0',0)+el(-200+sx*102-30,-40,7,7,'#7A1000',0) for sx in(-1,1)),960+200*2.3-200*2.3+0,665,1.0,o=0),
         lambda t,u:V_.g(512,628,2.3,''.join(f'<ellipse cx="{sx*44-14}" cy="-16" rx="30" ry="20" fill="#FFD070" opacity=".5" filter="url(#r_mo9)"/>'+el(sx*44-14,-16,17,13,'#F4E8C0',0)+el(sx*44-14,-16,4,9,'#3A0800',0) for sx in(-1,1))),
         O(lambda t,u:V_.mieng_ngai(t,.25+.2*abs(math.sin(t*9)),dom=0,rang=True,hong=False),515,830,.36),z=(1.02,1.3),at=(560,680),amb='dem_lang',rung=.0)]
def dua_ngai(x=960,y=700,s=1.2,mo=.6,cong=.35,**k):
    return (O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=cong),x,y,s,r=-18,**k),O(lambda t,u:V_.ngai(t,1.0),x+30,y-20,s*.85,**k))
K[343]=[ru(M('sang','khoc','SANG',x=640,y=430,s=2.8,rot=10,liec=14),*dua_ngai(1300,760,1.2),Q(1330,740,420,300,.35,'#60FFA0'),z=(1.02,1.14),at=(960,560),amb='dem_lang')]
def tai_giat(t,u):
    g_=math.sin(t*26)*10*max(0,1-u/1.6)
    s=V_.thu_nam(t,1,.55)
    return s+''.join(f'<g transform="translate({-200+a},{-80}) rotate({g_*sx:.1f})">'+p(f'M{-44},10 L{sx*30},-120 L44,0Z','#0C0C12',7)+p(f'M{-18},0 L{sx*18},-74 L20,-4Z','#3A2028',0)+'</g>' for a,sx in((-80,-1),(80,1)))
K[344]=[ru(O(tai_giat,1360,900,2.0),lambda t,u:toi_(.12),z=(1.04,1.2),at=(960,620),amb='dem_lang')]
def ham_(mo,x=960,y=520,s=1.25): return lambda t,u:V_.g(x,y,s,V_.mieng_ngai(t,mo(u),dom=0,rang=True,hong=False))
def tay_vao(u_dur=1.6):
    return (O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.45),640,760,1.05,r=66,di=(100,900,640,700),dur=u_dur,run=2),O(lambda t,u:V_.ngai(t,1.0),900,610,1.1,di=(360,800,920,570),dur=u_dur,run=2))
def nen_thu(*lop,z=(1.02,1.18),at=(960,540),rung=None,o=.0): return B('toi',O(lambda t,u:el(0,0,1000,700,'#0C0C12',0)+''.join(ln(f'M{(i*131)%1900-950},{-560+(i*67)%1100} q24,30 30,90',c='#2A303C',w=8) for i in range(150)),960,540,1.0),*lop,z=z,at=at,rung=rung,amb='dem_lang')
K[345]=[nen_thu(ham_(lambda u:1.0),*tay_vao(),z=(1.02,1.2))]
def khep_ham(t,u):
    k=em((u-.2)/1.5)
    return ham_(lambda u_:1.0-.92*k,1060,520,1.25)(t,u)
K[346]=[nen_thu(O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.6),700,720,1.05,r=66),khep_ham,mo_(2.2,4.2),z=(1.04,1.16),rung=1.55)]
K[347]=[B('toi',M('sang','sung',x=960,y=450,s=3.6,chop_=False,o=.8,run=1.5),lambda t,u:toi_(.2+.2*abs(math.sin(t*1.6))),z=(1.0,1.12),amb='dem_lang'),
        ('hàm nó mở ra',nen_thu(ham_(lambda u:.1+.9*em(u/1.2),1060),O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.7),700,720,1.05,r=66,di=(700,720,460,820),dur=1.4),lambda t,u:toi_(.6*(1-em(u/1.0)))))]
# ---- đoạn 77: đừng thưa ----
def om_nam(*lop,z=(1.02,1.14),at=(960,700),toi__=.3,to=None):
    return B('san_toi',thu(1060,930,1.15,mat=0),N('sang',760,1060,1.9,'so',dang='quy',nghieng=18,voi_phai=(960,940),voi_trai=(800,960)),lambda t,u:toi_(toi__),*lop,z=z,at=at,to=to,amb='dem_lang')
K[348]=[om_nam(z=(1.25,1.02),at=(880,800),toi__=.34)]
def tieng_goi(x,y,c='#C8E0F0'):
    return lambda t,u:''.join(f'<ellipse cx="{x}" cy="{y}" rx="{50+240*((u*.6+i/3)%1):.0f}" ry="{(50+240*((u*.6+i/3)%1))*.62:.0f}" fill="none" stroke="{c}" stroke-width="{9*(1-(u*.6+i/3)%1)+1:.1f}" opacity="{.55*(1-(u*.6+i/3)%1):.2f}"/>' for i in range(3))
K[349]=[om_nam(tieng_goi(1660,420),N('man',1660,860,1.1,'cuoi','MAN_G',o=.2,bong=False),suong(800,.25),to=(1100,640),toi__=.36)]
K[350]=[om_nam(tieng_goi(240,460,'#E8D8C0'),N('bong',250,880,1.2,'khoc','BONG_G',o=.28,bong=False),suong(820,.25),to=(720,660),toi__=.36)]
K[351]=[B('san_toi',M('sang','khoc',x=960,y=450,s=3.5,chop_=False,run=1.6,liec=0),lambda t,u:toi_(.18),z=(1.04,1.2),at=(960,450),amb='dem_lang')]
def sau_tai(vai,mo_mat=False):
    def f(t,u):
        k=em(u/1.2)
        kg=F('dem',lambda t2,u2:V_.g(1440+120*(1-k),1420,2.15,f'<g transform="rotate(-24)">{V_.ke_gay(t2,mieng=min(1,.15+2*am(vai,t2)))}</g>'))(t,u)
        toc=''.join(ln(f'M{1120-i*14},{330+i*26} q{-60-30*math.sin(t*5+i):.0f},{-10} {-130},{20+10*math.sin(t*4+i):.0f}',c='#1A1010',w=6) for i in range(8))
        return kg+M('sang','thuong' if mo_mat else 'so',None,x=760,y=470,s=3.0,chop_=False,liec=16 if not mo_mat else 0)(t,u)+toc
    return f
K[352]=[B('san_toi',sau_tai('MUON'),lambda t,u:toi_(.14),z=(1.02,1.2),at=(1000,460),amb='dem_lang',rung=.0)]
K[353]=[B('san_toi',M('sang','sung','SANG',x=960,y=440,s=3.8,chop_=False,liec=0),lambda t,u:''.join(el(960+sx*141,420,8,8,'#FFFFFF',0) for sx in(-1,1)),z=(1.04,1.24),at=(960,430),amb='dem_lang')]
def troi_hung(a=0.0,b=1.0,d=2.0): return lambda t,u:f'<rect x="-200" y="-200" width="2320" height="1480" fill="#F0A860" opacity="{a+(b-a)*em(u/d):.2f}" style="mix-blend-mode:soft-light"/>'
def ga_trong(x,y,s,vai_=True):
    def f(t,u):
        k=max(0,math.sin(min(u,1.6)*4.2))
        g_=el(0,0,90,66,'#A83A22',10)+p('M60,-20 C150,-130 180,-40 110,20 C160,0 150,60 80,36Z','#2A3A2A',9)+ln('M-20,60 v70 M30,60 v70',c='#D8A030',w=16)
        g_+=f'<g transform="rotate({-34*k:.0f} -40 -30)">'+el(-70,-70,36,42,'#C85A2A',9)+p('M-90,-112 q10,-30 26,-4 q16,-24 24,8Z','#C0201A',7)+p(f'M-102,-74 L-150,{-74-14*k:.0f} L-100,-60Z','#E8B030',6)+(p(f'M-100,-58 L-142,{-44+10*k:.0f} L-96,-48Z','#E8B030',6) if k>.4 else '')+el(-78,-76,8,8,'#140C0A',0)+'</g>'
        return f'<g transform="translate({x},{y}) scale({s})">{g_}</g>'
    return f
def hang_rao_go(x,y): return lambda t,u:ln(f'M{x-260},{y+140} L{x+260},{y+130}',c='#33261A',w=40)+''.join(ln(f'M{x+a},{y+90} v230',c='#2A2014',w=28) for a in(-200,0,200))
K[354]=[B('san_toi',F('dem',lambda t,u:V_.g(900+1400*em(u/2.6),1090,1.5,f'<g transform="rotate(24)">{V_.ke_gay(t,pose="cui",mieng=1.0)}</g>')),N('sang',560,1050,1.8,'so',dang='quy'),troi_hung(0,.7),z=(1.02,1.14),at=(960,660),rung=.0,amb='dem_lang'),
        ('gà gáy',B('cong_lang',hang_rao_go(960,620),ga_trong(960,620,2.3),troi_hung(.3,.9,1.0),z=(1.04,1.18),at=(960,560),amb='ban_ngay'))]
# ---- đoạn 78: gần sáng ----
def san_sang(*lop,z=(1.02,1.14),at=(960,700),to=None,bg='san_ngay',toi__=.16): return B(bg,*lop,lambda t,u:toi_(toi__,'#2A2A4A'),troi_hung(.5,.9,3.0),z=z,at=at,to=to,amb='ban_ngay')
def chan_dap(x,y,s=1.0): return F('am',O(lambda t,u:p(f'M-420,30 C-300,{-130-12*math.sin(t*2.6):.0f} 60,-90 430,20 C440,90 200,130 -20,120 C-260,130 -440,100 -420,30Z','#6A5A64',11)+ln('M-280,20 q200,-50 500,10 M-200,80 q200,-20 420,0',c='#4A3E46',w=11),x,y,s))
def vai_nam(x,y,s): return F('am',O(lambda t,u:p('M-40,-70 C60,-110 260,-90 360,-20 L360,110 C240,140 40,140 -40,100 Z',NV['dac_om']['ao'],11),x,y,s/1.9))
def dac_nam(vai=None,bieu='nham',x=620,y=800,s=1.9): return (vai_nam(x+40*s,y+20*s,s),M('dac_om',bieu,vai,x=x,y=y,s=s,rot=-74,than=False,chop_=False),chan_dap(x+560,y+70,1.0))
K[355]=[san_sang(*dac_nam(),N('sang',1540,1060,1.75,'so',dang='quy',flip=True),z=(1.0,1.18),at=(860,740),to=(760,780))]
K[356]=[san_sang(M('dac_om','thuong',x=960,y=440,s=3.2,rot=-22,chop_=True),lambda t,u:''.join(ln(f'M{800+i*46},{170+(i*31)%60} q{-60+i*11},90 {-90+i*22},{200+(i*47)%90}',c='#241C1C',w=8) for i in range(8)),chan_dap(960,900,1.7),z=(1.02,1.2),at=(960,450),toi__=.06)]
K[357]=[san_sang(chan_dap(520,780,1.6),F('am',O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.12),1100,660,1.45,r=84,di=(840,700,1100,660),dur=1.2)),
          lambda t,u:'',z=(1.02,1.22),at=(1080,600),toi__=.06)]
K[358]=[san_sang(M('dac_om','buon','DAC',x=960,y=440,s=3.4,rot=-8,liec=0),chan_dap(960,930,1.7),z=(1.02,1.16),at=(960,450),toi__=.06)]
def com_muoi(t,u):
    k=abs(math.sin(u*2.8))
    return (V_.g(960,900,1.25,V_.bat(True)+V_.lom_(-110,110,-90,-40,40))+V_.g(1060,880-260*k,1.0,el(0,0,56,44,'#F4F0E4',9)+V_.lom_(-30,30,-26,10,10,5))
            +V_.g(1180,940-260*k,.85,V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.75),-46))
K[359]=[san_sang(M('dac_om','khoc',x=960,y=420,s=3.0,nhai=.8),F('am',O(com_muoi,0,0,1.0)),z=(1.02,1.14),at=(960,560),toi__=.06)]
def bon_chan_xa(x0,x1,y,s): 
    def f(t,u):
        k=kep(u/4.2); X=x0+(x1-x0)*k
        return f'<g opacity="{1-.7*k:.2f}" filter="url(#f_bong)">'+H.thu_bon_chan(t,X,y-90*k-abs(math.sin(t*5))*8,s*(1-.45*k),0)+'</g>'
    return f
K[360]=[B('nui_ngay',bon_chan_xa(1080,900,780,.55),suong(620,.45),suong(720,.3),troi_hung(.3,.6),z=(1.02,1.3),at=(960,640),to=(900,560),amb='ban_ngay')]
# ---- đoạn 79: Mận nhận chồng ----
def chay_be(t,u):
    X=1800-1000*kep(u/3.2); h=abs(math.sin(t*9))*22
    return N('man',X,1050-h,1.8,'khoc',flip=True,nghieng=-14,tt=(30*math.sin(t*9),-20),voi_phai=(X+10,640-h))(t,u)+N('bong',X+40,800-h,1.05,'nham',nghieng=44,bong=False)(t,u)
K[361]=[san_sang(chay_be,*dac_nam(x=260,y=920,s=1.1),z=(1.0,1.12),at=(960,660),toi__=.08)]
def cam_tay(x=960,y=620,s=1.3):
    return (F('am',O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.15),x,y,s,r=96),
                  O(lambda t,u:V_.ban_tay(NV['man']['da'],NV['man']['ao'],cong=.55),x+10,y+230,s*.8,r=-34),
                  O(lambda t,u:V_.ban_tay(NV['man']['da'],NV['man']['ao'],cong=.6),x-60,y-180,s*.78,r=160,di=(x-170,y-250,x-60,y-180),dur=2.2)),)
K[362]=[san_sang(*cam_tay(),z=(1.02,1.24),at=(820,520),toi__=.1)]
K[363]=[san_sang(M('man','khoc','MAN',x=1040,y=440,s=3.2,rot=20),F('am',O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.25),640,720,1.05,r=52)),z=(1.04,1.18),at=(960,480),toi__=.08)]
# ---- đoạn 80: tôi nói thật ----
def ngon_boc(x,y): return F('am',O(lambda t,u:ln('M-30,-20 q20,26 -6,54 M22,-24 q28,22 6,58',c=C_,w=34)+ln('M-30,-20 q20,26 -6,54 M22,-24 q28,22 6,58',c='#E8E0CC',w=22),x,y,1.0))
def bac(*lop,z=(1.02,1.14),at=(960,640),to=None,toi__=.08): return B('hang_rao_ngay',F('am',I(lambda:p('M1060,800 H1920 V880 H1060Z','#6E5030',11)+p('M1060,880 H1920 V1090 H1060Z','#4A3418',10)+p('M1240,200 H1760 V800 H1240Z','#140C08',11)+p('M1200,190 H1800 V240 H1200Z','#3A2A14',10),x=0,y=0,loc=False)),*lop,lambda t,u:toi_(toi__,'#1A2A3A'),z=z,at=at,to=to,amb='ban_ngay')
def quy_san(bieu='buon',vai=None,x=520,y=1060,s=1.9,cui=18): return (N('sang',x,y,s,bieu,vai,dang='quy',nghieng=cui,voi_phai=(x+90,y-200),voi_trai=(x+40,y-200)),)
K[364]=[bac(N('man',1580,790,1.3,'gian',bong=False),N('bong',1690,780,1.1,'buon',bong=False),N('dac_om',1340,880,1.55,'thuong',dang='quy',flip=True),*quy_san(),ngon_boc(600,860),z=(1.0,1.12),at=(960,600))]
K[365]=[bac(M('sang','khoc','SANG',x=760,y=600,s=2.9,rot=30),z=(1.02,1.14),at=(800,640),toi__=.14)]
K[366]=[bac(M('dac_om','thuong',x=960,y=440,s=3.2,liec=-22,chop_=True),z=(1.02,1.22),at=(960,440))]
K[367]=[bac(M('man','gian',x=1000,y=430,s=3.1,liec=20,chop_=False),M('bong','nham',x=760,y=720,s=1.6,rot=-16),z=(1.02,1.14),at=(940,500),toi__=.22)]
def cua_bep(t,u): return B
K[368]=[B('bep',lambda t,u:N('dac_om',960,1060-60*em(u/2.4),2.0-.6*em(u/3.0),'thuong',dang='quy' if u<.6 else 'dung',o=1)(t,u),I(V_.bep_than,1.0,x=1340,y=930,s=.7),lambda t,u:V_.g(1340,920,.7,V_.duoc(t,0,0)),
          lambda t,u:f'<rect x="-200" y="-200" width="2320" height="1480" fill="#000" opacity="{.28}"/>',Q(1340,800,700,520,.4),z=(1.0,1.2),at=(960,620),amb='bep_dem')]
# ---- đoạn 81: của mày một nửa ----
def khoai_be(x=960,y=600,s=1.3,ut=False):
    def f(t,u):
        k=em((u-.3)/1.0)
        return F('am',O(lambda t2,u2:V_.g(-70*k,0,1,V_.khoai(True,t2,1.0),-8*k),x,y,s),O(lambda t2,u2:V_.g(70*k+40,0,-1,V_.khoai(True,None,1.3),8*k),x,y,s),
                 O(lambda t2,u2:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=ut,cong=.55),x-300-60*k,y+260,.95,r=34),O(lambda t2,u2:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],cong=.55),x+320+80*k,y+260,.95,r=-34))(t,u)
    return f
K[369]=[bac(khoai_be(),Q(960,600,500,340,.2,'#FFE0A0'),z=(1.03,1.16),at=(960,620),toi__=.14)]
def dua_khoai(vai=None):
    return (M('dac_om','thuong',vai,x=1320,y=390,s=2.6,liec=-18),F('am',O(lambda t,u:V_.g(0,0,1,V_.khoai(True,t,1.3)),700,640,1.2,di=(1100,620,680,660),dur=1.4),
            O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.55),860,800,.95,r=-52,di=(1280,790,860,800),dur=1.4)))
K[370]=[bac(*dua_khoai('DAC'),z=(1.0,1.12),at=(960,540))]
def ba_ngon(x=960,y=700): return (F('am',O(lambda t,u:V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],ba=True),x,y,1.4,r=10,run=2.5),O(lambda t,u:V_.g(0,0,1,V_.khoai(True,t,1.0)),x-10,y-90,1.1,run=2.5)),)
K[371]=[bac(*ba_ngon(),z=(1.02,1.14),at=(960,620),toi__=.14),('Mày ngủ giả',bac(M('dac_om','thuong','DAC',x=960,y=440,s=3.5,chop_=False),z=(1.04,1.2),at=(960,440)))]
K[372]=[B('san_ngay',F('am',I(lambda:p('M360,860 H1560 V930 H360Z','#6E5030',11)+p('M360,930 H1560 V1090 H360Z','#4A3418',10),x=0,y=0,loc=False)),N('sang',760,960,1.65,'buon',dang='quy',voi_phai=(880,790)),N('dac_om',1140,960,1.65,'cuoi',dang='quy',flip=True,voi_phai=(1020,790)),
         F('am',O(lambda t,u:V_.g(0,0,1,V_.khoai(True)),885,785,.45),O(lambda t,u:V_.g(0,0,-1,V_.khoai(True)),1015,785,.45)),troi_hung(.5,.9,3),z=(1.18,1.0),at=(950,740),amb='ban_ngay')]
# ---- đoạn 82: bây giờ ----
def bep_gia(*lop,z=(1.04,1.18),at=(960,640),to=None): return B('bep',*lop,z=z,at=at,to=to,amb='bep_dem')
K[373]=[bep_gia(N('sang_gia',760,1050,1.95,'thuong',dang='quy'),I(V_.bep_than,.9,x=1340,y=930,s=.7)),('không duỗi ra',bep_gia(O(lambda t,u:V_.ban_tay(NV['sang_gia']['da'],NV['sang_gia']['ao'],ba=True),960,640,1.55,r=78),Q(1400,800,500,400,.35),at=(960,560)))]
K[374]=[bep_gia(N('dac_gia',960,1050,1.95,'thuong',dang='quy',voi_phai=(1090,760),voi_trai=(860,800)),F('lua',O(lambda t,u:V_.bat(True),900,800,.6),O(lambda t,u:''.join(f'<rect x="{(i*37)%60-30}" y="{(u*520+i*53)%200-200}" width="10" height="10" fill="#F4F8FA"/>' for i in range(22))+V_.g(0,-240,.5,V_.ban_tay(NV['dac_gia']['da'],NV['dac_gia']['ao'],ut=False,cong=.85),160),900,760,1.0)),z=(1.08,1.24),at=(940,720))]
def hien(*lop,z=(1.02,1.16),at=(960,620),to=None,bg='san_ram'): return B(bg,*lop,z=z,at=at,to=to,amb='dem_lang')
K[375]=[hien(F('dem',I(lambda:p('M360,900 H1180 V960 H360Z','#4A3418',11),x=0,y=0,loc=False)),N('dac_gia',760,1010,1.8,'thuong',dang='quy',liec=-16),to=(700,560)),
        ('Mắt nó vẫn',hien(M('dac_gia','thuong',x=960,y=440,s=3.4,liec=-14,chop_=False),lambda t,u:''.join(f'<ellipse cx="{960+sx*126-14}" cy="418" rx="34" ry="22" fill="#8CFFC0" opacity="{.45*em((u-.3)/.8):.2f}" filter="url(#r_mo9)"/>' for sx in(-1,1)),lambda t,u:toi_(.14),z=(1.04,1.2),at=(960,430)))]
K[376]=[hien(M('dac_gia','cuoi',x=1420,y=420,s=2.3,liec=-18),F('lua',O(lambda t,u:V_.thuoc(t,True,.6),760,640,1.3,di=(1100,620,740,650),dur=1.3),O(lambda t,u:V_.ban_tay(NV['dac_gia']['da'],NV['dac_gia']['ao'],ut=False,cong=.6),940,790,.95,r=-50,di=(1360,800,940,790),dur=1.3),
          O(lambda t,u:V_.ban_tay(NV['sang_gia']['da'],NV['sang_gia']['ao'],ba=True),300,860,.95,r=56)),Q(760,640,420,300,.3),z=(1.02,1.12),at=(900,560))]
# ---- đoạn 83: cái áo hoa ----
def xu_bac(t,u):
    s=''
    for i in range(int(1+min(7,u*3))):
        s+=p(f'M{-120+i*40},{-i*7} h150 l-14,76 h-150Z','#B8B89A' if i%2 else '#A8A888',6)+el(-52+i*40,36-i*7,20,18,'#8A8A6A',3)
    return s
K[377]=[B('cho',M('dac_om','thuong',x=560,y=440,s=2.5,liec=14,nhai=.2),F('am',O(lambda t,u:V_.ao_hoa(),1330,520,1.15,r=3*math.sin(1.0)),O(xu_bac,900,840,1.2),O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.5),790,980,.85,r=34)),z=(1.02,1.14),at=(980,600),amb='ban_ngay')]
def bong_ao_xoay(t,u):
    w=math.sin(t*3.2)*8
    return N('bong_ao',820,1020,2.3,'cuoi','BONG',nghieng=w,voi_phai=(1085,760),voi_trai=(620,690+w*3))(t,u)
K[378]=[B('san_ngay',bong_ao_xoay,N('dac_om',1300,1060,1.9,'cuoi',dang='quy',flip=True,voi_phai=(1085,760)),N('sang',1700,1050,1.6,'cuoi',o=1),z=(1.04,1.14),at=(980,660),amb='ban_ngay'),
        ('Chú Sang ơi',B('san_ngay',M('bong_ao','cuoi','BONG',x=960,y=460,s=3.3),z=(1.02,1.14),amb='ban_ngay'))]
K[379]=[B('san_ngay',M('sang','khoc',x=800,y=460,s=2.8,rot=-14,liec=-16),F('am',O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.15),1280,760,1.0,r=-62,di=(1500,900,1180,760),dur=.8)),lambda t,u:toi_(.12),z=(1.03,1.16),at=(960,560),amb='ban_ngay'),
        ('Cái ngoéo tay',B('san_ngay',F('am',O(lambda t,u:V_.ban_tay(NV['dac_om']['da'],NV['dac_om']['ao'],ut=False,cong=.55),690,700,1.1,r=70),O(lambda t,u:V_.ban_tay(NV['bong']['da'],NV['bong_ao']['ao'],cong=.7),1180,660,.8,r=-76)),Q(960,640,500,340,.2,'#FFE0A0'),z=(1.04,1.2),at=(960,640),amb='ban_ngay'))]
# ---- đoạn 84: tiếng gõ còn lại ----
def nam_gia(vai=None,bieu='thuong',x=640,y=720,s=2.1): 
    return (F('lua',I(lambda:p('M140,800 H1500 V870 H140Z','#6E5832',10),x=0,y=0,loc=False)),M('sang_gia',bieu,x=x,y=y,s=s,rot=-70,than=False,chop_=False),
            F('lua',O(lambda t,u:p(f'M-300,-70 C-120,{-140-10*math.sin(t*1.8):.0f} 180,-90 560,-40 L580,80 H-300Z','#4E3E52',11),x+360,y+50,1.0)))
K[380]=[B('nha',*nam_gia(),O(lambda t,u:p('M-190,-520 H190 V280 H-190Z','#1A120A',14)+''.join(ln(f'M{a},-510 V270',c='#3A2814',w=18) for a in range(-150,170,75)),1640,620,1.0),mua_(.18,90),lambda t,u:toi_(.2),z=(1.02,1.18),at=(880,660),amb='mua_')]
K[381]=[CUA(cua(rung=(.1,.55),vuot=None),lambda t,u:V_.g(1060,640+300*em((u-.4)/1.8),1.0,''.join(mong(i*44,0,92,110,22,'#C8B888') for i in range(3)))+''.join(ln(f'M{1060+i*44},640 l0,{300*em((u-.4)/1.8):.0f}',c='#D8C8A8',w=9) for i in range(3)),z=(1.2,1.38),at=(1020,760),amb='mua_')]
K[382]=[B('toi',O(lambda t,u:V_.mat_to(liec=26*math.sin(t*1.1),c='#7A8A80',trang='#C8C8BC',duc=True),960,520,1.25,loc=False),lambda t,u:''.join(f'<path d="M{a},-40 H{a+w} V1120 H{a}Z" fill="#140C06" stroke="#080402" stroke-width="14"/>' for a,w in((-120,600),(1440,600))),
          lambda t,u:'',z=(1.0,1.22),at=(960,520),amb='mua_')]
K[383]=[B('nha',M('sang_gia','sung',x=960,y=440,s=3.5,chop_=False,liec=0),lambda t,u:toi_(.3),mua_(.12,60),z=(1.04,1.24),at=(960,440),amb='mua_')]
def tat_den(t,u):
    k=max(0,1-em((u-.8)/1.2))
    return V_.g(420,900,1.3,den_(t,0,0,1.0,tat=k))
K[384]=[B('nha',tat_den,O(lambda t,u:p('M-300,-640 H300 V280 H-300Z','#070403',14),1340,640,1.0,loc=False),lambda t,u:toi_(.9*em((u-1.0)/1.6)),mat_(c='#8CFFB8',x=1340,y=520,d=60,r=15,chop_=(3.6,)),z=(1.0,1.2),at=(1180,540),amb='mua_')]
