"""Các nhịp hù thêm sau (27/12/2026): chèn góc máy mới vào sau một cụm chữ đã có."""
from goc_tap import *
import ma_so as S
from canh_cau import CAU as _CU
CHEN={}
def dau_y(y,s,quy=False): return y-(258 if quy else 310)*s
def chen(CAU,n,ds):
    """ds: [(sau cụm chữ nào, [(cụm, góc máy), …]), …]; sau=None: thay hẳn góc máy trùng cụm"""
    for sau_,moi in ds:
        L=CAU[n]; i=next(i for i,(c,_) in enumerate(L) if c==sau_)
        CAU[n]=L[:i+1]+moi+L[i+1:]
CAU={}
def bo(n,*cum): _CU[n]=[(c,f) for c,f in _CU[n] if c not in cum]

def ke_van(x0,x1):
    """nhìn qua khe ván: hai mảng ván đen hai bên, khe ở giữa"""
    s=''
    for a,b in((-20,x0),(x1,1940)):
        s+=p(f'M{a},-20 H{b} L{b-14},300 L{b+8},640 L{b-6},1100 H{a}Z','#24150C',8)
        s+=''.join(ln(f'M{a+(b-a)*k:.0f},-20 q{30 if k<.5 else -30},560 6,1120',c='#2A180C',w=9) for k in(.2,.45,.7,.9))
    return s
def nhin_khe(x0,x1,xa=1.0,nghieng_=(0,0)):
    def ve(t,u):
        g=-16+32*em((u-.5)/.35) if nghieng_[1] else 0
        dau=f'<g transform="translate(960,{540+40*(1-xa)}) scale({3.3*xa}) rotate({g:.1f})">{S.dau_tron(t,4,go=False)}</g>'
        than=p(f'M{960-420*xa},1100 Q960,{760 if xa<1.3 else 940} {960+420*xa},1100Z','#20262A',8)
        return p('M-20,-20 H1940 V1100 H-20Z','#152230',0)+el(960,500,560,560,'#3A5A74',0,'opacity=".35" filter="url(#r_mo30)"')+than+dau+ke_van(x0,x1)
    return ve

# ================= ĐOẠN 2 · đêm lên bảy =================
bo(2,'Đấy là điều','Hồi ấy tôi')
_be=lambda bieu,dap=1.0,x=820: CANH('nha_dao',sau=lambda t,a,b:mau('dem',nguoi_nam(t,'phu_be',x,800,1.5,bieu=bieu,dap=dap)+den_(.34)),c0=c_(1.15,900,760),c1=c_(1.34,880,780))
_go_vach=CANH('sau_dem',sau=lambda t,a,b:S.khong_mat(t,1210+4*math.sin(t*2),1190,1.3,'voi',seed=3,go=False),c0=c_(1.0,960,540),c1=c_(1.22,1080,460))
def _bit_mieng():   # tay mẹ mọc từ vai mẹ, vươn sang bịt miệng con
    goc_=CANH('nha_dao',P('phu_be',1045,1010,1.5,dang='quy',bieu='so',liec=-11),P('me_tre',800,1010,1.75,dang='quy',bieu='so',liec=11,nghieng=10,voi_phai=(1064,736)),
        sau=lambda t,a,b:mau('dem',den_(.14)),c0=c_(1.45,930,700),c1=c_(1.65,950,690))
    return S.tat_den(goc_,khoang=((2.2,2.0),))
def _sang_ra(t,u):
    return p('M-20,-20 H1940 V1100 H-20Z','#7A5A38',0)+''.join(ln(f'M-20,{y} H1940',c='#3A2414',w=10) for y in range(90,1100,170))+S.loi_dau_tay(u,[(330,720,1.5,-12),(620,600,1.45,10),(930,660,1.6,-6),(1240,520,1.5,14),(1560,560,1.65,-8)],moi=.42,tre=.15,chay=True)
CHEN[2]=[('đêm đêm xin',[
 ('Năm lên bảy',_be('nham')),
 ('Cháu ơi',_go_vach),
 ('Cho bác mượn',CANH('sau_dem',sau=lambda t,a,b:S.khong_mat(t,900,2260,3.0,seed=3,go=False,nghieng=12),c0=c_(1.0,960,540),c1=c_(1.2,900,480))),
 ('Tôi ghé mắt',VE('toi',nhin_khe(880,1040),loc='',c0=c_(1.0),c1=c_(1.1))),
 ('Sát ngay bên',S.giat(VE('toi',nhin_khe(600,1320,1.45,(0,1)),loc='',c0=c_(1.0),c1=c_(1.08)),tre=.05,k=.18)),
 ('Mẹ bịt chặt',_bit_mieng()),
 ('Sáng ra',VE('vach',_sang_ra,loc='som',c0=c_(1.0),c1=c_(1.14,1000,560))),
 ('Người lớn bảo',CM('phu_be','buon',bg='nha_dao_mo',liec=9,c0=(1.0,960,540),c1=(1.16,960,520))),
])]

# ================= ĐOẠN 3 · trống tự kêu =================
def _trong_vach(t,u):
    d=math.exp(-max(0,u-.55)*4)*(u>.55)
    return p('M-20,-20 H1940 V1100 H-20Z','#241408',0)+ln('M960,-20 V300',c='#140D08',w=20)+H.trong(t,960+14*d*math.sin(t*70),560,1.7,d)+quang_(t,320,900,520,420,.35)
def _mat_goc(t,u): return p('M-20,-20 H1940 V1100 H-20Z','#060405',0)+S.mat_trong_toi(t,1180,470,1.7,mo=em((u-.25)/.5))+quang_(t,200,960,480,380,.3)
CHEN[3]=[('học thuộc những',[
 ('Có đêm đang',VE('toi',_trong_vach,loc='',c0=c_(1.0),c1=c_(1.14,960,560))),
 ('Thầy không ngẩng',CANH('nha_thay_mo',P('thay',760,1000,1.6,dang='quy',bieu='nham',nghieng=8),P('phu_sach',1200,1000,1.55,dang='quy',bieu='so',liec=11),
     sau=lambda t,a,b:mau('lua',H.sach(960,930,.34)+H.den_bat(t,560,1000,.8))+den_(.22),c0=c_(1.2,1000,700),c1=c_(1.42,1120,620))),
 ('Trong góc tối',S.giat(VE('toi',_mat_goc,loc='',c0=c_(1.0),c1=c_(1.25,1180,470)),tre=1.2,k=.3)),
])]

# ================= ĐOẠN 4 · bóng dưới chậu mở mắt =================
def _bong(liec,bieu='thuong'):
    return f'<g transform="translate(0,26) scale(1.12,.9)" opacity=".92">{ron.mat_nguoi("thay",bieu=bieu,liec=liec,chop=0)}</g>'+el(0,0,360,180,'#3A6A8A',0,'opacity=".2"')
CHEN[4]=[('như người đứng',[
 ('Rồi tôi thấy',CANH('sau_chieu',P('thay',960,840,1.55,dang='quy',bieu='nham',tt=(-24,30),tp=(24,-30),nghieng=6),
     sau=lambda t,a,b:mau('chieu',H.chau(960,890,.95,nuoc='#2A3844',m=_bong(0)+H.gon_(t,0,0,340,2,o=.3))),c0=c_(1.05,960,620),c1=c_(1.32,960,720))),
 ('Nó đảo tròng',S.giat(VE('sau_chieu',lambda t,u: H.chau(960,640,1.6,nuoc='#2A3844',m=_bong(16*em((u-.4)/.25)-8*em((u-1.4)/.2),'nham' if u<.1 else 'thuong')+H.gon_(t,0,0,340,2,o=.3))+(S.cuoi_ran(960,662,1.45,.5*em((u-1.6)/.3),den=False)),
     loc='chieu',c0=c_(1.1,960,620),c1=c_(1.45,960,640)),tre=1.7,k=.2)),
])]

# ================= ĐOẠN 5 · cái mặt tự xoay =================
def _mat_quay(t,u,xoay):
    k=.46+.54*xoay; lech=-170*(1-xoay)
    return quang_(t,400,860,520,420,.2)+ln('M960,-20 V190',c='#140A06',w=12)+H.dinh_(960,200,1.6)+f'<g transform="translate({960+lech*.3:.0f},540) scale({k*1.4:.3f},1.4) skewY({7*(1-xoay):.1f}) translate(-960,-540)">{H.mat_o(t,960,540,1.0,toc=0,ruoi=False,mat=.6*xoay,liec=-.9*(1-xoay))}</g>'
CHEN[5]=[('Mà phía sau',[
 ('Một lần tôi',CANH('nha_thay',P('phu_sach',560,1010,1.6,dang='quy',bieu='thuong',nghieng=17,tt=(-60,-30),tp=(-40,-20),liec=-6),
     sau=lambda t,a,b:mau('lua',H.gui_cui(690,1090,.62)+f'<g transform="translate(1180,400) scale(.55,1) translate(-1180,-400)">{H.mat_o(t,1180,400,.5,toc=0,ruoi=False)}</g>'),c0=c_(1.1,900,620),c1=c_(1.2,900,600))),
 ('Ngẩng lên',S.giat(VE('vach',lambda t,u: _mat_quay(t,u,em((u-.1)/.2)),loc='lua',c0=c_(1.0),c1=c_(1.1,960,520)),tre=.3,k=.22)),
 ('mà sợi dây',VE('vach',lambda t,u: _mat_quay(t,u,1),loc='lanh',c0=c_(2.0,960,240),c1=c_(1.5,960,380))),
])]

# ================= ĐOẠN 9 · tiếng cười sau lưng =================
def _sau_lung(t,u):
    v=em((u-.5)/.8)
    return f'<g opacity="{v:.2f}">'+el(1420,430,170,230,'#030202',0,'filter="url(#r_mo9)"')+p('M1150,1100 C1180,700 1300,620 1420,620 C1560,620 1680,720 1700,1100Z','#030202',0,'filter="url(#r_mo9)"')+S.mat_trong_toi(t,1420,400,1.25)+S.cuoi_ran(1420,420,1.2,v,den=False)+'</g>'
CHEN[9]=[('và ngoáy đuôi',[
 ('Đi được nửa',CANH('rung_dem',lambda t,a,b:P('phu_ao',640+90*(t-a),1030-10*(t-a),1.55,bieu='so',liec=-11,di=(620,900)),sau=lambda t,a,b:_sau_lung(t,t-a),c0=c_(1.05,960,620),c1=c_(1.18,1000,600))),
 ('Đó là tiếng',S.giat(CM('phu','so',bg='rung_dem',x=700,liec=10,truoc=None,sau=lambda t,a,b:_sau_lung(t,9),c0=(1.0,960,540),c1=(1.12,1000,520)),tre=.5,k=.2)),
])]

# ================= ĐOẠN 13 · dấu tay bò tới gối =================
def _san():
    return p('M-20,-20 H1940 V1100 H-20Z','#8A6240',0)+''.join(ln(f'M-20,{y} H1940',c='#2A1A0E',w=9) for y in range(60,1100,150))+''.join(ln(f'M{x},{y} v150',c='#2A1A0E',w=6) for x,y in((300,60),(900,210),(1500,60),(600,360),(1200,510),(400,660),(1700,810)))
_BUOC=[(150,170,1.2,120),(390,370,1.25,134),(620,250,1.3,104),(780,520,1.35,128),(1010,400,1.4,100),(1130,690,1.45,130),(1360,580,1.5,108)]
def _giot_san(t,u): return _san()+H.giot(560,-40,620,t,1.1)+H.giot(230,-40,300,t+.5,1.4)+S.loi_dau_tay(u,_BUOC[:1],tre=1.1)+quang_(t,1700,900,520,420,.3)
def _bo_toi(t,u): return _san()+S.loi_dau_tay(u,_BUOC,moi=.36)+quang_(t,1700,900,520,420,.3)
def _canh_goi(t,u):
    return _san()+el(1330,760,520,230,'#8A7A62',9)+el(1330,740,430,170,'#A89878',5)+S.loi_dau_tay(9,_BUOC[3:6])+S.dau_tay(720,780,2.1,112,.9*em((u-.5)/.15))
def _sat_tai(t,u,gan):
    k=em(u/1.6)*gan
    than=S.khong_mat(t,0,0,1.0,seed=7,go=True)   # cả cổ, vai, thân chồm vào từ mép phải
    return f'<g transform="translate({1720-560*k:.0f},{640-40*k:.0f}) rotate({-34*k:.1f}) scale(2.15) translate(4,548)">{than}</g>'
CHEN[13]=[('nhưng không dám',[
 ('Có tiếng nước',VE('nha_dao_mo',_giot_san,loc='am',c0=c_(1.0),c1=c_(1.12,700,500))),
 ('Từng dấu tay',VE('nha_dao_mo',_bo_toi,loc='am',c0=c_(1.2,520,380),c1=c_(1.2,1100,620))),
 ('Dấu cuối cùng',S.giat(VE('nha_dao_mo',_canh_goi,loc='am',c0=c_(1.0),c1=c_(1.3,780,760)),tre=.6,k=.14)),
 ('Rồi sát bên',CM('phu_sach','so',bg='nha_dao_mo',x=760,liec=14,sau=lambda t,a,b:mau('dem',_sat_tai(t,t-a,.85)),c0=(1.0,960,540),c1=(1.18,960,520))),
 ('Nằm yên',S.tat_den(CM('phu_sach','so',bg='nha_dao_mo',x=760,liec=14,sau=lambda t,a,b:mau('dem',_sat_tai(t,9,1.0)),c0=(1.15,980,540),c1=(1.45,1000,520)),khoang=((1.3,.12),(2.7,3.0)))),
])]

# ================= ĐOẠN 16 · tóc quấn cổ tay =================
def _quan(t,u):
    n=min(6,u*2.6)
    g=H.mat_o(t,620,430,1.15,toc=1,ruoi=False,mat=1,liec=1,cuoi=.5+.5*em((u-.6)/.8))
    g+=H.tay(1330,720,1.7,-100,da='#D8A982',ao='#1C1F38',nam=.35)
    g+=ln('M690,620 C820,900 1100,880 1330,690',c='#0C0A0A',w=26)+ln('M640,640 C760,960 1140,940 1372,730',c='#0C0A0A',w=12)
    for i in range(int(n)+1):
        v=min(1,n-i)
        if v<=0: break
        x=1330+i*30; g+=f'<path d="M{x},{636+i*5} q{38*v:.0f},{70*v:.0f} {-6*v:.0f},{146*v:.0f}" fill="none" stroke="#0C0A0A" stroke-width="13" stroke-linecap="round"/>'
    return g
CHEN[16]=[('Mai mẹ đồ',[
 ('Tóc nó từ',VE('nha_dao_mo',_quan,loc='lua',c0=c_(1.0),c1=c_(1.35,1300,700))),
 ('Mẹ cười bảo',CM('me','cuoi',bg='nha_dao_mo',liec=-8,c0=(1.05,960,540),c1=(1.2,960,510))),
])]

# ================= ĐOẠN 22 · ngón tay gỗ đo mặt mẹ =================
def _tay_go(t,tips):
    """một bàn tay gỗ liền khối thò từ trên xuống: cổ tay, lòng tay, ngón dài nhiều đốt, đầu ngón tại tips"""
    n=len(tips); px=sum(x for x,_ in tips)/n-20; py=min(y for _,y in tips)-300
    khoi=[f'M{px-62},-320 L{px+58},-320 C{px+46},{py-180} {px+52},{py-90} {px+108},{py-6} C{px+128},{py+40} {px+112},{py+70} {px+70},{py+74} L{px-86},{py+74} C{px-130},{py+66} {px-138},{py+26} {px-112},{py-10} C{px-56},{py-90} {px-52},{py-180} {px-62},-320Z']
    van=''; mong=''
    for i,(x,y) in enumerate(tips):
        kx,ky=px+(i-(n-1)/2)*62,py+48; o=i-(n-1)/2
        j=(kx+(x-kx)*.42+o*26,ky+(y-ky)*.4); m=(kx+(x-kx)*.75+o*15,ky+(y-ky)*.74); ds=[(kx,ky,31),(j[0],j[1],20),(m[0],m[1],15),(x,y,6)]
        for (ax,ay,aw),(bx,by,bw) in zip(ds,ds[1:]):
            d=math.hypot(bx-ax,by-ay) or 1; nx,ny=-(by-ay)/d,(bx-ax)/d; gx,gy=(ax+bx)/2,(ay+by)/2; gw=min(aw,bw)*.9
            khoi.append(f'M{ax+nx*aw:.0f},{ay+ny*aw:.0f} Q{gx+nx*gw:.0f},{gy+ny*gw:.0f} {bx+nx*bw:.0f},{by+ny*bw:.0f} Q{bx+(bx-ax)/d*bw*1.3:.0f},{by+(by-ay)/d*bw*1.3:.0f} {bx-nx*bw:.0f},{by-ny*bw:.0f} Q{gx-nx*gw:.0f},{gy-ny*gw:.0f} {ax-nx*aw:.0f},{ay-ny*aw:.0f}Z')
        for (ax,ay,aw) in ds[1:3]:
            r=aw*1.12; khoi.append(f'M{ax-r:.0f},{ay:.0f} a{r:.0f},{r:.0f} 0 1,0 {2*r:.0f},0 a{r:.0f},{r:.0f} 0 1,0 {-2*r:.0f},0Z')
            van+=ln(f'M{ax-aw*.7:.0f},{ay-4:.0f} q{aw*.7:.0f},9 {aw*1.4:.0f},0 M{ax-aw*.5:.0f},{ay+7:.0f} q{aw*.5:.0f},6 {aw:.0f},0',c='#43260F',w=3.5,e='opacity=".8"')
        van+=ln(f'M{kx:.0f},{ky-40:.0f} Q{j[0]-6:.0f},{j[1]-20:.0f} {j[0]:.0f},{j[1]+24:.0f} Q{m[0]-4:.0f},{m[1]-10:.0f} {x:.0f},{y-18:.0f}',c='#43260F',w=3,e='opacity=".6"')
        van+=ln(f'M{kx+9:.0f},{ky-6:.0f} L{j[0]+7:.0f},{j[1]-30:.0f}',c='#C8986A',w=5,e='opacity=".45"')
        mong+=p(f'M{x-8:.0f},{y-12:.0f} Q{x+o*3:.0f},{y+30:.0f} {x+8:.0f},{y-12:.0f} Q{x:.0f},{y-22:.0f} {x-8:.0f},{y-12:.0f}Z','#2A1608',4)
    van+=ln(f'M{px-20},-300 C{px-34},{py-200} {px+6},{py-120} {px-30},{py+20} M{px+26},-300 C{px+8},{py-190} {px+40},{py-60} {px+20},{py+40}',c='#43260F',w=4,e='opacity=".7"')
    return H.union_(khoi,'#8A5A34',11)+van+mong
def _me_ngu(t,u,ve_tay):
    return nguoi_nam(t,'me_dem',860,720,2.6,bieu='nham',dap=1)+ve_tay(t,u)
def _do_toan(t,u):
    return _tay_go(t,[(795+i*122+8*math.sin(t*2+i),300+385*em((u-.2*i)/1.6)-(24 if i in(0,3) else 0)) for i in range(4)])
def _do_tung(t,u):
    moc=((835,690),(885,772),(905,848))
    i=min(2,int(u/1.05)); v=em((u-1.05*i)/.4); a=moc[max(0,i-1)]; b=moc[i]
    x=a[0]+(b[0]-a[0])*v; y=a[1]+(b[1]-a[1])*v
    return _tay_go(t,[(x,y),(x+62,y-104),(x+118,y-98),(x+168,y-24+6*math.sin(t*9))])
CHEN[22]=[('Cái then ấy',[
 ('Vào tới nơi',VE('nha_dao_mo',lambda t,u:_me_ngu(t,u,_do_toan),loc='am',c0=c_(1.0),c1=c_(1.14,900,600))),
 ('đang đo trên',S.giat(VE('nha_dao_mo',lambda t,u:_me_ngu(t,u,lambda t_,u_:_do_toan(t_,u_+4)),loc='am',c0=c_(1.45,900,560),c1=c_(1.65,900,600)),tre=.05,k=.08)),
 ('Đo trán',VE('nha_dao_mo',lambda t,u:_me_ngu(t,u,_do_tung),loc='am',c0=c_(1.7,860,660),c1=c_(2.0,880,690))),
])]

# ================= ĐOẠN 28 · đầu quay ngược, cười rạn =================
def _quay_dau(t,u):   # 0 nhìn thẳng → 1 quay ngược ra sau → 0, theo từng nấc
    return round(em((u-.25)/1.0)*(1-em((u-2.4)/1.4))*10)/10
def _nguoi_quay():
    def than(t,a,b):
        u=t-a; k=_quay_dau(t,u); y=1400
        mat='nguoigo_ran' if .45<k else 'nguoigo'
        mat_=ron.mat_nguoi(mat,bieu="nham" if k<.5 else "thuong",chop=0,liec=0)
        if k>0:   # mặt trượt khỏi khối đầu, để lộ gáy tóc: nhìn ra đầu đang xoay, không bị dẹt
            gay='M-86,-6 C-100,-78 -52,-108 0,-108 C52,-108 100,-78 86,-6 C92,52 62,88 0,90 C-62,88 -92,52 -86,-6Z'
            mat_=(f'<clipPath id="cl_quay"><path d="{gay}"/></clipPath>'+el(-84,4,14,21,'#8A5A34',6)+el(84,4,14,21,'#8A5A34',6)+p(gay,'#0E0B0B',8)
                +ln('M0,-102 Q-10,-30 4,36 M-42,-88 Q-64,-30 -54,40 M44,-86 Q66,-28 56,44',c='#3A2A28',w=5)
                +f'<g clip-path="url(#cl_quay)"><g transform="translate({-210*k:.0f},0)">{mat_}</g></g>'+p(gay,'none',8))
        dau=f'<g transform="translate(960,330) rotate({8*k:.1f}) scale(2.3,2.4)">{mat_}</g>'
        return vai_ao('nguoigo',960,440,2.6)+f'<g filter="url(#f_lua)">{dau}</g>'
    return goc('le_mo',than,(1.0,960,540),(1.2,960,460))
_CU[28]=[(c,(CM('nguoigo_cuoi','nham',bg='le_mo',liec=-9,c0=(1.0,960,540),c1=(1.4,960,520)) if c=='mang mặt tôi' else f)) for c,f in _CU[28]]
_CU[28]=[(c,(S.giat(f,tre=.35,k=.2) if c=='mang mặt tôi' else f)) for c,f in _CU[28]]
CHEN[28]=[('mang mặt tôi',[
 ('Đầu nó còn',_nguoi_quay()),
 ('rồi cái đầu',CM('nguoigo_cuoi','nham',bg='le_mo',c0=(1.2,960,540),c1=(1.45,960,520))),
]),('như tôi vẫn',[
 ('Mặt anh đẹp',S.giat(CANH('le',P('me',700,1010,1.75,dang='quy',bieu='nham',liec=9),P('nguoigo_ran',1060,1050,2.0,dang='quy',nghieng=-20,liec=11),c0=c_(1.6,960,600),c1=c_(2.2,1050,520)),tre=.6,k=.12)),
])]

# ================= ĐOẠN 34 · hai khuôn mặt dưới chậu =================
def _hai_mat(t,u):
    tr=em(u/1.0)
    m=f'<g transform="translate(-130,10) scale(.82,.7)" opacity="{.95*tr:.2f}">{ron.mat_nguoi("phu_gia",bieu="so",chop=0)}</g>'
    m+=f'<g transform="translate(150,16) scale(.82,.7)" opacity="{.92*em((u-1.6)/1.2):.2f}">{ron.mat_nguoi("nguoigo_cuoi" if u<4.2 else "nguoigo_ran",chop=0)}</g>'
    return H.chau(960,640,1.65,nuoc='#2A3844',m=m+H.gon_(t,0,0,340,3,o=.3),duc=1-tr)
CHEN[34]=[('lấy khăn che',[
 ('Tôi đợi nó',CANH('sau_ngay',P('phu_gia',760,990,1.6,dang='quy',bieu='buon',liec=9,nghieng=12),sau=lambda t,a,b:mau('som',H.chau(1060,1020,.6,duc=max(0,1-(t-a)/2.0))),c0=c_(1.2,940,720),c1=c_(1.45,1000,800))),
 ('Dưới nước có',VE('sau_ngay',_hai_mat,loc='som',c0=c_(1.0,960,600),c1=c_(1.25,960,620))),
 ('Ngoài chậu thì',S.giat(VE('sau_ngay',lambda t,u: _hai_mat(t,u+5),loc='lanh',c0=c_(1.35,1040,640),c1=c_(1.6,1100,660)),tre=1.1,k=.18)),
])]

# ================= TIẾNG HÙ =================
TIENG={
 2:[('Năm lên bảy',1.1,'mo',.2,0),('Năm lên bảy',1.55,'mo',.22,0),('Năm lên bảy',2.0,'mo',.24,0),('Cháu ơi',-.1,'tho_so',.1,.3),
    ('Sát ngay bên',.05,'giat',.3,0),('Mẹ bịt chặt',1.5,'ket',.12,0),('Sáng ra',.2,'giot',.16,-.2),('Sáng ra',1.1,'giot',.14,.1),('Sáng ra',2.0,'giot',.13,.3)],
 3:[('Có đêm đang',1.3,'tum',.24,0),('Trong góc tối',1.2,'giat',.24,.2)],
 4:[('Rồi tôi thấy',1.0,'tram',.14,0),('Nó đảo tròng',1.7,'giat',.24,0)],
 5:[('Ngẩng lên',.3,'giat',.26,0),('mà sợi dây',.1,'rit_go',.14,0)],
 9:[('Đi được nửa',.7,'cuoi_go',.22,.3),('Đó là tiếng',.5,'giat',.26,0)],
 13:[('Có tiếng nước',.2,'giot',.2,-.3),('Từng dấu tay',.3,'giot',.18,0),('Từng dấu tay',1.2,'giot',.18,.2),('Dấu cuối cùng',.6,'giat',.2,0),
     ('Rồi sát bên',.4,'tho_so',.2,.5),('Nằm yên',2.0,'giat',.2,.3)],
 16:[('Tóc nó từ',.2,'van_san',.06,.2),('Tóc nó từ',1.0,'rit_go',.12,0),('Mẹ cười bảo',.2,'tram',.12,0)],
 22:[('Vào tới nơi',.3,'nut_co',.14,.2),('Vào tới nơi',1.6,'rit_go',.12,0),('Đo trán',.05,'go',.1,0),('Đo trán',1.1,'go',.1,0),('Đo trán',2.15,'nut_co',.16,0)],
 28:[('Đầu nó còn',.3,'nut_co',.24,0),('Đầu nó còn',.75,'nut_co',.2,.2),('rồi cái đầu',.1,'rit_go',.14,0),('mang mặt tôi',.35,'giat',.26,0),
     ('Mặt anh đẹp',.6,'giat',.22,0),('Mặt anh đẹp',1.0,'cuoi_go',.14,.2)],
 34:[('Dưới nước có',1.8,'tram',.14,0),('Ngoài chậu thì',1.1,'giat',.2,0)],
}
