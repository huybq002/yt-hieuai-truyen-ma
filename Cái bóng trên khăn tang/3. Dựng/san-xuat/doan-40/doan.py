"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tôi đưa đèn qua bên trái. Tất cả bóng trên vách trượt sang phải.', 0.2), ('KE', 'Đưa ngược qua bên kia, chúng lại trượt theo ánh đèn.', 0.2), ('KE', 'Bảy người trong nhà. Bảy cái bóng.', 0.2), ('KE', 'Tôi đếm lại lần nữa.', 0.2), ('LANH', 'Hết rồi, chị Hai.', 0.28), ('HANH', 'Ừ.', 0.28), ('KE', 'Chị cởi khăn, đặt vào lòng. Chị vuốt hai đường chỉ chéo, lần lượt vuốt những nếp nhăn.', 0.2), ('KE', 'Góc vải cháy xém vẫn còn. Dấu bàn tay đã biến mất.', 0.2), ('KE', 'Chị lại buộc khăn lên đầu, lần này không còn run nữa.', 0.2), ('KE', 'Sáng ra, dì Năm đi từng nhà đính chính chuyện tiền. Tôi đi với dì.', 0.2), ('KE', 'Có người nhìn tôi ngạc nhiên. Có người trách tôi sao không nói ngay từ đầu.', 0.2), ('KE', 'Tôi chịu nghe. Chị Hai đã chịu tiếng oan từng ấy ngày. Tôi không có quyền trốn sau lưng chị thêm nữa.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(40)
