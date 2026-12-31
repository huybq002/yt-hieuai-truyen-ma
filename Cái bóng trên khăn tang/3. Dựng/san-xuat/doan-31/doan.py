"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Anh Hai, chị Hai mất rồi. Chị bị kẹt trong chái!', 0.28), ('DUOC', 'Mất là mất sao? Có ai thấy nó xuống bến hông?', 0.28), ('KE', 'Anh chạy vòng nhà, gọi chị. Thành chạy ra bến. Dì Năm soi từng gian buồng.', 0.2), ('KE', 'Không đâu có chị.', 0.2), ('KE', 'Anh Hai chạy lại với giọng khàn đặc. Anh hỏi tôi sao chị có thể biến mất trong cái chái nhỏ như vậy. Tôi chỉ biết kéo anh vô.', 0.2), ('KE', 'Tôi biết nếu chị có thể tự đi, chị đã không để cái khăn chị quý trên chõng.', 0.2), ('KE', 'Tôi lấy đèn, đi trở vô chái. Hướng đèn qua trái, qua phải.', 0.2), ('KE', 'Cái bóng nhỏ của chị hiện giữa tấm vách. Nó cuộn tròn, như người ngồi bó gối giữa hai bức tường.', 0.2), ('DUOC', 'Hạnh! Em đâu rồi?', 0.28), ('KE', 'Anh quờ tay vào ván. Ván cứng ngắc.', 0.2), ('KE', 'Hình chị đưa một bàn tay ra. Bóng đen bên trên lập tức sà xuống.', 0.2), ('KE', 'Tôi lập tức đứng áp vai vào chỗ bóng chị. Hình bàn tay nhỏ rõ dần dưới ánh đèn.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(31)
