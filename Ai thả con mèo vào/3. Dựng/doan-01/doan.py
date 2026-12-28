"""Đoạn 1 – Câu hỏi lúc nửa đêm. Lời lấy từ kịch bản; góc máy theo từng cụm chữ ở canh_cau.py."""
from dao_dien import lam,AMB_THEM
LOI,canh,tieng,ma=lam(1)
MO_DEN=False; TAT_DEN=False; DUOI=.9
LOI[0]=LOI[0][:2]+(.45,)+LOI[0][3:]   # tiếng ma cất lên ngay giây đầu
