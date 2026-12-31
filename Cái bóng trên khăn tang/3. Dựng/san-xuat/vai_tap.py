"""Preset lấy từ danh sách VieNeu-TTS v3 Turbo, giữ người kể của repo."""
VAI={
 'KE':dict(ten=None,giong='Thiện Minh',nhip=.74,kg='ke'),
 'LANH':dict(ten='TƯ LÀNH',giong='Mỹ Duyên',nhip=1.0,kg='phong'),
 'HANH':dict(ten='CHỊ HAI HẠNH',giong='Thục Đoan',nhip=1.0,kg='phong'),
 'DUOC':dict(ten='ANH HAI ĐƯỢC',giong='Đức Trí',nhip=1.0,kg='phong'),
 'THANH':dict(ten='TƯ THÀNH',giong='Adam',nhip=1.0,kg='phong'),
 'MA':dict(ten='MÁ BẢY',giong='Kim Thanh',nhip=.90,kg='phong'),
 'DI':dict(ten='DÌ NĂM',giong='Thùy Dung',nhip=.96,kg='phong'),
 'TIA':dict(ten='TÍA BẢY',giong='Thái Sơn',nhip=.88,kg='phong'),
 'SAU':dict(ten='ÔNG SÁU',giong='Minh Triết',nhip=.93,kg='phong'),
}
for p in VAI.values():p.update(ncc='VieNeu',cao=1.0,nhap_cao=1.0)
