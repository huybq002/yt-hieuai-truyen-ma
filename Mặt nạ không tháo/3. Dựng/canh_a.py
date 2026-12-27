"""Đoạn 2–7."""
from goc_tap import *
F_=1.45
# ---- đồ vẽ riêng ----
def khan_che(t,a,b,x=960,y=575,s=2.75):
    return p(f'M{x-290},{y-40} Q{x},{y-100} {x+290},{y-40} L{x+250},{y+260} Q{x},{y+340} {x-250},{y+260}Z','#5A5E78',10)+''.join(ln(f'M{x+a_},{y-50} q{a_*.1},160 {a_*.05},320',c='#3E425A',w=8) for a_ in(-190,-80,60,170))
def non(x,y,s=1.0): return H.G(x,y,s,p('M0,-120 L260,40 Q0,110 -260,40Z','#C8A868',9)+ln('M0,-116 L-150,62 M0,-116 L-50,78 M0,-116 L60,78 M0,-116 L160,60',c='#8A6E3E',w=5))
def banh(x,y,s=1.0): return H.G(x,y,s,p('M-70,0 C-70,-60 70,-60 70,0 C60,34 -60,34 -70,0Z','#E8E2CC',7)+p('M-92,10 Q0,70 92,10 Q60,56 0,60 Q-60,56 -92,10Z','#3E6A34',7))
def muoi(x,y,r,s=1.0): return H.G(x,y,s,ln('M0,0 L150,-190',c='#140D08',w=30)+ln('M0,0 L150,-190',c='#A8844E',w=17)+el(-12,16,64,46,'#B8945A',8),r)

# ================= ĐOẠN 2 =================
def d2():
    thayca_treo=lambda t,a,b:P('thayca',780,930,1.35,tt=(150,20),tp=(-150,-20),dang='dung')
    phu_ho=P('nam1',1150,930,1.35,tt=(160,0),tp=(-160,0))
    mam_tre=[P('onggia',960,990,1.45,dang='quy',bieu='buon',tt=(-20,-40),tp=(20,40),liec=-6),P('tre1',600,1000,1.45,dang='quy',bieu='cuoi',liec=7,tp=(-70,-30)),P('tre2',1330,1000,1.45,dang='quy',bieu='cuoi',liec=-7,tt=(60,40))]
    def viet(t,u):
        n=min(1,.05+u/3.2); bx=1260-300*n+40*math.sin(u*9); by=560+90*math.sin(u*4)
        return H.giay_chu(900,560,1.25,n=n)+H.but_long(bx,by,1.0)+H.tay(bx+150,by-20,.95,-140,da='#C99672',ao='#17131C',nam=.7)
    ban_tho_ma=lambda t,u: ban_tho(960,620,1.5)+H.huong(t,960,720,.9)+''.join(H.nguoi_ngoi_mo(t,x,y,s,o=.18+.34*em((u-.4)/1.6),pha=x) for x,y,s in((420,1010,1.4),(700,900,1.1),(1230,900,1.1),(1520,1010,1.4)))
    ma_cua=lambda t,u: H.nguoi_mo(t,520+60*em(u/3),1070,1.45,o=.62)
    CAU[2]=[
     ('Bản tôi ở',CANH('ban_ngay',c0=c_(1.5,700,640),c1=c_(1.15,900,560))),
     ('mây thường nằm',CANH('ban_ngay',c0=c_(1.6,1150,470),c1=c_(1.9,1100,480))),
     ('Cuối đông gác',VE('nha_thay_ngay',lambda t,u: ln('M-20,200 H1940',c='#3A2414',w=50)+''.join(ngo(x,240,2.6,i) for i,x in enumerate((250,620,990,1360,1730))),c0=c_(1.0,800,540),c1=c_(1.18,1100,480))),
     ('Người rảnh tay',CANH('san_ngay',P('nam2',500,1000,F_,di=(380,640),tt=(30,0),tp=(-30,0)),P('nu1',1220,1000,F_,flip=True,di=(1420,1180)),sau=lambda t,a,b:mau('som',H.gui_cui(490+240*(t-a)/max(.1,b-a),790,.8)),c0=c_(1.15,900,700),c1=c_(1.25,900,720))),
     ('Người Dao chúng',CANH('le',thayca_treo,phu_ho,c0=c_(1.05,960,540),c1=(1.2,960,400))),
     ('con trai phải',CANH('le',P('phu_sach',960,1000,1.55,dang='quy',tt=(-30,-110),tp=(30,110),bieu='nham'),sau=lambda t,a,b:H.khoi_huong(t,700,960,.9,.3)+H.khoi_huong(t+2,1220,960,.9,.3),c0=c_(1.15,960,700),c1=c_(1.35,960,720))),
     ('Chưa làm lễ',CANH('nha_dao',*mam_tre,sau=lambda t,a,b:mau('lua',H.mam(t).join(('<g transform="translate(960,1040) scale(.56,.34)">','</g>'))),c0=c_(1.12,960,700),c1=c_(1.2,960,720))),
     ('thì sáu mươi',CM('onggia','buon',liec=-6,c0=(1.05,960,540),c1=(1.22,960,520))),
     ('Không được thắp',VE('nha_thay',lambda t,u: H.huong(t,960,820,1.6)+H.tay(1560-520*em(u/.8)+400*em((u-1.2)/.6),700,1.1,-74,da='#D29C74',ao='#2C3A4A'),loc='lua',c0=c_(1.05),c1=c_(1.18,960,560))),
     ('Việc làng không',CANH('san_ngay',P('lang',640,990,F_,bieu='thuong',liec=8,tp=(-60,-30)),P('nam1',900,990,F_,flip=True,bieu='cuoi'),P('nam2',1450,1000,F_,bieu='buon',liec=-9),c0=c_(1.25,1000,720),c1=c_(1.35,1100,720))),
     ('Làm lễ rồi',VE('nen_chieu',viet,c0=c_(1.05),c1=c_(1.16,960,560))),
     ('Sau này nằm',VE('nha_thay',ban_tho_ma,c0=c_(1.0),c1=c_(1.08,960,520))),
     ('tổ tiên nhận',VE('nha_thay',ban_tho_ma,c0=c_(1.5,960,620),c1=c_(1.75,960,600))),
     ('Không có tên',VE('toi',lambda t,u: quang_(t,960,620,620,380,.3)+H.dao_sac(960,640,1.35,mo=.85,phai=em((u-.2)/1.3),cu=1),c0=c_(1.05),c1=c_(1.2,960,600))),
     ('về tới cửa',VE('cua_dem',ma_cua,c0=c_(1.0),c1=c_(1.08,800,560))),
     ('Người già còn',CANH('ban_dem',sau=lambda t,a,b:''.join(H.nguoi_mo(t,x+22*(t-a)*d,y,s,o=.5,pha=x) for x,y,s,d in((300,990,.8,1),(880,930,.55,-1),(1330,970,.7,-1),(1700,1040,.95,-1))),c0=c_(1.05),c1=c_(1.18,900,700))),
     ('đêm đêm xin',VE('ban_dem',lambda t,u: H.nguoi_mo(t,960,1800-90*em(u/2.6),2.9,o=.82)+H.tay(1500-330*em(u/2.2),950-150*em(u/2.2),1.25,-48,da='#B8C4CC',ao='#5A6474',vien='#5A6474'),c0=c_(1.0),c1=c_(1.12,960,480))),
     ('Đấy là điều',CANH('nha_dao',P('melin',1180,990,1.5,dang='quy',bieu='so',tt=(70,60),tp=(-70,-60),liec=-8),P('tre1',700,1000,1.4,dang='quy',bieu='sung',liec=8,tt=(-30,-120),tp=(30,120)),P('tre2',480,1000,1.35,dang='quy',bieu='so',liec=8),c0=c_(1.15,850,720),c1=c_(1.28,860,720))),
     ('Hồi ấy tôi',CM('phu_sach','cuoi',c0=(1.02,960,540),c1=(1.1,960,540))),
     ('Tôi hai mươi',CANH('le',P('phu_sach',330,1000,1.6,bieu='thuong',liec=9),P('nam2',1010,1000,1.5,dang='quy',bieu='nham',tt=(-30,-110),tp=(30,110)),P('thayca',1330,1000,1.5,tt=(70,40),tp=(-20,10),liec=-8),c0=c_(1.2,560,720),c1=c_(1.08,800,640))),
     ('Bạn cùng lứa',VE('le_mo',lambda t,u: H.den_bat(t,640,860,1.55,pha=1)+H.den_bat(t,960,900,1.8,pha=2,chay=em((u-.5)/.5))+H.den_bat(t,1290,860,1.55,pha=3),c0=c_(1.05,960,620),c1=c_(1.2,960,640))),
     ('Tôi thì chưa',CM('phu_sach','buon',bg='le_mo',liec=7,c0=(1.1,960,520),c1=(1.28,960,500))),
    ]
# ================= ĐOẠN 3 =================
def d3():
    hoc=CANH('nha_thay',P('thay',760,1000,1.6,dang='quy',bieu='thuong',tp=(-60,-60),liec=9),P('phu_sach',1200,1000,1.55,dang='quy',bieu='thuong',tt=(56,56),tp=(-20,30),liec=-9),
        sau=lambda t,a,b:mau('lua',H.sach(960,930,.34)+H.giay_chu(1180,990,.2,n=kep((t-a)/4))),c0=c_(1.2,960,720),c1=c_(1.34,960,730))
    def trong_(t,u):
        d=abs(math.sin(u*7.2))**6
        return H.trong(t,640,780,1.35,d)+H.tay(360,620+90*(1-d),.8,120,da='#D9A77E',ao='#2B2733',nam=.8)+H.chieng(t,1360,620,1.15,abs(math.sin(u*7.2+1.9))**6)+H.tay(1660,820-60*abs(math.sin(u*7.2+1.9)),.8,-60,ao='#232842',nam=.8)
    def viet(t,u):
        n=min(1,.06+u*.42); bx=880+200*abs(math.sin(u*2.6))+20*math.sin(u*9); by=420+180*abs(math.sin(u*3.4))
        return p('M430,150 L1490,135 L1510,930 L410,945Z','#E4D6AC',8)+H.chu_lon(900,540,1.55,n)+H.but_long(bx+120,by,1.15)+H.tay(bx+290,by-20,1.0,-140,ao='#232842',nam=.7)+H.tay(bx+370,by-90,1.05,-128,da='#D9A77E',ao='#2B2733',nam=.45)
    def go_dua(t,u):
        d=0 if u>1.6 else abs(math.sin(u*math.pi*2.2))
        dy=-190*d
        return H.mam(t).join(('<g transform="translate(960,640) scale(1.05,.8)">','</g>'))+H.G(0,dy,1,ln('M470,760 L1130,720',c='#140D08',w=30)+ln('M470,760 L1130,720',c='#C8985A',w=18)+ln('M480,800 L1120,752',c='#140D08',w=30)+ln('M480,800 L1120,752',c='#C8985A',w=18)+H.tay(430,860,1.05,42,ao='#232842',nam=.75))+(H.gon_(t,1130,730,130,2,c='#F4E8C8',cy_=.45) if d<.3 and u<1.6 else '')
    def muoi_(t,u):
        v=em(u/.35); return muoi(1090-30*v,200+170*v,-14*v,1.5)+H.tay(1420-30*v,60+170*v,.9,-126,ao='#1C1F38',nam=.8)
    def chan_(t,u):
        k=em(u/1.8)
        return ''
    ngu=CANH('nha_thay',P('thay',1380,1000,1.55,dang='quy',bieu='cuoi',tt=(72,30),tp=(-10,10),liec=-9),
        sau=lambda t,a,b:mau('lua',nguoi_nam(t,'phu_sach',560,870,1.05,dap=.3+em((t-a-.8)/1.2))),c0=c_(1.2,900,780),c1=c_(1.34,880,800))
    quy=lambda lac:CANH('nha_thay',P('phu_sach',700,1000,1.6,dang='quy',bieu='buon',tt=(-30,-80),tp=(30,80),nghieng=14,liec=8),
        lambda t,a,b:P('thay',1220,1000,1.65,bieu='buon',nghieng=(10*math.sin((t-a)*5) if lac else 0),tt=(10,-6),tp=(-10,6),liec=-9),c0=c_(1.1,960,660),c1=c_(1.22,960,660))
    CAU[3]=[
     ('Tôi theo thầy',hoc),
     ('Tôi học đánh',VE('nha_thay_mo',trong_,c0=c_(1.05),c1=c_(1.14,960,580))),
     ('học thuộc những',CM('phu_sach','sung',bg='nha_thay_mo',sau=lambda t,a,b:mau('lua',H.sach(960,1010,.95)))),
     ('Chữ đầu tiên',VE('nen_chieu',viet,c0=c_(1.05),c1=c_(1.2,1000,520))),
     ('Thầy bảo người',CM('thay','thuong',bg='nha_thay_mo',c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Thầy ít nói',CM('thay','buon',bg='nha_thay_mo',c0=(1.0,960,540),c1=(1.06,960,540))),
     ('Dưới mắt trái',CM('thay','thuong',bg='nha_thay_mo',c0=(1.9,1080,560),c1=(2.4,1090,565))),
     ('khi cười nó',CM('thay','cuoi',bg='nha_thay_mo',c0=(1.7,1070,560),c1=(1.95,1080,540))),
     ('Thầy sang ăn',CANH('nha_dao',P('thay',700,1000,1.55,dang='quy',bieu='thuong',tp=(-70,-70),liec=7),P('phu_sach',1210,1000,1.55,dang='quy',bieu='cuoi',tt=(70,60),liec=-7),sau=lambda t,a,b:mau('lua',H.mam(t).join(('<g transform="translate(955,1040) scale(.5,.3)">','</g>'))),c0=c_(1.15,950,740),c1=c_(1.24,950,750))),
     ('tôi quen tay',VE('nen_chieu',go_dua,c0=c_(1.05,900,600),c1=c_(1.2,840,660))),
     ('Mẹ gõ muôi',CANH('nha_dao',P('me_tre',760,1000,1.7,bieu='gian',tp=(-130,-30),liec=9),P('phu_sach',1110,1010,1.5,dang='quy',bieu='nham',tt=(150,30),tp=(-150,-30),nghieng=14),
        sau=lambda t,a,b:mau('lua',muoi(1010,520,-10+28*em((t-a)/.25)-14*em((t-a-.3)/.3),.8)),c0=c_(1.25,940,660),c1=c_(1.35,940,650),rung=.25)),
     ('Thấy chưa',CM('thay','cuoi',vai='THAY',bg='nha_dao_mo')),
     ('Cha tôi mất',VE('nha_thay',lambda t,u: ban_tho(960,600,1.7)+H.huong(t,960,780,1.0),c0=c_(1.05),c1=c_(1.2,960,520))),
     ('Thầy sửa mái',CANH('san_ngay',P('thay',1060,520,.95,dang='quy',tp=(-84,-20),tt=(30,20),bieu='thuong'),sau=lambda t,a,b:mau('som',H.G(1230,400+22*abs(math.sin(t*5)),1,''.join(ln(f'M{a_},-20 L{a_+50},90',c='#C8A868',w=18) for a_ in range(-100,80,26)))+ln('M640,1010 L780,430 M760,1020 L900,430',c='#140D08',w=30)+ln('M640,1010 L780,430 M760,1020 L900,430',c='#8A5A2A',w=18)+''.join(ln(f'M{668+i*23},{900-i*95} h120',c='#8A5A2A',w=18) for i in range(5))),c0=c_(1.45,940,520),c1=c_(1.6,960,500))),
     ('thầy dạy tôi đeo',VE('nha_thay_mo',lambda t,u: p('M560,-20 H1360 L1420,1100 H500Z','#232842',10)+p('M556,430 H1364 L1370,540 H550Z','#8E2430',9)+H.dao_vo(1180,540,1.25,-14+14*em(u/.9))+ln(f'M556,485 Q900,{500+60*(1-em(u/.9)):.0f} 1180,490',c='#C8985A',w=22)+H.tay(700+260*em(u/1.0),760,.95,56,da='#D9A77E',ao='#2B2733',nam=.7)+H.tay(1420-60*em(u/1.0),820,.95,-58,da='#D9A77E',ao='#2B2733',nam=.7),c0=c_(1.05,960,520),c1=c_(1.16,1040,560))),
     ('thầy đắp chăn',ngu),
     ('Tôi coi thầy',CANH('nha_thay',P('thay',730,1000,1.6,dang='quy',bieu='cuoi',liec=8,tp=(-84,-10)),P('phu_sach',1150,1000,1.5,dang='quy',bieu='cuoi',liec=-8),sau=lambda t,a,b:mau('lua',H.lua_to(t,940,1060,.6)),c0=c_(1.2,940,720),c1=c_(1.3,940,720))),
     ('Nhưng mùa đông',quy(False)),
     ('thầy cũng lắc',quy(True)),
     ('Mẹ tôi mang',CANH('nha_thay',P('me',700,1000,1.65,bieu='cuoi',tp=(-80,-30),tt=(-70,-40),liec=9),P('thay',1250,1000,1.65,bieu='buon',tt=(70,40),liec=-9),sau=lambda t,a,b:mau('lua',banh(960-40*math.sin((t-a)*2),600,.9)),c0=c_(1.25,960,620),c1=c_(1.35,960,620))),
     ('thầy chỉ nhận',VE('nha_thay_mo',lambda t,u: banh(980,620,2.6)+H.tay(620,800,1.15,66,da='#D9A77E',ao='#2B2733',nam=.4)+H.tay(1340+340*em((u-.5)/.7),790,1.15,-66,ao='#1C1F38',nam=.3),c0=c_(1.05),c1=c_(1.15,900,600))),
     ('Chưa được',CM('thay','buon',vai='THAY',bg='nha_thay_mo',liec=-5,c0=(1.08,960,540),c1=(1.18,960,520))),
     ('Ba mùa đông',VE('nha_thay_mo',lambda t,u: H.cot_khac(960,540,1.0,.4+u*1.7)+H.tay(1060+60*math.sin(u*7),360+min(2,u*1.7)*170,.9,-62,ao='#1C1F38',nam=.7)+H.hoa_roi(t,26),c0=c_(1.0),c1=c_(1.14,960,560))),
     ('Ba lần để',CM('phu_sach','buon',bg='nha_thay_mo',c0=(1.2,960,520),c1=(1.35,960,500))),
     ('Đứa kém tôi',CANH('san_ngay',P('nam2',600,1000,1.65,di=(420,1000),bieu='cuoi',liec=8,nghieng=-6),P('phu_sach',1400,1000,1.55,bieu='buon',liec=-9),c0=c_(1.15,960,700),c1=c_(1.25,1000,700))),
     ('Nó gọi tôi',CM('nam2','cuoi',bg='san_ngay',liec=9,rot=-7,c0=(1.0,960,540),c1=(1.14,960,520))),
    ]
# ================= ĐOẠN 4 =================
def d4():
    lung=lambda bg,**kw:CANH(bg,P('thay',980,990,1.35,lung=True),sau=lambda t,a,b:mau(anh_sang(bg),H.chau(960,1010,.55,m=H.gon_(t,0,0,300,2))),**kw)
    def nhin(t,u): return H.chau(960,640,1.55,nuoc='#2A3844',m=H.gon_(t,40,0,330,2,o=.3)+el(0,10,170,130,'#0C1218',0,'opacity=".6" filter="url(#r_mo9)"'))
    def bam(t,u):
        r=2.4*math.sin(u*31)
        return H.chau(960,720,1.8,nuoc='#22303A',m=H.gon_(t,0,-40,330,3))+H.tay(230+r,300,1.45,128,da='#D9A77E',ao='#2B2733',nam=.55)+H.tay(1690-r,300,1.45,-128,da='#D9A77E',ao='#2B2733',nam=.55,flip=True)
    def khoang(t,u):
        x=200*math.sin(u*6.5); y=60*math.cos(u*6.5)
        return H.chau(960,720,1.6,nuoc='#2A3844',m=H.gon_(t,x*.6,y*.5,300,4,o=.8),duc=em((u-.3)/1.8))+H.tay(960+x,520+y,1.1,172,da='#D9A77E',ao='#2B2733',nam=.1)
    khan=lambda t,a,b:khan_che(t,a,b)
    CAU[4]=[
     ('Thầy có một',lung('sau_chieu',c0=c_(1.05,960,620),c1=c_(1.2,960,700))),
     ('Thầy không bao',lung('sau_chieu',c0=c_(1.5,980,740),c1=c_(1.8,980,720))),
     ('Có người tới',CM('thay','sung',bg='sau_chieu',liec=9,sau=lambda t,a,b:mau('chieu',H.G(0,620-620*em((t-a-.6)/.5),1,khan_che(t,a,b)+H.tay(690,900,1.0,24,da='#D9A77E',ao='#2B2733',nam=.6)+H.tay(1230,900,1.0,-24,da='#D9A77E',ao='#2B2733',nam=.6,flip=True))),c0=(1.0,960,540),c1=(1.08,960,540))),
     ('rồi mới quay',CM('thay','sung',bg='sau_chieu',sau=lambda t,a,b:mau('chieu',khan_che(t,a,b)),c0=(1.05,960,540),c1=(1.2,960,480))),
     ('Tối thầy cũng',lung('sau_dem',c0=c_(1.3,960,720),c1=c_(1.45,960,720))),
     ('Có trăng thì',VE('sau_dem',lambda t,u: H.chau(960,900,1.15,m=el(120,0,70,62,'#E8EAD6',0,f'opacity="{.85*(1-em((u-.5)/.9)):.2f}"')+H.gon_(t,120,0,200,2))+non(1560-520*em(u/1.3),470+90*em(u/1.3),1.5)+H.tay(1900-520*em(u/1.3),500,1.0,-108,da='#B08868',ao='#2B2733',nam=.7),c0=c_(1.05,960,640),c1=c_(1.15,1000,700))),
     ('Một lần tôi',CM('phu_sach','so',bg='sau_chieu',liec=8,x=760,sau=lambda t,a,b:cui(330,900,1,.96)+cui(1500,900,1,.96),c0=(1.02,960,540),c1=(1.14,940,540))),
     ('Thầy chẳng rửa',CANH('sau_chieu',P('thay',980,990,1.35,lung=True),sau=lambda t,a,b:mau('chieu',H.chau(960,1010,.55))+cui(160,900,1,.95),c0=c_(1.35,960,720),c1=c_(1.5,960,740))),
     ('Thầy chỉ nhìn',VE('sau_chieu',nhin,c0=c_(1.0,960,600),c1=c_(1.25,990,640))),
     ('lâu đến mức',VE('nen_chieu',lambda t,u: H.bat_com(t,960,640,2.2,com=1,khoi=False)+H.khoi_com(t,960,420,1.8,.7*(1-em((u-.2)/1.4))),loc='',c0=c_(1.05),c1=c_(1.18,960,580))),
     ('Tay thầy bíu',VE('sau_chieu',bam,c0=c_(1.0),c1=c_(1.12,960,520))),
     ('như người đứng',CANH('sau_chieu',P('thay',960,990,1.6,dang='quy',bieu='sung',tt=(-24,30),tp=(24,-30),nghieng=10),sau=lambda t,a,b:mau('chieu',H.chau(960,1030,.6)),c0=c_(1.4,960,740),c1=c_(1.65,960,740))),
     ('Rồi thầy khoắng',VE('sau_chieu',khoang,c0=c_(1.0),c1=c_(1.14,960,640))),
     ('mới đứng dậy',CANH('sau_chieu',lambda t,a,b:P('thay',980,990+60*(1-em((t-a)/1.0)),1.45,dang='dung',bieu='buon'),sau=lambda t,a,b:mau('chieu',H.chau(960,1030,.5,duc=1)),c0=c_(1.25,960,700),c1=c_(1.3,960,660))),
     ('Thầy quay ra',CM('thay','sung',bg='sau_chieu',liec=10,c0=(1.0,960,540),c1=(1.08,960,540))),
     ('mặt tái hẳn',CM('thay','so',bg='sau_chieu',loc='lanh',liec=8,c0=(1.2,960,520),c1=(1.34,960,500))),
     ('Con thấy gì',CM('thay','gian',vai='THAY',bg='sau_chieu',liec=6,c0=(1.3,960,500),c1=(1.45,960,490))),
     ('Con thấy nước',CM('phu_sach','sung',vai='PHU',bg='sau_chieu',liec=-7,sau=lambda t,a,b:cui(300,900,1,.9),c0=(1.02,960,540),c1=(1.08,960,540))),
    ]
# ================= ĐOẠN 5 =================
def d5():
    def vach_mat(c0,c1,cho=False,**k):
        def truoc(t,a,b): return mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False))
        return CANH('nha_thay',truoc=truoc,c0=c0,c1=c1,**k)
    M0=dict(toc=0,ruoi=False)
    def cho_vach(the,sua_,tai_=0.0,x=760,**kw):
        def sau(t,a,b):
            u=t-a
            return mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False,mat=0))+mau('lua',H.cho(t,x,985,1.35,the,sua=sua_(u) if callable(sua_) else sua_,tai=tai_(u) if callable(tai_) else tai_,vay=0))
        return CANH('nha_thay',sau=sau,**kw)
    def nut(t,u):
        R=random.Random(6); s=p('M-20,-20 H1940 V1100 H-20Z','#9A6E48',0)
        for i in range(9):
            x=R.randint(100,1800); y=R.randint(-50,300); d=f'M{x},{y}'
            for k in range(6): x+=R.randint(-120,120); y+=R.randint(80,180); d+=f' L{x},{y}'
            s+=ln(d,c='#3A2414',w=R.randint(7,18))+ln(f'M{x},{y-300} l{R.randint(-240,240)},{R.randint(30,120)}',c='#3A2414',w=6)
        return s+el(1500,100,520,330,'#FFE8B0',0,f'opacity="{.3+.1*math.sin(t*3):.2f}" filter="url(#r_mo30)"')
    def hoi(t,u): return H.mat_o(t,960,520,1.45,mo=.12,**M0)+H.khoi_com(t,960,600,1.6,.75*abs(math.sin(u*1.7)))
    def trao(t,u): return H.mat_o(t,960,620-40*em(u/1.5),.6,toc=0,ruoi=False,day=False)
    CAU[5]=[
     ('Vách sau nhà',vach_mat(c_(1.0),c_(1.5,1140,400))),
     ('Gỗ sẫm như',MAT(toc=0,ruoi=False,c0=(1.0,960,540),c1=(1.12,960,520))),
     ('Hai mắt khoét',MAT(toc=0,ruoi=False,c0=(2.2,960,450),c1=(2.5,960,450))),
     ('Miệng hơi hé',MAT(toc=0,ruoi=False,mo=lambda u:.04+.3*em((u-.2)/1.2),c0=(1.9,960,690),c1=(2.2,960,690))),
     ('Vân gỗ xoáy',MAT(toc=0,ruoi=False,c0=(3.0,800,610),c1=(3.5,810,600))),
     ('như có người',MAT(toc=0,ruoi=False,sau=lambda t,u:H.tay(560+110*em(u/1.6),900-190*em(u/1.6)+14*math.sin(u*3),1.0,42,da='#C99672',ao='#3A3040',nam=.45),c0=(1.8,820,630),c1=(2.0,820,620))),
     ('Nó không phải',vach_mat(c_(1.7,1150,420),c_(1.45,1150,460))),
     ('Mặt nạ làm',VE('nen_chieu',lambda t,u: p('M520,170 L1420,150 L1480,930 L460,950Z','#E8E4DA',9)+H.mat_giay(960,540,1.7),c0=c_(1.05),c1=c_(1.16))),
     ('người vẽ phải',VE('nen_chieu',lambda t,u: H.mat_giay(880,540,2.1)+H.but_long(1140+40*math.sin(u*5),520+30*math.sin(u*9),1.1)+H.tay(1330+40*math.sin(u*5),480+30*math.sin(u*9),1.0,-136,da='#C99672',ao='#3A3040',nam=.7),c0=c_(1.05,980,520),c1=c_(1.2,1050,500))),
     ('Cái mặt gỗ thì',MAT(bg='toi',y=460,s=.8,toc=0,ruoi=False,sau=lambda t,u:H.G(960,1000,1,el(0,0,110,30,'#3A342C',7)+el(0,-6,80,18,'#1A1610',0)+ln('M-40,-10 l-6,-40 M20,-10 l4,-30',c='#5A4A3A',w=7)),loc='lanh',c0=(1.0,960,540),c1=(1.18,960,520))),
     ('Có hôm trời',VE('toi',nut,loc='ngay',c0=c_(1.0),c1=c_(1.15,960,640))),
     ('mà hai hốc',MAT(toc=0,ruoi=False,uot=True,c0=(1.9,960,500),c1=(2.3,960,540))),
     ('Đêm rét miệng',VE('vach',hoi,loc='lanh',c0=c_(1.0),c1=c_(1.25,960,660))),
     ('Mà phía sau',VE('vach',lambda t,u: dinh_nen(1500,250)+H.G(720-60*em(u),540,1,H.mat_go(t,toc=0,ruoi=False).join(('<g transform="scale(.62,1.3)">','</g>')))+quang_(t,1300,540,420,500,.2),c0=c_(1.0),c1=c_(1.14,1100,540))),
     ('Thầy bảo đó',CANH('nha_thay',P('thaycu',700,1000,1.6,bieu='buon',tp=(-84,-20),liec=8),P('lin_tre',1240,1000,1.55,bieu='sung',tt=(84,20),liec=-8),sau=lambda t,a,b:mau('am',H.mat_o(t,975,600,.32,toc=0,ruoi=False,day=False)),ky=True,c0=c_(1.2,960,660),c1=c_(1.4,960,640))),
     ('Đốt thì tội',VE('toi',lambda t,u: H.lua_to(t,1380,1000,1.5)+H.mat_o(t,720+150*em(u/1.0)-150*em((u-1.4)/.8),560,.95,toc=0,ruoi=False,day=False)+H.tay(440+150*em(u/1.0)-150*em((u-1.4)/.8),800,1.0,56,da='#D9A77E',ao='#2B2733',nam=.6),loc='lua',c0=c_(1.0),c1=c_(1.12))),
     ('Cạnh nó có',VE('vach',lambda t,u: H.mat_o(t,420,560,1.0,toc=0,ruoi=False)+H.dinh_(1340,360,2.4),c0=c_(1.0,960,540),c1=c_(1.9,1330,390))),
     ('Đừng động vào',CM('thay','gian',vai='THAY',bg='nha_thay_mo',liec=-8,sau=lambda t,a,b:mau('lua',H.dinh_(1620,260,2.2)+H.tay(1700-200*em((t-a)/.2),640,1.0,-22,da='#D9A77E',ao='#2B2733',nam=.3)),c0=(1.04,960,540),c1=(1.14,1000,520),run=1)),
     ('Con Vện nhà',cho_vach('dung',lambda u:max(0,math.sin(u*9)),c0=c_(1.15,900,720),c1=c_(1.25,920,700))),
     ('ngay chỗ cái',cho_vach('dung',lambda u:max(0,math.sin(u*9)),c0=c_(1.9,1070,520),c1=c_(2.1,1100,480))),
     ('Đang ngủ nó',CANH('nha_thay',sau=lambda t,a,b:mau('lua',H.mat_o(t,1140,400,.46,toc=0,ruoi=False))+mau('lua',H.cho(t,860,985,1.35,'nam' if t-a<.75 else 'dung',sua=max(0,math.sin((t-a)*11))*(.75<t-a<1.6))),c0=c_(1.6,880,800),c1=c_(1.45,890,750))),
     ('Nó sủa xong',cho_vach('ngoi',lambda u:max(0,math.sin(u*9))*(u<.7),tai_=lambda u:em((u-.8)/.4),c0=c_(1.9,850,700),c1=c_(2.2,880,670))),
     ('Nhớ lời ta',CM('thay','buon',vai='THAY',bg='nha_thay_mo',c0=(1.12,960,520),c1=(1.3,960,500))),
     ('Đừng bao giờ',MAT(toc=0,ruoi=False,c0=(1.15,960,520),c1=(1.4,960,500),loc='lanh')),
     ('Đừng để nó',MAT(toc=0,ruoi=False,mat=lambda u:.55*em((u-.5)/.6),liec=0,c0=(2.3,960,455),c1=(2.7,960,455),loc='lanh')),
    ]
def dinh_nen(x,y): return H.dinh_(x,y,1.6)
# ================= ĐOẠN 6 =================
def d6():
    def cua_bat(t,u,com=1,khoi=True): return p('M-20,860 H1940 V1100 H-20Z','#4A3420',9)+ln('M0,900 H1920',c='#2A1A0E',w=8)+H.bat_com(t,960,800,1.35,com=com,khoi=khoi)
    def dat_bat(t,u):
        v=em(u/1.1); return cua_bat(t,u,khoi=v>.9).replace('translate(960.0,800.0)',f'translate(960.0,{560+240*v:.1f})')+H.tay(590,560+240*v,1.0,82,da='#C99E7E',ao='#1D2236',nam=.5)+H.tay(1330+200*em((u-1.6)/.8),560+240*v,1.0,-82,da='#C99E7E',ao='#1D2236',nam=.5,flip=True)
    def giay(t,u): return p('M-20,700 H1940 V1100 H-20Z','#5A4426',9)+H.giay_vai(960,700,2.0)+H.tay(1500-420*em(u/.9)+120*math.sin(u*3),640,1.2,-96,da='#C99E7E',ao='#1D2236',nam=.3)
    bamay_ng=P('bamay',560,1000,1.6,dang='quy',bieu='nham',tp=(-70,-40))
    duoc_nguoi=[P(n,x,1000+(i%2)*30,1.25,bieu='so',tp=(-140,-20),tt=(20,0),di=(x,x+90)) for i,(n,x) in enumerate((('nam1',260),('lang',640),('nu2',1010),('nam2',1400)))]
    def duoc_sau(t,a,b):
        u=(t-a)/max(.1,b-a); return ''.join(mau('lua',H.duoc(t+i,x+90*u+112,560+(i%2)*30,.7)) for i,x in enumerate((260,640,1010,1400)))
    def long_may(t,a,b):
        u=t-a; return mau('lua',H.tay(1450-260*em(u/.8)+40*em((u-1.2)/.9),900-290*em(u/.8),.95,-52,da='#C99E7E',ao='#1D2236',nam=.55))
    CAU[6]=[
     ('Cuối bản có',CANH('san_ngay',P('bamay',850,975,1.45,dang='quy',bieu='nham',tt=(-20,-30),tp=(20,30)),c0=c_(1.0,960,560),c1=c_(1.7,850,800))),
     ('mắt đã mờ',CM('bamay','hon',bg='san_ngay',c0=(1.5,960,520),c1=(1.75,960,515))),
     ('Tết nào bà',VE('cua_dem',dat_bat,loc='lua',c0=c_(1.0),c1=c_(1.14,960,700))),
     ('Đôi giày của',VE('san_ngay',giay,c0=c_(1.0),c1=c_(1.14,960,660))),
     ('mùa nắng nào',CANH('san_ngay',P('bamay',760,990,1.6,dang='quy',bieu='buon',tp=(-76,-30),tt=(-60,-20),nghieng=8),sau=lambda t,a,b:mau('som',H.giay_vai(1010+14*math.sin(t*3),970,.55)),c0=c_(1.5,870,820),c1=c_(1.65,870,830))),
     ('Phùng ơi',CM('bamay','nham',vai='BAMAY',bg='cua_dem',c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Về ăn đi',VE('cua_dem',lambda t,u:cua_bat(t,u),loc='lua',c0=c_(1.35,960,700),c1=c_(1.65,960,720))),
     ('Con trai bà',CANH('rung_suong',lambda t,a,b:P('phung_tre',900+120*(t-a),1000-26*(t-a),1.6-.1*(t-a),bieu='cuoi'),c0=c_(1.05),c1=c_(1.2,1100,620),ky=True)),
     ('ba mươi năm',CANH('rung_suong',lambda t,a,b:P('phung_tre',1200+80*(t-a),900-40*(t-a),1.1-.14*(t-a),opa=1-.9*em((t-a)/(b-a))),sau=lambda t,a,b:''.join(H.nguoi_mo(t,x,1100,.01) for x in()) +troisuong(t,760,.35),c0=c_(1.3,1200,640),c1=c_(1.4,1250,620),ky=True)),
     ('Cả bản đốt',CANH('rung_dem',*duoc_nguoi,sau=duoc_sau,c0=c_(1.05),c1=c_(1.15,900,620),loc='lua')),
     ('Chẳng thấy một',VE('rung_dem',lambda t,u: ln('M-20,620 Q500,560 980,640 T1940,560',c='#140D08',w=40)+ln('M980,640 q10,60 -8,130 q-20,40 6,80',c='#B0282E',w=3,e=f'opacity="{.9*(1-em((u-.9)/.5)):.2f}"')+H.duoc(t,300+240*em(u/2),900,1.3)+H.vet_duoc(500,700,.6),loc='',c0=c_(1.0),c1=c_(1.3,1000,680))),
     ('Nó ngã vào',CM('bamay','buon',vai='BAMAY',bg='nha_dao_mo',sau=long_may,c0=(1.05,960,540),c1=(1.14,940,520))),
     ('Lông mày trái',CM('phung_tre','thuong',bg='nha_dao_mo',ky=True,c0=(1.5,1040,500),c1=(2.3,1060,490))),
     ('Lần nào thầy',CANH('san_ngay',bamay_ng,P('thay',1100,1000,1.55,di=(1750,1100),bieu='buon',flip=True),c0=c_(1.1,960,680),c1=c_(1.2,900,700))),
     ('khẽ ho hai',CM('thay','nham',bg='san_ngay',rot=9,run=0,c0=(1.0,960,540),c1=(1.1,960,540))),
     ('bà cũng quay',CM('bamay','sung',bg='san_ngay',liec=9,rot=-6,c0=(1.0,900,540),c1=(1.2,960,520))),
     ('Thầy thì cúi',CANH('san_ngay',P('thay',1200,1000,1.6,di=(1150,400),bieu='nham',nghieng=18,flip=True),P('bamay',1600,990,1.35,dang='quy',bieu='sung'),c0=c_(1.15,900,700),c1=c_(1.25,800,700))),
     ('Tôi tưởng thầy',CM('phu_sach','sung',bg='san_ngay',liec=-8)),
     ('Ai đấy',CM('bamay','hon',vai='BAMAY',bg='san_ngay',liec=-7,c0=(1.05,960,540),c1=(1.2,960,520))),
     ('Người đi đường',CANH('san_ngay',P('bamay',1150,1000,1.75,bieu='hon',vai='BAMAY',tt=(88,10),tp=(70,20),nghieng=-8),c0=c_(1.3,1000,700),c1=c_(1.45,960,700))),
     ('Bà gọi',VE('san_ngay',lambda t,u: H.tay(1500-260*em(u/1.2),720+8*math.sin(u*14),1.6,-84,da='#C99E7E',ao='#1D2236',nam=.12),c0=c_(1.0),c1=c_(1.12,900,620))),
     ('Thầy không bao',CANH('duong_ngay',lambda t,a,b:P('thay',960,1040-60*(t-a),1.7-.2*(t-a),lung=True),c0=c_(1.05,960,620),c1=c_(1.2,960,700))),
    ]
# ================= ĐOẠN 7 =================
def d7():
    ngoai=lambda **kw:CANH('cua_dem',P('phu_sach',420,1060,2.0,bieu='sung',liec=9,tp=(-30,-140)),sau=lambda t,a,b:mau('dem',H.ong_tre(200,760,.9,8)+H.ong_tre(620,760,.9,-8)+ln('M120,520 L700,520',c='#4A3420',w=26)),**kw)
    mam_ruou=CANH('nha_dao',P('me',700,1000,1.6,dang='quy',bieu='buon',tp=(-84,-20),liec=9),P('thay',1230,1000,1.6,dang='quy',bieu='buon',liec=-8),
        sau=lambda t,a,b:mau('lua',H.ong_tre(965,930,.3,0)+H.bat_com(t,1060,975,.3,com=0,dua_=False)),c0=c_(1.2,960,740),c1=c_(1.3,960,740))
    def roi(t,u):
        y=min(880,250+1500*u*u); g=min(1,u/.55)
        s=p('M-20,940 H1940 V1100 H-20Z','#141A12',0)+H.ong_tre(760,y,1.0,18+66*g,nuoc=1 if u>.5 else 0,t=t)+H.ong_tre(1220,min(900,200+1100*u*u),1.0,-22-68*g,nuoc=1 if u>.6 else 0,t=t)
        if u>.55: s+=H.nuoc_ban(t,960,900,460,(u-.55)/1.0)+el(960,970,520*em((u-.55)/.8),50,'#5A7A90',0,'opacity=".55"')
        return s
    def ruou(t,u):
        return H.bat_com(t,960,700,2.1,com=0,dua_=False).replace('</g>','</g>',1)+el(960,696,300,100,'#C8D4C8',6,'opacity=".75"')+H.khoi_com(t,960,640,1.4,.6*(1-em(u/1.6)))
    CAU[7]=[
     ('Một đêm cuối',ngoai(c0=c_(1.0,800,600),c1=c_(1.18,700,640))),
     ('thì nghe thầy',VE('cua_dem',lambda t,u: ''.join(f'<g opacity=".7" filter="url(#r_mo9)">'+el(x+8*math.sin(t*1.3+i),500,62,76,'#140A04',0)+p(f'M{x-120},860 C{x-110},600 {x+110},600 {x+120},860Z','#140A04',0)+'</g>' for i,x in enumerate((760,1150))),loc='',c0=c_(1.5,960,560),c1=c_(1.9,960,540))),
     ('Vai nặng hai',ngoai(c0=c_(2.0,420,640),c1=c_(2.3,420,610))),
     ('tôi nín thở',CM('phu_sach','sung',bg='cua_dem',liec=9,x=700,c0=(1.05,900,540),c1=(1.2,860,520))),
     ('Thầy xem',CM('me','buon',vai='ME',liec=8,c0=(1.02,960,540),c1=(1.1,960,520))),
     ('Đủ tuổi mà',CM('thay','buon',vai='THAY',liec=-6,c0=(1.05,960,540),c1=(1.14,960,520))),
     ('Năm nay chưa',CM('thay','nham',vai='THAY',c0=(1.7,960,500),c1=(1.9,960,480))),
     ('Ống nước tuột',VE('san_dem',roi,loc='dem',c0=c_(1.05),c1=c_(1.2,960,700),rung=.55)),
     ('Con Đừng nói',CM('me','so',vai='ME',bg='cua_dem',run=2,c0=(1.02,960,540),c1=(1.14,960,520))),
     ('Thầy không muốn',CANH('nha_dao',P('phu_sach',700,1000,1.75,bieu='gian',vai='PHU',tp=(-92,0),run=2),P('me',300,1000,1.55,bieu='so',tt=(-40,-60),tp=(70,30),liec=9),P('thay',1420,1000,1.6,dang='quy',bieu='buon',liec=-9),c0=c_(1.15,900,660),c1=c_(1.25,960,660))),
     ('giỏi hơn thầy',CM('phu_sach','gian',vai='PHU',run=3,liec=8,c0=(1.15,960,520),c1=(1.35,960,500))),
     ('Tôi biết trước',CANH('nha_dao',P('phu_sach',760,1000,1.7,bieu='gian',nghieng=-6),P('thay',1300,1000,1.6,dang='quy',bieu='buon',liec=-9),c0=c_(1.3,760,620),c1=c_(1.45,760,600))),
     ('kiêng nói xấu',CM('thay','buon',liec=-4,c0=(1.5,1040,540),c1=(2.3,1085,565))),
     ('Đằng nào cũng',CM('phu_sach','gian',liec=-5,rot=-8,c0=(1.05,960,540),c1=(1.14,960,540))),
     ('Ta chỉ sợ',CM('thay','khoc',vai='THAY',c0=(1.2,960,520),c1=(1.45,960,505))),
     ('Sau này mẹ',CANH('nha_dao',P('thay',960,1000,1.7,dang='quy',bieu='khoc',tt=(-34,-132),tp=(34,132),nghieng=10),sau=lambda t,a,b:mau('lua',H.bat_com(t,1240,975,.5,com=0,dua_=False)),c0=c_(1.25,1000,740),c1=c_(1.45,1000,760))),
     ('đến khi bát',VE('nen_chieu',ruou,loc='lanh',c0=c_(1.05),c1=c_(1.2,960,640))),
     ('Tôi không nghe',CANH('san_dem',lambda t,a,b:P('phu_sach',1000+40*(t-a),1040-40*(t-a),1.75-.18*(t-a),lung=True),c0=c_(1.05,1000,640),c1=c_(1.12,1050,640))),
     ('Tôi quay đi',CANH('ban_dem',lambda t,a,b:P('phu_sach',1000+80*(t-a),1000-30*(t-a),1.0-.14*(t-a),lung=True,opa=1-.7*em((t-a)/(b-a))),c0=c_(1.2,1100,700),c1=c_(1.3,1150,680))),
    ]
for f in(d2,d3,d4,d5,d6,d7): f()
