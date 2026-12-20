"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Chum trong xó tối'
# Giọng chưa chốt: KE (Thu), NHUNG chỉ có giọng nháp VieNeu-TTS (máy đọc, miễn phí). Chờ người dùng chọn giọng thật.
VAI={'KE':vai('KE'),
     'NHUNG':vai('TRE',ten='NHUNG',cao=1.0,nhip=.9,kg='phong',nhap_cao=1.0,ncc='CHƯA CHỐT',giong='nữ trẻ miền Bắc, nói nhanh, mừng rỡ')}
# Thu: cô giáo người Kinh, áo khoác xám xanh. Nhung: áo chàm, tóc đen dài.
them_nv('thu',goc='congai',ten='Thu',ao='#6C8794',ao2='#4B6270')
them_nv('nhung',goc='congai',ten='Nhung',ao='#2D4F9A',ao2='#1E3670',khan=None)
THANG_NHAC='bac'
HAT_NHAC=57
