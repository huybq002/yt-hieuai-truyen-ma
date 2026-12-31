"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Lành, em đỡ chị dậy.', 0.28), ('KE', 'Tôi dìu chị đứng lên. Chị không quay lưng đi, cũng không giật tay ra khỏi tay tôi.', 0.2), ('HANH', 'Chị còn giận em. Nhưng chị biết em nói thiệt rồi.', 0.28), ('KE', 'Tôi gật đầu, khóc không ra tiếng.', 0.2), ('KE', 'Chị không nói là tha hết cho tôi. Chị chỉ giữ bàn tay tôi lại. Tôi biết còn nhiều ngày sau mình phải sống cho xứng với cái nắm tay ấy.', 0.2), ('HANH', 'Tía ơi, con nhớ tía. Mà con mệt quá rồi. Con muốn được sống yên với má, với anh em trong nhà.', 0.28), ('KE', 'Không có tiếng nào đáp lời chị. Chỉ có tiếng mưa ngoài mái và tiếng má sụt sùi sau lưng.', 0.2), ('KE', 'Cái đầu đen trên vách từ từ ngẩng lên.', 0.2), ('KE', 'Bấy giờ tôi mới thấy nó không giống tía chút nào.', 0.2), ('KE', 'Nó không có cái lưng hơi còng của tía. Không có đôi vai gầy của tía.', 0.2), ('KE', 'Nó chẳng có mặt. Chẳng có mắt.', 0.2), ('KE', 'Nó tan dần, từng vệt đen mỏng như khói đi qua khe ván.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(39)
