"""Giọng đã chốt cho từng vai (12/2026). Tập mới lấy ra dùng hoặc thêm vai mới trong tap.py.
cao/nhip = chỉnh sau khi tải về (×). kg = không gian: ke (sát tai) · phong · tre · ngoai · xa (vọng từ xa) · ap (áp sát). nhap_cao = độ cao khi dùng giọng nháp của máy."""
GIONG={
 'KE':dict(ten=None,cao=1.0,nhip=1.06,kg='ke',nhap_cao=.74,ncc='CHƯA CHỐT',giong='chọn giọng người kể của bạn',voice_id='',mo_hinh='',cai_dat=''),
 'MA':dict(ten='GIỌNG MÁ',cao=.98,nhip=.84,kg='xa',nhap_cao=.95,ncc='ElevenLabs',giong='Lam Vy – Emotional Storyteller',voice_id='BfchfKCM67ImGdaJ1smU',mo_hinh='Eleven v3',cai_dat='mặc định + thẻ diễn cảm tiếng Anh trong ngoặc vuông'),
 'TRE':dict(ten='EM NHỎ',cao=1.07,nhip=.86,kg='tre',nhap_cao=1.25,ncc='ElevenLabs',giong='Maria Nguyen',voice_id='sMaclK0SY992J03PaBbh',mo_hinh='Eleven v3',cai_dat='mặc định'),
 'TRAI':dict(ten='THẠNH',cao=1.0,nhip=.94,kg='phong',nhap_cao=.84,ncc='ElevenLabs',giong='Cuong',voice_id='oDwTDN34TJi6YiaJ8uzb',mo_hinh='Eleven v3',cai_dat='mặc định'),
}
def vai(goc,**k): return dict(GIONG[goc],**k)
