"""Đoạn 01 (thử 30 giây): mở đầu lên bản Khuổi Rặc → gặp Nhung → nhà sàn. Nền nhà sàn Tày CHƯA có: dùng nền Bắc Bộ tạm."""
from dien import *
LOI=[
 ('KE','Cuối tháng mười một năm ấy,|tôi ngồi xe khách từ tờ mờ sáng,|rồi đi bộ ba tiếng đường núi, mới tới bản Khuổi Rặc, xứ Lạng.',3.6),
 ('KE','Hôm đó là đám cưới của Nhung,|bạn học bốn năm sư phạm của tôi.',.5),
 ('NHUNG','Thu ơi! Sao mày lên muộn thế!|Tao tưởng mày bỏ tao rồi!',.6),
 ('KE','Nhung khoác tay tôi, kéo đi một mạch lên nhà.',.5),
 ('KE','Nhà chồng Nhung là nhà sàn bốn gian, nằm nửa lưng đồi.|Bước lên bậc thang cuối,|tôi thấy một cơn lạnh rất nhỏ chạy dọc sau gáy.',.8),
]
MO_DEN=True; TAT_DEN=True
DUOI=2.4
def moc(M): return dict()
# ---- góc máy
def g_duong(t,a,b): # Thu đi một mình trên đường núi, máy lùi
    u=(t-a)/(b-a); x=noi(t,a,b,700,1250); n=abs(math.sin(t*4.6))
    d,s=dat_nguoi(t,[dict(nv='thu',x=x,y=930-6*n,s=1.15,anh='ngay',nghieng=2*math.sin(t*4.6),tt=(30,10),tp=(-26,12),bong=True)])
    return 'langbac',giu(1.30-.20*em(u),x+80,640),d+DD,s+ve_lop(t,[('la',8)]),{}
g_xa=Toan('langbac',(1.0,960,540),(1.14,900,600),lop=[('la',7)],nguoi=[dict(nv='thu',x=1300,y=900,s=.9,anh='ngay',dang='dung',tt=(26,8),tp=(-24,10))])
def g_thu(t,a,b): return Can('langbac','thu',moc=[(0,dict(mat_='mo',may_='thuong',mieng_='thuong'))],x=900,s=3.0,L='ngay',tu=1.05,den=1.12)(t,a,b)
def g_nho(t,a,b): # hai cô bạn gặp nhau ở đầu cầu
    u=(t-a)/(b-a); d,s=dat_nguoi(t,[dict(nv='thu',x=1180,y=930,s=1.25,anh='ngay',flip=True,fx=-8,fy=2),dict(nv='nhung',x=noi(t,a,a+.5,420,880),y=930,s=1.25,anh='ngay',noi='NHUNG',mat_='cuoi' if False else 'mo',fx=8,fy=2)])
    return 'langbac',giu(1.15+.06*em(u),1020,640),d+DD,s,{}
g_nhung=Can('langbac','nhung','NHUNG',x=920,s=3.0,L='ngay',tu=1.05,den=1.12)
def g_keo(t,a,b): # Nhung khoác tay kéo đi
    u=(t-a)/(b-a); n=abs(math.sin(t*5)); x=noi(t,a,b,600,1500)
    d,s=dat_nguoi(t,[dict(nv='nhung',x=x+120,y=930-5*n,s=1.2,anh='ngay',tt=(30,6),tp=(-24,10),nghieng=2*math.sin(t*5)),dict(nv='thu',x=x,y=930-4*n,s=1.2,anh='ngay',tt=(26,8),tp=(-24,10),nghieng=-2*math.sin(t*5))])
    return 'langbac',giu(1.22,x+60,640),d+DD,s,{}
g_nha=Toan('langbac',(1.02,960,560),(1.18,1100,520),lop=[('suong',760,.16)],nguoi=[dict(nv='thu',x=800,y=930,s=1.0,anh='ngay',dang='dung')])
g_lanh=Can('bactrong','thu',moc=[(0,dict(mat_='mo',mieng_='thuong')),(0.0,dict())],x=900,s=3.3,L='lua_trai',tu=1.06,den=1.16,quang_=(420,600,760,'#7BA2C0',.12))
def canh(M):
    c=M.cau
    return [(0,g_duong,'ngay','mo'),(c('rồi đi bộ')-.1,g_xa,'ngay'),(c('Hôm đó')-.2,g_duong,'ngay'),(c('bạn học')+.2,g_thu,'ngay'),
        (c('Thu ơi')-.2,g_nho,'ngay','am_nhe'),(c('Tao tưởng')-.1,g_nhung,'ngay'),
        (c('Nhung khoác')-.2,g_keo,'ngay','am_nhe'),(c('Nhà chồng')-.2,g_nha,'ngay','tram'),(c('Bước lên')-.2,g_lanh,'nha_den','cang'),(c('Bước lên')+1.6,g_thu,'nha_den')]
def ma(M): return []
def tieng(M): return [('buoc',c,.07,.0) for c in [M.cau('Cuối tháng')+.6+.5*i for i in range(6)]]
def chu_man(M): return [(.5,3.4,['Truyện hư cấu, sáng tác để giải trí. Nhân vật và sự việc không có thật.','Địa danh, phong tục chỉ được dùng làm bối cảnh.'])]
