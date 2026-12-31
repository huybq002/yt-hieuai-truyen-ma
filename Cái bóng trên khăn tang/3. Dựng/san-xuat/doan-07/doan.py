"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('MA', 'Tía bây nói để tiền đây mà. Sao hổng còn đồng nào?', 0.28), ('DI', 'Chị hỏi con Hạnh thử coi. Nó ở gần ảnh nhứt.', 0.28), ('KE', 'Má đặt cái hộp xuống. Má không trả lời dì. Ngoài nhà, người đến viếng đang đứng nói chuyện.', 0.2), ('DI', 'Bà con đang hùn tiền lo đám. Con biết phong bì của tía ở đâu hông?', 0.28), ('HANH', 'Tía có dặn con cất chỗ kín. Con để nguyên chớ đâu có xài. Để con nhớ coi.', 0.28), ('KE', 'Chị đưa mắt nhìn xuống bếp. Một người gọi chị bưng nước, chị vội đi.', 0.2), ('KE', 'Chị còn quay lại, hỏi má có muốn chị kiếm ngay không. Má lắc đầu, nói để khách về rồi kiếm. Dì Năm thì vẫn đứng tựa cột.', 0.2), ('KE', 'Dì Năm nhìn theo, lắc đầu.', 0.2), ('DI', 'Nó biết chỗ tiền mà ngập ngừng như vậy, ai mà yên bụng.', 0.28), ('KE', 'Người khách nhìn chị Hai từ đầu tới chân. Bà nói nhỏ với người bên cạnh.', 0.2), ('KE', 'Tôi nhìn thấy vệt đen trên khăn dài thêm một chút.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(7)
