# Lỗi kỹ thuật đã gặp

- **Kiểu tiếng nền riêng** (vd. làng mùa khô): khai `AMB_THEM` trong code đạo diễn VÀ để mỗi `doan.py` nhập vào; bảng xem thử không chạy âm thanh nên chỉ lộ lỗi khi dựng. Chạy `thoai` + `am` cho mọi đoạn trước `dung-het`.
- **Câu rất ngắn** (dưới 2,5 giây): whisper hay bịa chữ (“Hãy subscribe…”). Giữ giờ chia theo kịch bản; nghe tay.
- **“Khớp %” trong SOI thấp bất thường** (28–70%) thường do whisper bịa trên đoạn dài có nghỉ. Kiểm bằng `soat_giong.py` (so từng file giọng) trước khi kết luận thiếu tiếng.
- **Hình phải đúng chữ**: đọc lại câu phụ đề cạnh ảnh xem thử (đã từng vẽ heo cho câu “Mẹ bán một con bò”).
- **Cảnh tối**: SOI báo góc dưới 7/100 thì mở ảnh xem; gầm sàn, đêm ngoài trời dễ thành đen đặc trên điện thoại. Góc cố ý tối (mặt nửa bóng, đốm than cuối phim) giữ được.
- **Người quay lưng trong đêm** dễ thành một khối đen: cần cổ, tai, viền sáng.
- **Chỉnh nhạc một đoạn**: `NHAC_DB` trong `doan.py`, rồi chỉ cần `am` + `ghep` (không phải dựng lại hình).
- **Gửi file trong app** có giới hạn (gặp 500 MB rồi 400 MB): dùng `tm.py gui`.
- **Phiên mới, máy mới**: video và nền không có trong git, giọng thì có. `dung-het` tự vẽ lại nền.

- **Góc máy bị soi “quá tối” sau khi đã dựng cả tập**: không cần dựng lại hình. Chép `3. Dựng/lam_sang.sh` của tập “Người gõ cửa xin ngải”, ghi đoạn và khoảng giây, chạy sau khi dựng và trước khi ghép.

## Thêm câu vào kịch bản đã có giọng
`giong_vieneu.py` đọc lại **mọi câu** của vai, mỗi lần đọc một khác, nên câu đang ổn có thể hỏng. Trước khi sửa lời chạy `scripts/giu_giong.py <đoạn…>` (đặt `VIENEU_CHON`), sửa lời xong mới đọc.
- **Việc chạy nền quá 2 giờ bị dừng** (thu giọng 61 đoạn mất ~2,5 giờ): chạy tiếp từ đoạn dở, câu đã đọc nằm trong bộ nhớ đệm giọng nên không đọc lại.
- **Sửa một tệp `.py` chung của tập làm `dung-het` coi mọi đoạn là cũ**: chỉ sửa vài cảnh thì chạy `dung` riêng các đoạn đó rồi `ghep`; chỉ sửa âm lượng thì chạy `am` rồi `ghep`.
- **Câu rất ngắn hoặc giọng hai lớp của cái xác**: máy dò chữ hay bịa. Nghe thử bản đọc thô trước khi đọc lại.
