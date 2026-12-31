"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Chị Hai, chị qua bên em ngồi đi.', 0.28), ('KE', 'Chị nhích qua. Tôi giơ đèn lên cao.', 0.2), ('KE', 'Dải đen cuộn lại. Trong một nhịp thở, nó biến thành một cái cổ tay, quặp chặt lấy bóng đầu chị.', 0.2), ('KE', 'Tôi buông tiếng kêu. Dầu suýt đổ khỏi đèn.', 0.2), ('HANH', 'Lành, em bị sao vậy? Đưa đèn chị cầm.', 0.28), ('KE', 'Tôi đưa đèn cho chị. Trên vách không còn gì lạ.', 0.2), ('KE', 'Chị nhìn tôi, rồi cúi xuống chiếc khăn.', 0.2), ('KE', 'Dấu tay vẫn nằm ở đó.', 0.2), ('LANH', 'Chị tháo khăn ra đi. Em xin chị đó.', 0.28), ('KE', 'Chị tháo khăn. Và trong một thoáng, tôi thấy cái dấu tay ấy siết lại.', 0.2), ('KE', 'Không phải trên khăn.', 0.2), ('KE', 'Mà ngay trên bóng cổ chị.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(12)
