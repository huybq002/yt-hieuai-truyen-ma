"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Khi mọi người mỏi chân, chị vẫn ngồi cạnh má. Má khóc, chị rót nước.', 0.2), ('MA', 'Từ rày ai ngồi đợi tụi bây ngoài cửa nữa, con?', 0.28), ('HANH', 'Còn con với mấy đứa ở đây, má.', 0.28), ('KE', 'Má ngả đầu lên vai chị. Lúc ấy, tôi tưởng không có gì chia được hai người.', 0.2), ('THANH', 'Chìa khóa ổ xuồng đâu rồi em?', 0.28), ('KE', 'Tôi lấy chìa từ túi áo đưa cho chồng. Đầu chìa móp một góc, do lần trước chồng tôi làm rớt.', 0.2), ('LANH', 'Em giữ giùm. Anh treo lại đó đi.', 0.28), ('KE', 'Thành không hỏi thêm. Tôi thở ra.', 0.2), ('DI', 'Bữa tía con trở bệnh, con Hạnh có ở nhà hông?', 0.28), ('KE', 'Tôi giật mình. Dì Năm là em của má, từ xóm dưới mới lên.', 0.2), ('LANH', 'Dạ. Rồi chị đi ra bến mất một hồi.', 0.28), ('KE', 'Tôi chưa nói hết câu. Mà cũng không muốn nói hết.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(5)
