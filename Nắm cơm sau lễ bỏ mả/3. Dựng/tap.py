"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Nắm cơm sau lễ bỏ mả'
# Giọng VieNeu (người dùng đã chốt), xử lý như tập “Đứa em cõng về”
def _v(goc,giong,**k): return vai(goc,ncc='VieNeu',giong=giong,**k)
VAI={'KE':_v('KE','Thiện Minh',cao=1.0,nhip=.82),
     'KHOI':_v('TRAI','Quốc Tuấn',ten='ANH KHƠI',cao=.99,nhip=.92,kg='phong'),          # anh còn sống
     'KHOI_MA':_v('MA','Quốc Tuấn',ten='ANH KHƠI',cao=.93,nhip=.86,kg='xa'),            # anh đã chết
     'DIN':_v('TRAI','Hải Đăng',ten='ĐIN',cao=1.08,nhip=.93,kg='phong'),
     'LEN':_v('TRAI','Ngọc Huyền',ten='CHỊ LEN',cao=1.0,nhip=.9,kg='phong'),
     'NE':_v('TRE','Trúc Ly',ten='BÉ NÊ',cao=1.12,nhip=.92),
     'NE_LON':_v('TRAI','Trúc Ly',ten='NÊ',cao=1.0,nhip=.92),
     'ME':_v('TRAI','Ngọc Linh',ten='MẸ',cao=.97,nhip=.88),
     'KHA':_v('TRAI','Thanh Bình',ten='ÔNG KHA',cao=.95,nhip=.86),
     'LANG':_v('TRAI','Phạm Tuyên',ten='NGƯỜI LÀNG',cao=1.0,nhip=.92,kg='ngoai'),
     'MEKHA':_v('MA','Ngọc Linh',ten='MẸ ÔNG KHA',cao=.95,nhip=.84,kg='xa'),
     'CHAKHA':_v('MA','Phạm Tuyên',ten='CHA ÔNG KHA',cao=.95,nhip=.86,kg='xa')}
# ---------- nhân vật ----------
them_nv('len',goc='congai',ten='Chị Len',ao='#4A3A52',ao2='#2E2436')
them_nv('len_gia',goc='len',toc='#5C5458',mat_gia=1,may_mau='#8A8286',ao='#3E3444',ao2='#2A2230',da='#E8C4A8')
them_nv('din',goc='thanh',ten='Đin',ao='#4E5C54',ao2='#35403A',khan=None,toc_kieu='dan_ong',cao=.92)
them_nv('din_nho',goc='din',cao=.66,ao='#6A6A4A',ao2='#4A4A34')
them_nv('din_gia',goc='din',toc='#7E7A74',da='#DDB896',gia=1,mat_gia=1,may_mau='#D8D4CA',ao='#3E4A52',ao2='#2A343C')
them_nv('khoi',goc='cha',ten='Anh Khơi',ao='#7A4A30',ao2='#55311E',rau=None,cao=1.05)
them_nv('me',goc='ma',ten='Mẹ',ao='#2E3448',ao2='#1F2434',khan=None,not_ruoi=0,mat_gia=1,may_mau='#4A4246',da='#E6BE9E')
them_nv('kha',goc='onggia',ten='Ông Kha',ao='#3A2E28',ao2='#271E1A')
them_nv('kha_nho',goc='mot',ten='Kha lúc nhỏ',ao='#5A4A3A',ao2='#3E3228',cao=.66)
them_nv('mekha',goc='ma',ten='Mẹ ông Kha',ao='#22242C',ao2='#15161C',khan=None,not_ruoi=0,da='#E4D2C0')
them_nv('chakha',goc='cha',ten='Cha ông Kha',ao='#46403A',ao2='#2E2A26',rau=None)
them_nv('ne',goc='begai',ten='Bé Nê',cao=.56,ao='#A8463C',ao2='#77302A',quan='#24222A')
them_nv('ne_lon',goc='congai',ten='Nê',ao='#8A3A34',ao2='#5E2824',cao=.95)
them_nv('khach',goc='thanh',ten='Người khách',ao='#56503E',ao2='#3A362A',khan=None,toc_kieu='dan_ong')
them_nv('lang',goc='cha',ten='Người làng',ao='#2F3440',ao2='#1F232C')
them_nv('lang2',goc='cha',ten='Người làng',ao='#43352E',ao2='#2C231E',rau=None,cao=.95)
them_nv('ba',goc='batu',ten='Bà cụ',ao='#332C3A',ao2='#221D28')
them_nv('co',goc='ma',ten='Người đàn bà',ao='#5A2E2A',ao2='#3E1F1C',khan=None,not_ruoi=0)
NEN_NGAY=('lang','san','san_som','san_chieu','nha_ngay','bepam','suoi','duong_chieu','duong_ngay','goc_cay','mo_cu','mo_ngay','le_sang','rao','choi','rang')
THANG_NHAC='nui'
# Giọng đọc “đẽo” nghe thành từ tục; giọng miền Nam đọc hỏi = ngã nên viết “đẻo” khi tạo giọng, phụ đề vẫn “đẽo”
DOC={'đẽo':'đẻo','Đẽo':'Đẻo'}
HAT_NHAC=83
