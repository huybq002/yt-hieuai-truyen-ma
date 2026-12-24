"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Nắm cơm sau lễ bỏ mả'
# Giọng VieNeu (người dùng đã chốt), xử lý như tập “Đứa em cõng về”
VAI={'KE':vai('KE',cao=1.0,nhip=.82,ncc='VieNeu',giong='Thiện Minh'),
     'KHOI':vai('MA',ten='ANH KHƠI',cao=.93,nhip=.86,kg='xa',ncc='VieNeu',giong='Quốc Tuấn'),
     'DIN':vai('MA',ten='ĐIN',cao=1.08,nhip=.95,kg='ap',ncc='VieNeu',giong='Hải Đăng')}
them_nv('len',goc='congai',ten='Chị Len',ao='#4A3A52',ao2='#2E2436')
them_nv('din',goc='thanh',ten='Đin',ao='#4E5C54',ao2='#35403A',khan=None,toc_kieu='dan_ong',cao=.92)
them_nv('khoi',goc='cha',ten='Anh Khơi',ao='#7A4A30',ao2='#55311E',rau=None,cao=1.05)
THANG_NHAC='nui'
# Giọng đọc “đẽo” nghe thành từ tục; giọng miền Nam đọc hỏi = ngã nên viết “đẻo” khi tạo giọng, phụ đề vẫn “đẽo”
DOC={'đẽo':'đẻo','Đẽo':'Đẻo'}
HAT_NHAC=83
