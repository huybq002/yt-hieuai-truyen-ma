"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Khi chị lên tới bậc cửa, tôi nhìn ngay cái khăn.', 0.2), ('KE', 'Ba ngón. Rõ ràng là ba ngón.', 0.2), ('KE', 'Một ngón dài, hai ngón nhỏ hơn. Chúng vắt qua sợi chỉ vá như bàn tay đang nắm đầu chị.', 0.2), ('KE', 'Lần này tôi không còn dám đụng vào.', 0.2), ('KE', 'Tối ấy, khách thưa dần. Mưa đã nhẹ hột.', 0.2), ('KE', 'Chị Hai lấy mấy cái áo cũ của tía, xếp từng cái một. Tôi ngồi xếp chung.', 0.2), ('HANH', 'Cái áo này tía thích. Bữa đi trạm xá, tía còn hỏi chị có đem theo hông.', 0.28), ('LANH', 'Dạ.', 0.28), ('KE', 'Chị nhìn một chỗ sờn nơi cổ áo. Rồi chị lấy hộp kim chỉ, sửa lại cái lai.', 0.2), ('HANH', 'Hồi sống tía cứ đòi chị để đó, đừng mất công.', 0.28), ('KE', 'Tôi nhìn cái hộp, nhìn tay chị. Chị gấp áo xong, đặt hộp trở lại tủ. Không nhìn dưới hộp.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(10)
