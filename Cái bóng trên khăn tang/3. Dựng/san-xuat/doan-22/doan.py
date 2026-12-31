"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Chị ở đây cũng được. Em vô với má đi.', 0.28), ('KE', 'Chái nằm sát bếp, chỉ có cái chõng tre. Gió tạt qua mấy khe vách.', 0.2), ('KE', 'Tôi đặt đèn xuống.', 0.2), ('LANH', 'Em ngồi lại với chị.', 0.28), ('DUOC', 'Em chịu khó đêm nay. Mai anh tính.', 0.28), ('HANH', 'Anh cũng sợ em hả anh?', 0.28), ('KE', 'Anh Được nhìn xuống sàn. Anh kéo mùng lên, buộc một góc.', 0.2), ('DUOC', 'Anh sợ má lo thêm.', 0.28), ('KE', 'Chị không hỏi nữa.', 0.2), ('KE', 'Đúng lúc ấy, ông Sáu chèo xuồng ghé. Ông sống bên kia rạch, thường đưa người qua trạm xá.', 0.2), ('KE', 'Ông nghe chuyện, liền hỏi tôi.', 0.2), ('SAU', 'Ai nói con Hạnh bỏ tía mày? Bữa đó tao đi chung mà.', 0.28), ('LANH', 'Dạ, người ta đồn chị... có lấy tiền của tía.', 0.28), ('SAU', 'Tiền trong nhà mày sao tao biết. Nhưng chuyến đó, nó trả tiền xuồng bằng tiền nó. Nó đi lo chạy chữa cho ổng. Tao thấy tận mắt.', 0.28), ('KE', 'Tôi nghe mà không dám nhìn ông.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(22)
