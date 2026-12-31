"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Em thấy cái gì, nói thiệt chị nghe.', 0.28), ('KE', 'Tôi há miệng mà không nói được. Tôi chỉ tay lên vách.', 0.2), ('KE', 'Chị nhìn theo. Cái bóng đã thu lại, chỉ còn một hình người bình thường.', 0.2), ('LANH', 'Có cái tay. Nó nắm cổ chị.', 0.28), ('HANH', 'Đưa chị coi. Hay tại cái chụp đèn nứt?', 0.28), ('KE', 'Chị tháo chụp kính, để ngọn lửa sáng rõ. Tôi đứng cạnh chị.', 0.2), ('KE', 'Hai cái bóng lại hiện trên vách, y như ngày tía còn ngồi cửa.', 0.2), ('KE', 'Riêng một ngón tay đen vẫn bám trên khăn.', 0.2), ('KE', 'Hôm đưa tía đi, nước vừa rút khỏi lối vườn. Bà con đi sau, áo trắng loang bùn.', 0.2), ('KE', 'Má đi không nổi, anh Hai dìu má về trước.', 0.2), ('KE', 'Chị Hạnh đứng lâu bên mộ. Chị cúi xuống nhặt một nhánh cây nằm chắn lối. Rồi chị khóc.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(13)
