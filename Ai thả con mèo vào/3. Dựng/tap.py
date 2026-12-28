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
     'KHANG':_v('Hải Đăng','KHANG'),
     'HOI':_v('Ngọc Linh','THÍM HỢI'),
     'KHIENG':_v('Quốc Tuấn','NGƯỜI KHIÊNG'),
     # cái xác nhại giọng người khác
     'XAC_BA':_v('Quỳnh Anh','CÁI XÁC'),'XAC_ME':_v('Ngọc Huyền','CÁI XÁC'),'XAC_LOC':_v('Xuân Vĩnh','CÁI XÁC'),'XAC_CU':_v('Phạm Tuyên','CÁI XÁC')}
NEN_NGAY=()
THANG_NHAC='bac'
DOC={}
HAT_NHAC=207
# ---------- nhân vật ----------
them_nv('khang',goc='thanh',ten='Khang',toc_kieu='dan_ong',da='#D9A67E',ao='#4C3B2C',ao2='#30241A',quan='#221C18',ao_kieu='canh',khan=None,not_ruoi=0)
them_nv('khang_be',goc='mot',ten='Khang lúc bé',ao='#6A5440',ao2='#46362A',quan='#2A221C',da='#E4B48C',tan_nhang=0)
them_nv('ba',goc='batu',ten='Bà',toc_kieu='ma',toc='#C6C1B6',toc_bong='#ECE8DE',da='#D2A07C',ao='#5B3A28',ao2='#3A2519',quan='#1A1614',ao_kieu='canh',khan=None,not_ruoi=0,mat_gia=1,may_mau='#D8D3C8')
them_nv('xac',goc='ba',ten='Cái xác',da='#A8AEA2',ao='#D9D6CA',ao2='#A8A598',quan='#C9C6B8')
them_nv('me',goc='ma',ten='Mẹ',ao='#5E4A56',ao2='#40323C',khan=None,not_ruoi=0,da='#DDB394')
them_nv('loc',goc='cha',ten='Chú Lộc',ao='#3E4A48',ao2='#2A3432',da='#C28C66',rau='ria')
them_nv('cu',goc='onggia',ten='Cụ Khán',ao='#46403A',ao2='#2E2A26',da='#D2A880')
them_nv('hoi',goc='ma',ten='Thím Hợi',ao='#6A4A34',ao2='#4A3222',toc_kieu='mo_qua',khan=None,not_ruoi=0,da='#DDB394')
them_nv('bat',goc='onggia',ten='Ông Bát',ao='#6A6258',ao2='#4A443C',rau=None,da='#C9A88A')
them_nv('dan1',goc='cha',ten='Người làng',ao='#55483A',ao2='#3A3026',da='#C99470')
them_nv('dan2',goc='cha',ten='Người làng 2',ao='#3E4250',ao2='#2A2C38',da='#B9845E',rau=None)
them_nv('vo_bat',goc='ma',ten='Vợ ông Bát',khan=None,ao='#5A4638',ao2='#3E3026',toc_kieu='mo_qua')
them_nv('khang_gia',goc='ongke',ten='Ông Khang',khan=None,toc_kieu='dan_ong',ao='#4C3B2C',ao2='#30241A')
them_nv('loc_gia',goc='ongke',ten='Chú Lộc già',khan=None,toc_kieu='dan_ong',ao='#3E4A48',ao2='#2A3432',da='#C9A080')
them_nv('loc_tran',goc='loc',ten='Chú Lộc cởi trần',ao='#C28C66',ao2='#A67450')
them_nv('bat_xac',goc='bat',ten='Xác ông Bát',da='#A8AEA2',ao='#7A766A',ao2='#56524A')
