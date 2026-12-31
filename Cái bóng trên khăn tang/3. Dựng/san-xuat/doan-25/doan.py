"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Đêm đó tôi không ngủ. Chị Hai nằm trên chõng, tôi nằm dưới chiếu.', 0.2), ('KE', 'Hễ chị trở mình, cái vách lại phát ra tiếng sột soạt. Tôi nhích tới, nắm lấy tay chị.', 0.2), ('HANH', 'Lành à. Nếu mai chị về bên ngoại ít bữa, em có buồn hông?', 0.28), ('LANH', 'Chị đừng đi đâu hết.', 0.28), ('HANH', 'Chị ở đây từng đó năm. Chị chưa từng coi cái nhà này là nhà người khác. Bây giờ tự nhiên nghe tiếng dép của mình ngoài hiên cũng sợ người ta khó chịu.', 0.28), ('KE', 'Tôi kéo mền lên cho chị. Tôi muốn nói xin lỗi, nhưng rồi lại nuốt xuống.', 0.2), ('KE', 'Tôi sợ mất những thứ chị đang mất.', 0.2), ('KE', 'Tôi sợ má nhìn mình như nhìn chị. Sợ chồng hỏi sao tôi không biết lo cho tía. Càng sợ, tôi càng để chị chịu phần nặng hơn.', 0.2), ('THANH', 'Em vô nhà ăn chút đi. Anh ngồi đây coi chị cho.', 0.28), ('LANH', 'Anh đừng có bỏ chị một mình nghen.', 0.28), ('KE', 'Thành thấy tôi nói lạ, nhưng cũng gật. Tôi đợi anh kéo ghế sát chõng, mới rời khỏi chái.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(25)
