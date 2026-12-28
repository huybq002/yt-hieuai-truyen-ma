"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Người gõ cửa xin ngải'            # tên truyện, hiện nhỏ dưới tên kênh
# ---- Vai: mã → giọng. Mã vai cũng là tên file giọng (giong/KE.mp3). Giọng đã chốt: KE, MA, TRE, TRAI (xem engine/vai.py)
VAI={'KE':vai('KE')}     # vd 'LAN':vai('TRE',ten='LAN') ; ten = nhãn nhỏ trên phụ đề, None = lời kể
# ---- Nhân vật mới: lấy người có sẵn làm gốc rồi đổi (xem references/hinh.md)
# them_nv('lan',goc='congai',ten='Lan',ao='#3E6C74',ao2='#2A4C52')
THANG_NHAC='nam'         # nam | bac | nui
HAT_NHAC=23       # số bất kỳ, mỗi tập một số khác để nhạc không trùng
