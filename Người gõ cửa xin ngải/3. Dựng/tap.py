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
# ---------- thêm cho cả tập ----------
them_nv('dacgia',goc='dac',ten='Đắc giả',da='#D99478')                       # hồng hào hơn người thật
them_nv('dac_om',goc='dac',ten='Đắc sau khi về',da='#C9AC94',toc='#2A2422')   # gầy, xanh
them_nv('dac_gia',goc='ongke',ten='Đắc già',khan=None,toc_kieu='dan_ong',da='#B9825E',toc='#9A958C',toc_bong='#D8D4C8',ao='#3A5248',ao2='#263830',mat_gia=1,may_mau='#C9C5BA')
them_nv('bong',goc='begai',ten='Bé Bống',ao='#8A7A66',ao2='#66584A',da='#EBC0A0',cao=.58)
them_nv('bong_ao',goc='bong',ao='#C23A32',ao2='#8E241F')                       # mặc áo hoa đỏ
them_nv('me',goc='bacu',ten='Mẹ Sang',da='#D9B49A',ao='#4E4440',ao2='#36302E',cao=.9,mat_gia=1,may_mau='#D8D3C8')
them_nv('tu',goc='onggia',ten='Ông Tư',da='#B88E70',ao='#35302A',ao2='#221E1A',quan='#191614',cao=.9,rau='dai',rau_mau='#B9B4A8',toc='#BDB8AC')
them_nv('lang1',goc='cha',ten='Người làng',da='#C9966E',ao='#4A4A56',ao2='#32323C',khan='vai')
them_nv('lang2',goc='cha',ten='Người làng 2',da='#B8865E',ao='#6A5236',ao2='#4A3824',rau=None)
them_nv('lang3',goc='congai',ten='Người làng 3',da='#D8AC8A',ao='#5A4050',ao2='#3E2A38',toc_kieu='ma')
them_nv('dac_nho',goc='mot',ten='Đắc lúc nhỏ',da='#C28C66',ao='#C28C66',ao2='#A8744F',quan='#3A3226',tan_nhang=0)
them_nv('sang_nho',goc='mot',ten='Sang lúc nhỏ',da='#D9A67E',ao='#D9A67E',ao2='#B8865E',quan='#2E2A24',tan_nhang=0,toc_kieu='thanh')
