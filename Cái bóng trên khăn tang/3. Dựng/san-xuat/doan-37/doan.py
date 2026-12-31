"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('THANH', 'Lành, nó chỉ em kìa.', 0.28), ('KE', 'Tôi thấy má nhìn tôi. Anh Hai nhìn tôi. Chị Hai thì ráng ngồi ngay ngắn để khỏi ngã.', 0.2), ('KE', 'Tôi muốn nói riêng với chồng sau. Tôi muốn chạy khỏi căn nhà đó.', 0.2), ('KE', 'Tôi nhớ cái bữa chị đứng ngoài bếp nhận lỗi cháy nồi giùm tôi. Chuyện nhỏ vậy chị còn dám nói. Sao một chuyện lớn như vầy tôi lại để mặc chị?', 0.2), ('KE', 'Nhưng chạy thì người ở lại sẽ là chị.', 0.2), ('LANH', 'Bữa tía bệnh, chị hỏi chìa khóa xuồng. Em giữ trong túi mà không đưa. Em sợ anh Thành la em.', 0.28), ('KE', 'Thành nhìn cái chìa rồi nhìn tôi.', 0.2), ('LANH', 'Chị phải đi tìm xuồng khác. Vậy mà em kể với dì là chị bỏ ra bến.', 0.28), ('LANH', 'Em biết chị đi lo cho tía. Em hổng kể lại cho đúng. Em để mọi người tưởng chị bỏ mặc tía.', 0.28), ('KE', 'Tôi ngước lên nhìn anh Hai.', 0.2), ('LANH', 'Em xin lỗi chị. Em xin lỗi cả nhà. Mai em đi nói lại với từng người nghe em nói.', 0.28)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(37)
