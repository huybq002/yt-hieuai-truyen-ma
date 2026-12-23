"""Khai báo chung của cả tập (mọi đoạn dùng chung). Trang phục người Mông vẽ TẠM, chưa đối chiếu ảnh thật."""
from vai import vai
from nhanvat import them_nv
TEN='Đứa em cõng về'
# Giọng VieNeu (người dùng đã chốt); cao/nhip gần 1 để giọng không bị méo
VAI={'KE':vai('KE',cao=1.0,nhip=.82,ncc='VieNeu',giong='Thiện Minh'),
     'ME':vai('MA',ten='MẸ',cao=1.0,nhip=.95,kg='phong',ncc='VieNeu',giong='Ngọc Huyền'),
     'GIA':vai('MA',ten='CÁI ĐỨA ẤY',cao=1.07,nhip=.9,kg='ap',ncc='VieNeu',giong='Trúc Ly')}
them_nv('pao',goc='mot',ten='Páo',tuoi='14 tuổi',ao='#2F3550',ao2='#A8403A',quan='#22242E',ao_kieu='canh',tan_nhang=0,cao=.84,chan_tran=0)
them_nv('may',goc='begai',ten='May',tuoi='7 tuổi',ao='#34406A',ao2='#B8453C',quan='#232535',toc='#171012',day_toc='#C9433F',cao=.66)
them_nv('me',goc='ma',ten='Mẹ',ao='#2E3150',ao2='#A8403A',quan='#1E1B24',toc_kieu='mo_qua',khan=None,khan_mau='#27304E',not_ruoi=0)
them_nv('paogia',goc='ongke',ten='Páo lúc già',ao='#2F3550',ao2='#20243A')
THANG_NHAC='nui'
HAT_NHAC=57
