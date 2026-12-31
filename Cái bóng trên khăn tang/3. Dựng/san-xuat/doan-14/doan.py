"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('DI', 'Coi bộ nó còn tiếc cái gì.', 0.28), ('KE', 'Tôi nghe rõ từng tiếng. Chị Hai cũng nghe.', 0.2), ('KE', 'Chị không quay lại. Chị bước vào bếp, cởi cái áo ướt ra.', 0.2), ('KE', 'Tôi nhìn cái khăn. Dấu tay ấy đã đủ năm ngón.', 0.2), ('LANH', 'Chị đưa đây em giặt cho. Đừng có mang lại cái này nữa.', 0.28), ('KE', 'Tôi xả nước qua khăn. Chị xoa một chút xà bông lên góc đen.', 0.2), ('KE', 'Vải nổi bọt trắng. Nước chảy xuống chậu trong veo.', 0.2), ('KE', 'Nhưng bàn tay đen vẫn ở nguyên đó.', 0.2), ('HANH', 'Hay cái khăn bị dính thứ gì lạ hả em?', 0.28), ('KE', 'Tôi không biết trả lời sao. Tôi tìm một mảnh vải trắng khác cho chị.', 0.2), ('KE', 'Tôi cứ nghĩ vải mới sẽ giúp chị yên tâm. Chị nhận lấy, còn dặn đừng nói với má, sợ má đang buồn lại thêm lo.', 0.2), ('LANH', 'Đổi khăn đi. Để cái này ngoài đây. Tối em coi lại.', 0.28), ('KE', 'Chị gật đầu, trở vô nhà.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(14)
