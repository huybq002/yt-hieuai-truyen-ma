"""Khai nhân vật V3 và cấu hình giọng thật cho toàn tập; không sửa bản demo đã duyệt."""
from pathlib import Path
import runpy
# Đăng ký trang phục và nhân vật đã chốt trong demo V3.
runpy.run_path(str(Path(__file__).resolve().parent.parent/'tap.py'))
from vai_tap import VAI
TEN='Cái bóng trên khăn tang'; KENH='Truyện Ma'
THANG_NHAC='nam'; HAT_NHAC=415; NHAC_DB=-2; DOC={}
