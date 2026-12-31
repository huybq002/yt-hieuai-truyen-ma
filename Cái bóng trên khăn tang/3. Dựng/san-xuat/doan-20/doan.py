"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('HANH', 'Để con đi theo chăm má.', 0.28), ('DI', 'Con ở nhà đi. Cho má yên bụng chút.', 0.28), ('KE', 'Chị Hai đứng lại. Tay còn chìa ra, cầm cái túi áo.', 0.2), ('KE', 'Trong túi là cái áo sạch chị chuẩn bị cho má. Chị quay vô lấy thêm chai nước, nhưng dì Năm đã mở dây xuồng.', 0.2), ('KE', 'Tôi lấy túi từ tay chị, bước lên xuồng với Thành.', 0.2), ('KE', 'Má quay mặt vào lòng tôi.', 0.2), ('MA', 'Con Lành, tía bây mới đi mà má cũng té. Rồi tới ai nữa hả con?', 0.28), ('LANH', 'Bậc gỗ trơn, má. Mình để người ta coi chân má trước đã.', 0.28), ('KE', 'Má gật, nhưng đôi tay vẫn run.', 0.2), ('KE', 'May má không bị thương nặng. Mọi người đưa má về nghỉ.', 0.2), ('KE', 'Đám người ghé hỏi thăm nghe hết chuyện. Đến tối, từ chuyện má té, họ kể thành chuyện nhà tôi bị trùng.', 0.2), ('KE', 'Một người nói chị Hai giữ tiền. Người khác nói chị bỏ mặc tía lúc bệnh.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(20)
