"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Người nói câu trước, người thêm câu sau. Qua miệng vài người, chuyện đã thành chuyện khác hẳn.', 0.2), ('KE', 'Tôi đứng đó, biết phần họ nói về chị không đầy đủ. Tôi chỉ cần nói thêm vài câu.', 0.2), ('KE', 'Nhưng Thành đứng bên cạnh tôi. Tôi cúi xuống.', 0.2), ('MA', 'Để con Lành làm, con.', 0.28), ('KE', 'Chị Hai đặt chén xuống. Chị vẫn hỏi má có đau hơn không.', 0.2), ('KE', 'Má không nhìn chị.', 0.2), ('KE', 'Tôi thấy một nhúm tóc chị rơi xuống trán. Chị đưa tay sửa, ngón tay lạnh đến tím tái.', 0.2), ('THANH', 'Hay để chị Hai nghỉ bên chái một đêm. Má đỡ sợ rồi tính.', 0.28), ('DUOC', 'Em à, chị em trong nhà, làm vậy coi sao được.', 0.28), ('DI', 'Một đêm thôi mà. Bộ để má bây sợ hoài?', 0.28), ('KE', 'Anh Hai không cãi nữa.', 0.2), ('KE', 'Tôi nhìn qua phía chị. Chị đứng sau tấm màn, nghe rõ hết. Chị rút cái áo đang phơi xuống, gấp lại rất chậm.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(21)
