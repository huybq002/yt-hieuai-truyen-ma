"""Khai nhân vật V3 và cấu hình giọng thật cho toàn tập; không sửa bản demo đã duyệt."""
from pathlib import Path
import runpy
# Đăng ký trang phục và nhân vật đã chốt trong demo V3.
runpy.run_path(str(Path(__file__).resolve().parent.parent/'tap.py'))
from vai_tap import VAI
TEN='Cái bóng trên khăn tang'; KENH='Truyện Ma'
THANG_NHAC='nam'; HAT_NHAC=415; NHAC_DB=-2; DOC={}
# Nhân vật hồi tưởng, không thay trang phục các vai V3.
from nhanvat import them_nv
them_nv('tiabay',goc='cha',ten='Tía Bảy',ao='#716451',ao2='#534638',quan='#2B2B28',da='#B99875',toc='#B8B4A8',toc_bong='#E0D8C4',mat_gia=1,cao=.91)
them_nv('dinam',goc='ma',ten='Dì Năm',ao='#74634D',ao2='#51483C',quan='#302B29',da='#C69F7B',cao=.95)
them_nv('ongsau',goc='cha',ten='Ông Sáu',ao='#635D4A',ao2='#3D3F31',quan='#2B2B28',da='#B89875',toc='#A8A499',mat_gia=1,cao=.90)

them_nv('hanh_gia',goc='mabay',ten='Chị Hai về già',ao='#547266',ao2='#314A42',toc='#B4B1AB',cao=.94)

AM_V4=True # lớp mưa thu thật đã có nguồn, thay tiếng ồn tổng hợp khi có cảnh mưa
