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
NEN_NGAY=('sanngay','nuongn','cho','moda')
HAT_NHAC=57
# ---------- nhân vật cả tập (đoạn 2–21) ----------
them_nv('ba',goc='batu',ten='Bà nội',tuoi='ngoài 70',ao='#262B44',ao2='#171B2E',quan='#17151C',cao=.86)
them_nv('su',goc='thay',ten='Ông Sử',ao='#201E28',ao2='#121118',quan='#201E28')
them_nv('sung',goc='mot',ten='Sùng',tuoi='14 tuổi',ao='#3D4A34',ao2='#6E7A3C',quan='#22242E',ao_kieu='canh',tan_nhang=0,cao=.86,chan_tran=0,toc='#14100F')
them_nv('ban',goc='cha',ten='Người bản',ao='#28304A',ao2='#1B2136',quan='#1F2029')
them_nv('banu',goc='ma',ten='Người bản (nữ)',ao='#31405C',ao2='#B8453C',quan='#1E1B24',toc_kieu='mo_qua',khan=None,khan_mau='#2B2340',not_ruoi=0)
them_nv('lu',goc='cha',ten='Ông Lử',ao='#3A2F3E',ao2='#271F2C',quan='#201E28')
them_nv('trai',goc='sung',ten='Con ông Lử',ao='#4A4038',ao2='#322A25',cao=.9,toc='#1B1412')
them_nv('maylon',goc='congai',ten='May lớn',ao='#B5423B',ao2='#D9A93F',quan='#27304E',cao=.95)
them_nv('bebe',goc='may',ten='Bà hồi nhỏ',ao='#6B4A5E',ao2='#D9A93F',cao=.74,day_toc='#D9A93F')
them_nv('beem',goc='may',ten='Em của bà',ao='#4C6B57',ao2='#C9613F',cao=.6,day_toc='#5E9A4C')
VOICE=dict(KE=('Thiện Minh',dict(cao=1.0,nhip=.82,kg='ke',ten=None)),ME=('Ngọc Huyền',dict(cao=1.0,nhip=.95,kg='phong',ten='MẸ')),
 GIA=('Trúc Ly',dict(cao=1.07,nhip=.9,kg='ap',ten='CÁI ĐỨA ẤY')),BA=('Ngọc Linh',dict(cao=.9,nhip=.92,kg='phong',ten='BÀ')),
 PAO=('Hải Đăng',dict(cao=1.14,nhip=.92,kg='phong',ten='PÁO')),SUNG=('Quốc Tuấn',dict(cao=1.2,nhip=.9,kg='ngoai',ten='SÙNG')),
 SU=('Thanh Bình',dict(cao=.9,nhip=.9,kg='phong',ten='ÔNG SỬ')),BAN=('Phạm Tuyên',dict(cao=1.0,nhip=.92,kg='ngoai',ten='NGƯỜI BẢN')))
for _k,(_g,_q) in VOICE.items(): VAI[_k]=vai('MA' if _k!='KE' else 'KE',ncc='VieNeu',giong=_g,**_q)
