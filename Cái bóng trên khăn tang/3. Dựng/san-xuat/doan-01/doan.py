"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Đêm đó, trong nhà tôi có năm người.', 0.2), ('KE', 'Nhưng trên vách lại có sáu cái bóng.', 0.2), ('LANH', 'Chị Hai. Đừng nhúc nhích.', 0.28), ('KE', 'Chị nghe lời tôi, đứng yên như tượng.|Cái bóng sau lưng chị vẫn cúi xuống.', 0.2), ('KE', 'Rồi nó đưa một bàn tay lên, chụp lấy chiếc khăn tang trên đầu chị.', 0.2), ('KE', 'Mấy chục năm qua, tôi vẫn nhớ bàn tay đó.|Không phải vì nó dài tới tận sàn.', 0.2), ('KE', 'Mà vì chính miệng tôi đã giúp nó mọc ra.', 0.2), ('KE', 'Chuyện bắt đầu vào mùa nước lớn năm ấy, ở một xóm nhỏ ven rạch miền Tây.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6
from mo_dau import canh,tieng,ma,chu_man,AMB_THEM
