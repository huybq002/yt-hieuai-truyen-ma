"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('LANH', 'Chị Hai. Có em đây. Chị nắm tay em nghen.', 0.28), ('KE', 'Bàn tay chị lạnh buốt. Tôi kéo nhẹ, chị bước ra khỏi góc tối, lảo đảo tựa vào tôi.', 0.2), ('KE', 'Cứ như chị vừa bị nhốt ở nơi không có ánh sáng. Chị mở mắt, nhưng không nói được.', 0.2), ('KE', 'Anh Hai mừng đến khóc. Tôi nói anh đứng sát chị, đừng rời ra.', 0.2), ('DUOC', 'Rồi phải làm sao nữa?', 0.28), ('LANH', 'Đưa chị lên nhà. Đèn đâu, lấy theo hết.', 0.28), ('KE', 'Tôi nhìn cái bóng đen trên vách. Nó tiếp tục kéo dài sau lưng chị.', 0.2), ('KE', 'Mỗi khi anh Hai đi trước vài bước, chị lại khựng lại, như chân bị mắc dưới sàn. Tôi nhắc anh chậm thôi, mình đi cùng nhau.', 0.2), ('KE', 'Chúng tôi đỡ chị ngồi xuống cạnh má. Má rờ trán chị, lấy áo khoác cho chị.', 0.2), ('KE', 'Chị nhìn má, mắt lạc đi.', 0.2), ('MA', 'Con ở đây. Má kiếm ra tiền rồi. Má biết rồi.', 0.28), ('KE', 'Một ngón tay đen trên vách bỗng co lại.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(32)
