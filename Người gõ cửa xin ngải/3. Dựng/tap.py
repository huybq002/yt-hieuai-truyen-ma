"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Người gõ cửa xin ngải'            # tên truyện, hiện nhỏ dưới tên kênh
# Giọng VieNeu: người dùng nhờ chọn hộ 7 vai (29/12/2026). Người kể giữ Thiện Minh (nhip .82).
# Giọng nhân vật đã xử lý sẵn trong file giọng (giong_tap.py) nên cao=nhip=1.
def _v(giong,ten=None,kg='phong'): return vai('KE',ncc='VieNeu',giong=giong,ten=ten,cao=1.0,nhip=1.0,kg=kg)
VAI={'KE':vai('KE',ncc='VieNeu',giong='Thiện Minh',ten=None,cao=1.0,nhip=.82,kg='ke'),
     'SANG':_v('Hải Đăng','SANG'),
     'DAC':_v('Xuân Vĩnh','ĐẮC'),
     'GIA':_v('Xuân Vĩnh','ĐẮC'),
     'THU':_v('Xuân Vĩnh','NGOÀI CỬA'),
     'TU':_v('Phạm Tuyên','ÔNG TƯ'),
     'MAN':_v('Ngọc Huyền','MẬN'),
     'ME':_v('Quỳnh Anh','MẸ'),
     'BONG':_v('Trúc Ly','BÉ BỐNG'),
     'MUON':_v('Đức Trí','KẺ LẠ'),
     'MAN_G':_v('Ngọc Huyền','NGOÀI SÂN'),'ME_G':_v('Quỳnh Anh','NGOÀI SÂN'),'BONG_G':_v('Trúc Ly','NGOÀI SÂN')}
NEN_NGAY=()
THANG_NHAC='nui'
DOC={}
HAT_NHAC=318
# ---------- nhân vật ----------
them_nv('sang',goc='thanh',ten='Sang',toc_kieu='dan_ong',khan=None,da='#D9A67E',ao='#5A4632',ao2='#3A2C1E',quan='#24201C',ao_kieu='canh')
them_nv('dac',goc='thanh',ten='Đắc',khan=None,da='#C28C66',ao='#3A5248',ao2='#263830',quan='#201C1A',ao_kieu='canh')
them_nv('man',goc='ma',ten='Mận',khan=None,not_ruoi=0,da='#DDB394',ao='#6A4438',ao2='#4A2E26')
them_nv('sang_gia',goc='ongke',ten='Ông Sang',khan=None,toc_kieu='dan_ong',ao='#4A3E34',ao2='#2E261E',da='#C99A74',toc='#8C887F',toc_bong='#D8D4C8',mat_gia=1,may_mau='#C9C5BA')
