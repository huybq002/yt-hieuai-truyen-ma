"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Em đã nói rồi mà anh.', 0.28), ('KE', 'Anh Hai cúi đầu. Bàn tay đen trên vách vùng vẫy. Ngọn đèn chao đảo.', 0.2), ('KE', 'Còn một bàn tay khác. Nó không nắm cổ chị. Nó chỉ vào tôi.', 0.2), ('KE', 'Tôi biết nó muốn gì.', 0.2), ('KE', 'Tất cả những lời oan đã được gỡ gần hết. Chỉ còn lời đầu tiên tôi chưa dám nói trước mọi người.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(36)
