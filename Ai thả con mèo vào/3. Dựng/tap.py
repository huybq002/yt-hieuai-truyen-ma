"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Ai thả con mèo vào'            # tên truyện, hiện nhỏ dưới tên kênh
# Giọng VieNeu (người dùng chọn 28/12/2026; đã thử người kể Xuân Vĩnh rồi quay lại giọng cũ).
# Người kể giữ Thiện Minh, đọc như các tập trước (nhip .82). Giọng nhân vật đã xử lý sẵn trong file giọng (giong_tap.py) nên cao=nhip=1.
def _v(giong,ten=None,kg='phong'): return vai('KE',ncc='VieNeu',giong=giong,ten=ten,cao=1.0,nhip=1.0,kg=kg)
VAI={'KE':vai('KE',ncc='VieNeu',giong='Thiện Minh',ten=None,cao=1.0,nhip=.82,kg='ke'),
     'XAC':_v('Đoan Trang','CÁI XÁC','phong'),
     'BA':_v('Quỳnh Anh','BÀ'),
     'ME':_v('Ngọc Huyền','MẸ'),
     'LOC':_v('Xuân Vĩnh','CHÚ LỘC'),
     'CU':_v('Phạm Tuyên','CỤ KHÁN'),
     'KHANG':_v('Hải Đăng','KHANG')}
NEN_NGAY=()
THANG_NHAC='bac'
DOC={}
HAT_NHAC=207
# ---------- nhân vật ----------
them_nv('khang',goc='thanh',ten='Khang',toc_kieu='dan_ong',da='#D9A67E',ao='#4C3B2C',ao2='#30241A',quan='#221C18',ao_kieu='canh',khan=None,not_ruoi=0)
them_nv('khang_be',goc='mot',ten='Khang lúc bé',ao='#6A5440',ao2='#46362A',quan='#2A221C',da='#E4B48C',tan_nhang=0)
them_nv('ba',goc='batu',ten='Bà',toc_kieu='ma',toc='#C6C1B6',toc_bong='#ECE8DE',da='#D2A07C',ao='#5B3A28',ao2='#3A2519',quan='#1A1614',ao_kieu='canh',khan=None,not_ruoi=0,mat_gia=1,may_mau='#D8D3C8')
them_nv('xac',goc='ba',ten='Cái xác',da='#A8AEA2',ao='#D9D6CA',ao2='#A8A598',quan='#C9C6B8')
