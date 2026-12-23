"""Đoạn 01. Mẫu đầy đủ có chú thích: templates/vi-du-mien-bac/doan-01/doan.py"""
from dien import *
LOI=[ # (mã vai, câu – dấu | ngắt dòng phụ đề, khoảng lặng trước câu (giây), tuỳ chọn dict(kg='ap', tts='[whispers] …'))
 ('KE','Câu mở đầu đặt người nghe vào ngay sự việc.|Câu thứ hai.',2.0),
]
MO_DEN=True; TAT_DEN=True     # đoạn nối giữa phim: MO_DEN=TAT_DEN=False; DUOI=.6
DUOI=2.4
def moc(M): return dict()     # vd dict(mo=M.chu('cất',M.cau('Nó từ từ'))-.05)
# ---- góc máy: dùng xưởng trong engine/dien.py
g1=Toan('dem',(1.03,980,560),(1.12,1080,590),lop=[('nuoc',[(560,640,130),(880,700,110)]),('domdom',[(520,700,90,50),(930,820,110,50)])])
def canh(M): return [(0,g1,'dem_nuoc','mo')]   # (giây cắt, góc máy, tiếng không gian, kiểu nhạc)
def ma(M): return []          # [dict(mo=T['mo'],goi=T['goi'],toi=(từ,đến))]
def tieng(M): return []       # [('giot',3.2),('sot',5.0,.05,.2)]
def chu_man(M): return [(1.0,7.0,['Truyện hư cấu, sáng tác để giải trí. Nhân vật và sự việc không có thật.','Địa danh, phong tục chỉ được dùng làm bối cảnh.'])]   # câu rào: chỉ ở đoạn 01
