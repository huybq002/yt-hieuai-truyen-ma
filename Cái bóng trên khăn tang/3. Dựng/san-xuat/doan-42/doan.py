"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Đám giỗ đầu của tía, má dắt chúng tôi ra thăm mộ. Hôm đó nước đã xuống, lối vườn ráo chân.', 0.2), ('KE', 'Chị Hai nắm tay tôi đi trước, má theo sau.', 0.2), ('KE', 'Mấy người trong nhà ngồi lại lâu lắm. Nhắc chuyện tía lúc còn sống, rồi cùng cười.', 0.2), ('KE', 'Cái đèn dầu tía để lại, tới giờ vẫn nằm trong nhà tôi.', 0.2), ('KE', 'Chị Hai già rồi, cũng như tôi. Lâu lâu chị sang chơi, hai đứa lại ngồi sát nhau như hồi trẻ.', 0.2), ('KE', 'Có bữa cúp điện, tôi thắp cái đèn cũ lên.', 0.2), ('KE', 'Trên vách, chỉ có hai cái bóng.', 0.2), ('KE', 'Một cái cao, một cái thấp.', 0.2), ('KE', 'Cả hai đều còn có nhau.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(42)
