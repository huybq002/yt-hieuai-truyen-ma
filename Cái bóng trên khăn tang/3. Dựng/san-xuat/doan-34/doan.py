"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Chị Hai. Đừng nhúc nhích.', 0.28), ('KE', 'Chị đứng yên. Bóng thứ sáu vẫn cúi xuống.', 0.2), ('KE', 'Nó đưa tay, chụp lấy chiếc khăn đang buộc lại trên đầu chị.', 0.2), ('KE', 'Hai đường chỉ trắng trên khăn căng ra. Tôi thấy rõ chỗ chị đã ngồi vá nó.', 0.2), ('KE', 'Một chiếc khăn khác hiện trong bóng tối. Nó cũng có nút buộc, cũng có góc xém.', 0.2), ('KE', 'Nhưng không có hai đường chỉ trắng bắt chéo.', 0.2), ('KE', 'Tôi chộp lấy tay chị, không để chị bước theo chiếc khăn kia.', 0.2), ('LANH', 'Cái khăn này mới là của chị. Chị đứng đây với em!', 0.28), ('KE', 'Dì Năm chạy lên trước, ông Sáu theo sau. Thấy cảnh trong nhà, dì chỉ biết lặng người.', 0.2), ('DI', 'Nó còn ở đây hả?', 0.28), ('KE', 'Trên vách, cái bóng giơ một bàn tay khác lên. Tôi nhìn dì, rồi nhìn ông Sáu.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(34)
