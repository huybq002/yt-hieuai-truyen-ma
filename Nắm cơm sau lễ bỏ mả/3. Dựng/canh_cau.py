"""Góc máy theo TỪNG CỤM CHỮ của lời kể: CAU[đoạn] = [(cụm chữ, góc máy), …].
Góc máy bắt đầu đúng lúc người kể đọc tới cụm chữ đó. Hình phải cho thấy điều cụm chữ đang nói.
Cụm chữ chép y lời trong kịch bản (đủ dài để không nhầm), đúng thứ tự; cụm đầu tiên bắt đầu từ giây 0.
('…+0.8', …) = 0,8 giây sau cụm chữ (chỗ nghỉ có tiếng động mà chưa có lời)."""
from dao_dien import *
from canh_bang import P,lop,L,G,ONG,vet_trang,nam
import dao_dien as dd,hinh_tap as H,hinh_ron as R,ron

PHU=lambda c,o:f'<rect width="1920" height="1080" fill="{c}" opacity="{o}"/>'
def VR(bg,ve,**k):
    """cận đồ vật/hình rợn đã có màu sẵn (không nhuộm)"""
    k.setdefault('loc',''); return V(bg,ve,**k)
def MATMA(bg='nga_ba',vai=None,s=3.2,x=1010,y=560,che_=None,lia=0.0,hien=.3,to=.5,c0=(1.0,960,540),c1=(1.08,960,540),truot=None,mo_=1.0):
    """mặt ma mắt đục. che_: lớp vẽ đè (tượng, bụi cây); truot=(dx, giây): trượt ra từ sau vật che"""
    def than(t,a,b):
        u=t-a; z=am(vai,t) if vai else 0; dx=truot[0]*(1-em((u-.15)/truot[1])) if truot else 0; li=lia(u) if callable(lia) else lia
        m=f'<ellipse cx="{x}" cy="540" rx="560" ry="560" fill="#5F8894" opacity="{.36*em(u/.5):.2f}" filter="url(#r_mo30)"/>'
        m+=f'<g transform="translate({x+dx:.1f},{y+4*tho(t):.1f}) scale({s+to*em(u/(b-a)):.3f})"><g filter="url(#r_vien)"><g filter="url(#r_ban)">{R.than_ma(t)}</g></g></g>'
        m+=f'<g transform="translate({x+dx+3*z*math.sin(t*83):.1f},{y+4*tho(t):.1f}) scale({s+to*em(u/(b-a)):.3f}) rotate({-9+2.5*nhieu(t,.5,4):.2f})"><g filter="url(#sang)"><g filter="url(#r_vien)"><g filter="url(#r_ban)">{R.dau_duc(t,min(1.1,.12+1.5*z),li,mo_)}</g></g></g></g>'
        if che_: m+=dd._ve(che_,t,a,b)
        return m+PHU('#000',f'{.6*(1-em(u/hien)):.2f}')
    return goc(bg,than,c0,c1,d=SANG_MA)
tuong_=lambda x,y,s,**k:ron.tuong(x,y,s,tay='ha',moi=True,mat_mo=0,**k)
com_bat=lambda x,y,s=.62:lop(L(x,y+10,H.la(0,0,s*1.3),1,'dem'),L(x,y,H.bat(0,0,s,1),1,'dem'))
def dem(m): return f'<g filter="url(#f_dem)">{m}</g>'
CAU={}

# ================================================= ĐOẠN 16 – HỎI THĂM
def _boc_xa(t,a,b):   # tượng, tay xám luồn qua nách gỗ xuống bát cơm
    v=em((t-a-.5)/1.5); x2,y2=1190-330*v,770+150*v
    return R.lung_ma(t,1420,1010,.86)*0+ron.ma_doi(1480,1040+4*math.sin(t*1.3),1.1,tay='buong',cui=1,sang=0,mieng=0,ngoi=True)+dd.tay_xam(1400,690,1240,800,1190-330*v,770+110*v,1.35,140)+f'<g>{tuong_(1240,1080,1.42)}</g>'+dd.tay_xam(1205,735,(1205+x2)/2+30,(735+y2)/2+44,x2,y2,1.35,140)
nguoi_len_xa=lambda t,a,b:dd.nguoi1(t,a,b,P('len',300,850,.95,dang='quy',bieu='thuong',**ONG),'dem')
CAU[16]=[
 ('Đêm thứ tư',T('rung_dem',c0=(1.0,960,560),c1=(1.1,1000,600),truoc=lop(G(lambda t,u:suong_(t,820,.16)),G(lambda t,u:dem(R.dung_lung('len',1090+22*u,880-9*u,.92-.03*u,t,1,gui=True)))),
    sau=G(lambda t,u:dem(R.dung_lung('din',470+30*u,1120,1.75,t+.4,1))+R.bui(t,.6,8,.55)))),
 ('Lần này tôi phải',VR('rung_dem',lambda t,u:dem(R.vach_la(t,u)),y=560,c0=(1.0,960,540),c1=(1.14,960,500),tren=lambda t,a,b:R.bui(t,.35*em((t-a)/.9),3))),
 ('Chị không ra nhà mồ',T('mo_dem',c0=(1.0,900,560),c1=(1.08,1000,560),sau=G(lambda t,u:dem(R.dung_lung('len',1130+95*u,1000,1.25,t,1,gui=True))),suong=(860,.2))),
 ('Đến ngã ba suối',T('nga_ba',c0=(1.0,960,560),c1=(1.22,1040,640),truoc=G(lambda t,u:tuong_(1120,850,.62)),sau=G(lambda t,u:dem(R.dung_lung('len',560+60*u,960,1.0,t,1,gui=True))),suong=(740,.3),tren=vet_trang(1120,760,360,240,.2))),
 ('chị quỳ xuống trước',T('nga_ba',c0=(1.0,960,540),c1=(1.12,960,600),truoc=G(lambda t,u:tuong_(960,900,1.35)),sau=G(lambda t,u:dem(dd.nguoi_lung(t,'len',960,1130+90*(1-em(u/.5)),1.75))),tren=vet_trang(960,430,420,380,.2))),
 ('bức tượng+0.2',VR('nga_ba',lambda t,u:tuong_(0,330,2.3)+dem(H.la(0,330,2.2)+H.bat(0,250-70*em(u/.7),1.7,1)+H.tay(-330,430-70*em(u/.7),1.5,48,ao='#4A3A52',nam=.25)+H.tay(330,430-70*em(u/.7),1.5,-48,ao='#4A3A52',nam=.25,flip=True)),y=520,sang=('#8AB0C8',.2))),
 ('Sau lưng tượng có',T('nga_ba',c0=(1.0,960,560),c1=(1.2,1040,650),truoc=lop(nguoi_len_xa,G(lambda t,u:R.tuong_lung(650,980,1.3))),sau=G(lambda t,u:R.lung_ma(t,1180,1090,1.35)),tren=vet_trang(1180,640,460,360,.22))),
 ('Một cánh tay xám',T('nga_ba',c0=(1.05,1000,620),c1=(1.4,980,760),truoc=_boc_xa,sau=com_bat(850,970,.9),tren=vet_trang(1000,820,560,300,.18))),
 ('Bốc một nắm',VR('nga_ba',lambda t,u:(lambda k:dem(H.bat(-60,250,2.2,.8))+R.tay_boc(t,20+330*k,-120-230*k,1.9,em(u/.6),112+10*k,com=u>.4)+(R.hat_roi(t,40+200*k,150-120*k,10,1.6,300) if u>.7 else ''))(em((u-.75)/.5)),y=600,sang=('#8AB0C8',.32),c0=(1.0,960,540),c1=(1.12,980,540))),
 ('Tiếng nhai lạo xạo',VR('toi',lambda t,u:R.khung_mieng(t,u,1.0),y=560,c0=(1.0,960,540),c1=(1.16,960,570),tren=PHU('#081420',.34))),
 ('Từ từ thôi',C('len',bieu='cuoi',bg='nga_ba',vai='LEN',s=3.0,x=760,tren=vet_trang(760,430,520,420,.14),sau=G(lambda t,u:R.tay_boc(t,1640,860+8*math.sin(t*2),1.7,.6,212)))),
 ('Nghe chữ còn',VR('nga_ba',lambda t,u:dem(H.bat(-60,400,1.7,.6))+R.hat_roi(t,-30,150,5,.6,250)+R.tay_boc(t,60,-170,2.1,.8,100),y=560,sang=('#8AB0C8',.34),c0=(1.0,960,540),c1=(1.25,970,520))),
 ('Rồi từ sau lưng tượng',VR('nga_ba',lambda t,u:R.tay_boc(t,-40+190*em((u-.35)/.8),40,1.45,.55*em((u-1.0)/.5),-24,com=False)+tuong_(-120,1500,2.9),y=540,c0=(1.0,960,540),c1=(1.1,1040,520),tren=vet_trang(1250,500,380,420,.18))),
 ('một nửa khuôn mặt',MATMA(s=2.6,x=1130,y=400,truot=(-230,1.3),hien=.1,to=.2,lia=-.6,che_=G(lambda t,u:tuong_(840,2040,2.9)))),
 ('Da xám như tro',VR('toi',lambda t,u:f'<g transform="translate({-60-46*u:.0f},{120}) scale(8.4)"><g filter="url(#sang)">{R.dau_duc(t,.1,.2)}</g></g>',y=560,c0=(1.0,960,540),c1=(1.1,1000,540),tren=lambda t,a,b:PHU('#0A1620',.12)+R.tro_bay(t))),
 ('Môi tím',VR('toi',lambda t,u:R.khung_mieng(t,u,0,com=False),y=600,c0=(1.12,960,560),c1=(1.24,960,570),tren=PHU('#0A1620',.2))),
 ('Con mắt đục',VR('toi',lambda t,u:R.khung_mat(t,u,-1.2*(1-em((u-.15)/.5)),True,min(1,.35+em(u/.3))),y=540,c0=(1.0,960,540),c1=(1.3,960,540),tren=PHU('#0A1620',.14))),
 ('Đin à',MATMA(vai='KHOI_MA',s=2.35,x=985,y=400,che_=G(lambda t,u:R.bui(t,.35,8,1)),lia=0,to=.35)),
 ('Chị tôi quay phắt',T('nga_ba',c0=(1.5,960,600),c1=(1.62,960,560),sau=G(lambda t,u:dem(dd.nguoi_lung(t,'len',960,1120,2.0)) if u<.42 else dem(f'<g transform="translate({960+90*math.exp(-(u-.42)*9):.0f},500) scale({2.5+.5*em((u-.42)/.4):.2f})">{ron.mat_nguoi("len",bieu="so",liec=-6)}</g>'+dd.vai_ao('len',960,500,2.9)) if False else (lambda k:dem(dd.vai_ao('len',960,540,2.7)+f'<g transform="translate({960+120*math.exp(-k*9):.0f},540) scale({2.7*(1-.5*math.exp(-k*12)):.2f},2.9)">{ron.mat_nguoi("len",bieu="so",liec=-7*math.sin(k*3))}</g>'))(u-.42)))),
 ('Tôi thì hiểu',VR('rung_dem',lambda t,u:dem(R.bit_mieng(t,'din',4)),y=560,c0=(1.0,960,540),c1=(1.18,960,520),tren=lambda t,a,b:R.bui(t,.5,3,.8))),
 ('Đêm ấy mày ngủ',MATMA(vai='KHOI_MA',s=3.1,x=975,y=440,to=.35,hien=.2)),
 ('Tôi ngã lăn',T('nga_ba',c0=(1.0,900,600),c1=(1.12,960,700),sau=G(lambda t,u:(lambda v:dem(f'<g transform="translate({520+520*v:.0f},{560+230*v:.0f}) rotate({330*v-40:.0f})">{ron.nguoi("din",0,400,2.0,tt=(-60,-140),tp=(60,140),bieu="so",mo_mieng=.8)}</g>'+''.join(f'<ellipse cx="{500+i*90+240*v:.0f}" cy="{930+(i%3)*40-150*math.sin(3.14*kep(u*1.1-i*.08)):.0f}" rx="{26+i%4*9}" ry="{19+i%3*7}" fill="#4A5658" stroke="{K}" stroke-width="6"/>' for i in range(10))))(em(u/1.5))),tren=vet_trang(900,820,600,300,.2))),
 ('hai tay bịt tai',V('nga_ba',lambda t,u:R.bit_tai(t),y=560,loc='dem',sang=('#8AB0C8',.24),c0=(1.0,960,540),c1=(1.14,960,540))),
 ('Đá cào rách lưng',V('nga_ba',lambda t,u:R.lung_rach(t,u),y=600,loc='dem',sang=('#8AB0C8',.2),c0=(1.02,960,540),c1=(1.14,960,580))),
 ('Nó nhớ',VR('toi',lambda t,u:R.khung_mat(t,u,0,False),y=540,c0=(1.0,960,540),c1=(1.14,960,540),tren=PHU('#0A1620',.3))),
 ('Người mất rồi',T('cua',c0=(1.0,960,540),c1=(1.14,1000,500),sau=G(lambda t,u:f'<g filter="url(#f_lanh)">{R.dung_lung("khoi",900,1190,2.35,t,0,tay_go=1-max(math.exp(-((u-.47)/.05)**2),math.exp(-((u-.65)/.05)**2)))}</g>'),tren=PHU('#3A5E82',.18))),
 ('đứa nào giả vờ',VR('nha_toi',lambda t,u:f'<g filter="url(#f_lanh)"><g transform="rotate(-74) scale(3.5,3.7)">{ron.mat_nguoi("din",bieu="nham" if u<.62 or u>1.5 else "sung",liec=8)}</g>'+p('M-1000,120 C-560,60 -260,170 60,190 C400,200 700,120 1000,170 L1000,700 L-1000,700Z','#3E4A30',10)+R.net('M-960,156 C-540,100 -250,206 60,226 C400,236 690,156 960,204','#B85A3A',9,.7)+'</g>',y=500,c0=(1.0,960,540),c1=(1.16,940,520),tren=PHU('#3A5E82',.16))),
 ('Tôi sốt li bì',V('nha_ngay',lambda t,u:R.nam_sot(t),y=480,loc='som',c0=(1.0,960,540),c1=(1.12,960,500))),
 ('Trong cơn mê',VR('gam',lambda t,u:(lambda k:f'<g transform="translate(-330,-560)">'+p('M-120,-200 L130,-200 L118,1300 L-112,1300Z','#4A3626',12)+R.net('M-60,-200 q20,600 -4,1500 M40,-200 q-24,700 10,1500 M90,100 q-20,300 0,600','#2A1C12',9)+'</g>'+''.join(f'<circle cx="-190" cy="0" r="{60+430*v:.0f}" fill="none" stroke="#CFE4EA" stroke-width="{12*(1-v):.1f}" opacity="{.7*(1-v):.2f}"/>' for v in((u-2.01)/.5,(u-2.19)/.5) if 0<v<1)+R.nam_tay_ma(90-190*k,0,2.0,-8))(max(math.exp(-((u-2.01)/.05)**2),math.exp(-((u-2.19)/.05)**2))),y=540,c0=(1.0,960,540),c1=(1.14,900,540),sang=('#7E3A34',.3),tren=PHU('#3A0E10',.16))),
 ('Lần nào tôi cũng',V('nha_toi',lambda t,u:R.bat_day(t,max(0,u-1.05)),y=790,loc='dem',sang=('#8AB0C8',.2),c0=(1.0,960,540),c1=(1.12,960,520))),
 ('quờ tay tìm',V('nha_toi',lambda t,u:R.then_tan(t,u,9),y=520,loc='lanh',c0=(1.0,960,540),c1=(1.12,960,540))),
 ('Lần nào cũng quờ',V('toi',lambda t,u:R.then_tan(t,u,.55),y=520,loc='lanh',c0=(1.0,960,540),c1=(1.2,960,540),sang=('#4A6E86',.26))),
]

# ================= TIẾNG ĐỘNG ĐÚNG CHỮ =================
# TIENG[đoạn] = [(cụm chữ, trễ giây, tên tiếng, độ to, trái/phải −1..1), …]; phát đúng lúc đọc tới cụm chữ
TIENG={}
TIENG[16]=[('tôi lại đi theo',0,'la',.05,-.3),('phải thấy',0,'la',.06,.3),('Một cánh tay xám',.1,'ket',.05,.3),('rụt về',0,'la',.05,.4),('Tiếng nhai lạo xạo',.1,'nhai',.13,0),('Nghe chữ còn',.9,'nut',.05,.2),('từ sau lưng tượng',.2,'ket',.06,.3),
 ('nhìn thẳng vào',0,'tim',.16,0),('quay phắt',0,'whoosh',.09,0),('Tôi thì hiểu',0,'tim',.16,0),('Tôi ngã lăn',.2,'la',.10,-.2),('ngã lăn',.2,'chat',.08,.1),('lăn xuống',.35,'chat',.07,.3),('Đá cào',.1,'que',.09,0),('Nó nhớ',0,'tim',.18,0),
 ('mất rồi',0,'go',.10,.2),('hai tiếng gõ',0,'go',.17,0),('bật dậy',0,'la',.07,0),('vào khoảng không',0,'hu',.05,0)]
