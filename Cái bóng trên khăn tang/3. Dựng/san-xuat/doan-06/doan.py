"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('DI', 'Tía bây có để dành chút tiền. Bữa nay má bây kiếm hoài hổng ra. Mày biết để đâu hông?', 0.28), ('LANH', 'Dạ, con hổng biết.', 0.28), ('KE', 'Đó là sự thật. Tôi không biết tiền nằm ở đâu.', 0.2), ('KE', 'Nhưng câu trước của tôi thì chưa phải là sự thật trọn vẹn.', 0.2), ('KE', 'Dì đi thẳng lên nhà trên. Tôi nghe dì hỏi má về tiền tía.', 0.2), ('KE', 'Chị Hai không nghe thấy. Chị đang sửa lại cái đèn dầu, lau muội đen bám chụp kính.', 0.2), ('KE', 'Chị ngẩng mặt nhìn tôi, cười một cái rất mệt.', 0.2), ('KE', 'Tôi định chạy lại giúp chị. Bỗng thấy trên khăn có một vệt đen bằng hạt lúa.', 0.2), ('KE', 'Chị không chạm vào muội đèn. Vệt ấy nằm ở phía sau đầu, tận chỗ chị không với tới.', 0.2), ('KE', 'Tôi bước qua phía cửa để xem kỹ. Nắng ngoài hiên không chiếu tới chỗ ấy, vậy mà vệt đen rõ như vừa được vẽ lên.', 0.2), ('KE', 'Tôi nghĩ bụng, lát nữa lấy nước lau là xong.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(6)
