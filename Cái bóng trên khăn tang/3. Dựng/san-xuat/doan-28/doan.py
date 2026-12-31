"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Hay chị đợi anh Tư về chút. Ảnh dặn em đừng đưa xuồng cho ai.', 0.28), ('HANH', 'Tía mệt lắm rồi. Chị đi kêu ông Sáu, mình đâu tự chèo.', 0.28), ('KE', 'Tôi nghe chị nói, vẫn không đưa. Tôi nghĩ chồng về sẽ biết tính sao.', 0.2), ('KE', 'Tôi nghĩ mình không có quyền tự quyết.', 0.2), ('KE', 'Chị còn chỉ ra ngoài bến, nói ông Sáu biết con nước. Tôi vẫn lắc đầu. Chị nhìn cái túi áo của tôi, hình như biết chìa khóa ở trong đó.', 0.2), ('HANH', 'Thôi. Em ở với má. Chị đi kiếm xuồng khác.', 0.28), ('KE', 'Chị chạy ra mưa. Tôi quay vào nhà, vẫn giữ chìa khóa.', 0.2), ('KE', 'Một lát sau, nghe tiếng chị gọi ở bến. Ông Sáu kiếm được xuồng. Hai người trở lên đón tía ra trạm xá.', 0.2), ('KE', 'Tôi không biết nếu mình đưa chìa ngay thì mọi việc sẽ khác đi hay không.', 0.2), ('KE', 'Không ai có thể biết chắc điều đó.', 0.2), ('KE', 'Chỉ có một chuyện tôi biết rõ: chị đã cố tìm cách đưa tía đi, còn tôi thì giữ chìa lại.', 0.2), ('KE', 'Vậy mà khi dì hỏi, tôi chỉ kể chị bỏ ra bến.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(28)
