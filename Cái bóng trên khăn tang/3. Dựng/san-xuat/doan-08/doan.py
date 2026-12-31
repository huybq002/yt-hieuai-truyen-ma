"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Chị đứng yên, để em lau vết dơ sau đầu.', 0.28), ('HANH', 'Chắc dính khói đèn đó em.', 0.28), ('KE', 'Tôi thấm khăn tay vào nước. Chà lần đầu, không sạch. Chà lần nữa, vết đen chẳng nhạt đi.', 0.2), ('KE', 'Mà cái khăn trong tay tôi vẫn trắng.', 0.2), ('KE', 'Tôi ghé mắt sát hơn. Vải chỗ ấy không hề bẩn. Từng sợi trắng vẫn hiện dưới một lớp đen mỏng.', 0.2), ('KE', 'Giống như bóng của một ngón tay ai đó đang đè lên.', 0.2), ('KE', 'Tôi nhìn ra phía sau, tưởng có người đứng chắn nắng. Hiên nhà trống trơn.', 0.2), ('LANH', 'Chị Hai, cái này kỳ quá.', 0.28), ('HANH', 'Thôi em, đừng bận lòng. Chị còn đi lo cho má.', 0.28), ('KE', 'Chị buộc khăn lại. Tôi muốn giữ chị thêm, nhưng phía bếp có tiếng má gọi.', 0.2), ('KE', 'Tôi không ngờ chỉ một buổi chiều, cái ngón tay nhỏ đó đã có thêm hai ngón khác.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(8)
