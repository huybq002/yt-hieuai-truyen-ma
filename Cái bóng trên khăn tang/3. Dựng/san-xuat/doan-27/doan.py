"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tờ tiền cuối nằm sát đáy. Số tiền đúng với dòng tía ghi bên trong.', 0.2), ('MA', 'Còn đủ. Tía bây để dành mua thuốc cho má.', 0.28), ('KE', 'Má ngồi nhìn cái phong bì. Rồi má hỏi tôi một câu.', 0.2), ('MA', 'Sao hồi đó bây không nói cho má hay?', 0.28), ('KE', 'Tôi nhìn cái chìa khóa. Tôi nghe cổ họng mình nghẹn lại.', 0.2), ('KE', 'Tôi có thể nói chỉ là dì Năm hiểu lầm. Có thể nói chị Hai không biết mình cất tiền đâu.', 0.2), ('KE', 'Nhưng một điều khác vẫn còn nguyên.', 0.2), ('KE', 'Là chuyện cái chìa khóa đó.', 0.2), ('HANH', 'Lành, chìa khóa xuồng đâu? Chị nhờ ông Sáu chở tía đi trạm xá.', 0.28), ('KE', 'Bữa đó Thành đi giăng lưới chưa về. Trước khi đi anh dặn tôi coi chừng xuồng. Nước lớn, sợ ai mượn làm hư.', 0.2), ('KE', 'Chìa khóa nằm ngay trong túi áo tôi.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(27)
