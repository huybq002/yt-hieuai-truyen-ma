"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Tôi sửng sốt. Tôi xin má nói lại lần nữa.', 0.2), ('MA', 'Tiền tía bây còn nguyên. Con Hạnh hổng có lấy đồng nào hết.', 0.28), ('KE', 'Ngón tay ấy rụt thêm một đoạn. Tôi nhìn quanh nhà.', 0.2), ('KE', 'Phải rồi. Nó lớn lên không phải mỗi khi có mưa, hay có đám tang.', 0.2), ('KE', 'Hễ ai nói một lời oan cho chị, nó lại có thêm một ngón.', 0.2), ('KE', 'Tôi chợt nhớ tới hôm mình đứng trong bếp, thấy cái vệt đen đầu tiên.', 0.2), ('KE', 'Nếu lời nói làm nó lớn lên, vậy có lẽ chỉ những người nói ra mới làm nó nhỏ lại được.', 0.2), ('KE', 'Tôi kêu cả nhà đứng gần chị, nhìn thẳng vào vách.', 0.2), ('KE', 'Trong nhà lúc đó có năm người: má, anh Hai, chị Hai, Thành và tôi. Dì Năm đã xuống bến kêu ông Sáu.', 0.2), ('KE', 'Cái đèn cũ của tía đặt giữa chúng tôi. Trên vách hiện lên năm bóng người.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(33)
