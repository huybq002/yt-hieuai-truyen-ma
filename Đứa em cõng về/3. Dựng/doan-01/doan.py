"""Đoạn 1 – Tiếng huýt trọn (trọn đoạn, lời đúng kịch bản)."""
from dien import *
LOI=[
('KE','Nửa đêm, em gái tôi|ngồi dậy huýt sáo.', 2.1),
('KE','Ba nốt. Cao, cao hơn,|rồi thả xuống.', .8),
('KE','Tròn trịa.|Không hụt một chút nào.', .4),
('KE','Tôi nằm cứng người trên phản.|Mồ hôi lạnh chảy ngược vào tai.', 1.0),
('KE','Vì em gái tôi,|từ lúc sinh ra cho đến đêm ấy,|chưa một lần nào huýt được nốt cuối.', .5),
('KE','Nó ngồi ở góc nhà,|quay mặt vào vách.', 1.2),
('KE','Cái lưng nhỏ xíu.|Cái áo chàm mẹ mới thay chiều nay.', .4),
('KE','Hai ngày trước,|chính tôi cõng nó từ trên núi về.', .7),
('KE','Cả bản ra đón.|Mẹ tôi khóc đến ngất.', .3),
('KE','Rồi từ ngoài nương,|rất xa, có tiếng đáp.', 1.1),
('KE','Cũng ba nốt ấy.|Cũng tròn trịa như thế.', 1.6),
('KE','Vai nó rung lên.|Nó đang cười.', 1.0),
('ME','May à. Khuya rồi,|vào nằm với mẹ.', 1.4),
('KE','Nó bò vào lòng mẹ tôi.', 1.0),
('KE','Mẹ tôi ôm chặt nó,|vùi mặt vào tóc nó, ngủ tiếp.', .3),
('KE','Còn nó thì không ngủ.', .8),
('KE','Qua vai mẹ, hai con mắt nó mở,|nhìn thẳng sang chỗ tôi.', .3),
('GIA','Anh ơi.', 1.3),
('KE','Em tôi không biết nói.', 1.8),
('KE','Bây giờ tôi đã già.|Chuyện năm mười bốn tuổi,|tôi chưa kể trọn cho ai nghe.', 2.0),
('KE','Vì muốn hiểu cái đêm ấy,|phải kể từ trước đó.', .7),
('KE','Từ cái tát của tôi.', .8),
]
MO_DEN=TAT_DEN=True
DUOI=2.0
def moc(M):
    return dict(dap=M.het('Rồi từ ngoài')+.15, anh=M.cau('Anh ơi'), cuoi=M.cau('Em tôi không'))
def lung(t,x,y,s,rung=0):
    """đứa bé ngồi quay lưng vào người xem"""
    q=rung*math.sin(t*38)*4
    m=f'<g transform="translate({x+q:.1f},{y+1.5*tho(t):.1f}) scale({s})">'
    m+=el(0,4,120,18,'#000',0,'opacity=".4"')+p('M-92,0 C-112,-24 -70,-44 0,-44 C70,-44 112,-24 92,0Z','#232535',8)
    m+=p('M-42,-168 C-70,-140 -78,-80 -72,-30 Q0,-8 72,-30 C78,-80 70,-140 42,-168Z','#34406A',9)+ln('M-70,-44 Q0,-22 70,-44',c='#B8453C',w=10)+ln('M0,-150 V-52',c='#27304E',w=6)
    m+=f'<g transform="translate(0,-232) rotate({rung*math.sin(t*19)*2:.2f})">'+p('M-112,30 C-132,-70 -74,-122 0,-122 C74,-122 132,-70 112,30 C118,62 96,86 66,80 C30,94 -30,94 -66,80 C-96,86 -118,62 -112,30Z','#171012',9)+ln('M0,-116 Q-6,-30 0,30',c='#4A3A40',w=5)+''.join(f'<circle cx="{a}" cy="22" r="13" fill="#C9433F" stroke="#17100F" stroke-width="6"/>' for a in(-86,86))+'</g>'
    return m+'</g>'
def nen_lua(t): return DD+quangdong('gd',1122,900,760,'#FF8A2E',.13+.05*nhieu(t,1.9,2))
def g_toan(t,a,b): # cả gian nhà: mẹ ngủ trên phản, nó ngồi quay mặt vào vách
    u=(t-a)/(b-a)
    s=rect(0,0,W,H,'url(#gd)')+anh_('nb',nam(0,'me',1500,800,1.15,mat_='nham',mieng_='thuong'))+anh_('nl',lung(t,520,930,1.15))
    return 'nhamong',may(u,(1.04,960,560),(1.22,800,640)),nen_lua(t)+anh('nb','lua_xa',26)+anh('nl','lua_phai',26),s,{}
def anh_(i,x): return f'<g filter="url(#{i})">{x}</g>'
def g_lung(t,a,b,rung=0): # cận lưng
    u=(t-a)/(b-a)
    return 'nhamongmo',may(u,(1.05,960,560),(1.17,960,540)),nen_lua(t)+anh('nl','lua_phai',26),rect(0,0,W,H,'url(#gd)')+anh_('nl',lung(t,960,990,2.3,rung)),{}
def g_rung(t,a,b): return g_lung(t,a,b,em((t-a-.6)/.5))
g_pao=Can('nhamongmo','pao',moc=[(0,dict(mat_='to',may_='lo',mieng_='buon',fx=-12,fy=2))],x=1080,s=3.0,L='lua_phai',quang_=(1500,900,800,'#C8601E',.14),tu=1.04,den=1.16)
def g_nuong(t,a,b): # ngoài nương, không có ai
    u=(t-a)/(b-a); s=domdom(t,[(520,700,60,40),(1380,660,50,40)],7)+troisuong(t,620,.16)+troisuong(t+40,820,.10)
    o=.75*em((t-T['dap'])/.6)  # bóng nhỏ đứng trong sương, hiện ra cùng tiếng đáp
    b=f'<g transform="translate(1330,742) scale(.62)" opacity="{o:.2f}">'+p('M-46,0 C-60,-70 -40,-130 -20,-140 C-60,-170 -46,-236 0,-236 C46,-236 60,-170 20,-140 C40,-130 60,-70 46,0Z','#0B1119',5)+'<circle cx="-14" cy="-188" r="6" fill="#CFF3EA"/><circle cx="14" cy="-188" r="6" fill="#CFF3EA"/></g>'
    return 'nuong',may(u,(1.05,900,560),(1.45,1300,620)),DD,b+s,{}
g_cuoi_=Can('nhamongmo','may',vai='GIA',moc=[(0,dict(mat_='to',may_='thuong',mieng_='cuoi',fx=0,fy=0,chop=0,nghieng=11))],x=960,s=3.9,L=((.62,.70,.82),60,.5),tu=1.08,den=1.30)
def g_gia(t,a,b):
    n,c,d,s,o=g_cuoi_(t,a,b); return n,c,d,s,o
g_cuoi2=Can('nhamongmo','pao',moc=[(0,dict(mat_='to',may_='lo',mieng_='noi3',fx=0,fy=0,chop=0))],x=960,s=4.2,L=((.66,.70,.82),50,.5),tu=1.10,den=1.22)
def tren_phan(t,a,b): # cận cậu bé nằm trên phản
    u=(t-a)/(b-a); d=anh('np','lua_phai',26)
    x=rect(0,0,W,H,'url(#gd)')+f'<g filter="url(#np)">{nam(t,"pao",700,720,2.6,mat_="to",may_="lo",mieng_="buon",fx=10,fy=0,chop=chop(t,41))}</g>'
    return 'nhamongmo',may(u,(1.04,960,560),(1.20,800,580)),nen_lua(t)+d,x,{}
g_khoc=Can('nhamongmo','me',moc=[(0,dict(mat_='nham',may_='lo',mieng_='buon',fx=-4,fy=6,nghieng=9))],x=900,s=2.9,L='lua_phai',quang_=(1500,900,800,'#C8601E',.14))
g_me=Can('nhamongmo','me',vai='ME',moc=[(0,dict(mat_='nham',may_='thuong',mieng_='thuong',fx=-10,fy=2,nghieng=-8))],x=1000,s=2.8,L='lua_phai',quang_=(1500,900,800,'#C8601E',.14))
def om(t,a,b,mo=0,gan=0): # mẹ đắp chăn ôm nó, nó nhìn qua vai mẹ
    u=(t-a)/(b-a); vao=1 if mo else em((t-a)/2.4)
    k=anh('nm','lua_phai',26)+anh('nc','lua_phai' if not mo else ((.66,.72,.84),40,.5),26)
    con=f'<g filter="url(#nc)"><g transform="translate({noi(t,a,a+2.4,1650,1270) if not mo else 1270:.0f},{noi(t,a,a+2.4,620,545) if not mo else 545:.0f}) scale(1.65)">{dau("may",mat_="to" if mo else "nham",mieng_="thuong",chop=0,giot=False)[0]}</g></g>'
    me=f'<g filter="url(#nm)">{nam(t,"me",960,760,2.5,mat_="nham",mieng_="thuong",fx=-14,fy=4,nghieng=-12)}</g>'
    cam=(1.06,960,560),(1.18,1040,560)
    if gan: cam=(1.55,1180,560),(1.95,1230,540)
    return 'nhamongmo',may(u,*cam),nen_lua(t)+k,rect(0,0,W,H,'url(#gd)')+con+me,{}
def g_vao(t,a,b): return om(t,a,b)
def g_ngu(t,a,b): return om(t,a+.0-3,b)
def g_vai(t,a,b): return om(t,a,b,1)
def g_vai2(t,a,b): return om(t,a,b,1,1)
def g_matdo(t,a,b): # cận đôi mắt, hai chấm than đỏ
    u=(t-a)/(b-a); s=9.5+.9*em(u); d=anh('nm2',((.34,.36,.48),0,0),40)+quangdong('gr',960,500,900,'#C8401E',.10+.03*nhieu(t,2,3))
    x=rect(0,0,W,H,'#08060A')+f'<g filter="url(#nm2)"><g transform="translate(960,560) scale({s:.2f})">{dau("may",mat_="to",mieng_="thuong",chop=0,giot=False)[0]}</g></g>'+rect(0,0,W,H,'url(#gr)')
    x+=''.join(f'<circle cx="{960+i*39*s:.1f}" cy="{560-6*s:.1f}" r="{3.2*s:.1f}" fill="#FF3B1E" opacity="{.75+.2*nhieu(t,3,2):.2f}"/>' for i in(-1,1))
    return 'nhamongmo',(1.0,960,540),d,x,{}
g_gia_ke=NguoiKe(nen='nhamongmo',ten='paogia')
def canh(M):
    c=M.cau
    return [(0,g_toan,'nha_den','mo'),(c('Nửa đêm')+1.3,g_lung,'nha_den','tram'),
        (c('Ba nốt')-.2,g_pao),(c('Tròn trịa')-.2,g_lung),
        (c('Tôi nằm')-.4,tren_phan),(c('Mồ hôi')-.2,g_pao),(c('Vì em gái')-.2,g_lung),(c('chưa một lần')-.1,tren_phan,'nha_den','tram'),
        (c('Nó ngồi ở góc')-.4,g_toan),(c('Cái lưng')-.2,g_lung),
        (c('Hai ngày')-.3,g_pao),(c('Cả bản')-.2,g_toan),(c('Mẹ tôi khóc')-.15,g_khoc,'nha_den','am_nhe'),
        (c('Rồi từ ngoài')-.5,g_nuong,'dem','cang'),(T['dap']+1.1,g_lung,'nha_den','cang'),
        (c('Cũng tròn')-.2,g_pao),(c('Vai nó')-.4,g_rung),
        (c('May à')-.5,g_me,'nha_den','mo'),(c('Nó bò')-.3,g_vao),(c('Mẹ tôi ôm')-.1,g_ngu),
        (c('Còn nó thì')-.3,g_vai,'nha_den','tram'),(c('Qua vai')-.2,g_vai2),(c('nhìn thẳng')-.1,tren_phan),
        (T['anh']-.55,g_gia,'im','im'),(T['cuoi']-.45,g_matdo,'nha_den','mo'),
        (c('Bây giờ')-.8,g_gia_ke,'nha_den','am'),(c('Chuyện năm')-.1,g_pao),(c('tôi chưa kể')-.1,g_gia_ke),
        (c('Vì muốn')-.2,g_nuong,'dem','am'),(c('phải kể')-.1,g_gia_ke,'nha_den','am'),(c('Từ cái tát')-.2,g_lung,'nha_den','im')]
def tieng(M):
    c=M.cau
    return [('huyt',.25,.14,-.1),('cu',c('Rồi từ ngoài')-.35,.035,-.6),('huyt',T['dap'],.045,.6,dict(f=1400)),('sot',c('Vai nó')+.3,.05),('sot',c('Nó bò')+.2,.05),
            ('tram',T['anh']+.75,.14),('tram',T['cuoi']-.45,.10)]
def chu_man(M): return [(.5,5.6,['Truyện hư cấu, sáng tác để giải trí. Nhân vật, sự việc và luật về ma không có thật.','Địa danh, phong tục chỉ được dùng làm bối cảnh.'])]
