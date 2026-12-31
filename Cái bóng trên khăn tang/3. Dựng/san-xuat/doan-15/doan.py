"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tôi vừa bước tới cửa thì nghe tiếng dây phơi bật một cái.', 0.2), ('KE', 'Ngoái lại, tôi thấy chiếc khăn cũ trắng tinh. Tôi tưởng hết rồi.', 0.2), ('KE', 'Cho tới khi chị Hai cúi xuống lấy chén.', 0.2), ('KE', 'Trên chiếc khăn mới, một bàn tay đen đang hiện ra từng ngón một.', 0.2), ('LANH', 'Chị coi đi. Nó theo chị qua đây rồi nè.', 0.28), ('KE', 'Chị soi khăn trong miếng gương nhỏ. Lần này chị nhìn thấy.', 0.2), ('KE', 'Môi chị tái đi. Chị đặt khăn xuống, lùi về phía tôi.', 0.2), ('HANH', 'Chị có làm gì đâu, Lành.', 0.28), ('LANH', 'Em biết. Chị ở sát em nghen.', 0.28), ('KE', 'Nói vậy, nhưng lòng tôi đã bắt đầu sợ chị.', 0.2), ('KE', 'Tôi sợ cái tay kia. Tôi sợ nó bò sang vách, bò qua tôi.', 0.2), ('KE', 'Còn có một điều tôi sợ hơn hết. Là nếu chị kể chuyện bữa đó trước mặt mọi người.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(15)
