"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Má, bữa đó chị đi tìm xuồng cho tía. Chị có hỏi chìa. Con hổng đưa liền.', 0.28), ('KE', 'Má không nói. Tôi nghe tiếng nước đập dưới bến.', 0.2), ('LANH', 'Con sợ anh Thành la. Sau đó dì hỏi, con không kể hết. Con để dì hiểu lầm chị.', 0.28), ('MA', 'Trời ơi, sao con để chị con chịu tiếng dữ vậy?', 0.28), ('KE', 'Tôi quỳ xuống. Má nắm lấy tay tôi, kéo lên.', 0.2), ('MA', 'Thôi đứng dậy. Đi kêu nó vô đây. Má phải nói với nó.', 0.28), ('KE', 'Tôi chạy thẳng ra chái.', 0.2), ('LANH', 'Chị Hai đâu anh?', 0.28), ('THANH', 'Chị nói muốn rửa mặt. Anh đi lấy nước, mới quay vô hổng thấy chị nữa.', 0.28), ('KE', 'Tôi nhìn cái khăn trên gối. Chiếc khăn cũ cháy xém mà chị đã nhặt lại từ bếp, còn hai đường chỉ vá.', 0.2), ('KE', 'Cái khăn ấy trắng tinh. Không còn dấu ngón tay nào.', 0.2), ('KE', 'Tôi đưa đèn sát vách. Ở góc chái có một hình người lom khom, tóc búi thấp.', 0.2), ('KE', 'Hình người ấy cố ngẩng đầu. Tôi nhận ra bóng của chị.', 0.2), ('KE', 'Tôi gọi chị Hai. Không có tiếng trả lời.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(29)
