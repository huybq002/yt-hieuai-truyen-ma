# Tự kiểm trước khi giao

`tm.py dung`/`soi` ghi `ra/SOI.md`. Rồi tự xem bảng ảnh `xem` (và 6–8 ảnh liên tiếp quanh lúc ma hiện: `xem <đoạn> 28.8 29.4 30 30.1 30.2 30.6`).

**Trước khi dựng**
- [ ] Đã đọc hết kịch bản và tìm nhạc, hiệu ứng nguồn mở hợp với nó (am-thanh.md); có `3. Dựng/am-thanh/NGUON.md`, mục nào dùng tiếng skill thì đã ghi

**Đo bằng máy**
- [ ] Không góc máy > 5,6 giây; không khung đứng yên ngoài chỗ tối cố ý
- [ ] Phụ đề lệch ≤ 0,2 giây, không dòng nào hiện < 0,7 giây
- [ ] Nghe lại bằng máy khớp ≥ 90%; từng chữ lệch đã xem là đọc sai hay máy nghe nhầm
- [ ] −14 ± 0,5 LUFS, đỉnh ≤ −1; nhạc thấp hơn giọng 14–20 dB
- [ ] Không rè: “bộ chặn đỉnh phải ép” ≤ 1% thời lượng (xem am-thanh.md)
- [ ] Không góc nào tối < 7/100

**Xem bằng mắt**
- [ ] **Không có đầu, tay, chân rời**: chạy `tm.py xem <đoạn>` (mỗi góc một hình), cận mặt phải có cổ + vai áo, tay có cẳng/tay áo ra khỏi khung, chân có ống quần ra khỏi khung, mép dưới thân không hở
- [ ] Không máu, vết thương hở, lưỡi sắc chạm da, trẻ em bị hại (`an-toan-youtube.md`), kể cả ảnh bìa
- [ ] Mỗi cụm chữ kể một chi tiết thì hình cho thấy đúng chi tiết đó (che phụ đề vẫn đoán được câu)
- [ ] Nét mặt đúng câu (không cười trong đám tang); mắt nhìn đúng phía người đối thoại
- [ ] Tay chạm đúng đồ vật; chân chạm đất; người không lơ lửng, không bị cắt đầu; không che mất phụ đề
- [ ] Ánh sáng đúng phía nguồn sáng; không trăng sáng giữa mưa; ngày/đêm đúng lời kể
- [ ] Mặt ma mở mắt đúng chữ; đom đóm đã tắt; tối đen rồi mới sang cảnh
- [ ] Nhân vật giữ nguyên tóc, áo giữa các góc; hai người không trùng màu áo
- [ ] Lời kể nói gì hình cho thấy đúng vậy (kể "quay lưng" thì không vẽ mặt)
- [ ] Tên kênh đọc được, tên truyện đúng tập này

**Truyện**
- [ ] Điềm nào cài cũng đã trả; không còn [CẦN KIỂM CHỨNG] ở xương sống
- [ ] Không trùng `so-tap.md`; không dùng tên, nhân vật, hình, tiếng kênh khác

**Báo cho người dùng** ngắn và thật: đã làm gì, tốn bao nhiêu credit, chỗ chưa ổn, chỗ cần tai người nghe. Những giới hạn đã biết: môi chỉ đóng/mở theo độ to; cử động đơn giản; giọng máy khó khóc nấc; một số chữ dễ nghe nhầm (chôn, gốc gáo, giàn).
Ảnh so với video mẫu chỉ để xem riêng, không đăng, không đưa vào skill.

- Lời kể không tự chỏi nhau: “câu dối đầu tiên”, “lần thứ hai”, “chưa bao giờ”, số ngày đêm còn lại. `soat-truyen` liệt kê các câu có chữ ấy, phải đọc lại. (Tập 8 lọt lỗi này.)

**Mở đầu kênh**
- [ ] Intro đúng file chuẩn `assets/intro/Intro_Truyen_Ma_Vung_Nui_1080p30.mp4`, SHA-256 khớp; chỉ chèn một lần. Intro đếm 3–2–1, tên Truyện Ma – Vùng Núi, không lời kể, không tình tiết; đúng 192 khung.
- [ ] Câu hỏi dẫn truyện do VieNeu đọc, hình và phụ đề đúng lời, không trả lời ngay hay spoil; rồi mới vào nội dung gốc.
- [ ] Không cắt lời, không mất cảnh, không lặp intro; mốc chương/phụ đề rời cộng đúng thời lượng intro + câu hỏi.
