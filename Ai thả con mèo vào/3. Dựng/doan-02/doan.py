"""Đoạn 2 – Bà tôi. Đoạn thử chỉ lấy 3 câu đầu (THU=3); dựng cả tập thì đổi THU=None."""
from dao_dien import lam,AMB_THEM
THU=3
LOI,canh,tieng,ma=lam(2,THU)
MO_DEN=False; TAT_DEN=bool(THU); DUOI=1.6 if THU else .6
def chu_man(M): return [(.6,7.2,['Đây là truyện hư cấu, sáng tác để giải trí. Điều kiêng kỵ dân gian chỉ được mượn làm bối cảnh;',
                                 'không phải hướng dẫn hay khẳng định về tang lễ.'])]
