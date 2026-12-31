"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Bỗng một bàn tay to hơn cả đầu chị vươn ra.', 0.2), ('KE', 'Nó kéo cái bóng của chị tuột vào đường nứt giữa hai tấm ván.', 0.2), ('LANH', 'Chị Hai!', 0.28), ('KE', 'Tôi chạy ra khỏi chái. Tôi biết mình phải làm gì rồi.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(30)
