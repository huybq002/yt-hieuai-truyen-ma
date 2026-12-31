"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Dì nói với ai chuyện chị Hai lấy tiền, giờ dì nói lại dùm. Tiền đây, má đếm đủ rồi.', 0.28), ('KE', 'Dì nhìn phong bì. Dì mở miệng định nói gì, nhưng không thành tiếng.', 0.2), ('SAU', 'Năm, coi cho kỹ. Đừng nói theo lời người khác nữa.', 0.28), ('DI', 'Hồi đó dì hổng thấy con lấy. Dì đoán bậy rồi đi nói với má con, nói với mấy bà ngoài xóm. Dì xin lỗi.', 0.28), ('KE', 'Một ngón tay biến mất ngay trước mắt chúng tôi. Bàn tay đen còn bốn ngón.', 0.2), ('KE', 'Dì nhìn ra sân, nơi mấy người hàng xóm thường ghé qua. Dì nói mai dì sẽ đi tìm từng người, không để lời oan nằm lại ở xóm.', 0.2), ('KE', 'Dì ôm ngực, ngồi lặng.', 0.2), ('SAU', 'Chính tui đưa hai người ra trạm xá. Hạnh chạy tìm xuồng, rồi cùng tui quay lại đón ông Bảy. Nó lo cho ổng, tui làm chứng.', 0.28), ('KE', 'Anh Hai nhìn vợ. Tôi thấy anh mím môi rất chặt.', 0.2), ('DUOC', 'Em... sao em hổng nói anh nghe?', 0.28)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(35)
