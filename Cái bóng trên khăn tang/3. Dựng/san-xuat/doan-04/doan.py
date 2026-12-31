"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tía mất vào đợt mưa kéo dài ấy. Trước đó, sức tía đã yếu lâu rồi.', 0.2), ('KE', 'Hôm tía trở bệnh, chị Hai cùng ông Sáu đưa tía ra trạm xá. Tôi ở nhà với má.', 0.2), ('KE', 'Gần sáng, anh Hai trở về báo tin. Tôi chỉ nhớ má ngồi thụp xuống, không nói được câu nào.', 0.2), ('KE', 'Bà con sang giúp việc tang. Người thì nấu nước, người dọn bàn, người an ủi má.', 0.2), ('KE', 'Nhà có tang, con cháu mặc đồ trắng. Màu vải thô ấy nhìn giữa căn nhà tối, buồn lắm.', 0.2), ('KE', 'Chị Hai cắt thêm vải, may lại những chỗ bị xổ chỉ.', 0.2), ('LANH', 'Khăn chị rách rồi. Lấy cái của em đi.', 0.28), ('HANH', 'Khỏi. Chị vá chút là được.', 0.28), ('KE', 'Chị khâu hai đường chỉ chéo lên chỗ rách. Nhỏ bằng đầu móng tay.', 0.2), ('KE', 'Tôi nhìn mãi hai đường chỉ đó, vì tay chị run quá, phải xỏ kim đến ba lần.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(4)
