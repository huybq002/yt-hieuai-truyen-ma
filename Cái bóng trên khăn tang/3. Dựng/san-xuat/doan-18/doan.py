"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('DUOC', 'Gì mà la dữ vậy?', 0.28), ('LANH', 'Có cái bóng. Em thấy nó kéo chị.', 0.28), ('KE', 'Mấy người nhìn vách. Chỉ còn một vết muội cũ.', 0.2), ('KE', 'Anh Hai đỡ chị dậy. Má đứng im, nhìn vệt đen trên chiếc khăn cháy xém.', 0.2), ('DI', 'Nhà vừa có tang mà xảy ra chuyện vầy. Hay là trùng rồi?', 0.28), ('KE', 'Má nghe chữ đó, ngồi bệt xuống ghế.', 0.2), ('KE', 'Tôi chưa kịp hỏi dì nói gì, trên tấm vách đã mọc thêm một bàn tay.', 0.2), ('KE', 'Lần này, không chỉ có mình tôi nhìn thấy.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(18)
