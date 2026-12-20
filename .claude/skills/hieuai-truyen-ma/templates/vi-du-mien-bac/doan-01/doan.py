"""VÍ DỤ ~30 giây miền Bắc (ma giếng, bà cháu). Soi bóng: nay đã có xưởng Soi() trong dien.py."""
from dien import *
LOI=[
('KE','Bà tôi dặn,|đêm xuống, chớ soi mặt xuống giếng làng.', .5),
('KE','Đêm ấy bà ốm, thèm nước giếng.|Tôi xách gàu đi.', .5),
('KE','Mặt nước có hai cái bóng.|Một là tôi.|Một là người đàn bà, từ từ mở mắt.', .45),
('HON','Xuống đây… với ta…', .9),
('KE','Rồi bóng thứ ba hiện lên.|Là bà tôi.', 1.0),
('BA','Về đi cháu. Có bà đây.', .4, {'kg':'xa'}),
('KE','Tôi chạy về, thì bà đã mất.|Mà vạt áo bà, ướt đẫm nước giếng.', .6),
]
MO_DEN=TAT_DEN=True
DUOI=1.7
def moc(M):
    n=M.cau('Một là người'); h=M.het('Xuống đây')
    return dict(di=M.cau('Tôi xách'),mo=M.chu('mở',n)-.05,goi=M.cau('Xuống đây'),het=h+.12,ba3=M.cau('Rồi bóng'),hien=M.chu('hiện',M.cau('Rồi bóng'))-.1,mat=M.chu('mất'),uot=M.cau('Mà vạt'))
# ---------- đồ vật riêng ----------
def gau(x=0,y=0,s=1): # gàu gỗ đai tre, quai dây thừng; gốc = chỗ tay nắm
    return f'<g transform="translate({x},{y}) scale({s})">'+ln('M-27,50 Q0,-24 27,50',c='#B99A62',w=6)+p('M-34,48 L34,48 L26,104 Q0,112 -26,104Z','#8A5B35',7)+ln('M-31,64 Q0,72 31,64 M-28,90 Q0,98 28,90',c='#D0AE6C',w=5)+el(0,48,34,8,'#3A2416',5)+'</g>'
# ---------- góc máy ----------
DOM=[(700,640,120,50),(1250,760,130,50),(1480,860,120,40),(300,760,90,40),(1020,560,90,40)]
g_gieng=Toan('giengdem',(1.95,900,790),(2.25,880,810),lop=[('domdom',[(760,720,70,40),(1060,760,70,40),(1180,860,60,30)],9)])
def g_hai(t,a,b): # bà ngồi trên phản dặn cháu
    u=(t-a)/(b-a); d,s=dat_nguoi(t,[dict(nv='ti',x=1290,y=836,s=1.10,dang='ngoi',anh='lua_trai',fx=12,fy=-5,mat_='mo'),dict(nv='ba',x=1580,y=838,s=1.22,dang='ngoi',anh='lua_trai',noi='BA',fx=-12,fy=5)])
    return 'bactrong',giu(1.28+.10*em(u),1330,565),DD+quangdong('gd',950,740,620,'#FFA23E',.17+.05*nhieu(t,1.9,2))+d,rect(0,0,W,H,'url(#gd)')+dendau(t,950,776,.95)+s,{}
def g_om(t,a,b): # bà nằm ốm, cháu ngồi cạnh
    u=(t-a)/(b-a); d,s=dat_nguoi(t,[dict(nv='ti',x=1140,y=935,s=1.12,dang='quy',anh='lua_trai',fx=13,fy=4,mat_='buon',may_='lo',mieng_='buon')])
    d+=DD+anh('nb','lua_trai',26)+quangdong('gd',950,740,620,'#FFA23E',.17+.05*nhieu(t,1.9,2))
    return 'bactrong',giu(1.42+.10*em(u),1330,690),d,rect(0,0,W,H,'url(#gd)')+dendau(t,950,776,.95)+f'<g filter="url(#nb)">{nam(t,"ba",1445,790,1.2,mat_="gia",may_="lo",mieng_="buon",fx=-9,fy=3,chop=chop(t,61))}</g>'+s,{}
def g_di(t,a,b): # xách gàu ra giếng, đi bằng trượt + nhún
    u=(t-a)/(b-a); n=abs(math.sin(t*5.2)); x=1330-150*u; y=955-9*n
    d=DD+anh('ng','trang',26); s=f'<ellipse cx="{x:.0f}" cy="960" rx="72" ry="10" fill="#000" opacity=".4"/>'+f'<g filter="url(#ng)">'+dat('ti',round(x,1),round(y,1),1.15,fx=-13,fy=2,may_='lo',nghieng=-3+3*math.sin(t*5.2),tt=(34,8),tp=(-24,14),camt=f'<g transform="rotate({-42+5*math.sin(t*5.2):.1f})">{gau(0,4,1.15)}</g>',chop=chop(t,23))+'</g>'
    return 'giengdem',giu(1.50+.08*u,1120-50*u,760),d,ve_lop(t,[('domdom',DOM)])+s+troisuong(t,900,.12),{}
TOI_=dict(nv='ti',x=610,y=650,s=2.1,chim=False); HO=dict(nv='hon',x=1285,y=478,s=1.75,loc='lanh')   # ba bóng dưới giếng: xưởng Soi
def g_soi(t,a,b): return Soi([dict(HO,mo=None,ro=.85*em((t-a-.25)/.9),mieng_='buon'),TOI_])(t,a,b)
def g_hon(t,a,b): return Soi([dict(HO,mo=T['mo'],mieng_='buon',moc=[(T['mo'],dict(mieng_='thuong'))]),dict(TOI_,moc=[(T['mo'],dict(mat_='to',may_='lo',mieng_='noi3'))])],(1.44,1200,440),(1.62,1235,430))(t,a,b)
g_can=MaCan('matgiengmo','HON','hon')
BA_=dict(nv='ba',x=990,y=500,s=1.95,loc='am',mat_='gia',fx=-7,fy=4); SO=dict(TOI_,mat_='to',may_='lo',mieng_='buon',fx=10,fy=3)
def g_chan(t,a,b): k=em((t-T['hien'])/.9); return Soi([dict(HO,mo=T['mo'],ro=1-.55*k),dict(BA_,ro=k),SO],(1.06,960,500),(1.20,960,500))(t,a,b)
def g_laba(t,a,b): return Soi([dict(HO,mo=T['mo'],ro=.45-.45*em((t-a)/2)),dict(BA_,noi='BA'),SO],(1.60,930,460),(1.74,930,460))(t,a,b)
def g_mat(t,a,b): # bà nằm yên, cháu quỳ bên
    u=(t-a)/(b-a); d,s=dat_nguoi(t,[dict(nv='ti',x=noi(t,a,a+.9,1000,1140),y=930,s=1.12,dang='quy',anh='lua_trai',fx=13,fy=4,mat_='to',may_='lo',mieng_='noi3',moc=[(T['mat'],dict(mat_='buon',mieng_='buon'))])])
    d+=DD+anh('nb','lua_trai',26)+quangdong('gd',950,740,620,'#FFA23E',.13+.04*nhieu(t,1.9,2))
    return 'bactrong',giu(1.34+.14*em(u),1330,690),d,rect(0,0,W,H,'url(#gd)')+dendau(t,950,776,.95)+f'<g filter="url(#nb)">{nam(0,"ba",1445,790,1.2,mat_="nham",mieng_="thuong",fx=-6,fy=3)}</g>'+s,{}
def g_vat(t,a,b): # vạt áo nhỏ nước xuống nền
    u=(t-a)/(b-a); d=DD+quangdong('gv',420,420,900,'#F0983E',.26+.04*nhieu(t,1.9,2))+den_nv('vv',(.95,.88,.78),-40,0,.4,'#060409',40); w=6*math.sin(t*1.1)
    s=rect(0,0,W,H,'url(#gv)')
    s+='<g filter="url(#vv)">'+p('M300,250 H2000 V400 H240Z','#C9B17E',9)+''.join(ln(f'M{360+i*110},258 L{316+i*112},394',c='#A18A58',w=5) for i in range(16))+p('M240,400 H2000 V480 H240Z','#7A4E2C',10)
    s+=p(f'M700,330 L1240,330 C1262,470 {1282+w:.0f},590 {1290+w:.0f},690 Q{1150+w:.0f},742 {980+w:.0f},738 Q{800+w:.0f},736 {672+w:.0f},700 C{676+w:.0f},590 690,460 700,330Z','#7A4B33',11)
    s+=f'<path d="M688,530 C770,500 850,560 980,526 C1080,500 1180,552 1266,516 C{1280+w:.0f},590 {1286+w:.0f},650 {1290+w:.0f},690 Q{1150+w:.0f},742 {980+w:.0f},738 Q{800+w:.0f},736 {672+w:.0f},700 C{674+w:.0f},640 682,590 688,530Z" fill="#33201A" opacity=".72"/>'
    s+=ln(f'M985,340 C990,480 {982+w:.0f},600 {984+w:.0f},730',w=8)+''.join(ln(f'M{948+w*k:.0f},{y} h74',c='#4A2A1C',w=11) for y,k in((430,.2),(540,.5),(650,.8)))+ln(f'M800,400 C796,520 {790+w:.0f},600 {784+w:.0f},690 M1150,400 C1156,520 {1170+w:.0f},600 {1176+w:.0f},690',c='#4A2A1C',w=7)+ln(f'M{682+w:.0f},672 Q{980+w:.0f},738 {1282+w:.0f},662',c='#553020',w=9)
    s+=p('M180,-20 H2000 V330 C1800,392 1560,330 1380,372 C1180,410 960,344 760,384 C600,410 420,350 200,372Z','#3F5F78',11)+ln('M420,60 Q470,200 430,350 M900,40 Q960,190 930,350 M1420,40 Q1470,190 1430,350',c='#2C4558',w=8)
    s+='</g>'
    s+='<ellipse cx="975" cy="905" rx="330" ry="40" fill="#24404C" stroke="#17100F" stroke-width="8"/><ellipse cx="900" cy="896" rx="120" ry="10" fill="#FFD08A" opacity=".45"/>'
    for i,x in enumerate((735,900,1070,1225)):
        q=((t+.37*i)%1.25)/1.25; Y=742+(.0 if q<.35 else ((q-.35)/.65)**2*160); s+=f'<path d="M{x+w:.0f},{Y-26:.0f} q-15,26 0,36 q15,-10 0,-36z" fill="#BFE8F0" stroke="{K}" stroke-width="5" opacity="{1 if q<.97 else 0}"/>'
        s+=f'<ellipse cx="{x}" cy="900" rx="{20+90*q:.0f}" ry="{4+10*q:.0f}" fill="none" stroke="#CFE8EE" stroke-width="4" opacity="{.8*(1-q):.2f}"/>'
    return 'bacmo',giu(1.04+.08*em(u),960,560),d,s,{}
g_cuoi=Can('bacmo','ti',moc=[(0,dict(mat_='buon',may_='lo',mieng_='buon',fx=8,fy=8,nghieng=4))],x=900,s=3.3,L='lua_trai',quang_=(420,620,800,'#F08A34',.14))
g_cuoi0=g_cuoi
def g_cuoi(t,a,b): # thêm giọt nước mắt lăn
    n,c,d,s,o=g_cuoi0(t,a,b); q=kep((t-a-.2)/2.4); return n,c,d,s+f'<path d="M792,{515+95*q*q:.0f} q-15,26 0,36 q15,-10 0,-36z" fill="#D6F0F5" stroke="{K}" stroke-width="5" opacity="{em(q*6):.2f}"/>',o
def canh(M):
    c=M.cau
    return [(0,g_hai,'nha_den','tram'),(c('đêm xuống')+.5,g_gieng,'dem'),
        (c('Đêm ấy')-.3,g_om,'nha_den','am_nhe'),(c('Tôi xách')-.1,g_di,'dem','tram'),
        (c('Mặt nước')-.2,g_soi,'dem','cang'),(c('Một là người')-.1,g_hon),(T['goi']-.9,g_can),
        (c('Rồi bóng')-.3,g_chan,'dem','am_nhe'),(c('Là bà')-.1,g_laba,'dem','am'),
        (c('Tôi chạy')-.3,g_mat,'nha_den','am'),(T['uot']-.15,g_vat),(M.het('Mà vạt')-.75,g_cuoi)]
def ma(M): return [dict(mo=T['mo'],goi=T['goi'],toi=(T['het'],T['ba3']-.35))]
def tieng(M):
    c=M.cau; r=[('giot',c('đêm xuống')+1.0,None,.1),('sot',c('Đêm ấy')+.1,None,.2)]
    r+=[('buoc',T['di']+.1+.6*i,.07,.2-.1*i) for i in range(3)]+[('giot',c('Mặt nước')+.1,.12,0,dict(f=640)),('giot',c('Một là tôi')+.2,.07,-.2)]
    r+=[('giot',T['hien'],.09,0,dict(f=980)),('buoc',c('Tôi chạy')-.2,.10,-.3),('buoc',c('Tôi chạy')+.1,.11,-.1)]
    return r+[('giot',T['uot']+.5+1.1*i,.11,.1*(-1)**i,dict(f=720+70*i)) for i in range(4)]
def chu_man(M): return [(.5,5.6,['Truyện hư cấu, sáng tác để giải trí. Nhân vật và sự việc không có thật.','Địa danh, phong tục chỉ được dùng làm bối cảnh.'])]
