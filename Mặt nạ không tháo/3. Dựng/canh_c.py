"""Đoạn 18–26."""
from goc_tap import *

def chu(t,a): return t-a
def den_dan(u,m,d=.9): return den_(min(1,max(0,(u-m)/d)))
def qua_toi(ve,m,d=.7): return lambda t,u: ve(t,u)+den_dan(u,m,d)
def matf(**k): 
    kk=dict(toc=0,ruoi=False); kk.update(k); return kk
def deo(x,y,s,**k):
    kk=matf(**k); return lambda t,a,b: mau(None,H.mat_o(t,x,y,s,**kk))
def mat_vach(c0,c1,bg='vach',y=520,s=1.45,**k): return MAT(bg=bg,c0=c0,c1=c1,y=y,s=s,**matf(**k))
def ngo3(t,u,hien=3,run=0.0,to=None):
    r=run*math.sin(t*31)
    g=''
    ds=(('mat',620),('mieng',960),('cua',1300))
    for i,(v,x) in enumerate(ds[:hien]):
        big=(to==i)
        g+=H.ngo_hat(x+(r if i==2 else 0),640 if not big else 600,1.7 if not big else 2.5,v if to is not None and i<=to else None)
    return g
def nen_dat(m): return p('M-20,-20 H1940 V1100 H-20Z','#241811',0)+''.join(el(150+(i*431)%1700,120+(i*269)%900,34,14,'#3A2818',0,'opacity=".8"') for i in range(34))+m
def bong_tron(t,x=960,y=640,s=1.0):   # bóng không mặt in trên vách
    return f'<g transform="translate({x+8*math.sin(t)},{y}) scale({s})" opacity=".85" filter="url(#r_mo9)">{el(0,-150,170,200,"#060302",0)}{p("M-380,500 C-360,60 -180,20 0,20 C180,20 360,60 380,500Z","#060302",0)}</g>'
def dau_y(y,s,quy=False): return y-(258 if quy else 310)*s      # tâm đầu người đứng/quỳ
def mat_bet(x,y,rx=205,ry=200,mau_='#DDAE88'):   # mặt trơn, không mắt mũi
    return el(x,y,rx,ry,mau_,0,'filter="url(#r_mo9)"')+el(x,y,rx*.82,ry*.82,mau_,0)+el(x-60,y-60,90,70,'#F4D0B0',0,'opacity=".35" filter="url(#r_mo30)"')+el(x+90,y+40,80,120,'#7A4A34',0,'opacity=".3" filter="url(#r_mo30)"')
def dam_dong(bg='san_le',quay=False,them=None,**kw):
    ds=[P(n,x,y,s,bieu='sung' if quay else 'so',liec=(9 if x<960 else -9) if quay else 0) for n,x,y,s in (('nam1',200,1010,1.35),('nu1',470,970,1.25),('tre1',690,1030,1.0),('lang',930,960,1.3),('nu2',1180,975,1.25),('tre2',1420,1030,1.0),('nam2',1700,1010,1.35))]
    if them: ds=ds+them
    return CANH(bg,*ds,sau=lambda t,a,b:mau('lua',H.duoc(t,80,760,.8)+H.duoc(t+2,1850,760,.8)),**kw)

# ================= ĐOẠN 18 =================
def d18():
    def nam_bau(t,a,b): return ''
    def roi_tui(t,a,b):
        y=min(1010,700+1100*max(0,t-a-.25)**2)
        return mau('som',H.G(1520,y,1.0,p('M-80,-60 Q0,-110 80,-60 L96,50 Q0,100 -96,50Z','#2A2E55',9)+ln('M-70,-66 Q0,-150 70,-66',c='#8E2430',w=16),20*em((t-a-.6)/.3)))
    def hai_tay(run=0.0,c=650):
        return lambda t,a,b: mau('lua',H.tay(c+run*math.sin(t*9),1180-330*em((t-a)/1.0),1.05,32,da='#D9A77E',ao='#2B2733',vien='#5E1E26',nam=.25)+H.tay(1920-c-run*math.sin(t*9),1180-330*em((t-a)/1.0),1.05,-32,da='#D9A77E',ao='#2B2733',vien='#5E1E26',nam=.25,flip=True))
    CAU[18]=[
     ('Sáng ngày thứ ba',CANH('duong_ngay',lambda t,a,b:P('thay',960,900+50*(t-a),1.3+.1*(t-a),bieu='buon'),c0=c_(1.05,960,620),c1=c_(1.14,960,660))),
     ('Thầy thấy tôi',CANH('san_ngay',P('phu',520,1040,1.6,dang='quy',bieu='nham',nghieng=26),P('thay',1300,1000,1.7,bieu='sung',liec=-10,tt=(30,10),tp=(-20,0)),sau=lambda t,a,b:nam_bau(t,a,b)+roi_tui(t,a,b),c0=c_(1.1,960,720),c1=c_(1.2,900,740),rung=.2)),
     ('Thầy không hỏi',CANH('san_ngay',P('thay',1180,1000,1.7,dang='quy',bieu='buon',tt=(70,40),tp=(-10,30),liec=-9),P('phu',760,1000,1.6,dang='quy',bieu='buon',liec=9),c0=c_(1.3,960,720),c1=c_(1.45,940,720))),
     ('Thầy đặt hai tay',CM('phu','buon',bg='san_ngay',sau=hai_tay(),c0=(1.02,960,540),c1=(1.14,960,540))),
     ('Thầy sờ rất chậm',CM('phu','nham',bg='san_ngay',sau=lambda t,a,b:mau('lua',H.tay(700+40*math.sin(t*1.6),820+40*math.cos(t*1.6),1.1,36,da='#D9A77E',ao='#2B2733',vien='#5E1E26',nam=.15)),c0=(1.9,860,620),c1=(2.2,850,640))),
     ('Con đeo nó',CM('thay','buon',vai='THAY',bg='san_ngay',liec=-6,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Thầy Con xin lỗi',CM('phu','khoc',vai='PHU',bg='san_ngay',liec=6,c0=(1.05,960,540),c1=(1.2,960,540))),
     ('Miệng tôi đã',CM('phu','buon',bg='san_ngay',c0=(2.5,960,700),c1=(2.9,960,710))),
     ('Thầy vẫn nghe',CM('thay','khoc',bg='san_ngay',run=1,c0=(1.3,1000,530),c1=(1.9,1060,560))),
    ]
# ================= ĐOẠN 19 =================
def d19():
    xep=CANH('nha_thay_mo',P('thay',760,1000,1.7,dang='quy',bieu='buon',tp=(-30,30),liec=9),P('phu',1330,1000,1.6,dang='quy',bieu='buon',liec=-9),
        sau=lambda t,a,b:mau('lua',H.lua_to(t,1700,1060,.7)+''.join(H.ngo_hat(930+i*110,985,.42) for i in range(min(3,int((t-a)*2.2)+1)))),c0=c_(1.2,960,760),c1=c_(1.34,960,780))
    def hat_(to,c0,c1,run=0.0,tay_=False):
        def ve(t,u):
            g=nen_dat(ngo3(t,u,3,run,to))
            return g+(H.tay(1660-190*em(u/.7),1060-140*em(u/.7),1.0,-40,da='#D9A77E',ao='#2B2733',nam=.45) if tay_ else '')
        return VE('toi',ve,c0,c1,loc='lua')
    def cam_hat(t,u):
        return nen_dat('')+H.tay(960,860+5*math.sin(t*29),2.0,0,da='#D9A77E',ao='#2B2733',nam=.55)+H.ngo_hat(960,520-30*em(u/1.0),1.6,'cua')
    def lay_sac(t,u):
        v=em(u/1.2); return H.ruong_dong(t,960,860,1.5)+H.dao_sac(960,640-200*v,.75,mo=.06,cu=1)+H.tay(560,900-200*v,1.0,56,da='#D9A77E',ao='#2B2733',nam=.6)+H.tay(1360,900-200*v,1.0,-56,da='#D9A77E',ao='#2B2733',nam=.6,flip=True)
    def mo_sac(t,u): return H.dao_sac(960,600,1.4,mo=min(1,.1+u*.6),cu=1)+H.tay(960-300*min(1,.1+u*.6)-120,940,.9,50,da='#D9A77E',ao='#2B2733',nam=.6)+H.tay(960+300*min(1,.1+u*.6)+120,940,.9,-50,da='#D9A77E',ao='#2B2733',nam=.6,flip=True)
    CAU[19]=[
     ('Thầy xếp ba hạt',xep),
     ('Mỗi hạt ngô',hat_(None,c_(1.0),c_(1.16,960,620),run=4,tay_=True)),
     ('Ai đeo',CM('thay','nham',vai='THAY',bg='nha_thay_mo',liec=-5,c0=(1.1,960,520),c1=(1.3,960,500))),
     ('Đêm một nó',hat_(0,c_(1.5,760,600),c_(1.7,660,590))),
     ('Đêm hai lấy',hat_(1,c_(1.6,960,600),c_(1.8,960,590))),
     ('Đêm ba nó',hat_(2,c_(1.4,1150,600),c_(1.8,1300,590))),
     ('Đêm nay là',VE('toi',cam_hat,loc='lua',c0=c_(1.0),c1=c_(1.2,960,520))),
     ('Nó chỉ sợ',VE('nha_thay_mo',lay_sac,loc='lua',c0=c_(1.0),c1=c_(1.12,960,520))),
     ('Người có tên',VE('toi',mo_sac,loc='lua',c0=c_(1.0),c1=c_(1.18,960,580))),
     ('Mà tôi thì',VE('vach',lambda t,u: bong_tron(t,960,560,1.0+.12*em(u/2.0))+quang_(t,300,900,500,420,.28),loc='',c0=c_(1.0),c1=c_(1.14,960,500))),
     ('Cái đinh Sao',CM('phu','so',vai='PHU',bg='nha_thay_mo',liec=10,c0=(1.05,960,540),c1=(1.16,1000,520))),
     ('Thầy cũ dặn',CANH('nha_thay',P('thaycu',820,1000,1.7,bieu='buon',tp=(-112,-10),liec=8),P('lin_tre',460,1000,1.55,bieu='sung',liec=8),sau=lambda t,a,b:mau('lua',H.dinh_(1140,250,1.0)+H.mat_o(t,1500,400,.46,**matf())),ky=True,c0=c_(1.05,960,560),c1=c_(1.14,1000,540))),
     ('Đinh trống là',VE('vach',lambda t,u: H.dinh_(960,430,3.4),loc='lua',c0=c_(1.0),c1=c_(1.4,960,450))),
     ('Treo sang đó',VE('vach',lambda t,u: H.dinh_(620,300,2.0)+H.mat_o(t,1250,600,.95,**matf(mat=.8*em((u-.9)/.6),liec=-1.0)),loc='lua',c0=c_(1.0),c1=c_(1.25,1200,540))),
     ('Ba mươi năm',VE('vach',lambda t,u: H.dinh_(900,420,2.6)+''.join(ln(f'M900,420 L{900+math.cos(i*.9)*330:.0f},{420+math.sin(i*.9)*250:.0f}',c='#C8C0B0',w=3,e='opacity=".45"') for i in range(7))+''.join(f'<circle cx="900" cy="420" r="{r}" fill="none" stroke="#C8C0B0" stroke-width="2" opacity=".35"/>' for r in(90,170,250))+H.tay(1500-240*em(u/1.3)+200*em((u-2.0)/1.0),760-130*em(u/1.3)+110*em((u-2.0)/1.0),1.05,-56,da='#D9A77E',ao='#2B2733',nam=.35),loc='lanh',c0=c_(1.0),c1=c_(1.14,960,500))),
     ('không dám nhổ',VE('vach',lambda t,u: H.dinh_(900,420,2.6)+H.tay(1180-90*em(u/1.0)+160*em((u-1.5)/.8),620-70*em(u/1.0)+90*em((u-1.5)/.8),1.3,-50,da='#D9A77E',ao='#2B2733',nam=.15),loc='lanh',c0=c_(1.4,940,480),c1=c_(1.6,940,460),rung=.3)),
     ('Mặt đi theo',VE('nen_chieu',lambda t,u: H.dao_sac(960,520,1.15,mo=.9,cu=1)+H.tay(1420,930-120*abs(math.sin(u*5.5)),1.05,-36,da='#D9A77E',ao='#2B2733',nam=.55),loc='lua',c0=c_(1.0),c1=c_(1.14,1100,620))),
     ('Đặt được tên',VE('ban_ngay',lambda t,u: H.ga(960,760,2.4,gay=abs(math.sin(u*3.2)) if u>.5 else 0),loc='dem',c0=c_(1.0),c1=c_(1.2,960,600))),
     ('mặt con phải về',CM('thay','buon',bg='nha_thay_mo',liec=-4,c0=(1.3,960,500),c1=(1.5,960,480))),
    ]
# ================= ĐOẠN 20 =================
def d20():
    def lua_(t,a,b): return mau('lua',H.lua_to(t,1500,1060,1.0))
    def um(t,u):   # bóng mặt nạ lơ lửng trên bóng người ngủ (không chạm)
        y=300+110*em(u/1.8)
        return el(960,620,820,470,'#D88A3A',0,'opacity=".6" filter="url(#r_mo30)"')+quang_(t,1560,900,620,520,.6)+p('M260,920 C330,800 470,760 560,800 C700,720 1150,740 1650,900 L1650,980 H260Z','#050302',0)+el(440,830,120,100,'#050302',0)+f'<g transform="translate(470,{y}) scale(.62) rotate(-70)" opacity=".94"><path d="{H.MAT_D}" fill="#050302"/>'+''.join(el(x,-48,42,26,'#E8742A',0,f'opacity="{.7*em(u/1.0):.2f}"') for x in(-70,70))+'</g>'+den_dan(u,2.0,.8)
    def khoang(t,u):
        x=210*math.sin(u*6); y=62*math.cos(u*6)
        return H.chau(960,720,1.6,nuoc='#2A3844',m=H.gon_(t,x*.6,y*.5,300,4,o=.8),duc=em((u-.3)/1.8))+H.tay(960+x,520+y,1.1,172,da='#D9A77E',ao='#2B2733',nam=.1)
    def bong_nuoc(t,u):
        m=f'<g transform="translate({5*math.sin(t*2)},20) scale(1.0,.82)" opacity="{.96}">{ron.mat_nguoi("thay_that",bieu="buon",chop=0)}<path d="M30,-58 l24,44" stroke="#DCAE86" stroke-width="15" fill="none"/><path d="M33,-52 l18,32" stroke="#A0302A" stroke-width="5" fill="none"/></g>'+el(0,20,330,170,'#3A6A8A',0,'opacity=".2"')
        return H.chau(960,640,1.6,nuoc='#2A3844',m=m+H.gon_(t,0,0,340,3,o=.3+.4*em(u/1.5)),duc=.92*em((u-1.3)/1.3))
    CAU[20]=[
     ('Thầy ngập ngừng',CM('thay','buon',bg='nha_thay_mo',liec=11,c0=(1.05,960,540),c1=(1.18,940,520))),
     ('Còn cách nào',CM('phu','so',vai='PHU',bg='nha_thay_mo',liec=-8,c0=(1.15,960,520),c1=(1.3,960,500))),
     ('Có Úp nó',CANH('nha_thay_mo',P('thay',1050,1000,1.7,dang='quy',bieu='nham',vai='THAY',liec=10,nghieng=8),sau=lua_,c0=c_(1.25,1200,740),c1=c_(1.45,1220,740))),
     ('Nó sẽ cho',VE('nha_thay_mo',um,loc='lua',c0=c_(1.0),c1=c_(1.12,760,620))),
     ('Sao thầy biết',CM('thay','buon',bg='nha_thay_mo',liec=8,sau=lambda t,a,b:quang_(t,1250,620,330,330,.28+.14*math.sin(t*9)),c0=(1.5,1040,550),c1=(2.3,1090,565))),
     ('Thầy không đáp',CANH('san_dem',P('thay',980,1030,1.8,lung=True),sau=lambda t,a,b:mau('dem',H.chau(1420,980,.5,nuoc='#24384A')),c0=c_(1.05,980,640),c1=c_(1.2,1050,680))),
     ('Thầy ra khoắng',VE('san_dem',khoang,loc='lua',c0=c_(1.0),c1=c_(1.12,960,640))),
     ('Lưng thầy còng',CANH('san_dem',lambda t,a,b:P('thay',900,1030+40*em((t-a)/1.4),1.8,lung=True),sau=lambda t,a,b:mau('dem',H.gui_cui(900,990+50*em((t-a)/1.4),1.35)),c0=c_(1.05,930,660),c1=c_(1.2,920,720))),
     ('Trước khi nước',VE('san_dem',bong_nuoc,loc='lua',c0=c_(1.1,960,620),c1=c_(1.45,1000,600))),
     ('một cái lông mày',VE('san_dem',lambda t,u: bong_nuoc(t,u*.35),loc='lua',c0=c_(2.4,1030,590),c1=c_(2.9,1040,585))),
    ]
# ================= ĐOẠN 21 =================
def d21():
    ba_nguoi=lambda t,a,b:[P('thayca',960,900+36*(t-a),1.35+.07*(t-a),bieu='buon',tp=(-30,-60)),]
    def lam_le(t,a,b):
        return mau('lua',H.coi_banh(t,420,900,.8))
    def den3(chay=(1,1,1)):
        return lambda t,u: H.den_bat(t,560,880,1.7,pha=1,chay=chay[0])+H.den_bat(t,960,930,2.0,pha=2,chay=chay[1])+H.den_bat(t,1360,880,1.7,pha=3,chay=chay[2])
    def thu(t,u):
        c=[1.0 if u>.25 else 0, 1.0 if u>1.0 else 0, 1.0 if u>1.75 else 0]
        if u>2.6: c=[0,0,0]
        x=560+400*min(2,int(u/.75))
        return den3(c)(t,u)+(H.tay(x+200,640,1.0,-60,da='#C99672',ao='#17131C',nam=.6)+H.duoc(t,x,600,.22) if u<2.3 else '')
    def chieu(t,u): return p('M540,620 H1380 L1500,960 H420Z','#B8945A',9)+''.join(ln(f'M{560-i*12},{650+i*44} H{1360+i*12}',c='#8A6A38',w=6) for i in range(7))+el(960,790,200,90,'#000',0,f'opacity="{.35+.2*math.sin(t*4):.2f}" filter="url(#r_mo9)"')
    CAU[21]=[
     ('Thầy sai người',CANH('duong_ngay',lambda t,a,b:P('nam1',640,920+30*(t-a),1.2+.06*(t-a),bieu='buon'),lambda t,a,b:P('nam2',1320,920+30*(t-a),1.2+.06*(t-a),bieu='buon'),lambda t,a,b:P('thayca',960,940+34*(t-a),1.4+.07*(t-a),bieu='buon',tp=(-30,-60)),sau=lambda t,a,b:mau('ngay',H.gay(1090,990+40*(t-a),1.0,8)),c0=c_(1.05,960,620),c1=c_(1.2,960,660))),
     ('mời thầy cả',CM('thayca','buon',bg='duong_ngay',c0=(1.05,960,540),c1=(1.16,960,520))),
     ('Lại nó à',CM('thayca','buon',vai='THAYCA',bg='nha_thay',liec=-7,c0=(1.1,960,520),c1=(1.26,960,500))),
     ('Ta tưởng nó',CM('phu','buon',bg='nha_thay_mo',liec=8,c0=(1.3,960,540),c1=(1.55,960,540))),
     ('Thầy cả cũng',CANH('nha_thay',P('thayca',620,1000,1.7,bieu='buon',liec=10,tt=(20,0)),P('thay',1320,1000,1.7,bieu='nham',liec=-6),sau=lambda t,a,b:mau('lua',H.gay(880,1040+60*em((t-a)/1.0),.9,-70*em((t-a-.4)/.6))),c0=c_(1.2,960,620),c1=c_(1.32,960,600))),
     ('Ông nhìn thầy',CM('thayca','nham',bg='nha_thay_mo',liec=10,c0=(1.3,960,500),c1=(1.5,960,490))),
     ('Bình thường người',CANH('san_ngay',P('nam1',700,1000,1.5,tp=(-120,-30),tt=(60,30)),P('nu1',1300,1000,1.45,dang='quy',bieu='cuoi',tp=(-70,-30),liec=-8),P('nu2',1640,1000,1.4,bieu='buon'),sau=lam_le,c0=c_(1.05,960,680),c1=c_(1.14,900,700))),
     ('Nhà thầy tôi',CANH('le',P('nam1',520,1000,1.5,tt=(160,0),tp=(-160,0)),P('nam2',1420,1000,1.5,tt=(160,0),tp=(-160,0)),c0=c_(1.0,960,540),c1=c_(1.2,960,400))),
     ('Ba cây đèn',VE('le_mo',den3(),loc='lua',c0=c_(1.0),c1=c_(1.15,960,660))),
     ('Ông thắp thử',VE('le_mo',thu,loc='',c0=c_(1.05),c1=c_(1.14,960,640))),
     ('Mặt ở đâu',CANH('le',P('thayca',560,1000,1.75,bieu='buon',vai='THAYCA',tp=(-60,-10),liec=8),c0=c_(1.15,760,640),c1=c_(1.25,820,660))),
     ('Giữa lễ phải',VE('le',chieu,loc='lua',c0=c_(1.0,960,700),c1=c_(1.4,960,780))),
     ('Trước lễ phải',CM('thayca','gian',vai='THAYCA',bg='nha_thay_mo',c0=(1.1,960,520),c1=(1.22,960,500))),
     ('Không hát',CANH('le',P('thayca',960,1000,1.6,bieu='buon',tp=(-120,-10)),P('thay',460,1000,1.55,bieu='nham',nghieng=8),P('phu',1450,1000,1.55,dang='quy',bieu='nham'),c0=c_(1.1,960,640),c1=c_(1.2,960,660))),
     ('Tôi nhớ câu',CM('phu_sach','gian',bg='nha_dao_mo',ky=True,run=3,liec=8,c0=(1.15,960,520),c1=(1.4,960,500))),
     ('Con nói sai',CANH('nha_thay',P('thay',1220,1000,1.75,bieu='khoc',liec=-9,tt=(30,20),tp=(-10,0)),lambda t,a,b:P('phu',800,1010,1.6,dang='quy',bieu='khoc',vai='PHU',nghieng=20+30*em((t-a)/1.2),tt=(-30,-40),tp=(30,40)),c0=c_(1.2,1000,700),c1=c_(1.4,1000,760))),
     ('Đó là câu cuối',CM('phu','khoc',bg='nha_thay_mo',c0=(1.6,960,660),c1=(2.0,960,690))),
     ('Sau đó miệng',VE('vach',lambda t,u: H.mat_o(t,960,520,1.45,**matf(mo=max(0,.35-.3*em(u/1.3)),mat=.5*(1-em((u-1.0)/.8)))),loc='lanh',c0=c_(1.7,960,660),c1=c_(2.0,960,670))),
     ('Thầy cởi áo',CANH('nha_thay',P('thay',1180,1000,1.75,bieu='buon',tt=(96,20),tp=(40,10),liec=-9),lambda t,a,b:P('phu' if t-a<1.2 else 'phu_ao',820,1000,1.6,dang='quy',bieu='buon',liec=8),sau=lambda t,a,b:mau('lua',H.G(1180-340*em((t-a-.3)/.9),640+60*em((t-a-.3)/.9),1.0,p('M-130,-60 Q0,-110 130,-60 L170,150 Q0,190 -170,150Z','#2B2630',9)+ln('M-60,-76 L0,20 L60,-76',c='#15131A',w=18))) if t-a<1.2 else '',c0=c_(1.2,960,660),c1=c_(1.34,940,660))),
     ('Áo còn ấm',CM('phu_ao','nham',bg='nha_thay_mo',sau=lambda t,a,b:H.khoi_huong(t,720,1080,.8,.3,2)+H.khoi_huong(t+3,1220,1080,.8,.3,2),c0=(1.0,960,540),c1=(1.14,960,560))),
    ]
# ================= ĐOẠN 22 =================
def d22():
    MX_,MY_=1300,380
    def me_ngu(t,x=640,y=880,s=1.25): return mau('lua',nguoi_nam(t,'me_dem',x,y,s,bieu='nham',ao='#2A1E28'))
    def phong(t,a,b,m,**k):
        return mau('lua',H.mat_o(t,MX_,MY_,.56,**matf(toc=.55,da=1.0,**m(t-a))))+me_ngu(t)
    def canh_mat(c0,c1,**k):
        def ve(t,u):
            kk={a_:(v(u) if callable(v) else v) for a_,v in k.items()}
            if kk.get('mo')=='noi': kk['mo']=min(1,1.6*am('MAT',t))
            return quang_(t,420,900,520,420,.2)+H.mat_o(t,960,520,1.45,**matf(toc=.55,da=1.0,**kk))
        return VE('vach',ve,c0,c1,loc='lua')
    def giu(hx,hy_of):
        def ve(t,a,b):
            u=t-a; y=hy_of(u); r=3*math.sin(t*27)
            return me_ngu(t,560,900,1.35)+mau('lua',H.mat_o(t,hx+r,y,.6,**matf(toc=.3,da=1.0,day=False,mat=.6)))+mau('dem',H.tay(hx-165+r,y+220,.95,30,nam=.6,go=.01)+H.tay(hx+165+r,y+220,.95,-30,nam=.6,go=.01,flip=True))
        return ve
    def ngan(t,u):
        return H.mat_trong(960,520,1.5)+H.mo_hoi_tho(t,960,720,1.5,.85)+H.mo_hoi_tho(t+.7,940,640,1.1,.6)+quang_(t,400,900,500,420,.2)
    def om(ve_mat,l=760,r=1160,y=1060):
        return lambda t,a,b: mau('lua',ve_mat(t,t-a))+mau('dem',H.tay(l,y,1.1,62,nam=.55,go=.01)+H.tay(r,y,1.1,-62,nam=.55,go=.01,flip=True))
    CAU[22]=[
     ('Lễ cần cái mặt',CANH('cua_dem',lambda t,a,b:P('phu_ao',320+300*em((t-a)/1.8),1070,1.9,bieu='buon',liec=10,nghieng=14),c0=c_(1.05,900,600),c1=c_(1.2,820,620))),
     ('Cái then ấy',VE('nen_chieu',lambda t,u: H.then_cua(960,540,1.35,u=1-em((u-.5)/1.0))+H.G(300+320*em((u-.3)/1.0),556,1.0,p('M-220,-14 H200 L260,0 L200,14 H-220Z','#A8B060',6))+H.tay(140+320*em((u-.3)/1.0),600,.95,78,da='#8A5A34',ao='#231812',nam=.75,go=1.0),loc='dem',c0=c_(1.0),c1=c_(1.12,960,540))),
     ('Nó đang chờ',CANH('nha_dao',sau=lambda t,a,b:phong(t,a,b,lambda u:dict(mat=.2+.6*em(u/1.2),liec=-.5)),c0=c_(1.0,960,560),c1=c_(1.25,1100,500))),
     ('Nó ngáp một',canh_mat(c_(1.0),c_(1.15,960,620),mo=lambda u:math.sin(math.pi*min(1,max(0,u-.2)/1.9))*1.25,nham=lambda u:.85 if .5<u<1.8 else 0,mat=.6)),
     ('Lấy ta đi',canh_mat(c_(1.2,960,520),c_(1.5,960,540),mo='noi',mat=1,cuoi=lambda u:.2+.8*em(u/1.2))),
     ('Úp lên bà',canh_mat(c_(2.1,960,600),c_(2.5,960,610),mat=1,cuoi=1.0,mo=lambda u:.15*abs(math.sin(u*9)))),
     ('Nó liếc xuống',canh_mat(c_(2.2,960,455),c_(2.6,960,455),mat=1,liec=lambda u:-em((u-.2)/.5))),
     ('Bà ấy già',CANH('nha_dao',sau=lambda t,a,b:phong(t,a,b,lambda u:dict(mat=1,liec=-1,cuoi=.8,mo=.1*abs(math.sin(u*8)))),c0=c_(1.7,640,860),c1=c_(1.95,620,860))),
     ('Con sẽ có mặt',canh_mat(c_(1.0),c_(1.3,960,500),mat=1,cuoi=lambda u:.8+.9*em(u/2.0),mo=lambda u:.2*abs(math.sin(u*8)),liec=0)),
     ('Tôi cầm nó',CANH('nha_dao',sau=giu(560,lambda u:420+40*em(u/2.0)),c0=c_(1.25,620,660),c1=c_(1.4,600,680))),
     ('Gỗ ấm và nặng',CANH('nha_dao',sau=giu(560,lambda u:460+90*em(u/1.6)),c0=c_(1.9,580,640),c1=c_(2.1,580,700))),
     ('Phú Đắp chăn',CANH('nha_dao',sau=lambda t,a,b:mau('lua',nguoi_nam(t,'me_dem',760,720,2.4,bieu='nham',vai='ME',ao='#2A1E28')),c0=c_(1.1,900,700),c1=c_(1.25,860,700))),
     ('Mẹ nói mơ',CANH('nha_dao',sau=lambda t,a,b:mau('lua',nguoi_nam(t,'me_dem',600+14*math.sin((t-a)*2),900,1.35,bieu='buon',ao='#2A1E28'))+mau('lua',H.mat_o(t,620,520,.6,**matf(toc=.3,da=1.0,day=False,mat=.8,liec=-.6)))+mau('dem',H.tay(455,740,.95,30,nam=.6,go=.01)+H.tay(785,740,.95,-30,nam=.6,go=.01,flip=True)),c0=c_(1.3,700,700),c1=c_(1.4,700,690))),
     ('Hơi thở của',VE('toi',ngan,loc='',c0=c_(1.0),c1=c_(1.16,960,620))),
     ('Tôi ôm nó',CANH('cua_dem',lambda t,a,b:P('phu_ao',960,1340+40*(t-a),3.0-.12*(t-a),bieu='so'),sau=om(lambda t,u:H.mat_o(t,960,850,.85,**matf(toc=.3,da=1.0,day=False,mat=.7))),c0=c_(1.0),c1=c_(1.08,960,560))),
     ('Trong lòng tôi',CANH('toi',sau=om(lambda t,u:H.mat_o(t,960+6*math.sin(t*43),520,1.25,**matf(toc=.4,da=.7,day=False,mat=1,cuoi=-.7,mo=.14+.14*abs(math.sin(u*13)),liec=.6*math.sin(u*3))),640,1280,880),loc='lua',c0=c_(1.0),c1=c_(1.14,960,600),rung=.4)),
     ('giận dữ',VE('toi',lambda t,u: H.mat_o(t,960+9*math.sin(t*47),520,1.45,**matf(toc=.4,da=.4,day=False,mat=1,cuoi=-.8,mo=.3+.2*abs(math.sin(u*15)))),loc='lua',c0=c_(1.9,960,640),c1=c_(2.3,960,650),rung=.7)),
    ]
# ================= ĐOẠN 23 =================
def d23():
    def mo_nap(t,u):
        v=em(u/.8); g=H.ruong_mo(t,mo=0,den=.62)
        return g+(f'<g transform="translate(0,{-1100*v:.0f})">'+p('M150,90 H1770 L1860,1070 H60Z','#4A2E1A',12)+p('M760,900 h400 v110 h-400Z','#8A7240',8)+'</g>' if v<1 else '')
    def hang(t,u,mo=0.0):
        return p('M-20,-20 H1940 V1100 H-20Z','#0E0804',0)+''.join(H.rang_mat_nho(300+i*440+(-60*u),560+(i%2)*50,2.0,i+2,mo=mo) for i in range(5))
    def lat(t,u):
        n=min(1,max(0,u-.4)/1.4)
        return H.khac_vach(960,540,1.6,30,n)+H.tay(420,1000,1.0,48,da='#D9A77E',ao='#2B2733',nam=.5)
    def mon(t,u,c=1.0): return p('M-20,-20 H1940 V1100 H-20Z','#0E0804',0)+H.mat_mon(960,540,1.45*c)+H.tay(1500-220*em(u/1.4),900-260*em(u/1.4)+20*math.sin(u*3),1.0,-50,da='#D9A77E',ao='#2B2733',nam=.2)
    def sap(t,u):
        v=em((u-.15)/.18); r=rung_lac(u,.33,18)
        return H.ruong_dong(t,960,760+r,1.5)+(H.G(960,760-285-320*(1-v),1.5,p('M-384,-60 H384 L364,18 H-364Z','#5A3A22',11)) if v<1 else '')+H.tay(960,760-340-320*(1-v)+r,1.4,172,da='#D9A77E',ao='#2B2733',nam=.15)
    CAU[23]=[
     ('Thầy bảo cất',CANH('nha_thay_ngay',P('phu_ao',760,1000,1.6,dang='quy',bieu='buon',tp=(-40,-20),liec=-9),sau=lambda t,a,b:mau('lua',H.ruong_dong(t,430,900,.62)+H.mat_o(t,720,860,.3,**matf(day=False))),c0=c_(1.5,560,780),c1=c_(1.75,520,800))),
     ('dưới bàn thờ',VE('nha_thay_ngay',lambda t,u: H.ruong_dong(t,960,860,1.5),loc='lua',c0=c_(1.0),c1=c_(1.18,960,760))),
     ('Tôi mở nắp',VE('toi',mo_nap,loc='',c0=c_(1.0),c1=c_(1.05,960,560))),
     ('Trong rương toàn',VE('toi',lambda t,u: H.ruong_mo(t,mo=0,den=.5),loc='',c0=c_(1.6,640,500),c1=c_(1.6,1280,620))),
     ('Hàng chục cái',VE('toi',lambda t,u: H.ruong_mo(t,mo=0,den=.45),loc='',c0=c_(1.25,960,600),c1=c_(1.0))),
     ('Đèn vừa soi',VE('toi',lambda t,u: H.ruong_mo(t,mo=0,den=.75*(1-em((u-.2)/.5))+.1)+H.den_bat(t,1700-260*em(u/.9),300,.9),loc='',c0=c_(1.0),c1=c_(1.08,960,560))),
     ('tất cả cùng mở',VE('toi',lambda t,u: H.ruong_mo(t,mo=em((u-.08)/.22),den=.35),loc='',c0=c_(1.08,960,560),c1=c_(1.5,960,520),rung=.5)),
     ('Cái nào cũng đẽo',VE('toi',lambda t,u: hang(t,u,.8),loc='lua',c0=c_(1.0),c1=c_(1.12,960,560))),
     ('một chàng trai',VE('toi',lambda t,u: p('M-20,-20 H1940 V1100 H-20Z','#0E0804',0)+H.rang_mat_nho(960,540,4.0,8,mo=.9),loc='lua',c0=c_(1.0),c1=c_(1.16,960,520))),
     ('Cái nào lông mày',VE('toi',lambda t,u: hang(t,u*2.2,.6),loc='lua',c0=c_(2.1,720,470),c1=c_(2.1,1250,470))),
     ('Đằng sau mỗi',VE('toi',lat,loc='lua',c0=c_(1.0),c1=c_(1.2,960,520))),
     ('Ba mươi cái',VE('toi',lambda t,u: H.khac_vach(960,540,1.6,30,1.0),loc='lua',c0=c_(1.7,960,520),c1=c_(2.0,960,540))),
     ('Cái dưới đáy',VE('toi',mon,loc='lua',c0=c_(1.0),c1=c_(1.14,960,520))),
     ('Chỉ còn chỗ',VE('toi',lambda t,u: mon(t,u+2),loc='lua',c0=c_(2.2,1080,420),c1=c_(2.8,1070,400))),
     ('Ta khắc để',VE('nha_thay_mo',sap,loc='lua',c0=c_(1.0),c1=c_(1.14,960,660),rung=.3)),
     ('khỏi quên',CM('thay','khoc',vai='THAY',bg='nha_thay_mo',c0=(1.2,960,520),c1=(1.35,960,505))),
     ('Năm nào ta',CANH('nha_thay_mo',P('thay',960,1000,2.0,dang='quy',bieu='khoc',vai='THAY',tt=(-40,-110),tp=(40,110),nghieng=8),sau=lambda t,a,b:mau('lua',H.ruong_dong(t,1500,940,.6)+H.mat_o(t,985,800,.42,**matf(day=False))),c0=c_(1.2,960,700),c1=c_(1.45,970,740))),
    ]
# ================= ĐOẠN 24 =================
def d24():
    def lan(t,u):
        v=em(u/1.2); x=200+760*v
        return p('M-20,700 H1940 V1100 H-20Z','#4A3420',0)+H.giay_vai(1420,880,1.1)+H.G(x,820,.6,H.mat_go(t,**matf(day=False)),-200*(1-v))
    def so(t,u,dau=(1100,760),cuoi=(1140,620)):
        v=em(u/1.3)
        return H.mat_o(t,960,540,1.35,**matf(day=False))+H.tay(dau[0]+(cuoi[0]-dau[0])*v+90,dau[1]+(cuoi[1]-dau[1])*v+250,1.0,-36,da='#C99E7E',ao='#1D2236',nam=.2)
    om=CANH('san_le',P('bamay',960,1000,2.1,dang='quy',bieu='khoc',vai='BAMAY',tt=(-36,-110),tp=(36,110),run=2),sau=lambda t,a,b:mau('lua',H.mat_o(t,985,800,.5,**matf(day=False))),c0=c_(1.15,960,720),c1=c_(1.3,960,720))
    CAU[24]=[
     ('Cả bản kéo',dam_dong(c0=c_(1.0,960,560),c1=c_(1.12,960,640))),
     ('Bà Mẩy cũng',CANH('san_le',lambda t,a,b:P('bamay',560+200*em((t-a)/1.8),1000,1.7,bieu='nham',tp=(-40,-40),liec=8),P('nu1',400,990,1.4,bieu='buon'),sau=lambda t,a,b:mau('lua',H.gay(690+200*em((t-a)/1.8),1000,.85,-4)),c0=c_(1.2,760,700),c1=c_(1.32,820,700))),
     ('Người ta đứng',dam_dong(c0=c_(1.6,600,760),c1=c_(1.6,1320,760))),
     ('ai cũng muốn',CM('phu_ao','buon',bg='san_le',sau=lambda t,a,b:mau('lua',H.duoc(t,330,820,1.1)+H.duoc(t+1,1600,820,1.1)),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('Một cái mặt lăn',VE('san_le',lan,loc='lua',c0=c_(1.0,900,700),c1=c_(1.25,960,800))),
     ('Bà nhặt lên',VE('toi',lambda t,u: so(t,u,(960,640),(940,520)),loc='lua',c0=c_(1.0),c1=c_(1.14,960,520))),
     ('lần gò má',VE('toi',lambda t,u: so(t,u,(960,540),(1090,660)),loc='lua',c0=c_(1.5,1040,580),c1=c_(1.65,1060,600))),
     ('rồi dừng ở',VE('toi',lambda t,u: so(t,u,(1080,640),(1100,415)),loc='lua',c0=c_(1.9,1060,470),c1=c_(2.5,1060,430))),
     ('Thằng Phùng nhà',om),
     ('Ai đẽo mặt',CM('bamay','khoc',vai='BAMAY',bg='san_le',run=3,c0=(1.15,960,520),c1=(1.45,960,500))),
     ('Cả sân quay',dam_dong(quay=True,c0=c_(1.05,960,620),c1=c_(1.25,960,720))),
     ('Anh Lìn Sao',CANH('san_le',P('lang',600,1000,1.75,bieu='sung',vai='LANG',tp=(-92,0),liec=9),P('thay',1340,1000,1.7,bieu='sung',liec=-9),c0=c_(1.2,960,660),c1=c_(1.32,1050,650))),
     ('Thầy há miệng',CM('thay','sung',bg='san_le',loc='lanh',liec=-5,run=2,c0=(1.3,960,540),c1=(1.6,960,560))),
     ('Thầy nghẹn',CM('thay','nham',bg='san_le',rot=10,sau=lambda t,a,b:mau('lua',H.tay(1120,1150-200*em((t-a)/.3),.95,-30,da='#D9A77E',ao='#2B2733',nam=.75)),c0=(1.05,960,540),c1=(1.15,960,540),run=0)),
     ('Bà Mẩy ngẩng',CM('bamay','hon',bg='san_le',liec=10,rot=-6,c0=(1.0,900,560),c1=(1.3,960,500))),
     ('hướng đúng về',CANH('san_le',P('bamay',560,1000,1.75,bieu='hon',liec=10,nghieng=10),P('thay',1360,1000,1.75,bieu='so',liec=-10),c0=c_(1.2,900,660),c1=c_(1.35,1100,640))),
    ]
# ================= ĐOẠN 25 =================
def d25():
    def hai(t,a,b):
        u=t-a
        return [P('lin_tre',560+70*u,1000,1.65,bieu='cuoi',liec=9),P('phung_tre',1200+70*u,1000,1.65,bieu='cuoi',liec=-9)]
    cui_=lambda t,a,b: mau('am',H.gui_cui(520+70*(t-a),720,.8)+H.gui_cui(1250+70*(t-a),720,.8))
    def tuong(c0,c1,*ds,**kw): return CANH('nha_thay',*ds,ky=True,c0=c0,c1=c1,**kw)
    mat_tr=lambda t,a,b: mau('am',H.mat_o(t,1140,400,.46,**matf()))
    def nuoc_(t,u): return H.chau(960,640,1.6,nuoc='#2A3844',m=H.gon_(t,0,0,340,3,o=.5*(1-em(u/1.4)))+f'<g transform="translate(0,10) scale(.66,.56)" opacity="{.92*em(u/1.0)}">{H.mat_go(t,**matf(day=False))}</g>')
    def tuot(t,a,b):
        u=t-a; v=em((u-.3)/.6)
        return mat_bet(960,590)*1 + mau('lua',H.mat_o(t,975+560*v,590+60*v,1.08,**matf(day=False))+H.tay(620+560*v,1150,1.0,34,nam=.6)+H.tay(1340+560*v,1150,1.0,-34,nam=.6,flip=True))
    CAU[25]=[
     ('Thầy kể',CANH('duong_ngay',lambda t,a,b:hai(t,a,b)[0],lambda t,a,b:hai(t,a,b)[1],sau=cui_,ky=True,c0=c_(1.1,900,700),c1=c_(1.2,1050,700))),
     ('Thằng Lìn có',CM('lin_tre','cuoi',bg='duong_ngay',ky=True,liec=8,c0=(1.3,1000,540),c1=(2.2,1090,565))),
     ('Thằng Phùng có',CM('phung_tre','cuoi',bg='duong_ngay',ky=True,liec=-8,c0=(1.3,1000,520),c1=(2.3,1060,490))),
     ('Một đêm hai',tuong(c_(1.1,900,640),c_(1.2,950,640),lambda t,a,b:P('lin_tre',420+160*em((t-a)/1.5),1010,1.6,bieu='so',liec=10,nghieng=14),lambda t,a,b:P('phung_tre',720+180*em((t-a)/1.5),1010,1.6,bieu='cuoi',liec=10,nghieng=14),sau=mat_tr)),
     ('Thằng Phùng gan',tuong(c_(1.4,1100,560),c_(1.6,1120,520),P('phung_tre',820,1000,1.7,bieu='cuoi',tp=(-116,-10),liec=10),sau=mat_tr)),
     ('Nó đeo thử',CM('phung_tre','nham',bg='nha_thay_mo',ky=True,sau=lambda t,a,b:mau('lua',H.mat_o(t,975,1300-710*em((t-a)/1.1),1.08,**matf(day=False))+H.tay(620,1520-520*em((t-a)/1.1),1.0,32,nam=.55)+H.tay(1340,1520-520*em((t-a)/1.1),1.0,-32,nam=.55,flip=True)),c0=(1.0,960,540),c1=(1.14,960,540))),
     ('Rồi nó soi',VE('sau_dem',nuoc_,loc='lua',ky=True,c0=c_(1.05,960,620),c1=c_(1.5,960,650))),
     ('Nó giật được',CM('phung_tre','so',bg='sau_dem',ky=True,run=3,sau=tuot,c0=(1.0,960,540),c1=(1.1,960,540))),
     ('Nhưng mặt nó',CM('phung_tre','thuong',bg='sau_dem',ky=True,sau=lambda t,a,b:mat_bet(960,590,212,208),c0=(1.15,960,560),c1=(1.6,960,580))),
     ('Mẹ nó cầm',CANH('san_dem',P('bamay_tre',560,1000,1.75,bieu='gian',tp=(-92,0),liec=10),lambda t,a,b:P('phung_tre',1250+200*em((t-a)/1.8),1000,1.65,bieu='so',liec=-10,nghieng=-12),sau=lambda t,a,b:mau('lua',H.duoc(t,750,560,.75))+mat_bet(1250+200*em((t-a)/1.8),dau_y(1000,1.65),104,100),ky=True,c0=c_(1.1,960,660),c1=c_(1.2,1050,660),rung=.3)),
     ('Bà không nhận',CM('bamay_tre','gian',bg='san_dem',ky=True,liec=9,run=3,c0=(1.15,960,520),c1=(1.35,960,500))),
     ('Nó ngủ ngoài',CANH('rung_suong',P('phung_tre',960,1000,1.5,dang='quy',bieu='buon',tt=(-30,-70),tp=(30,70),nghieng=12),sau=lambda t,a,b:mat_bet(970,dau_y(1000,1.5,True),94,88)+troisuong(t,880,.4),ky=True,c0=c_(1.15,960,700),c1=c_(1.35,960,740))),
     ('không còn ai gọi',CANH('rung_dem',lambda t,a,b:P('phung_tre',960,1000,1.3,dang='quy',bieu='buon',nghieng=14,opa=1-.4*em((t-a)/2.0)),sau=lambda t,a,b:mat_bet(970,dau_y(1000,1.3,True),82,78,'#8A8AA0')+troisuong(t,860,.45),ky=True,c0=c_(1.5,960,800),c1=c_(1.0,960,560))),
    ]
# ================= ĐOẠN 26 =================
def d26():
    def lin_ngu(t,x=520,y=860,s=1.35): return mau('dem',nguoi_nam(t,'lin_tre',x,y,s,bieu='cuoi' ,ao='#2A2438'))
    def quy_canh(t,a,b):
        u=t-a
        return (mat_bet(940,dau_y(930,1.75,True),96,92,'#9A8890')
                +mau('dem',H.mat_o(t,940,760+6*math.sin(t*2),.44,**matf(day=False,mat=.6*em(u/1.2))))+lin_ngu(t,540,900,1.4))
    def san_tay(t,u):
        return p('M-20,760 H1940 V1100 H-20Z','#2A1E28',0)+H.tay(560,700,1.5,82,da='#EDC39E',ao='#3A3550',nam=.62+.06*math.sin(t*1.3))+H.san_cu(880,660,1.5,1)
    def up(t,u):
        y=200+520*em(u/1.7)
        return (p('M-20,-20 H1940 V1100 H-20Z','#10131F',0)+f'<g transform="translate(960,1010) scale(2.3)">{ron.mat_nguoi("lin_tre",bieu="nham",chop=0)}</g>'
                +el(960,1010,620,330,'#0A1020',0,'opacity=".35"')+H.mat_o(t,960,y,.9,**matf(day=False,mat=.9))+den_dan(u,.9,.8))
    CAU[26]=[
     ('Đêm thứ ba',CANH('nha_dao',P('phung_tre',940,930,1.75,dang='quy',bieu='khoc',tt=(-36,-110),tp=(36,110),liec=-9),sau=quy_canh,ky=True,c0=c_(1.05,880,640),c1=c_(1.22,800,680))),
     ('Thằng Lìn ngủ',CANH('nha_dao',sau=lambda t,a,b:lin_ngu(t,760,760,2.4),ky=True,c0=c_(1.0,900,700),c1=c_(1.3,780,720))),
     ('Chiều hôm ấy',CANH('duong_ngay',P('lin_tre',720,1000,1.75,bieu='cuoi',tp=(-84,-10),liec=9),P('phung_tre',1240,1000,1.75,bieu='cuoi',tt=(84,10),liec=-9),sau=lambda t,a,b:mau('am',H.san_cu(910,500,.45,1)+H.san_cu(1060,505,.45,1)),ky=True,c0=c_(1.25,980,620),c1=c_(1.45,980,590))),
     ('Trong tay nó',VE('nha_dao_mo',san_tay,loc='dem',ky=True,c0=c_(1.0),c1=c_(1.18,860,640))),
     ('Rồi nó úp',VE('toi',up,loc='',c0=c_(1.0),c1=c_(1.14,960,720))),
     ('Sáng ra có',CANH('rung_suong',lambda t,a,b:P('nguoigo',960+50*(t-a),1010-40*(t-a),1.5-.17*(t-a),lung=True,nghieng=5*math.sin(t*4)),sau=lambda t,a,b:troisuong(t,760,.4),c0=c_(1.05,960,620),c1=c_(1.18,1020,600))),
     ('Chẳng ai biết',CANH('rung_suong',lambda t,a,b:P('nguoigo',1160+20*(t-a),780-18*(t-a),.8-.06*(t-a),lung=True,opa=1-.9*em((t-a)/1.6)),sau=lambda t,a,b:troisuong(t,620,.55),c0=c_(1.4,1170,600),c1=c_(1.6,1180,580))),
     ('Còn mẹ thằng',CANH('san_ngay',P('melin',780,1000,1.75,bieu='khoc',tp=(-84,-30),tt=(-70,-30),liec=9),P('lin_tre',1100,1000,1.75,bieu='nham'),ky=True,c0=c_(1.3,940,620),c1=c_(1.45,960,600))),
     ('mừng vì con',CM('lin_tre','sung',bg='san_ngay',liec=-10,sau=lambda t,a,b:mau('som',H.tay(560,1180,1.05,34,da='#D8A982',ao='#2A2438',nam=.55)+H.tay(1380,1180,1.05,-34,da='#D8A982',ao='#2A2438',nam=.55,flip=True)),ky=True,c0=(1.2,960,540),c1=(1.5,1040,560))),
     ('Còn cả bản',CANH('rung_dem',*[P(n,x,1000+(i%2)*30,1.3,bieu='so',tp=(-140,-20),di=(x,x+120)) for i,(n,x) in enumerate((('nam1',240),('lang',600),('nu2',1000),('nam2',1380)))],sau=lambda t,a,b:''.join(mau('lua',H.duoc(t+i,x+120*min(1,(t-a)/max(.1,b-a))+105,570+(i%2)*30,.7)) for i,x in enumerate((240,600,1000,1380))),loc='lua',c0=c_(1.05,900,640),c1=c_(1.15,1050,640))),
     ('Phùng đứng ngay',CM('lin_tre','so',bg='rung_dem',liec=11,sau=lambda t,a,b:mau('lua',H.duoc(t,360,800,1.1)+H.duoc(t+2,1560,800,1.1))+H.vet_duoc(960,700,.5),c0=(1.0,960,540),c1=(1.3,960,520))),
     ('Ta tên là',CM('thay','khoc',vai='THAY',bg='nha_dao_mo',sau=lambda t,a,b:mau('lua',H.tay(720-40*em((t-a)/1.2),1240-190*em((t-a)/1.2),1.2,22,da='#D9A77E',ao='#2B2733',nam=.1)+H.tay(1200+40*em((t-a)/1.2),1240-190*em((t-a)/1.2),1.2,-22,da='#D9A77E',ao='#2B2733',nam=.1,flip=True)),c0=(1.15,960,540),c1=(1.45,960,540))),
    ]
for f in(d18,d19,d20,d21,d22,d23,d24,d25,d26): f()
