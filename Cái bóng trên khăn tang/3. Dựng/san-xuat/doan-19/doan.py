"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('MA', 'Cái gì vừa chạy trên vách vậy, Năm?', 0.28), ('DI', 'Em hổng biết. Hồi nhỏ em nghe người ta kể chuyện nhà có người chết rồi còn người khác mất theo. Họ gọi là trùng tang.', 0.28), ('KE', 'Má nghe vậy, hai bàn tay nắm vào nhau.', 0.2), ('HANH', 'Tía thương tụi con lắm. Tía đâu có làm gì tụi con.', 0.28), ('KE', 'Chẳng ai đáp lời chị. Anh Hai đứng gần đó, nhưng cũng chẳng nắm tay chị.', 0.2), ('KE', 'Tôi thấy mặt chị lúc ấy. Vừa sợ, vừa như bị ai giật mất chỗ dựa.', 0.2), ('KE', 'Sáng hôm sau, má xuống bến rửa mặt. Bậc gỗ ẩm trơn, má trượt chân.', 0.2), ('KE', 'Thành chạy tới đỡ. Má đau quá, không đứng lên được.', 0.2), ('THANH', 'Em lấy áo cho má. Anh đi kêu xuồng, đưa má ra trạm xá.', 0.28), ('KE', 'Anh không chờ ai nói thêm.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(19)
