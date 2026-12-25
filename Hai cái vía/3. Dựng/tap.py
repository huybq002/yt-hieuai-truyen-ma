"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Hai cái vía'
# Giọng VieNeu (người dùng đã chốt), xử lý như tập “Đứa em cõng về”
def _v(goc,giong,**k): return vai(goc,ncc='VieNeu',giong=giong,**k)
VAI={'KE':_v('KE','Thiện Minh',cao=1.0,nhip=.82),
     # hai người vợ CÙNG một giọng (lời kể nói rõ); chỉ khác chỗ đứng: ngoài cửa vọng vào, trong nhà sát tai
     'IN':_v('TRAI','Ngọc Huyền',ten='ÍN',cao=1.0,nhip=.9,kg='phong'),
     'NGOAI':_v('MA','Ngọc Huyền',ten='NGOÀI CỬA',cao=1.0,nhip=.86,kg='xa'),
     'TRONG':_v('MA','Ngọc Huyền',ten='TRONG NHÀ',cao=1.0,nhip=.86,kg='ap'),
     'PAN':_v('TRAI','Hải Đăng',ten='PẢN',cao=1.04,nhip=.93,kg='phong'),
     'PANGIA':_v('TRAI','Thiện Minh',ten='PẢN',cao=1.0,nhip=.84,kg='ngoai'),
     'ME':_v('TRAI','Ngọc Linh',ten='MẸ',cao=.95,nhip=.86),
     'MO':_v('TRAI','Thanh Bình',ten='ÔNG MO CHỰA',cao=.95,nhip=.86),
     'LANG':_v('TRAI','Phạm Tuyên',ten='TRƯỞNG BẢN',cao=1.0,nhip=.92,kg='ngoai'),
     'CHI':_v('TRAI','Trúc Ly',ten='CHỊ HÀNG XÓM',cao=1.0,nhip=.92,kg='ngoai')}
# ---------- nhân vật ----------
them_nv('in',goc='congai',ten='Ín',ao='#2B3350',ao2='#171C30',quan='#12131C')
them_nv('pan',goc='thanh',ten='Pản',ao='#3A4250',ao2='#252B36',khan=None,toc_kieu='dan_ong',cao=.98)
NEN_NGAY=()
THANG_NHAC='nui'
DOC={}
HAT_NHAC=97
# hai người vợ: mặt giống hệt nhau. 'in' ướt, búi tóc lệch; 'trong' khô, tóc xoã
them_nv('trong',goc='congai',ten='Người trong nhà',ao='#2B3350',ao2='#171C30',quan='#14151F',toc='#15100F')
NV_UOT=dict(ao='#1E2438',ao2='#12162A',quan='#0E0F18')
them_nv('in_uot',goc='ma',ten='Ín (ướt)',khan=None,not_ruoi=0,toc='#100C0E',da='#DCC6B4',ao_kieu='canh',**NV_UOT)
them_nv('in_lung',goc='in_uot',ten='Ín (ướt, quay lưng)',toc_kieu='bui')
