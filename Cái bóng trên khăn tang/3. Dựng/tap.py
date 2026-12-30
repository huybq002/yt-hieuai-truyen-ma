"""Tập Cái bóng trên khăn tang. Thiết kế riêng, theo bộ dựng mới của repo."""
from vai import vai
from nhanvat import them_nv
TEN='Cái bóng trên khăn tang'; KENH='Truyện Ma'
VAI={'KE':vai('KE',ncc='VieNeu',giong='Thiện Minh',ten=None,cao=1,nhip=.82,kg='ke'),
     'LANH':vai('KE',ncc='VieNeu',giong='Ngọc Huyền',ten='TƯ LÀNH',cao=1,nhip=1,kg='phong')}
# Chỉ là cấu hình giọng sản xuất, demo nháp dùng WAV Sound đã được duyệt.
THANG_NHAC='nam'; HAT_NHAC=415; NHAC_DB=-2
NEN_NGAY=()
them_nv('lanh',goc='ma',ten='Tư Lành',ao='#8B5140',ao2='#57372C',quan='#28282B',da='#D8AE88',khan=None,not_ruoi=0)
them_nv('hanh',goc='ma',ten='Chị Hai Hạnh',ao='#547266',ao2='#314A42',quan='#252B30',da='#D9B493',khan=None,not_ruoi=0,cao=1.01)
them_nv('duoc',goc='cha',ten='Anh Hai Được',ao='#817253',ao2='#524631',quan='#2A2927',da='#BE916B',rau=None,cao=1.12)
them_nv('thanh4',goc='cha',ten='Tư Thành',ao='#566872',ao2='#334650',quan='#262B2F',da='#C8A181',rau=None,cao=1.05)
them_nv('mabay',goc='ma',ten='Má Bảy',ao='#47414A',ao2='#302A37',toc='#B0ACAD',toc_bong='#E4DECA',da='#C7A68E',khan=None,mat_gia=1,cao=.88)
them_nv('lanh_gia',goc='mabay',ten='Tư Lành về già',ao='#80534C',ao2='#58352E',cao=.94)
