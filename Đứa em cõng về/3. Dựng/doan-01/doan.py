"""Đoạn thử 30 giây: mở đầu 'Đứa em cõng về' – tiếng huýt trọn."""
from dien import *
LOI=[
('KE','Nửa đêm, em gái tôi|ngồi dậy huýt sáo.', 2.1),
('KE','Ba nốt. Tròn trịa.|Không hụt một chút nào.', 1.2),
('KE','Mà em tôi, từ bé đến lúc ấy,|chưa một lần huýt được nốt cuối.', .8),
('KE','Rồi ngoài nương,|có tiếng đáp.', 1.0),
('KE','Vai nó rung lên.|Nó đang cười.', 2.4),
('GIA','Anh ơi.', 1.3),
('KE','Em tôi không biết nói.', 1.5),
]
MO_DEN=TAT_DEN=True
DUOI=2.0
def moc(M):
    return dict(dap=M.het('Rồi ngoài')+.15, anh=M.cau('Anh ơi'), cuoi=M.cau('Em tôi không'))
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
def canh(M):
    c=M.cau
    return [(0,g_toan,'nha_den','mo'),(c('Nửa đêm')+1.3,g_lung,'nha_den','tram'),
        (c('Ba nốt')-.2,g_pao),(c('Không hụt')-.1,g_lung),
        (c('Mà em tôi')-.3,g_pao,'nha_den','tram'),(c('chưa một lần')-.1,g_toan),
        (c('Rồi ngoài')-.3,g_nuong,'dem','cang'),(T['dap']+1.2,g_lung,'nha_den','cang'),
        (c('Vai nó')-.2,g_rung),(T['anh']-.55,g_gia,'im','im'),
        (T['cuoi']-.35,g_cuoi2,'nha_den','mo')]
def tieng(M):
    return [('huyt',.25,.14,-.1),('huyt',T['dap'],.045,.6,dict(f=1400)),('sot',M.cau('Vai nó')+.3,.05),
            ('tram',T['anh']+.75,.16)]
def chu_man(M): return [(.5,5.6,['Truyện hư cấu, sáng tác để giải trí. Nhân vật, sự việc và luật về ma không có thật.','Địa danh, phong tục chỉ được dùng làm bối cảnh.'])]
