"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Em hổng sợ chị sao?', 0.28), ('LANH', 'Sợ. Mà chị đâu có làm gì em.', 0.28), ('KE', 'Bàn tay chị siết bàn tay tôi. Vết đen trên vách rút lại một khúc.', 0.2), ('KE', 'Tôi bắt đầu hiểu: nó không sợ đèn. Nó sợ chị còn có người đứng cạnh.', 0.2), ('KE', 'Nhưng chỉ một mình tôi thì không đủ.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(24)
