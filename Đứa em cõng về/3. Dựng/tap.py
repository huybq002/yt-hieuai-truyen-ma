"""Khai báo chung của cả tập (mọi đoạn dùng chung). Trang phục người Mông vẽ TẠM, chưa đối chiếu ảnh thật."""
from vai import vai
from nhanvat import them_nv
TEN='Đứa em cõng về'
# nhap_cao để 1.0 vì giọng nháp VieNeu (KE=Thiện Minh, GIA=Trúc Ly) đã đúng tuổi, không cần kéo cao thấp
VAI={'KE':vai('KE',nhap_cao=1.0),
     'ME':vai('MA',ten='MẸ',nhap_cao=1.0,kg='phong',ncc='CHƯA CHỐT',giong='nữ trung niên miền Bắc, ngái ngủ'),
     'GIA':vai('MA',ten='CÁI ĐỨA ẤY',cao=1.05,nhip=.86,kg='ap',nhap_cao=1.06,ncc='CHƯA CHỐT',giong='cần giọng trẻ con thì thầm miền Bắc')}
them_nv('pao',goc='mot',ten='Páo',tuoi='14 tuổi',ao='#2F3550',ao2='#A8403A',quan='#22242E',ao_kieu='canh',tan_nhang=0,cao=.84,chan_tran=0)
them_nv('may',goc='begai',ten='May',tuoi='7 tuổi',ao='#34406A',ao2='#B8453C',quan='#232535',toc='#171012',day_toc='#C9433F',cao=.66)
them_nv('me',goc='ma',ten='Mẹ',ao='#2E3150',ao2='#A8403A',quan='#1E1B24',toc_kieu='mo_qua',khan=None,khan_mau='#27304E',not_ruoi=0)
them_nv('paogia',goc='ongke',ten='Páo lúc già',ao='#2F3550',ao2='#20243A')
THANG_NHAC='nui'
HAT_NHAC=57
