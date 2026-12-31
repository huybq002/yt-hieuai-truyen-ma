"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tôi dập góc vải vừa bén. Cái khăn rơi xuống đất.', 0.2), ('KE', 'Trên vách, một cái đầu đen nhú lên khỏi bóng bếp. Nó nghiêng qua một bên.', 0.2), ('KE', 'Mỗi ngón tay dài bằng một cánh tay người. Chúng mò từng tấm ván như tìm đường.', 0.2), ('KE', 'Tôi lùi tới đâu, bàn tay đen bò tới đó. Không có mắt mà nó vẫn biết đường tránh ánh lửa. Tôi lạnh cả người.', 0.2), ('KE', 'Tôi chạy lên nhà gọi chị. Mới tới nửa đường, chị đã bật dậy.', 0.2), ('HANH', 'Em làm gì cái khăn của chị?', 0.28), ('KE', 'Chị ôm cổ, thở dốc. Tôi chạy tới bên giường.', 0.2), ('KE', 'Ngay trên tấm vách phía sau chị, bóng đen ấy đã đuổi kịp tôi.', 0.2), ('KE', 'Nó không chạm vào da chị. Nó chụp lấy bóng chị trên vách.', 0.2), ('KE', 'Chị quỵ xuống. Tôi chộp lấy cái đèn dầu cạnh giường, đưa sát tấm ván.', 0.2), ('KE', 'Bóng chị tan theo ánh sáng. Bóng đen không tan. Nó rút bàn tay về, chui qua khe vách.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(17)
