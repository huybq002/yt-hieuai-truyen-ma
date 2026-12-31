"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('THANH', 'Anh dặn em giữ xuồng. Anh cứ nghĩ giữ được cái xuồng là hay.', 0.28), ('KE', 'Anh nắm lấy chìa khóa.', 0.2), ('THANH', 'Anh cũng có lỗi vì nghe lời đồn rồi nghi chị, không hỏi lại. Chị Hai, em xin lỗi.', 0.28), ('KE', 'Cái ngón tay trên vách co rút.', 0.2), ('MA', 'Không ai ở đây biết nếu bữa đó đi sớm hơn thì tía bây có còn sống hông. Đừng bắt đứa này gánh tai họa thay đứa kia.', 0.28), ('KE', 'Má nhìn chị Hai.', 0.2), ('MA', 'Má đau lòng mà làm con đau theo. Má sai rồi.', 0.28), ('DUOC', 'Hạnh, anh hổng tin em. Em ở đây chừng đó năm, vậy mà anh để em ra chái nằm một mình.', 0.28), ('KE', 'Chị Hai quay mặt đi. Anh không ép chị nhìn mình.', 0.2), ('DUOC', 'Anh xin lỗi. Anh biết nói một câu hổng đủ. Anh sẽ sửa.', 0.28), ('KE', 'Cả nhà im phăng phắc. Tôi nhìn lên vách.', 0.2), ('KE', 'Mỗi bàn tay đen lần lượt tóp lại. Chúng giống như những bàn chân nhện không còn sức bám.', 0.2), ('KE', 'Nhưng cái đầu đen vẫn còn đó. Nó cúi xuống, sát bóng của chị Hai.', 0.2), ('KE', 'Tôi tưởng nó sắp chụp chị lần nữa.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(38)
