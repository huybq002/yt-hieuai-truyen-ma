"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Vô nhà, tôi không ăn. Tôi nhớ lời chị tối trước: tía dặn chị để tiền dưới một cái hộp.', 0.2), ('KE', 'Tôi nhìn quanh tủ. Chén, chai dầu, mấy cuộn chỉ. Có cái hộp kim bằng thiếc đã tróc màu.', 0.2), ('KE', 'Cái hộp ấy nhẹ lắm, sao dưới đáy có một miếng gỗ kê dày?', 0.2), ('KE', 'Tôi nhấc cái hộp. Nhấc luôn miếng gỗ kê.', 0.2), ('KE', 'Dưới miếng gỗ, một phong bì gấp mép nằm im. Bìa giấy ghi bằng nét chữ xiêu vẹo của tía.', 0.2), ('KE', 'Tiền để má xài. Tôi đọc đi đọc lại mấy chữ đó.', 0.2), ('KE', 'Mối dán cũ vẫn nguyên. Không có dấu bị mở.', 0.2), ('KE', 'Tôi cầm phong bì mà hai tay lạnh ngắt. Thứ này nằm trong nhà suốt mấy ngày. Mọi người cứ hỏi nhau, trách nhau, nhưng chẳng chịu tìm cho kỹ.', 0.2), ('LANH', 'Má, tiền nè. Chị Hai cất dưới hộp kim đúng như tía dặn.', 0.28), ('KE', 'Má nhìn dòng chữ. Khóe mắt má đỏ lên.', 0.2), ('MA', 'Chữ ổng. Ổng hay viết cái chữ m như vầy.', 0.28), ('KE', 'Má mở phong bì trước mặt tôi.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(26)
