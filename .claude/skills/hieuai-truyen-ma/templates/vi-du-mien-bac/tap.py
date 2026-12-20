"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Bóng bà dưới giếng'
# BÀ và HỒN GIẾNG chưa có giọng chốt: mới dùng giọng nháp, phải thử và chờ người dùng chốt trước khi tạo
VAI={'KE':vai('KE'),
     'BA':vai('MA',ten='BÀ',cao=1.0,nhip=.95,kg='phong',nhap_cao=.86,ncc='CHƯA CHỐT',giong='cần giọng bà cụ miền Bắc'),
     'HON':vai('MA',ten='HỒN GIẾNG',cao=.96,nhip=.84,kg='ap',nhap_cao=1.0,ncc='CHƯA CHỐT',giong='cần giọng nữ trẻ miền Bắc')}
them_nv('ti',goc='mot',ten='Cháu (Tí)',tuoi='9 tuổi, người kể lúc nhỏ',ao='#8FB0A6',ao2='#5F8278',quan='#3A3440',ao_kieu='canh',tan_nhang=0,toc='#1D1512')
them_nv('ba',goc='bacu',ten='Bà',tuoi='ngoài 70',ao='#7A4B33',ao2='#553020')
them_nv('hon',goc='hongai',ten='Hồn giếng',ao='#C9D6D2',ao2='#93A7A3')
THANG_NHAC='bac'
HAT_NHAC=41
