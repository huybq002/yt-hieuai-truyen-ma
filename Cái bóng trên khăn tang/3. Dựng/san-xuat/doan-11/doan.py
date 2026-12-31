"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('MA', 'Để đó. Má tự làm.', 0.28), ('HANH', 'Má mệt rồi, để con.', 0.28), ('MA', 'Má nói để đó.', 0.28), ('KE', 'Chị rụt bàn tay về. Má ôm áo đi ra. Chị ngồi một mình, nhìn xuống hai đầu gối.', 0.2), ('KE', 'Tôi nghe chị hít một hơi thật sâu. Chị không khóc trước mặt má. Chị chỉ gập từng mép áo cho ngay ngắn, dù áo đã xếp xong.', 0.2), ('KE', 'Tôi kiếm chuyện nói cho chị vui. Tôi nhắc bữa hai chị em làm cháy nồi cơm.', 0.2), ('KE', 'Chị mỉm cười mà mắt ươn ướt.', 0.2), ('LANH', 'Má buồn nên vậy thôi chị. Đừng để bụng.', 0.28), ('HANH', 'Ừ. Chị biết mà.', 0.28), ('KE', 'Tôi nhấc đèn lên, tính đi lấy nước. Bóng tôi trên vách trượt theo ánh sáng.', 0.2), ('KE', 'Bóng chị cũng trượt.', 0.2), ('KE', 'Nhưng ở ngay chân tóc chị, một dải đen kéo ngược về phía đèn.', 0.2), ('KE', 'Tôi đưa đèn qua phải. Dải đen lại kéo qua trái.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(11)
