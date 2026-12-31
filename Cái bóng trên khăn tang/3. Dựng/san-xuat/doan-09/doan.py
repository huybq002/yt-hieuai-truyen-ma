"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('THANH', 'Anh Hai, má với dì đang kiếm tiền của tía.', 0.28), ('DUOC', 'Tiền để đâu thì tìm. Giờ tía mất rồi, nhắc chi cho rối thêm.', 0.28), ('THANH', 'Dì nói chỉ có chị Hai biết chỗ.', 0.28), ('KE', 'Anh Hai ngừng quấn dây. Anh nhìn lên nhà.', 0.2), ('DUOC', 'Em cất tiền tía ở đâu?', 0.28), ('HANH', 'Em nhớ để dưới một cái hộp. Lát em vô kiếm. Tía dặn em giữ để má xài.', 0.28), ('DUOC', 'Vậy có lấy ra đồng nào hông?', 0.28), ('KE', 'Câu hỏi làm chị khựng lại.', 0.2), ('HANH', 'Anh nghĩ em lấy tiền của tía thiệt sao?', 0.28), ('DUOC', 'Anh hỏi vậy thôi.', 0.28), ('KE', 'Anh đặt ca nước xuống mép ván. Chị quay đi. Nước trong ca còn đầy.', 0.2), ('KE', 'Tôi đứng ở đầu bếp, nghe hết. Tôi ước lúc đó mình đã bước ra.', 0.2), ('KE', 'Tôi nhìn bàn tay anh Hai. Hồi trước mỗi lần chị bưng nước xuống, anh thường đỡ ngay. Bữa đó anh để chị đứng chờ.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(9)
