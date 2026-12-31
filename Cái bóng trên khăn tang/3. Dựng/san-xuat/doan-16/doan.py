"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Chị thức mấy đêm rồi. Tôi bảo chị chợp mắt một chút.', 0.2), ('KE', 'Chị lại lấy khăn cũ, nói cái mới cứng làm chị nhức đầu. Chị đặt khăn vá cạnh gối, rồi quay mặt vô vách.', 0.2), ('KE', 'Khi chị ngủ, tôi cầm chiếc khăn lên. Tôi chỉ định thử xem dấu đen có dính sang tay mình không.', 0.2), ('KE', 'Cái khăn nhẹ tênh. Vậy mà lúc tôi kéo nó ra, chị bỗng rùng mình.', 0.2), ('KE', 'Tôi nghĩ bụng, thứ gì bám vào vải thì bỏ cái vải đi.', 0.2), ('KE', 'Bếp còn chút than đỏ. Tôi lấy kẹp, đưa một góc khăn lại gần.', 0.2), ('KE', 'Tôi không muốn chị biết mình làm vậy. Tôi chỉ muốn mọi chuyện hết đi cho rồi.', 0.2), ('KE', 'Giờ nghĩ lại, tôi đã lầm.', 0.2), ('KE', 'Một sợi chỉ cong lên. Mùi vải khét len vào mũi.', 0.2), ('KE', 'Bàn tay đen chợt dãn ra như nước đổ trên mặt bàn.', 0.2), ('KE', 'Nó trườn khỏi mép khăn. Bò qua miếng gạch. Rồi chui thẳng xuống dưới bóng cái bếp.', 0.2), ('LANH', 'Trời đất!', 0.28)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(16)
