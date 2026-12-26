"""Đoạn 23–33."""
from chung import *
import canh_2 as Q, canh_3 as J
CAU={}; TIENG={}
def lap(o,m): return f'<g opacity="{kep(o):.2f}">{m}</g>'
# ================= 23 – CHUYỆN CỦA NÓ =================
def _keke(co=0.0,pan=True,k=None):
    def f(t,a,b):
        u=co(u_(t,a,b)) if callable(co) else co; c=2.0-1.45*u
        s=ho_(t,560,880,460,320)+D.bong_ma(t,1230+170*u,800,1.05-.35*u,'xoa',.66,0,c)
        s+=mau('lua',ron.nguoi('trongb',1220,960,1.35,dang='quy',tt=(0,-78),tp=(0,78),bieu='buon',nghieng=-3,liec=-7,chop=0,mo_mieng=_mieng('TRONG',t)))
        if pan: s+=mau('lua',ron.nguoi('pan2',330,980,1.35,dang='quy',bieu='so' if u<.5 else 'buon',liec=7))
        return s
    return f
def _hamieng(t,a,b): m=abs(math.sin((t-a)*2.6)); u=(t-a); return J._ngang(t+0,a-9,b-8,.35+.65*m)+g(960,560,2.5,4,el(0,46,20*m,13*m,'#2A1A18',5))
def _cuoi(t,a,b):  # hôm cưới: nó đứng vào chỗ của Ín
    v=em(u_(t,a,b)*1.8-.3); q=lambda n:ron.nguoi(n,1100,990,1.5,bieu='cuoi',chop=0,tt=(10,-30))
    return ho_(t,560,880,460,320)+mau('am',ron.nguoi('pan',760,990,1.55,bieu='cuoi',tp=(-14,30)))+lap(1-v,mau('am',q('in')))+lap(v,mau('am',q('trongb')))+mau('am',D.mam(930,1010,.7))
CAU[23]=[
 ('Nó không giận',goc('nhabep',_keke(0),(1.0,960,560),(1.08,1000,540))),
 ('rồi kể',C('trongb','buon','nhabep',s=2.7,y=500,loc='lua',liec=-7,truoc=ho(300,900,520,420))),
 ('Ở trong ấy không',goc('hoc_trong',lambda t,a,b:J._trongoc(t,a,b,nguoiqua=False),(1.0,960,560),(1.1,880,580))),
 ('Người ta đi qua',goc('hoc_trong',J._trongoc,(1.2,1040,580),(1.4,1140,560))),
 ('Mẹ ơi',goc('hoc_trong',J._trongoc,(1.7,1170,540),(1.9,1180,530))),
 ('Em cũng muốn thưa',goc('hoc_trong',_hamieng,(1.05,960,560),(1.25,960,600))),
 ('Mà không ai',goc('hoc_trong',lambda t,a,b:J._trongoc(t,a,b,nguoiqua=False),(1.5,600,560),(1.35,620,600))),
 ('Cái bóng cao tới',goc('nhabep',_keke(lambda u:em(u*1.15)),(1.0,1000,540),(1.12,1100,560))),
 ('Nhỏ bằng một đứa',goc('nhabep',_keke(1),(1.4,1200,660),(1.55,1220,660))),
 ('Tôi sợ nó',C('pan2','so','nhabep',s=2.8,y=500,liec=7,loc='dem')),
 ('Bây giờ tôi vẫn sợ',goc('nhabep',_keke(1),(1.2,560,660),(1.3,480,640))),
 ('Nhưng tôi thấy thương',C('pan2','buon','nhabep',s=2.9,y=500,loc='lua')),
 ('và thế còn khó',goc('nhabep',_keke(1),(1.12,860,620),(1.0,960,560))),
 ('Anh đừng ra gỡ',goc('nhabep',J._nuocmatnguoc(bieu='buon',ls='lua'),(1.0,960,560),(1.12,960,530))),
 ('Sáng mai là em',goc('nhabep',J._nuocmatnguoc(bieu='cuoi',ls='lua'),(1.2,960,520),(1.35,960,490))),
 ('Nhớ cả cái hôm cưới',goc('bep_am',_cuoi,(1.05,940,600),(1.2,960,580))),
 ('Sáng mai',VR('nhabep',lambda t,u:Q._buocchi(t,9),x=860,y=480,loc='dem',c0=(1.05,960,540),c1=(1.2,1000,540))),
 ('nó sẽ nhớ hết',C('trongb','cuoi','nhabep',s=2.8,y=500,loc='lua')),
 ('Còn Ín của tôi',C('uot2','buon','bac_nu',s=2.8,y=500,loc='dem',sau=lambda t,a,b:suong_(t,760,.6)+suong_(t+9,560,.35))),
]
TIENG[23]=[('Ở trong ấy không',0,'hang_giot',.09,0),('Mẹ ơi',0,'xi_xao',.04,.4),('Em cũng muốn',0,'tho_nang',.08,0),('Cái bóng cao',0,'van_san',.08,.2),('Sáng mai',0,'vai',.05,0)]
# ================= 24 – NGƯỜI KHÔNG MẶT =================
def _gogai(t,a,b,con=1.0,suong=.2):
    u=u_(t,a,b); n=int(26*con*(1-.5*u)); s=J._gai(t,560,1360,560,1060,n,11)+Q.lung_(t,'pan2',960,980,1.45,.3,'dem')
    k=abs(math.sin(t*2.4)); return s+J._gai(t,1080,1300,560-120*k,640-120*k,3,5)+suong_(t,1000-260*suong,.3+.4*suong)
def _dungquay(t,a,b): return suong_(t,820,.4)+Q.lung_(t,'in_lung',960,960,1.35,0)+''.join(VI.giot(t,x,y,980,1.8,ph,1.0) for x,y,ph in((900,760,0),(1020,780,.8)))+suong_(t+7,980,.5)
def _quaylai(t,a,b):
    v=em((u_(t,a,b)-.35)*3); s=f'<g transform="translate(960,0) scale({abs(1-2*v)*.95+.05:.3f},1) translate(-960,0)">'
    s+=Q.lung_(t,'in_lung',960,960,1.35,0) if v<.5 else mau('dem',ron.nguoi('uot0',960,960,1.35,bieu='thuong',chop=0)); return suong_(t,820,.4)+s+'</g>'+suong_(t+7,980,.5)
def _matnhoa(t,a,b): return mau('dem',vai_ao('uot0',960,560,2.9)+f'<g transform="translate(960,560) scale(2.9)">{ron.mat_nguoi("uot0",bieu="thuong",chop=0)}</g>')+''.join(VI.giot(t,x,y,y+330,1.7,ph,1.2) for x,y,ph in((760,620,0),(1150,640,.8)))+suong_(t,980,.4)
def _haimat(t,a,b):
    u=em(u_(t,a,b)*1.1); s=mau('lua',vai_ao('trongb',490,580,2.1)+g(490,580,2.1,0,D.mat_phan('trongb',.4+.6*u,.4+.6*u,.4+.6*u,.4+.6*u,id_='m1',bieu='cuoi',chop=0)))
    m=vai_ao('uot',1430,580,2.1)+g(1430,580,2.1,0,D.mat_phan('uot',.8-.8*u,.7-.7*u,.7-.7*u,.8-.6*u,id_='m2',bieu='buon',chop=0))
    return ho_(t,480,860,420,340)+'<rect x="970" y="0" width="950" height="1080" fill="#0A1220" opacity=".8"/>'+s+mau('dem',m)+'<rect x="950" y="-10" width="20" height="1100" fill="#14100C"/>'+suong_(t,980,.3)
def _chanrun(t,a,b,xuong=0.0):
    r=3*math.sin(t*40); y=D.bac_y(5)+14; k=em(u_(t,a,b)*1.4)*xuong; return mau('dem',bchan(880+r,y+100*k,1.45,'#D8AA88')+bchan(1050-r,y+14,1.45,'#D8AA88')+p('M770,-40 H1160 L1150,360 Q960,400 780,360Z','#1C202C',10))+suong_(t,940,.5)
def _doimat(t,a,b): return mau('dem',ron.nguoi('uot0',1130,900,1.2,bieu='thuong',chop=0))+Q.lung_(t,'pan2',760+60*em(u_(t,a,b)*1.3),1060,1.6,0)+suong_(t,960,.5)
def _nhun(ds,**k): # tay anh bấm: cả hai bàn tay nhún, ngón anh siết
    def f(t,u): q=xung(u,ds); return g(0,0,1+.05*q,1.5*q,D.nam_tay(t,0,0,1.2,bam=0,uot=True,bun=True,**k))
    return f
def _bamyeu(t,u): return D.nam_tay(t,0,0,1.25,bam=.55*xung(u,(.45,),.22),uot=True,bun=True)
def _divao(t,a,b): u=u_(t,a,b); return lap(1-.75*u,Q.lung_(t,'in_lung',960+90*u,980-90*u,1.35-.55*u,1))+suong_(t,900,.5)+suong_(t+9,720,.3)
CAU[24]=[
 ('Đêm thứ ba',goc('bac_nu',_gogai,(1.0,960,600),(1.08,960,640))),
 ('Gỡ đến bậc cuối',goc('bac_nu',lambda t,a,b:_gogai(t,a,b,.3,.3+.7*u_(t,a,b)),(1.15,960,680),(1.25,960,720))),
 ('Dưới chân thang',goc('san2_dem',lambda t,a,b:_dungquay(t,a,b),(1.0,960,560),(1.12,960,580))),
 ('Áo chàm',goc('san2_dem',lambda t,a,b:_dungquay(t,a,b),(1.6,960,640),(1.9,960,540))),
 ('Ín ơi',C('pan2','khoc','cua',vai='PAN',s=2.8,y=500,loc='dem')),
 ('Người ấy quay lại',goc('san2_dem',_quaylai,(1.2,960,600),(1.45,960,540),amb='im')),
 ('Không có mắt',goc('san2_dem',_matnhoa,(1.0,960,560),(1.1,960,540))),
 ('Không có mũi',goc('san2_dem',_matnhoa,(1.25,960,560),(1.35,960,560))),
 ('Chỉ còn một khóe',goc('san2_dem',_matnhoa,(1.6,970,650),(2.0,980,690))),
 ('Cái mặt trong nhà',goc('nhabep',_haimat,(1.0,960,560),(1.05,960,560))),
 ('Chân tôi muốn chạy',goc('bac_nu',_chanrun,(1.05,960,600),(1.15,960,640))),
 ('Đôi chân này',goc('trang_',lambda t,a,b:Q._chanchay(t,a,b,'som')+suong_(t,900,.5),(1.0,960,560),(1.08,960,600))),
 ('Tôi bước xuống',goc('san2_dem',_doimat,(1.05,960,620),(1.15,980,600))),
 ('Tôi nắm lấy tay',VR('san2_dem',_nhun((1.7,2.15)),y=560,loc='dem')),
 ('Rất lâu sau',VR('san2_dem',_nhun((99,)),y=560,loc='dem',c0=(1.2,980,540),c1=(1.4,980,510),amb='im')),
 ('Một cái',VR('san2_dem',_bamyeu,y=560,loc='dem',c0=(1.45,980,500),c1=(1.5,980,490),amb='im')),
 ('Rồi cô ấy rút tay',VR('san2_dem',lambda t,u:D.nam_tay(t,0,0,1.2,mo=em((u-.2)/1.1),uot=True,bun=True),y=560,loc='dem')),
 ('Cô ấy quay lưng',goc('rung_tre_dem',_divao,(1.0,960,560),(1.12,1000,600))),
]
TIENG[24]=[('Đêm thứ ba',.1,'nut',.12,.2),('Đêm thứ ba',1.2,'nut',.10,-.2),('Dưới chân thang',0,'gio_rit',.07,0),('Người ấy quay lại',0,'tram',.15,0),('Không có mắt',0,'tim',.14,0),('Đôi chân này',0,'chay',.09,0),('Tôi bước xuống',.1,'buoc_go',.10,0),('Một cái',.35,'tim',.08,0),('Cô ấy quay lưng',0,'buoc_uot',.09,.3)]
# ================= 25 – ĐỪNG BUÔNG =================
def _chi(t,x,y): return D.soi_chi(f'M{x},{y} Q{x-160},{y+120+8*math.sin(t*2):.0f} {x-420},{y+90} T{x-1100},{y+220}',6)
def _dicap(t,a,b,s_=1.2,xa=.25,chi=True,n1='in_lung',x=860,ls='dem',di=1):
    u=u_(t,a,b); k=s_*(1-xa*u); y=1000-80*xa*4*u*.5; s=Q.lung_(t,'pan2',x,y,k,di,ls)+Q.lung_(t+.6,n1,x+190*k,y-6,k*.96,di,ls)+mau(ls,_ong(f'M{x+56*k:.0f},{y-170*k:.0f} L{x+136*k:.0f},{y-170*k:.0f}','#2A3448',24*k))
    return (_chi(t,x-50*k,y-160*k) if chi else '')+s
def _duoi(t,a,b): u=em(u_(t,a,b)); return lap(.8,Q.lung_(t,'in_lung',1180,860,.85,1))+Q.lung_(t*1.6,'pan2',520+330*u,1020-60*u,1.45-.3*u,1.4)+suong_(t,900,.5)
def _chup(t,u): return D.nam_tay(t,-60*(1-em(u/.6)),0,1.2,mo=1-em((u-.2)/.5),uot=True,bun=True)
def _hoatre(k0,k1,toc=0.0):
    def f(t,u):
        k=k0+(k1-k0)*em(u/2.0); s=D.nam_tay(t,2*math.sin(t*31)*k,0,1.25,tre_=k,da2='#C9C7A8' if k>.5 else '#DCCBB0',uot=True)
        n=int(toc*u*3.2) if toc else 0
        for i in range(min(n,9)): s+=ln(f'M{-250+i*17},-120 C{-215+i*17},-60 {-215+i*17},60 {-258+i*17},130',c='#0B090C',w=15)+ln(f'M{-246+i*17},-112 C{-214+i*17},-60 {-216+i*17},40 {-250+i*17},110',c='#3E3A4A',w=3)
        if toc: s+=''.join(ln(f'M{-190+i*22},-130 C{-60+i*40},{-330+20*math.sin(t+i):.0f} {240+i*60},{-300-i*20} {900},{-420+i*50}',c='#0B090C',w=11) for i in range(6))
        return s
    return f
TAYS=((250,420,60),(420,820,40),(180,700,75),(620,300,120),(1310,280,-125),(1690,430,-70),(1520,800,-40),(1740,720,-80),(860,210,160),(1090,200,-165),(560,560,80),(1390,560,-80))
def _nhieutay(t,a,b,tan=0.0,mat=0.0,bam=True,hien=1.0):
    s=''; v=tan(u_(t,a,b)) if callable(tan) else tan
    for i,(x,y,r_) in enumerate(TAYS):
        o=em((t-a)*2.2-i*.22) if hien is None else hien
        q=xung((t-a+i*.05)%2.2,(.5,.9),.12) if bam else 0
        s+=lap(o*(1-v)*.95,mau('dem',H.tay(x,y+60*v,.95,r_,da='#DCD6CE',ao='#1E2540',nam=.12+.55*q)))
    if mat: s+=''.join(lap(mat*(.3+.2*math.sin(t*1.3+i)),f'<g filter="url(#r_mo9)">'+mau('dem',g(x,y,1.0,0,ron.mat_nguoi('uot',bieu='buon',chop=0)))+'</g>') for i,(x,y) in enumerate(((330,250),(1600,240),(960,150))))
    return s+mau('dem',ron.nguoi('pan2',960,1060,1.35,bieu='so' if v<.5 else 'nham',liec=8*math.sin(t*2.4),chop=0,tp=(-20,40)))+suong_(t,930,.6)+suong_(t+7,640,.35)
def _omtay(t,a,b,ghi=1):
    m=vai_ao('pan2',960,420,2.7)+f'<g transform="translate(960,420) scale(2.7)">{ron.mat_nguoi("pan2",bieu="nham",chop=1,fy=8)}</g>'
    return mau('dem',m)+D.tay_tre(1120,930,1.0,205,.9,.3,'#A8A990',cang=700)+mau('dem',H.tay(700,960,1.25,52,da='#D8AA88',ao='#2A3448',nam=.6)+H.tay(1240,1000,1.2,-44,da='#D8AA88',ao='#2A3448',nam=.65,flip=True))
def _tantay(t,a,b): return _nhieutay(t,a,b,tan=lambda u:em(u*1.3),bam=False)
CAU[25]=[
 ('Tôi đuổi theo',goc('rung_tre_dem',_duoi,(1.0,960,560),(1.12,1000,600))),
 ('chụp được tay',VR('rung_tre_dem',_chup,y=560,loc='dem')),
 ('Lần này tôi nắm chặt',VR('rung_tre_dem',lambda t,u:D.nam_tay(t,0,0,1.25,uot=True,bun=True)+D.soi_chi('M-330,-90 Q-350,10 -322,104 M-352,-92 Q-374,10 -346,106 M-346,100 Q-500,260 -900,240',10),y=560,loc='dem',c0=(1.1,940,540),c1=(1.3,930,550))),
 ('Đi được một quãng',goc('rung_tre_dem',lambda t,a,b:_dicap(t,a,b)+suong_(t,900,.5),(1.05,960,620),(1.15,980,600))),
 ('bàn tay trong tay tôi',VR('rung_tre_dem',_hoatre(0,1),y=560,loc='dem')),
 ('Tôi sờ thấy đốt tre',VR('rung_tre_dem',_hoatre(1,1),y=560,loc='dem',c0=(1.4,1040,600),c1=(1.6,1040,640))),
 ('Tôi không buông',C('pan2','gian','rung_tre_dem',s=2.9,y=500,loc='dem',c0=(1.0,960,540),c1=(1.1,960,520))),
 ('Có cái gì như tóc',VR('rung_tre_dem',_hoatre(1,1,.9),y=560,loc='dem')),
 ('Quấn mãi',VR('rung_tre_dem',_hoatre(1,1,3),y=560,loc='dem',c0=(1.3,860,540),c1=(1.6,820,550))),
 ('Tôi không buông',C('pan2','khoc','rung_tre_dem',s=3.1,y=490,loc='dem',c0=(1.05,960,540),c1=(1.2,960,510))),
 ('Rồi trong sương chìa',goc('rung_tre_dem',lambda t,a,b:_nhieutay(t,a,b,hien=None,bam=False),(1.0,960,540),(1.05,960,540))),
 ('Tay nào cũng là tay',goc('rung_tre_dem',lambda t,a,b:_nhieutay(t,a,b,bam=False),(1.35,560,520),(1.4,700,500))),
 ('Tay nào cũng bấm',goc('rung_tre_dem',_nhieutay,(1.35,1400,520),(1.2,1200,540))),
 ('Anh ơi',goc('rung_tre_dem',lambda t,a,b:_nhieutay(t,a,b,mat=1),(1.0,960,540),(1.12,960,480))),
 ('Em đây',goc('rung_tre_dem',lambda t,a,b:_nhieutay(t,a,b,mat=1.3),(1.4,1300,400),(1.5,1400,380))),
 ('Tôi nhắm mắt lại',C('pan2','nham','rung_tre_dem',s=2.8,y=500,loc='dem')),
 ('Tôi ôm bàn tay',goc('rung_tre_dem',_omtay,(1.0,960,560),(1.12,960,640))),
 ('Vì Ín đang giận',C('uot2','gian','rung_tre_dem',s=2.7,y=500,loc='dem',sau=lambda t,a,b:suong_(t,780,.5))),
 ('Người đang giận',goc('rung_tre_dem',_omtay,(1.15,960,480),(1.3,960,420))),
 ('Những bàn tay kia tan',goc('rung_tre_dem',_tantay,(1.0,960,540),(1.04,960,560))),
 ('Chỉ còn một bàn tay',VR('rung_tre_dem',lambda t,u:D.nam_tay(t,0,0,1.25,uot=True,bun=True),y=560,loc='dem',c0=(1.1,980,540),c1=(1.3,1020,540))),
]
TIENG[25]=[('Tôi đuổi theo',0,'chay',.11,0),('Đi được một quãng',0,'la_buoc',.11,0),('bàn tay trong tay tôi',.3,'tre_ket',.14,.1),('Tôi sờ thấy',.1,'tre_ket',.10,.1),('Có cái gì như tóc',0,'xeo',.08,0),('Quấn mãi',.2,'xeo',.09,-.2),('Rồi trong sương chìa',0,'tram',.13,0),('Anh ơi',-.1,'xi_xao',.06,0),('Những bàn tay kia tan',0,'gio_rit',.10,0)]
# ================= 26 – NGƯỜI CHẠY NGƯỢC =================
def _chaytoi(t,x,y,s,o=1.0,mo=0,mat='so',lech=0):   # một Pản chạy thẳng về phía mình
    f=t*13+lech; m=f'<g transform="rotate({4*math.sin(f):.1f} {x:.0f} {y:.0f})">'+ron.nguoi('pan',x,y-abs(math.sin(f))*34*s,s,tt=(20+46*max(0,math.sin(f)),-70),tp=(-20-46*max(0,-math.sin(f)),70),bieu=mat,mo_mieng=.7+.3*math.sin(f),chop=0)+'</g>'
    return f'<g opacity="{o:.2f}"'+(f' filter="url(#r_mo{mo})"' if mo else '')+f'>{mau("lanh",m)}</g>'
def _loimo(t,a,b): return _dicap(t,a,b,1.05,.15)+suong_(t,980,.5)+f'<g transform="translate({-260*em(u_(t,a,b)):.0f},0)">'+suong_(t,620,.6)+'</g>'
def _nguoc(t,a,b,u0=0,u1=1): u=u0+(u1-u0)*u_(t,a,b); return _chaytoi(t,960+30*math.sin(t*3),760+300*u,.45+1.3*u,.35+.65*u,3 if u<.45 else 0)+suong_(t,900,.6)+suong_(t+9,660,.4)
def _matchay(t,a,b): 
    y=470+14*math.sin(t*13); return mau('lanh',vai_ao('pan',960,y+20,2.9)+f'<g transform="translate({960+10*math.sin(t*6.5):.0f},{y+20:.0f}) scale(2.9)">{ron.mat_nguoi("pan",bieu="so",mo_mieng=.95,chop=0)}</g>')+suong_(t*3,960,.6)+suong_(t*3+7,300,.3)
def _tayxoe(t,u): k=math.sin(t*13); return H.tay(40*k,140+30*abs(k),1.7,-14+16*k,da='#D8AA88',ao='#2A3448',nam=0)
def _luotqua(t,a,b):
    u=em(u_(t,a,b)*1.2); x=2050-2300*u; s=mau('dem',ron.nguoi('pan2',620,1040,1.55,bieu='so',liec=9-18*u,tp=(-50,10),chop=0)+ron.nguoi('uot2',860,1040,1.5,bieu='buon',tt=(50,-10),liec=9-18*u,chop=0))
    return s+f'<g transform="rotate(-8 {x:.0f} 1000)">'+_chaytoi(t,x,1090,1.75)+'</g>'+suong_(t*2,960,.5)
def _khuat(t,a,b): u=u_(t,a,b); return lap(1-.9*u,Q.lung_(t*2.4,'pan',960-200*u,1010-170*u,1.5-.95*u,1.4))+suong_(t,880,.55)+suong_(t+9,680,.4)
def _nhieutoi(n,o=1.0):
    def f(t,a,b):
        s=''; r=random.Random(4)
        ds=((.3,1200,0),(.02,640,2),(.5,420,4),(.12,1560,1),(.68,1500,3),(.4,860,5),(.8,300,2),(.58,1080,6))[:n]
        for p0,x,l in sorted(((q[0]+(t-a)*.42+.15)%1,q[1],q[2]) for q in ds): s+=_chaytoi(t,x+(x-960)*.5*p0,740+340*p0,.4+1.2*p0,o*min(1,.2+p0*1.5)*(1 if p0<.86 else max(0,(1-p0)/.14)),3 if p0<.25 else 0,lech=l)
        return s+suong_(t,880,.55)+suong_(t+9,660,.35)
    return f
def _inkhung(t,a,b): return lap(.6,_nhieutoi(4,.7)(t,a-3,b))+mau('dem',ron.nguoi('uot2',960,1060,1.6,bieu='buon',liec=9*math.sin(t*1.7),chop=0))+suong_(t,980,.5)
def _chan(t,a,b): v=em(u_(t,a,b)*2); return lap(.55,_nhieutoi(5,.8)(t,a-4,b))+mau('dem',ron.nguoi('uot2',1130,1020,1.45,bieu='so' if v<.6 else 'buon',liec=-5,chop=0))+mau('dem',ron.nguoi('pan2',760-240*(1-v)+60*v,1040,1.55,bieu='so',liec=7,tt=(30,-20),tp=(-84,0),chop=0,mo_mieng=_mieng('PAN',t)))+suong_(t,990,.4)
def _vang(t,a,b): return lap(1-em(u_(t,a,b)*1.3),_nhieutoi(4,.5)(t,a-5,b))+_dicap(t,a,b,1.1,.1,n1='in_lung')+suong_(t,900,.5)
CAU[26]=[
 ('Sương mở ra một lối',goc('rung_tre_dem',_loimo,(1.0,960,560),(1.1,980,560))),
 ('Rồi phía trước',C('pan2','so','rung_tre_dem',s=2.8,y=500,loc='dem',run=1.3)),
 ('Có người chạy ngược',goc('rung_tre_dem',lambda t,a,b:_nguoc(t,a,b,0,.4),(1.0,960,560),(1.1,960,560))),
 ('Chạy rất nhanh',goc('rung_tre_dem',lambda t,a,b:Q._chanchay(t,a,b,'dem')+suong_(t,900,.5),(1.0,960,560),(1.08,960,600))),
 ('Tôi nhận ra cái dáng',goc('rung_tre_dem',lambda t,a,b:_nguoc(t,a,b,.4,1),(1.0,960,560),(1.1,960,520))),
 ('Đó là tôi',goc('rung_tre_dem',_matchay,(1.0,960,540),(1.12,960,500),rungm=.25)),
 ('Tôi của cái hôm',goc('rung_tre_dem',_matchay,(1.05,960,540),(1.15,960,520),rungm=.25)),
 ('Mắt trợn lên',goc('rung_tre_dem',_matchay,(1.5,960,480),(1.75,960,470),rungm=.25)),
 ('Bàn tay phải',VR('rung_tre_dem',_tayxoe,x=960,y=560,loc='dem')),
 ('Nó chạy qua sát vai',goc('rung_tre_dem',_luotqua,(1.0,960,560),(1.05,900,580),rungm=.2)),
 ('Nó không nhìn tôi',C('pan2','sung','rung_tre_dem',s=2.7,y=500,loc='dem',liec=-9)),
 ('Cũng không ngoái',goc('rung_tre_dem',_khuat,(1.0,960,560),(1.1,900,600))),
 ('Rồi lại một tôi nữa',goc('rung_tre_dem',_nhieutoi(2),(1.0,960,560),(1.05,960,560))),
 ('Rồi một tôi nữa',goc('rung_tre_dem',_nhieutoi(5),(1.05,960,560),(1.1,960,560))),
 ('Cả khu rừng',goc('rung_tre_dem',_nhieutoi(8),(1.0,960,560),(1.12,960,600),rungm=.2)),
 ('Ín đứng nhìn theo',C('uot2','buon','rung_tre_dem',s=2.8,y=500,loc='dem',liec=8,sau=lambda t,a,b:suong_(t*2,800,.5))),
 ('Đêm nào ở ngoài này',goc('rung_tre_dem',_inkhung,(1.0,960,560),(1.12,960,620))),
 ('Đừng nhìn nó',goc('rung_tre_dem',_chan,(1.05,960,620),(1.2,980,600))),
 ('Anh đi vào',C('pan2','khoc','rung_tre_dem',vai='PAN',s=2.9,y=500,loc='dem')),
 ('Tiếng chân thưa dần',goc('rung_tre_dem',_vang,(1.0,960,560),(1.06,960,560))),
 ('Trước mặt chúng tôi',T('hoc_dem',c0=(1.05,960,560),c1=(1.3,960,640),suong=(940,.4))),
]
TIENG[26]=[('Sương mở ra',0,'la_buoc',.10,0),('Rồi phía trước',.2,'chay',.06,.4),('Có người chạy',0,'chay',.09,.2),('Chạy rất nhanh',0,'chay',.13,0),('Đó là tôi',-.15,'tram',.16,0),('Mắt trợn lên',0,'tho_nang',.12,0),('Nó chạy qua',.1,'whoosh',.10,-.3),('Nó chạy qua',0,'chay',.12,-.2),('Rồi lại một tôi',0,'chay',.09,-.4),('Rồi một tôi',0,'chay',.09,.4),('Cả khu rừng',0,'chay',.14,0),('Đêm nào ở ngoài',0,'chay',.05,.3)]
# ================= 27 – NÓI THẬT =================
def _vaohoc(t,a,b,ls='dem'): u=em(u_(t,a,b)); return Q.lung_(t,'in_lung',960,960-110*u,1.05-.2*u,1 if u<.95 else 0)+suong_(t,960,.35)
def _chanreu(t,a,b): return Q._reulun(t,a,b).split('<path d="M260,1100')[0]+'</g>'+mau('dem',''.join(bchan(x,776,1.25,'#CDBBAC',True,bun=True) for x in(1060,1200))+p('M920,-40 H1340 L1310,420 Q1130,460 950,420Z','#14151F',10))
def _quyhoc(t,a,b,noi=False): return mau('dem',ron.nguoi('uot0',1130,880,1.0,bieu='thuong',tt=(50,-10),chop=0))+mau('dem',ron.nguoi('pan2',820,960,1.3,dang='quy',tp=(-86,0),bieu='khoc',fy=-10,mo_mieng=_mieng('PAN',t) if noi else 0))+suong_(t,980,.35)
def _noidoi(t,a,b): return mau('ngay',''.join(ron.nguoi(n,x,980,1.15,bieu='thuong',liec=(960-x)/110,chop=chop(t,i)) for i,(n,x) in enumerate((('chi',300),('nam2',560),('nu3',1360),('bacu2',1620)))))+mau('ngay',ron.nguoi('pan',960,1010,1.4,bieu='so',liec=-6,tt=(70,-30),mo_mieng=.5+.4*math.sin(t*11)))
def _roitay(t,u,am=False): # giọt nước rơi xuống mu bàn tay anh, ấm
    k=em((u-.5)/.25)**2; s=D.nam_tay(t,0,120,1.25,uot=False,bun=True)
    if u<.74: s+=g(-150,-420+430*k,2.0,0,p('M0,-20 C10,0 11,13 0,16 C-11,13 -10,0 0,-20Z','#CFEAF2',3))
    else: r=(u-.74)*150; s+=''.join(f'<ellipse cx="-150" cy="24" rx="{r*q:.0f}" ry="{r*q*.35:.0f}" fill="none" stroke="#E8F2EA" stroke-width="6" opacity="{max(0,1-(u-.74)/1.3):.2f}"/>' for q in(.6,1))+el(-150,24,44,14,'#CFEAF2',0,'opacity=".6"')+f'<ellipse cx="-150" cy="30" rx="300" ry="200" fill="#F0A050" opacity="{.35*em((u-.8)/.8):.2f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
    return s
def _hienmat(m0,m1,vai=None,bieu='buon',s_=2.9):
    """nét mặt cô ấy trở về: m0, m1 = (mắt trái, mắt phải, mũi, miệng) lúc đầu, lúc cuối"""
    def f(t,a,b):
        u=em(u_(t,a,b)*1.25); q=[x+(y-x)*u for x,y in zip(m0,m1)]
        m=vai_ao('uot',960,560,s_)+g(960,560,s_,0,D.mat_phan('uot',*q,id_='mh',bieu=bieu,chop=0,mo_mieng=_mieng(vai,t) if vai else .1))
        o=min(q[0],q[1]); m+=''.join(el(960+sx*s_*30,560-s_*2,60,30,'#C8584A',0,f'opacity="{.22*(q[0] if sx<0 else q[1]):.2f}" filter="url(#r_mo9)"') for sx in(-1,1))
        return f'<ellipse cx="960" cy="560" rx="800" ry="520" fill="#C87A3A" opacity="{.16*o:.2f}" filter="url(#r_mo30)"/>'+mau('dem',m)
    return f
def _manh(ds): return lambda t,u:g(3*math.sin(t*50)*xung(u,ds),0,1,0,D.nam_tay(t,0,0,1.3,bam=1.25*xung(u,ds,.2),bun=True))
def _haiquy(t,a,b,n='uot',vai=None): return mau('dem',ron.nguoi(n,1130,900,1.1,bieu='khoc',tt=(50,-10),fy=6,mo_mieng=_mieng(vai,t) if vai else .1,chop=0)+ron.nguoi('pan2',820,970,1.35,dang='quy',tp=(-86,0),bieu='khoc',fy=-8))+suong_(t,990,.3)
CAU[27]=[
 ('Cô ấy bước vào hốc',goc('hoc_dem',_vaohoc,(1.1,960,620),(1.3,960,660),amb='rung_im')),
 ('đứng lại đúng chỗ',goc('hoc_trong',_chanreu,(1.05,1100,640),(1.2,1130,700),amb='rung_im')),
 ('Tôi quỳ xuống',goc('hoc_dem',_quyhoc,(1.05,960,640),(1.15,960,660),amb='rung_im')),
 ('Tôi nói to',T('hoc_dem',c0=(1.3,960,560),c1=(1.0,960,540),amb='rung_im',sau=lambda t,a,b:_quyhoc(t,a,b))),
 ('Anh không tuột tay',C('pan2','khoc','hoc_dem',vai='PAN',s=2.7,y=500,loc='dem',amb='rung_im')),
 ('Anh buông',C('pan2','khoc','hoc_dem',vai='PAN',s=3.0,y=490,loc='dem',c0=(1.05,960,540),c1=(1.15,960,520),amb='rung_im')),
 ('Em bấm tay anh',VR('trang_',J._bamluon,y=560,loc='som',c0=(1.2,980,520),c1=(1.4,980,500))),
 ('anh vẫn buông',VR('trang_',J._momo,y=560,loc='som')),
 ('Anh bỏ chạy',goc('trang_',J._bochay,(1.05,960,580),(1.0,960,560))),
 ('Anh nói dối cả bản',goc('san2',_noidoi,(1.05,960,620),(1.2,960,580))),
 ('Nói dối cả ông mo',goc('bep_am',J._nhamo,(1.1,980,620),(1.2,1040,600))),
 ('Rồi em về',goc('bac_nu',J._gaisuong,(1.1,960,560),(1.25,960,520))),
 ('Một giọt nước rơi',VR('hoc_dem',_roitay,y=520,loc='dem',c0=(1.0,960,540),c1=(1.1,920,540),amb='im')),
 ('Ấm',VR('hoc_dem',lambda t,u:_roitay(t,u+.8),y=520,loc='dem',c0=(1.3,880,530),c1=(1.4,860,530),amb='im')),
 ('Trên khuôn mặt nhẵn',goc('hoc_dem',_hienmat((0,0,0,.15),(1,0,.3,.15)),(1.05,960,560),(1.2,930,540))),
 ('Rồi con mắt kia',goc('hoc_dem',_hienmat((1,0,.3,.15),(1,1,1,.3)),(1.2,960,540),(1.3,960,520))),
 ('Em gọi anh cả đêm',goc('hoc_dem',_hienmat((1,1,1,.6),(1,1,1,1),'NGOAI','khoc'),(1.05,960,560),(1.15,960,560))),
 ('Anh biết',C('pan2','khoc','hoc_dem',vai='PAN',s=2.8,y=500,loc='dem')),
 ('Anh nghe mà',C('pan2','khoc','hoc_dem',vai='PAN',s=3.1,y=490,loc='dem')),
 ('Cô ấy nhìn tôi rất lâu',goc('hoc_dem',_hienmat((1,1,1,1),(1,1,1,1),None,'gian'),(1.0,960,560),(1.2,960,540))),
 ('Rồi ngón tay ấy',VR('hoc_dem',_manh((9,)),y=560,loc='dem',c0=(1.1,960,540),c1=(1.25,970,520),amb='im')),
 ('Hai cái',VR('hoc_dem',_manh((.12,.62)),y=560,loc='dem',c0=(1.3,980,510),c1=(1.45,980,500),amb='im')),
 ('Cô ấy chưa tha',goc('hoc_dem',_haiquy,(1.1,960,640),(1.2,980,640))),
 ('Cô ấy chỉ nói là',C('uot','khoc','hoc_dem',s=2.8,y=500,loc='dem')),
 ('Đưa em về',goc('rung_tre_dem',lambda t,a,b:_dicap(t,a,b,1.2,.2)+suong_(t,940,.4),(1.05,960,620),(1.12,980,600))),
]
TIENG[27]=[('Cô ấy bước vào',0,'buoc_uot',.08,0),('Anh bỏ chạy',0,'chay',.10,-.2),('Một giọt nước',.6,'nho_giot',.22,0),('Rồi con mắt kia',0,'tho_nang',.04,0),('Hai cái',0,'tim',.18,0)]
# ================= 28 – ANH LÀ AI =================
def _cham(t,a,b): return J._changam(t,a,b)+suong_(t,960,.4)
def _trongmo(o0,o1): return lambda t,u:''.join(p(f'M0,0 C30,-50 90,-60 130,0 C90,26 30,24 0,0Z','#2E5A36',6).replace('<path',f'<path transform="translate({x},{y}) rotate({r_}) scale(1.5)"',1) for x,y,r_ in((-80,-120,20),(60,-40,-30),(-120,60,40),(120,60,10),(260,-90,60)))+D.nam_tay(t,0,0,1.25,op2=o0+(o1-o0)*em(u/1.6),bun=True)
def _haidung(t,a,b,vai=None,bieu='buon',n='uot2',cach=0,ng=0): return mau('dem',ron.nguoi('pan2',760-cach,1020,1.5,bieu='so' if cach else 'buon',liec=7,tp=(-52 if not cach else -14,10),mo_mieng=_mieng('PAN',t),chop=chop(t,3)))+lap(.86,mau('dem',ron.nguoi(n,1080+cach,1020,1.45,bieu=bieu,liec=-6,tt=(52 if not cach else 14,-10),nghieng=ng,mo_mieng=_mieng('NGOAI',t),chop=0)))+suong_(t,980,.5)
def _cong(t,a,b,vai='PAN',s_=1.55,bieu='khoc',mat='nham',y=1060,vain=None):
    """anh cõng cô: đầu cô tựa vai phải anh, hai tay vòng trước ngực, hai chân thò hai bên hông"""
    b_=10*abs(math.sin(t*3.4)); x=960+8*math.sin(t*1.7); k=s_; m=''
    m+=''.join(_ong(f'M{x+sx*66*k:.0f},{y-150*k-b_:.0f} Q{x+sx*128*k:.0f},{y-130*k-b_:.0f} {x+sx*112*k:.0f},{y-60*k-b_:.0f}','#14151F',34*k)+el(x+sx*112*k,y-46*k-b_,15*k,22*k,'#CDBBAC',7) for sx in(-1,1))
    m+=_ong(f'M{x+58*k:.0f},{y-300*k-b_:.0f} Q{x+60*k:.0f},{y-240*k-b_:.0f} {x+40*k:.0f},{y-170*k-b_:.0f}','#2B3350',104*k)
    m+=f'<g transform="translate({x+74*k:.0f},{y-372*k-b_:.0f}) rotate(17) scale({.62*k:.2f})">'+ron.mat_nguoi('uot',bieu=mat,chop=1 if mat=='nham' else 0,liec=-6,mo_mieng=_mieng(vain,t) if vain else 0)+'</g>'
    m+=ron.nguoi('pan2',x,y-b_,k,bieu=bieu,tt=(34,-96),tp=(-34,96),mo_mieng=_mieng(vai,t) if vai else 0,chop=chop(t,4))
    for sx in(-1,1): m+=_ong(f'M{x+sx*62*k:.0f},{y-262*k-b_:.0f} Q{x+sx*40*k:.0f},{y-214*k-b_:.0f} {x-sx*8*k:.0f},{y-196*k-b_:.0f}','#2B3350',24*k)
    m+=el(x-10*k,y-196*k-b_,13*k,11*k,'#CDBBAC',6)+el(x+9*k,y-190*k-b_,13*k,11*k,'#CDBBAC',6)
    return mau('dem',m)+suong_(t,1000,.5)+suong_(t+9,820,.25)
def _catre(t,u): # đĩa cá trê bị đẩy ra
    v=em((u-.4)/.6); return g(120*v,60,1,0,el(0,70,330,60,'#000',0,'opacity=".35"')+el(0,40,320,84,'#8A6438',10)+el(0,26,280,62,'#B08A54',6)+p('M-190,10 C-120,-70 60,-70 150,0 L220,-50 L210,60 L150,24 C60,80 -120,80 -190,10Z','#4A4238',9)+el(-140,2,9,9,'#F0E8D0',4)+''.join(ln(f'M-184,{14+i*6} q-60,{-30+i*22} -96,{-14+i*26}',c='#2A2420',w=6) for i in range(3))+ln('M-90,-34 Q0,-54 80,-30',c='#6E6454',w=8))+H.tay(-430+150*v,110,1.15,78,da='#EBC8AA',ao='#2B3350',nam=.05)
def _vaingon(t,u): k=xung(u,(.7,1.2),.2); return p('M-900,700 C-880,120 -500,-60 -60,-70 L300,-60 V700Z','#2A3448',12)+ln('M-620,240 q60,120 40,300',c='#141C2C',w=10)+H.tay(330,150,1.5,-98,da='#D8C8BC',ao='#2B3350',nam=.12).replace('zz','')+g(20,60-34*k,1,-90,_ong('M0,0 L0,-120','#D8C8BC',36)+el(0,-132,13,15,'#F0E4DC',4))
CAU[28]=[
 ('Đường về xa',goc('rung_tre_dem',lambda t,a,b:_dicap(t,a,b,.8,.3,n1='in_lung')+suong_(t,900,.5),(1.0,960,560),(1.1,960,620))),
 ('Ín bước mỗi lúc',goc('rung_tre_dem',_cham,(1.05,900,640),(1.12,960,680))),
 ('Tôi nhìn xuống',C('pan2','so','rung_tre_dem',s=2.8,y=500,loc='dem',fy=10) if False else C('pan2','buon','rung_tre_dem',s=2.8,y=500,loc='dem',liec=6)),
 ('Qua đầu ngón tay',VR('rung_tre_dem',_trongmo(1,.3),y=560,loc='dem')),
 ('tôi thấy được cả lá',VR('rung_tre_dem',_trongmo(.3,.22),y=560,loc='dem',c0=(1.4,1040,540),c1=(1.6,1060,540))),
 ('Mình đi đâu',goc('rung_tre_dem',lambda t,a,b:_haidung(t,a,b),(1.1,980,600),(1.2,1040,560))),
 ('Về nhà',C('pan2','cuoi','rung_tre_dem',vai='PAN',s=2.7,y=500,loc='dem',liec=6)),
 ('Nhà mình có hai',T('san2_dem',c0=(1.0,960,540),c1=(1.15,960,560),tren=lambda t,a,b:tran(.12))),
 ('Anh là ai',C('uot2','thuong','rung_tre_dem',vai='NGOAI',s=2.9,y=500,loc='dem',rot=7,c0=(1.0,960,540),c1=(1.15,960,520),amb='im')),
 ('Tôi tưởng mình',C('pan2','sung','rung_tre_dem',s=2.8,y=500,loc='dem',run=1.2)),
 ('Câu ấy mới là',goc('rung_tre_dem',lambda t,a,b:_haidung(t,a,b,bieu='thuong',cach=170,ng=5),(1.2,960,620),(1.0,960,560))),
 ('Tôi cõng cô ấy',goc('rung_tre_dem',lambda t,a,b:_cong(t,a,b,None),(1.0,960,560),(1.1,960,560))),
 ('Tôi vừa đi vừa kể',goc('rung_tre_dem',lambda t,a,b:_cong(t,a,b,None),(1.25,980,480),(1.4,1000,440))),
 ('Em sợ tối',VR('ruong_dem',Q._nam([.3,.6]),y=560,loc='dem')),
 ('Em ghét cá trê',VR('bep_am',_catre,x=960,y=600,loc='am')),
 ('Em búi tóc một',goc('nha_ngay',Q._bui,(1.0,960,540),(1.06,960,520))),
 ('Em đứng trên tảng',goc('suoi_lu',Q._inda,(1.2,1080,600),(1.4,1160,620))),
 ('lần sau anh chạy',C('in','buon','suoi_lu',s=2.7,y=500,loc='som')),
 ('Trên vai tôi',VR('rung_tre_dem',_vaingon,x=960,y=560,loc='dem',amb='im')),
 ('Thế mà anh có cầm',goc('rung_tre_dem',lambda t,a,b:_cong(t,a,b,None,mat='buon',vain='NGOAI'),(1.5,1060,440),(1.7,1090,420),amb='im')),
 ('Tôi vừa khóc vừa',C('pan2','khoc','rung_tre_dem',s=2.8,y=500,loc='dem',sau=lambda t,a,b:'')),
 ('Cô ấy nhớ ra tôi',C('uot','cuoi','rung_tre_dem',s=2.7,y=500,loc='dem')),
 ('Nhớ ra bằng đúng',goc('rung_tre_dem',lambda t,a,b:_cong(t,a,b,None,bieu='cuoi',mat='buon',s_=1.2,y=1000),(1.15,960,560),(1.0,960,540))),
]
TIENG[28]=[('Đường về xa',0,'la_buoc',.10,0),('Ín bước mỗi',0,'buoc_uot',.08,.2),('Qua đầu ngón',0,'tram',.09,0),('Anh là ai',-.3,'tram',.12,0),('Tôi cõng cô',0,'la_buoc',.11,0),('Trên vai tôi',.6,'vai',.05,.2)]
# ================= 29 – TRƯỚC LÚC GÀ GÁY =================
def _nguoicua(t,s_=1.12,bieu='thuong',ke='trongb',x=960,y=704): return ron.nguoi(ke,x,y,s_,bieu=bieu,chop=0,mo_mieng=_mieng('TRONG',t))
def _doidau(bieu='thuong',cao=0.0,duoi=True):
    def f(t,a,b):
        c=cao*em(u_(t,a,b)*1.2) if cao else 0; s=f'<path d="M920,704 L1000,704 L{1130+60*c:.0f},1060 L{790-60*c:.0f},1060Z" fill="#030304" opacity="{.35+.3*c:.2f}" filter="url(#r_mo9)"/>'
        s+=mau('lua',f'<g transform="translate(960,704) scale({1-.12*c:.2f},{1+.3*c:.2f}) translate(-960,-704)">'+_nguoicua(t,1.12,bieu)+'</g>')
        if duoi: s+=Q.lung_(t,'pan2',640,1080,1.05,0,'dem')+Q.lung_(t,'in_lung',1290,1080,1.0,0,'dem')
        return s+suong_(t,1020,.3)
    return f
def _thannam(t,a,b,dung=True,tho_=0.0,mat='nham'):
    """thân Ín nằm nghiêng bên bếp"""
    k=6*math.sin(t*2)*tho_; s=ho_(t,560,880,460,320)
    s+=mau('lua',el(1130,964,420,26,'#000',0,'opacity=".45"')+p('M760,930 C740,850 800,830 880,850 L900,950 L770,960Z',NV['trong']['toc'],9)+''.join(ln(f'M{800-i*16},{930+i*5} q-90,20 -{150+i*20},{16+i*7}',c=NV['trong']['toc'],w=16) for i in range(5))
      +p(f'M900,960 C890,{860-k:.0f} 960,{820-k:.0f} 1080,{838-k:.0f} C1160,{820-k:.0f} 1240,{826-k*.5:.0f} 1300,850 L1330,962Z','#2B3350',10)+p('M1290,850 C1400,830 1520,860 1620,900 L1690,930 L1684,962 L1310,962Z','#14151F',10)+el(1700,944,34,17,'#E0C4AC',7)
      +f'<g transform="translate(860,890) rotate(-82) scale(.98)">{ron.mat_nguoi("trong",bieu=mat,chop=1 if mat=="nham" else 0,mo_mieng=.1 if mat=="nham" else .9)}</g>'+_ong(f'M960,{900-k:.0f} Q1010,960 1100,950','#2B3350',36)+el(1118,950,24,17,'#EBC8AA',7))
    if dung: s=mau('dem',ron.nguoi('trongb',1420,900,1.35,bieu='thuong',liec=-6,chop=0))+s
    return s
def _suongao(t,x,y,s,cao=1.0,dau_=None,ao_='#2B3350',**k): return D.suong_ng(t,x,y,s,ao_=ao_,cao=cao,dau_=dau_,**k)
def _caolen(t,a,b):
    u=em(u_(t,a,b)*1.1); d=g(0,20,1.28,0,D.mat_chay('trongb',.15+.25*u,t,bieu='so',chop=0,mo_mieng=.3))
    return ho_(t,300,900,520,420,.25)+mau('dem',_suongao(t,960,1090,1.25,.9+.5*u,d,tay=1))+mau('dem',''.join(_ong(f'M{960+sx*70},{1090-560*(.9+.5*u)*1.2:.0f} Q{960+sx*330},{640-260*u:.0f} {960+sx*(300+160*u):.0f},{420-120*u:.0f}','#2B3350',44) for sx in(-1,1)))+''.join(D.tay_tre(960+sx*(300+160*u),430-120*u,.75,(150 if sx<0 else 30),1.1,.3,cang=0) for sx in(-1,1))
def _baucua(t,u): r=4*math.sin(t*34); return p('M-150,-700 L150,-700 C250,-380 230,200 270,700 L-270,700 C-230,200 -250,-380 -150,-700Z','#2B3350',11)+ln('M0,-700 V700',c='#141A28',w=9)+''.join(_ong(f'M{sx*150},-420 Q{sx*210},-120 {sx*330},-70','#2B3350',96) for sx in(-1,1))+''.join(p(f'M{sx*620-90},-640 h180 v1300 h-180Z','#3A281A',12)+D.tay_tre(sx*400+r,-60,1.0,(8 if sx>0 else 172),1.15,.55,cang=60)+''.join(ln(f'M{sx*560-30+i*24},{-20+i*60} l{sx*18},70',c='#120A06',w=7) for i in range(4)) for sx in(-1,1))
def _chay_(u0,u1,vai=None,bieu='so'):
    def f(t,a,b):
        u=u0+(u1-u0)*u_(t,a,b); return ho_(t,300,900,520,420,.3)+mau('dem',vai_ao('trongb',960,500,2.9)+f'<g transform="translate(960,500) scale(2.9)">{D.mat_chay("trongb",u,t,bieu=bieu,chop=0,mo_mieng=_mieng(vai,t) if vai else .2)}</g>')
    return f
def _cosum(t,a,b,ao_='#2B3350'): return ho_(t,300,900,520,420,.25)+mau('dem',D.suong_ng(t,960,1010,1.5,'ngoi',ao_=ao_,nghieng=16,dau_=g(0,20,1.28,0,D.mat_chay('trongb',.6,t,bieu='so',chop=0))))
def _garan(t,a,b): return f'<g filter="url(#f_dem)">'+H.ga(t,960,920,2.3)+'</g>'
CAU[29]=[
 ('Chúng tôi về tới',goc('san2_rang',lambda t,a,b:_dicap(t,a,b,1.0,.2)+suong_(t,1000,.3),(1.0,960,560),(1.08,960,560))),
 ('Gà sắp gáy',goc('san2_rang',_garan,(1.1,960,640),(1.2,960,640))),
 ('Nó đứng ở đầu',goc('ngoai',_doidau(),(1.0,960,560),(1.25,960,480))),
 ('Nó đã lấy cái áo',C('trongb','thuong','nhabep',s=2.6,y=500,loc='lua')),
 ('Nó đã bước ra khỏi',goc('nhabep',_thannam,(1.0,1040,600),(1.08,1080,620))),
 ('Sau lưng nó',goc('nhabep',lambda t,a,b:_thannam(t,a,b,False),(1.3,1080,780),(1.45,1000,800))),
 ('Hai người nhìn nhau',goc('ngoai',_doidau(),(1.0,960,560),(1.05,960,560),amb='im')),
 ('Ở giữa là chín bậc',goc('bac_nu',lambda t,a,b:_hienbong(t,a,b),(1.0,960,440),(1.0,960,620),amb='im')),
 ('Anh gọi em mà',goc('ngoai',_doidau('khoc',1.0),(1.15,960,520),(1.4,960,440))),
 ('Anh gọi em về mà',C('trongb','khoc','nhabep',vai='TRONG',s=2.9,y=500,loc='dem')),
 ('Người nó cao dần',goc('nhabep',_caolen,(1.0,960,560),(1.0,960,520))),
 ('Tay nó bám',VR('cua',_baucua,x=960,y=560,loc='dem')),
 ('Cả cái nhà',goc('san2_rang',lambda t,a,b:'',c0=(1.1,960,540),c1=(1.2,960,520),rungm=1.4)),
 ('Khuôn mặt của Ín',goc('nhabep',_chay_(.0,.8),(1.0,960,560),(1.12,960,540))),
 ('Đừng bỏ em',goc('nhabep',_chay_(.6,1.0,'TRONG','khoc'),(1.1,960,540),(1.3,960,520))),
 ('Tôi đã nghe câu ấy',C('pan2','sung','san2_rang',s=2.8,y=500,loc='dem',c0=(1.0,960,540),c1=(1.12,960,520),amb='im')),
 ('Trong sương',goc('trang_',lambda t,a,b:trang(t,.8),(1.0,960,540),(1.15,960,540),amb='im')),
 ('Từ miệng vợ tôi',C('in','so','trang_',s=2.9,y=490,sau=lambda t,a,b:trang(t,.4),run=1.5,amb='im')),
 ('Nó đâu có dọa',goc('nhabep',_cosum,(1.0,960,560),(1.12,960,520))),
 ('Nó đang sợ',goc('nhabep',_cosum,(1.4,960,420),(1.6,960,400))),
]
def _hienbong(t,a,b): return f'<path d="M880,-20 C860,300 760,700 700,1100 L1220,1100 C1160,700 1060,300 1040,-20Z" fill="#020203" opacity=".5" filter="url(#r_mo9)"/>'+''.join(D.dau_chan(900 if i%2 else 1020,D.bac_y(i)+14,.8+.06*i,.5,1 if i%2 else -1) for i in range(5,9))
TIENG[29]=[('Chúng tôi về',0,'buoc_uot',.08,.2),('Nó đứng ở đầu',-.1,'tram',.13,0),('Anh gọi em mà',0,'van_san',.12,0),('Người nó cao',0,'ket',.12,0),('Tay nó bám',.2,'tre_ket',.13,-.2),('Cả cái nhà',0,'van_san',.18,0),('Cả cái nhà',.3,'ket',.12,.3),('Khuôn mặt của Ín',.1,'xeo',.07,0)]
# ================= 30 – CÁI ÁO CỦA NÓ =================
def _merara(t,a,b): u=em(u_(t,a,b)); return ho_(t,560,880,460,320)+mau('am',ron.nguoi('me',1500-330*u,980,1.5,bieu='buon',tt=(40,-80),tp=(-96,-4),nghieng=3))+mau('am',D.ao(t,1486-330*u,740,.42,0,'#4A5A8A','#28345C',lech=True))
def _aolech(t,u,k=1.0): return D.ao(t,-40,-150,1.75*k,0,'#4A5A8A','#28345C',lech=True)+H.tay(-420,330,1.2,38,da='#D2AC90',ao='#33304A',nam=.45)+H.tay(400,330,1.2,-38,da='#D2AC90',ao='#33304A',nam=.45,flip=True)
def _khau(t,u):
    k=math.sin(t*3); X=60+120*max(0,k); Y=-20-120*max(0,k)
    s=p('M-1000,40 C-500,-60 300,-40 1000,60 V700 H-1000Z','#4A5A8A',11)+''.join(ln(f'M{-620+i*62},{30+((i*37)%50)-20} l{34},{((i*53)%44)-22}',c='#C8D0E4',w=8) for i in range(11))
    return s+ln(f'M50,30 Q{(50+X)/2:.0f},{Y-60:.0f} {X:.0f},{Y:.0f}',c='#C8D0E4',w=4)+ln(f'M{X-6:.0f},{Y+44:.0f} l20,-92',c='#E8ECF0',w=8)+H.tay(X+90,Y+120,1.15,-30,da='#D2AC90',ao='#33304A',nam=.62,flip=True)+H.tay(-300,250,1.15,42,da='#D2AC90',ao='#33304A',nam=.4)
def _duaao(t,a,b,vai='ME',nhan=0): 
    return ho_(t,560,880,460,320)+mau('am',ron.nguoi('me',640,1000,1.4,bieu='cuoi',fy=-14,tp=(-92,-6),mo_mieng=_mieng('ME',t),liec=6))+mau('am',_suongao(t,1240,1040,1.2,1.0,g(0,20,1.0,0,D.mat_nhan(t,.25,0)),nghieng=-10,tay=0))+mau('am',D.ao(t,880,770,.42,0,'#4A5A8A','#28345C',lech=True))
def _nhanao(mat=.6,mieng=0.0,vai=None):
    def f(t,a,b):
        mm=max(mieng,.35+.65*_mieng(vai,t)) if vai else mieng; q=_mieng(vai,t) if vai else 0
        return ho_(t,300,900,520,420,.3)+g(960,470,2.5,0,g(0,130,1,0,p('M-30,-60 h60 l10,120 h-80Z','#A9B498',5)+p('M-150,200 C-150,90 -80,50 0,50 C80,50 150,90 150,200 L160,400 H-160Z','#2B3350',6)))+g(960,470,2.4,-6+2*math.sin(t),D.mat_nhan(t,mat,mm)+(el(0,50,15,11*q,'#2A1A18',4) if q>.1 else ''))
    return f
def _so(t,u): return D.ao(t,0,-200,2.3,0,'#4A5A8A','#28345C',lech=True)+D.tay_tre(-520+260*em(u/2),250,1.0,-30+8*math.sin(t*2),.95,.25)
def _somui(t,u): return p('M-1000,-300 H1000 V700 H-1000Z','#4A5A8A',10)+''.join(ln(f'M{-700+i*88},{20+((i*37)%70)-30} l{50},{((i*53)%60)-30}',c='#C8D0E4',w=12) for i in range(16))+D.tay_tre(-820+900*em(u/2.4),330,1.4,-62,1.0,.2)
def _chandai(t,a,b): u=(t-a)*3.2; X=760+230*u_(t,a,b); return ho_(t,560,880,460,320)+mau('am',''.join(bchan(X+i*150,930-60*max(0,math.sin(u+i*3.14)),1.4,'#A9B498') for i in (0,1))+p(f'M{X-90:.0f},-40 H{X+240:.0f} L{X+262:.0f},620 Q{X+75:.0f},660 {X-112:.0f},620Z','#2B3350',11)+ln(f'M{X-106:.0f},590 Q{X+75:.0f},628 {X+256:.0f},590',c='#171C30',w=12))
def _tien(t,a,b): return _doisuong(t,a,b)
def _doisuong(t,a,b,sang=0.0,ao_='#2B3350',o=1.0,mat=.5):
    s=mau('dem',_suongao(t,960,704,.76,1.0,g(0,20,1.0,0,D.mat_nhan(t,mat,0)),ao_=ao_)); s=lap(o,s)
    v=sang*em(u_(t,a,b)); return s+Q.lung_(t,'pan2',640,1080,1.05,0,'dem')+Q.lung_(t,'in_lung',1290,1080,1.0,0,'dem')+suong_(t,980,.4)+f'<rect width="1920" height="1080" fill="#F2F0E0" opacity="{.28*v:.2f}"/>'+suong_(t+5,820,.5*v)
def _gapao(t,u): v=em((u-.2)/1.2); return D.tay_tre(-420+90*v,330-30*v,.95,-50,.9,.3)+D.tay_tre(420-90*v,330-30*v,.95,-130,.9,.3)+D.ao_gap(0,60,1.6)
def _aobac(t,a,b): v=em(u_(t,a,b)*1.6); return D.ao_gap(960,-140+250*v,1.35)+(D.tay_tre(780,-60+150*v,.7,70,.9,.3)+D.tay_tre(1150,-60+150*v,.7,110,.9,.3) if v<.98 else '')+el(960,170,260,20,'#000',0,'opacity=".3"')
def _macao(t,a,b): return ho_(t,300,900,520,420,.3)+mau('som',_suongao(t,960,1060,1.3,1.0,g(0,20,1.0,0,D.mat_nhan(t,.5,0)),ao_='#4A5A8A'))
def matsuong(t,u=1.0,cuoi=.5,nh=None):
    """khuôn mặt riêng của Sương: trẻ, mắt dài, tàn nhang, hai má hồng"""
    n=chop(t,6) if nh is None else nh; m=D.mat_nhan(t,0,0); q=f'<g opacity="{u:.2f}">'
    m=m.replace('#C3CBB0','#DCD8C0'); 
    for sx in(-1,1):
        x=sx*38; q+=ln(f'M{x-26},{-62-sx*2} Q{x},-76 {x+26},{-62+sx*2}',c='#3A3228',w=8)
        q+=(ln(f'M{x-24},-24 Q{x},-12 {x+24},-24',c='#1A1210',w=7) if n>.5 else p(f'M{x-26},-22 Q{x},-46 {x+26},-26 Q{x},-6 {x-26},-22Z','#FBF6E8',5)+el(x,-25,10,11,'#3E5A3A',3)+el(x+3,-29,3.5,3.5,'#fff',0))+el(x+sx*10,20,20,12,'#E08A70',0,'opacity=".45" filter="url(#r_mo3)"')+''.join(el(x-10+i*10,8+(i%2)*6,2.4,2.4,'#8A6A4A',0) for i in range(3))
    q+=ln('M0,-14 Q-10,14 2,18',c='#6A5A48',w=6)+(p(f'M-24,44 Q0,{52+22*cuoi:.0f} 24,44 Q0,{56+8*cuoi:.0f} -24,44Z','#7A3A34',5) if cuoi else ln('M-20,48 Q0,52 20,48',c='#7A3A34',w=6))+'</g>'
    toc=p('M-88,-30 C-110,-170 -60,-236 0,-236 C60,-236 110,-170 88,-30 C84,-90 60,-150 0,-156 C-60,-150 -84,-90 -88,-30Z','#2E3A2A',8)
    return m+f'<g opacity="{u:.2f}">{toc}</g>'+q
def _hienra(u0,u1,cuoi=.2,s_=2.5):
    def f(t,a,b):
        u=u0+(u1-u0)*em(u_(t,a,b)*1.2)
        return f'<ellipse cx="960" cy="480" rx="860" ry="560" fill="#F0E4B8" opacity="{.16+.14*u:.2f}" filter="url(#r_mo30)"/>'+g(960,480,s_,0,p('M-30,60 h60 l10,120 h-80Z','#CFCDB4',5)+p('M-150,330 C-150,220 -80,176 0,176 C80,176 150,220 150,330 L160,500 H-160Z','#4A5A8A',6)+ln('M-20,186 Q0,204 20,186',c='#28345C',w=7)+matsuong(t,u,cuoi))
    return f
def _chaome(t,a,b,o=0.0):
    v=em(u_(t,a,b)*1.1)*o; s=lap(1-v,mau('som',_suongao(t,1130,1010,1.15,.95,g(0,20,1.05,0,matsuong(t,1,1.0,1 if .35<u_(t,a,b)<.5 else 0)),ao_='#4A5A8A',nghieng=-5)))
    return s+mau('som',ron.nguoi('me',700,1000,1.4,bieu='cuoi',fy=-10,tp=(-60,0),liec=6))+f'<rect width="1920" height="1080" fill="#F6F2E0" opacity="{.35*v:.2f}"/>'+''.join(el(1130+130*math.sin(i*2.3+t)+40*v*math.cos(i),900-i*30-260*v,8,8,'#F6F2E0',0,f'opacity="{.8*v*(1-i/22):.2f}"') for i in range(20))
CAU[30]=[
 ('Lúc ấy mẹ tôi',goc('nhabep',_merara,(1.05,1080,620),(1.12,1040,620))),
 ('Trên tay mẹ',VR('nhabep',_aolech,x=960,y=560,loc='am')),
 ('Mẹ lòa',C('me','thuong','nhabep',s=2.7,y=500,loc='am')),
 ('Mẹ khâu suốt',VR('nhabep',_khau,x=940,y=560,loc='am')),
 ('Đường kim xiên',VR('nhabep',_somui0:=lambda t,u:p('M-1000,-300 H1000 V700 H-1000Z','#4A5A8A',10)+''.join(ln(f'M{-900+i*88},{20+((i*37)%70)-30} l{50},{((i*53)%60)-30}',c='#C8D0E4',w=12) for i in range(21)),x=960,y=540,loc='am',c0=(1.0,900,540),c1=(1.1,1020,540))),
 ('tay áo bên dài',VR('nhabep',_aolech,x=960,y=560,loc='am',c0=(1.2,760,500),c1=(1.2,1160,500))),
 ('Áo kia của nó',goc('nhabep',_duaao,(1.0,960,560),(1.06,960,560))),
 ('Áo này của con',goc('nhabep',_duaao,(1.45,800,640),(1.6,840,680))),
 ('Nó cúi xuống',goc('nhabep',_nhanao(.5),(1.0,960,560),(1.12,960,600))),
 ('Nó sờ cái áo',VR('nhabep',_so,x=960,y=560,loc='am')),
 ('Sờ từng mũi chỉ',VR('nhabep',_somui,x=960,y=540,loc='am')),
 ('Của em ạ',goc('nhabep',_nhanao(.9,.4,'TRONG'),(1.1,960,520),(1.25,960,500))),
 ('Của con',C('me','cuoi','nhabep',vai='ME',s=2.7,y=500,loc='am')),
 ('Tao đo theo',goc('nhabep',_chandai,(1.05,920,660),(1.15,1000,680))),
 ('Ông mo dặn',C('mo','thuong','bep_am',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Mà muốn tiễn',goc('ngoai',_doisuong,(1.0,960,560),(1.1,960,520))),
 ('Em tên là Sương',C('pan2','cuoi','san2_rang',vai='PAN',s=2.7,y=500,loc='som')),
 ('Sương ơi',goc('nhabep',_nhanao(1,.3),(1.15,960,520),(1.3,960,490))),
 ('Trả áo ấy cho',goc('ngoai',lambda t,a,b:_doisuong(t,a,b,.6),(1.1,960,540),(1.2,960,500))),
 ('Rồi về rừng',T('rung_tre',c0=(1.0,960,540),c1=(1.1,960,520),suong=(860,.5))),
 ('Nó đứng im',goc('ngoai',lambda t,a,b:_doisuong(t,a-9,b-8,.6),(1.3,960,460),(1.45,960,430),amb='im')),
 ('Rồi nó trả lại',VR('nhabep',_gapao,x=960,y=540,loc='am')),
 ('đặt lên bậc thứ',goc('bac_nu',_aobac,(1.2,960,360),(1.4,960,300))),
 ('Nó mặc áo mới',goc('nhabep',_macao,(1.0,960,560),(1.12,960,480))),
 ('Và trên cái chỗ',goc('nhabep',_hienra(0,.15,0),(1.0,960,560),(1.1,960,520))),
 ('hiện ra một khuôn mặt',goc('nhabep',_hienra(.15,1,0),(1.1,960,520),(1.15,960,500))),
 ('Mặt của nó',goc('nhabep',_hienra(1,1,.5),(1.15,960,500),(1.3,960,470))),
 ('Gà gáy',goc('san2_rang',lambda t,a,b:mau('som',H.ga(t,960,920,2.3,keu=a)),(1.1,960,640),(1.15,960,620))),
 ('Nó cười với mẹ',goc('nhabep',lambda t,a,b:_chaome(t,a,b),(1.1,940,580),(1.2,960,540))),
 ('rồi tan ra',goc('nhabep',lambda t,a,b:_chaome(t,a,b,1.0),(1.2,960,540),(1.1,960,540))),
]
TIENG[30]=[('Mẹ khâu suốt',.1,'vai',.05,0),('Nó sờ cái áo',.1,'vai',.05,0),('Tao đo theo',0,'buoc_go',.10,.2),('Rồi nó trả lại',.2,'vai',.07,0),('đặt lên bậc',.5,'vai',.05,0),('Gà gáy',.0,'ga',.13,.2),('rồi tan ra',0,'gio_rit',.06,0)]
# ================= 31 – CHÍN BẬC =================
def _leo(i0,i1,ao_=1): return lambda t,a,b:buoc_thang(t,a,b,i0,i1,da='#CDBBAC',quan='#14151F',uot=True,ls='dem')+(D.ao_gap(960,110,1.0) if ao_ else '')
def _hitvao(t,a,b):
    u=t-a; k=em((u-.7)/.35); return ho_(t,300,900,520,420,.3)+(_thannam(t,a,b,False,.2) if u<.7 else mau('lua',f'<g transform="translate(0,{-40*k:.0f})">'+vai_ao('trong',960,520,2.9)+f'<g transform="translate(960,520) scale(2.9)">{ron.mat_nguoi("trong",bieu="so",mo_mieng=1.0*(1-em((u-1.8)/1.0)),chop=0)}</g></g>'))
def _haivc(t,a,b,rut=0.0,vai=True,bieu='thuong',pan='buon'):
    v=em(u_(t,a,b)*2)*rut if rut else 0; q=70*(1-v) if rut else 12
    return ho_(t,560,880,460,320)+mau('am',ron.nguoi('pan',780,970,1.45,dang='quy',tp=(-70,-6) if rut else (-14,20),bieu=pan,fy=8 if pan=='buon' else 0,liec=6,mo_mieng=_mieng('PAN',t),chop=chop(t,3))+ron.nguoi('trong',1150+40*v,970,1.4,dang='quy',tt=(q,-10),bieu=bieu,liec=-6,mo_mieng=_mieng('IN',t),chop=chop(t,6)))
def _sogau(t,u): return D.ao(t,120,-760,2.6,0)+H.tay(-330+70*em(u/1.0),330,1.3,50,da='#E2B48E',ao='#2A3448',nam=.3)
def _ganhnuoc(xa=0):
    def f(t,a,b): u=u_(t,a,b); return mau('ngay',''.join(R.dung_lung(n,x,y,s,t+q,di=.9)+(VI.vay_uot(x,y,s,NV['in']['quan']) if n=='in' else '')+(H.ong_nuoc(x+70*s,y-240*s,.6*s) if n=='in' else '') for n,x,y,s,q in(('in',1180+20*u,880-40*u,.8-.1*u,0),('pan',640+30*u,1010-40*u,1.2-.12*u,.7))))+suong_(t,960,.15)
    return f
def _boruong(t,a,b): u=u_(t,a,b); return Q.lung_(t,'in',1010,900-30*u,.9,.8)+Q.lung_(t+.7,'pan',880,990-30*u,1.12,.8)+D.dom_dom(t)
def _tayra(t,u): v=em(u/1.3); return D.nam_tay(t,260*(1-v),40*(1-v),1.2,mo=1-em((u-1.3)/.6))
def _gia(t,a,b): return Q.lung_(t,'pangia',820,1000,1.25,.5)+Q.lung_(t+.6,'ingia',1060,1000,1.15,.5)+mau('dem',_ong('M880,790 L1000,790','#2A3448',26))+D.dom_dom(t)
CAU[31]=[
 ('Vợ tôi bước lên',goc('bac_nu',_leo(8,5,0),(1.0,960,560),(1.06,960,560))),
 ('Lần này tôi nghe',C('pan2','khoc','san2_rang',s=2.7,y=500,loc='som')),
 ('Bảy',goc('bac_nu',_leo(3,0),(1.1,960,400),(1.25,960,300))),
 ('Trong nhà',goc('nhabep',_thannamnho:=lambda t,a,b:_thannam(t,a,b,False,.15),(1.05,1040,660),(1.2,980,740))),
 ('Ín hít vào',goc('nhabep',_hitvao,(1.0,960,560),(1.1,960,560))),
 ('Em về rồi',C('trong','khoc','nhabep',vai='IN',s=2.8,y=500,loc='am')),
 ('Cái áo chàm nằm',goc('bep_am',lambda t,a,b:_haivc(t,a,b,bieu='khoc',pan='khoc'),(1.15,1040,620),(1.3,1120,620))),
 ('Tôi sờ gấu áo',VR('bep_am',_sogau,y=500,loc='am')),
 ('Khô rồi',VR('bep_am',_sogau2:=lambda t,u:_sogau(t,u+2),y=500,loc='am',c0=(1.35,820,640),c1=(1.5,800,660))),
 ('Trên vách có ba',goc('bep_am',lambda t,a,b:J._bongtuong(t,a,b,3),(1.0,1000,560),(1.05,1040,540),amb='nha_dem')),
 ('Ba cái bóng',goc('bep_am',lambda t,a,b:J._bongtuong(t,a,b,3),(1.25,1100,500),(1.3,1100,480),amb='nha_dem')),
 ('Anh buông tay em',goc('bep_am',lambda t,a,b:_haivc(t,a,b,1.0),(1.2,980,640),(1.35,1000,620),amb='im')),
 ('Anh buông',C('pan','buon','bep_am',vai='PAN',s=2.8,y=500,amb='im')),
 ('Tôi không nói gì',goc('bep_am',lambda t,a,b:_haivc(t,a,b),(1.05,960,620),(1.0,960,600),amb='im')),
 ('Lần này tôi không',C('pan','buon','bep_am',s=2.9,y=500,liec=5)),
 ('Suốt mùa măng',goc('ban',_ganhnuoc(),(1.05,960,620),(1.12,980,620))),
 ('Tôi đi sau',goc('ban',_ganhnuoc(),(1.4,760,720),(1.2,860,680))),
 ('Đến một đêm',goc('ruong_toi',_boruong,(1.0,960,560),(1.12,960,620))),
 ('có bàn tay thò',VR('ruong_toi',_tayra,y=560,loc='dem',c0=(1.0,960,540),c1=(1.12,960,540))),
 ('Bấm hai cái',VR('ruong_toi',Q._nam([.25,.62]),y=560,loc='dem',c0=(1.25,970,520),c1=(1.35,970,510),amb='im')),
 ('Tôi bấm lại',VR('ruong_toi',lambda t,u:g(0,0,1+.05*xung(u,(.4,.8)),0,D.nam_tay(t,0,0,1.2)),y=560,loc='dem',c0=(1.2,970,530),c1=(1.1,960,540))),
 ('Và từ đó tới già',goc('ruong_dem',_gia,(1.1,960,600),(1.0,960,540))),
]
TIENG[31]=[('Vợ tôi bước lên',0,'buoc_go',.11,0),('Bảy',0,'buoc_go',.12,0),('Ín hít vào',.62,'hit',.16,0),('Tôi sờ gấu',.2,'vai',.06,0),('Suốt mùa măng',0,'buoc',.06,0),('Đến một đêm',0,'de_gan',.05,.3)]
# ================= 32 – NÓI VỚI CẢ BẢN =================
def _hoiban(bieu='cuoi',quay=0,giua=True,xan=0):
    def f(t,a,b):
        s=''; ds=(('nam2',250,900),('chi',480,880),('nu3',700,870),('nam3',1230,870),('bacu2',1450,880),('lang',1690,900))
        for i,(n,x,y) in enumerate(ds): s+=ron.nguoi(n,x,y,1.05,bieu=bieu,liec=(960-x)/110 if not quay else (x-960)/80,fy=10 if quay else 0,chop=chop(t,i+2),mo_mieng=(.4+.4*math.sin(t*9+i*2) if bieu=='cuoi' else 0))
        if giua: s+=ron.nguoi('pan',960,1010,1.35,bieu='buon',fy=6,tt=(130,-40) if xan else (12,-8),mo_mieng=_mieng('PAN',t))
        return mau('ngay',s)
    return f
def _xantay(k0,k1,dau=5,mo=0.0): 
    def f(t,u):
        s=D.co_tay(t,-60,0,1.35,k0+(k1-k0)*em(u/1.2),dau=dau)
        if k1>k0: s+=H.tay(-420-300*em(u/1.2),-250,1.1,150,da='#E2B48E',ao='#2A3448',nam=.6)
        if mo: v=em((u-.4)/1.6); s=lap(1-v,s)+lap(v,D.co_tay(t,-60,0,1.35,1,dau=dau-1))
        return s
    return f
def _incua(t,a,b): return mau('ngay',ron.nguoi('in',1493,582,.62,bieu='thuong',chop=chop(t,3)))
def _daton(t,a,b): return mau('ngay',ron.nguoi('pan',720,1000,1.35,dang='quy',bieu='thuong',tp=(-70,0),liec=5)+ron.nguoi('in',1200,1000,1.3,dang='quy',bieu='thuong',tt=(60,0),liec=-5)+H.bat(960,900,.95,1.0))+mau('ngay',H.ong_nuoc(1040,880,.7))
def _canhchi(t,u): r=5*math.sin(t*1.4); return tre0+g(0,0,1,r,D.soi_chi('M0,-60 Q-30,40 10,120 T-6,330 M0,-60 Q40,30 36,110 T60,290',9).replace('#1A1418','#2E4AA0').replace('#5A5260','#8AA4E0')+p('M-30,-70 q30,-30 62,0 q10,34 -26,38 q-40,4 -36,-38Z','#2E4AA0',8)+ln('M-20,-60 l34,26 M18,-74 l-22,44',c='#16245A',w=7))
tre0=_ong('M-1100,-150 Q-200,-20 1100,-130','#6E8A48',44)+''.join(ln(f'M{x},{y} q14,30 0,56',c='#3A4A26',w=9) for x,y in((-620,-116),(-150,-92),(330,-94),(760,-126)))+''.join(p('M0,0 C50,-34 150,-34 230,20 C150,34 50,34 0,0Z','#4E7A3C',7).replace('<path',f'<path transform="translate({x},{y}) rotate({r_})"',1) for x,y,r_ in((-560,-70,60),(-480,-70,24),(420,-70,40),(520,-70,80),(800,-100,30)))
CAU[32]=[
 ('Hôm sau cả bản',goc('san2',_hoiban(),(1.0,960,580),(1.06,960,600))),
 ('Ai cũng khen',goc('san2',_hoiban(giua=False),(1.5,1420,640),(1.6,1460,630))),
 ('dám vào rừng đêm',C('nam2','cuoi','san2',s=2.6,y=500,loc='ngay')),
 ('Tôi xắn tay áo',VR('san2',_xantay(0,1),y=560,loc='ngay')),
 ('Năm dấu ngón tay',VR('san2',_xantay(1,1),y=560,loc='ngay',c0=(1.2,900,540),c1=(1.4,900,540))),
 ('Cháu không tuột tay',C('pan','khoc','san2',vai='PAN',s=2.7,y=500,loc='ngay')),
 ('Cháu buông tay vợ',C('pan','khoc','san2',vai='PAN',s=3.0,y=490,loc='ngay',c0=(1.05,960,540),c1=(1.15,960,520))),
 ('Không ai mắng',goc('san2',_hoiban('sung',0),(1.1,960,600),(1.2,960,600),amb='im')),
 ('Họ chỉ im',goc('san2',_hoiban('buon',1),(1.2,960,600),(1.05,960,580),amb='im')),
 ('Im như cái đêm',goc('bac_nu',J._gaisuong,(1.1,960,540),(1.3,960,480),amb='im')),
 ('Ín đứng ở cửa',goc('san2',_incua,(1.5,1380,560),(2.1,1470,500))),
 ('Cô ấy không cười',C('in','thuong','san2',s=2.8,y=500,loc='ngay')),
 ('Tối ấy tôi nhìn',VR('nhabep',_xantay(1,1),y=560,loc='lua')),
 ('Năm dấu',VR('nhabep',_xantay(1,1,5,1),y=560,loc='lua',c0=(1.15,900,540),c1=(1.3,900,540))),
 ('Mùa măng sau',goc('luy_tre',_daton,(1.05,960,640),(1.12,960,680))),
 ('Vòng măng ở đó',T('luy_tre',c0=(1.2,960,680),c1=(1.0,960,540))),
 ('Trên cành thấp nhất',VR('luy_tre',_canhchi,x=960,y=440,loc='ngay')),
 ('Nút buộc xiên xẹo',VR('luy_tre',_canhchi,x=960,y=440,loc='ngay',c0=(1.6,960,470),c1=(1.8,960,470))),
 ('y như đường kim',VR('nhabep',_khau,x=940,y=560,loc='am')),
]
TIENG[32]=[('Hôm sau cả bản',0,'xi_xao',.06,0),('Ai cũng khen',.2,'cuoi',.05,.4),('Tôi xắn tay',.1,'vai',.09,0),('Mùa măng sau',0,'la',.06,.2),('Trên cành thấp',0,'gio_rit',.04,0)]
# ================= 33 – CÁI ÁO THỨ NĂM =================
def _choxua(n,x,bieu='cuoi'): return lambda t,a,b:ho_(t,560,880,460,320)+f'<g opacity="{.5*(1-em(u_(t,a,b)*1.1)):.2f}" filter="url(#r_mo3)">'+mau('am',ron.nguoi(n,x,970,1.45,dang='quy',bieu=bieu))+'</g>'+mau('am',D.bat_nuoc(t,x,980,.55))
def _nhabon(t,a,b): return ho_(t,560,880,460,320)+mau('am',ron.nguoi('nam3',620,940,1.2,dang='quy',bieu='cuoi')+ron.nguoi('nu3',1330,940,1.15,dang='quy',bieu='cuoi')+ron.nguoi('pangia',860,980,1.35,dang='quy',bieu='cuoi',liec=4)+ron.nguoi('ingia',1100,980,1.3,dang='quy',bieu='cuoi',liec=-4))
def _giabuoc(t,a,b): return ho_(t,560,860,460,320)+mau('am',ron.nguoi('pangia',1000,900,1.5,dang='quy',tt=(46,-58),tp=(-46,58),bieu='thuong',fy=8,nghieng=4+2*math.sin(t*1.4),chop=chop(t,4)))+Q._buocao(t,a,b)
def _duanam(t,a,b): return ho_(t,560,880,460,320)+mau('am',ron.nguoi('pangia',720,980,1.45,dang='quy',tp=(-60,0),bieu='thuong',liec=6)+ron.nguoi('ingia',1180,980,1.4,dang='quy',tt=(70,-6),bieu='cuoi',liec=-6)+D.ao_gap(950,810,.75,'#4A5A8A'))
def _namao(t,a,b,phong=lambda u:0.0,cong=lambda u:0.0,goi=False):
    u=t-a; ph=phong(u); c=cong(u); s=''
    s+=mau('dem',''.join(tre(x,1010,430,20,'#4A5030','#14180C',x,la=False) for x in(210,1710))+D.don(120,1800,480,c*.5)+''.join(D.ao(t,360+i*300,494+(c*.6 if i in(3,4) else 0),.66,0,Q.MAUAO[i],nu=i%2==1) for i in range(4))+D.ao(t,1560,496+c*.9,.7,ph,'#4A5A8A','#28345C',lech=True))
    return s+suong_(t,960,.45)+suong_(t+8,760,.25)
def _aonam(ph): return lambda t,u:D.don(-1000,1000,-360,20*ph(u))+D.ao(t,0,-340+26*ph(u),1.9,ph(u),'#4A5A8A','#28345C',lech=True)
CAU[33]=[
 ('Dấu ngón tay cuối',VR('nha_ngay',lambda t,u:lap(1-em((u-.8)/1.8),D.co_tay(t,-60,0,1.35,1,dau=1))+lap(em((u-.8)/1.8),D.co_tay(t,-60,0,1.35,1,dau=0)),y=560,loc='ngay')),
 ('Mẹ tôi mất',goc('bep_am',_choxua('me',1000),(1.1,1000,640),(1.2,1000,660))),
 ('Ông mo Chựa',goc('bep_am',_choxua('mo',1000,'thuong'),(1.1,1000,640),(1.2,1000,660))),
 ('Vợ chồng tôi có',goc('bep_am',_nhabon,(1.05,980,620),(1.12,980,620))),
 ('Bây giờ đêm cuối',goc('bep_am',_giabuoc,(1.0,960,540),(1.08,940,600))),
 ('tôi là người buộc',VR('bep_am',Q._cannut,y=520,loc='am')),
 ('Nhà tôi bốn người',goc('bep_am',_nhabon,(1.25,980,640),(1.3,980,640))),
 ('Bốn cái áo',goc('bep_am',lambda t,a,b:Q._buocao(t,a,b,y=640,k=.72),(1.1,960,700),(1.15,1000,700))),
 ('Nhưng năm nào Ín',goc('bep_am',_duanam,(1.1,960,660),(1.3,960,700))),
 ('cái áo thứ năm',VR('bep_am',lambda t,u:D.ao(t,0,-200,1.9,0,'#4A5A8A','#28345C',lech=True),x=940,y=560,loc='am')),
 ('Tay áo bên dài',VR('bep_am',lambda t,u:D.ao(t,0,-200,1.9,0,'#4A5A8A','#28345C',lech=True),x=940,y=560,loc='am',c0=(1.4,600,430),c1=(1.4,1360,430))),
 ('Về ăn tết',goc('dau_ban',Q._goisuong('pangia','cuoi','PANGIA'),(1.0,960,560),(1.15,860,560))),
 ('Bốn cái áo kia',goc('dau_ban',lambda t,a,b:_namao(t,a,b),(1.0,960,560),(1.06,900,580))),
 ('Còn cái áo thứ năm',goc('dau_ban',lambda t,a,b:_namao(t,a,b),(1.3,1360,620),(1.6,1500,640),amb='im')),
 ('nó đã nặng rồi',VR('dau_ban',_aonam(lambda u:em(u/1.1)*(.55+.45*math.cos((u-1.1)*2.2)) if u<9 else 0),x=960,y=560,loc='dem',c0=(1.0,960,560),c1=(1.15,960,580),amb='im')),
]
TIENG[33]=[('Bây giờ đêm',0,'lua_gan',.06,-.3),('tôi là người buộc',.3,'vai',.07,0),('Về ăn tết',-.3,'gio_rit',.05,0),('Bốn cái áo kia',0,'gio_rit',.06,0),('nó đã nặng',.0,'tho_nang',.06,0),('nó đã nặng',.1,'tre_ket',.10,0)]
