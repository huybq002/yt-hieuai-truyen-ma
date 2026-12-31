"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('SAU', 'Nhà mới có người mất, đừng vì đau bụng mà làm đau người khác. Chuyện gì chưa rõ, hỏi cho rõ.', 0.28), ('KE', 'Ông nói tối mai sẽ qua, nếu nhà muốn nghe rõ chuyện chuyến xuồng.', 0.2), ('KE', 'Ông chống chèo đi. Tôi nhìn theo mãi.', 0.2), ('KE', 'Tôi trở lại chái. Chị Hai đang ngồi ôm gối.', 0.2), ('KE', 'Đèn tôi vừa đưa qua cửa, bóng cái chõng hiện lên. Bóng tôi kéo dài xuống sàn.', 0.2), ('KE', 'Tôi đưa đèn cao hơn, rọi vào người chị.', 0.2), ('KE', 'Ghế, chõng và cái mùng đều có bóng. Riêng chỗ chị ngồi thì không.', 0.2), ('LANH', 'Chị Hai, qua đây. Qua bên em.', 0.28), ('KE', 'Chị bước xuống chõng. Khi chị đứng sát tôi, một chút bóng mờ hiện dưới chân chị.', 0.2), ('KE', 'Tôi dịch ra một bước. Nó lại tắt.', 0.2), ('KE', 'Tôi không dám dịch ra lần nữa.', 0.2), ('KE', 'Tôi kéo cái đèn lại gần hai đứa. Ánh sáng rõ hơn, mà bóng chị không khá hơn chút nào. Chỉ khi tôi chạm vào vai chị, nó mới đậm lên.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(23)
