"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Nước sông đục như nước vo gạo.|Bờ đất trước nhà tôi mỗi sáng lại mất thêm một lóng tay.', 0.2), ('KE', 'Tôi mới về làm dâu hơn một năm. Chồng tôi là Thành, thứ tư trong nhà.', 0.2), ('KE', 'Còn chị Hai Hạnh đã sống ở đó gần chục năm.', 0.2), ('HANH', 'Đưa đây, em. Đi chân không trên bờ trơn lắm.', 0.28), ('LANH', 'Chị làm cái gì cũng lẹ hết trơn.', 0.28), ('KE', 'Chị cười, dùng dây lạt buộc quai dép cho tôi.|Rồi chị xắn quần, gánh hai thùng nước lên nhà.', 0.2), ('KE', 'Có chị, tôi ít khi phải lo việc nặng.', 0.2), ('KE', 'Chị biết tôi nhớ nhà, lâu lâu lại chèo xuồng chở tôi qua bên ngoại.|Mỗi lần về, chị dúi thêm nải chuối vào giỏ.|Chị không kể với ai.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6
from hoi_tuong import canh,tieng,ma

# Riêng đoạn này: 197 -> khoảng 192 chữ/phút.
from tap import VAI
VAI['KE']['nhip']=.72
