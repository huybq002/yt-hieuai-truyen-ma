"""Lời theo kịch bản đã duyệt; cảnh theo manifest. CHƯA DỰNG."""
LOI = [('KE', 'Anh Hai sửa lại bậc thềm nơi má té. Thành đưa chìa khóa xuồng cho chị.', 0.2), ('THANH', 'Chị giữ chung với em. Có việc gấp thì mình kiếm người giúp, khỏi đợi ai.', 0.28), ('KE', 'Chị nhận chìa, treo lên chỗ cả nhà đều lấy được. Rồi chị bưng nước cho hai anh em uống.', 0.2), ('KE', 'Anh Hai cũng đưa chị coi cuốn sổ chi tiêu, nói từ nay mọi người cứ hỏi thẳng nhau. Chị gật, kéo ghế mời tôi ngồi chung.', 0.2), ('KE', 'Tôi xin chị cho vá lại góc khăn. Chị gật.', 0.2), ('KE', 'Hồi đó, chị dạy tôi vá dép, nấu cơm, đủ thứ việc lặt vặt. Bữa ấy, chị dạy tôi một chuyện không thể học bằng kim chỉ.', 0.2), ('HANH', 'Lần sau có chuyện, cứ nói với chị trước nghen em.', 0.28), ('LANH', 'Dạ.', 0.28), ('KE', 'Tôi tưởng chị nói về chuyện cái khăn. Sau này tôi mới hiểu chị nói chuyện chúng tôi với nhau.', 0.2), ('KE', 'Chị cần người ngồi lại nghe chị, chứ không cần người đứng từ xa thương hại chị.', 0.2)]
MO_DEN=False; TAT_DEN=False; DUOI=.6

from dao_dien_tang import bind
canh,tieng,ma=bind(41)
