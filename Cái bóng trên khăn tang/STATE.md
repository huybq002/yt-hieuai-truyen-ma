# STATE – Cái bóng trên khăn tang
- Giai đoạn: Dựng (V3 đã duyệt; sản xuất toàn tập bị chặn tại khâu giọng).
- Thể loại: truyện ma dân gian miền Tây, 2D kiểu rợn. Kịch bản 35 phút đã xong, chưa dựng toàn tập.
- 30/12/2026: người dùng cần đồ họa và âm thanh tốt hơn, nghiên cứu SFX mã nguồn mở, chuyển động thật 30 FPS. Demo V2 có 11 góc máy, bản thu CC0 mới, phối stereo và 900 khung riêng.
- Bài học chờ: 30 FPS phải tính từ khung render, không dùng bản 15 FPS nhân đôi. Tăng chi tiết nền, chuyển động chính/phụ theo lời, dùng SFX thu thực có giấy phép CC0 và ghi nguồn; giọng giữ ở tiền cảnh, tránh cue âm thanh quá đột ngột.
- Việc tiếp theo: người dùng duyệt V2; kiểm tra phát âm và cảm xúc bằng tai; chốt mức độ chi tiết/hiệu ứng rồi mới dựng từng đoạn.

- 30/12/2026: người dùng yêu cầu đổi tiêu đề góc trái thành “Truyện Ma” và đọc bản repo mới. Demo đã sửa tên; lần dựng tiếp dùng AGENTS.md tại main 9bf9b50, mẫu Người gõ cửa xin ngải, khớp từng cụm lời, cận cảnh liền cổ/vai/thân, tay mềm và ma không mặt đúng mẫu, kiểm mưa/tiếng phụ theo từng nửa giây. V2 chỉ sửa tiêu đề, không tuyên bố đã dựng lại hình theo toàn bộ quy chuẩn mới.

- Demo V3: dựng lại đoạn 01 theo cấu trúc Người gõ cửa xin ngải và engine tại 9bf9b50. 12 góc máy, tay bóng dài liền khối, bố cục nhân vật/khăn tang rõ, tiêu đề Truyện Ma, cue hình và SFX theo cụm lời. Giọng Sound nháp cũ và mốc chữ ước lượng; VieNeu/ASR/Chromium chưa chạy ở môi trường demo. Chờ duyệt demo rồi mới sản xuất toàn tập.

- 30/12/2026: **Người dùng chốt V3**; yêu cầu dựng trọn tập ~35 phút, VieNeu, 1080p 30 FPS. Giai đoạn chuyển sang Dựng. 42 đoạn được chuẩn bị trong `3. Dựng/san-xuat`, 125 cảnh/458 dòng nguyên văn; VieNeu 3.9.0 đã tạo giọng thật đoạn 01 (Thiện Minh + Mỹ Duyên), 9 preset đã xác minh; chưa ASR. Khởi động bộ thu các đoạn còn lại bị bảo mật chặn do kết nối telemetry Microsoft ngoài dự kiến. Chromium tải lỗi 403. Chờ môi trường VieNeu/ONNX chặn telemetry được xác nhận an toàn rồi mới tiếp tục. Không thay Sound, không tuyên bố đã dựng cả tập.

- 31/12/2026: phục hồi checkpoint từ GitHub; máy phiên mới không còn model VieNeu. Giữ nguyên giọng thật đoạn 01, điều chỉnh nhịp kể 193 chữ/phút, 14 góc máy; phối lại theo từng nửa giây, min 15,8 dB. Mốc chữ sơ bộ chưa ASR. Chuẩn bị hình đoạn 02 (12 góc), chưa thu giọng và chưa xuất video đoạn 02. Không thay Sound; chưa dựng toàn tập.

- Đã xuất và lưu bản kiểm đoạn 01 (VieNeu thật): 1920×1080, 30 FPS, 982 khung, 32,733 giây; AAC stereo 48 kHz, -14,0 LUFS, đỉnh -2,0 dBFS. MP4 không đưa vào git. Bản kiểm chưa ASR, chưa thay thế bản duyệt V3 hay bản hoàn chỉnh của tập.

- 31/12/2026: người dùng yêu cầu intro chung kênh Truyện Ma – Vùng Núi, đếm ngược 3–2–1 trước lời kể, sau intro mở bằng một câu hỏi dẫn truyện theo đúng tình tiết. Intro gốc 6,4 giây, giọng hook VieNeu Thiện Minh đã thu offline; thêm engine nối mở đầu không mã hóa lại thân phim.

- 31/12/2026: đã dựng đủ 42 đoạn V4 với giọng VieNeu, nối intro 192 khung + câu hỏi 196 khung + thân phim 63.808 khung, tổng 64.196 khung / 35:39,87, 1920×1080 30 FPS. Đã kiểm toàn bộ 63.808 gói H.264 thân phim khớp bản V4 gốc; ghép stream-copy, kiểm giải mã hai điểm nối. Giọng hỏi Thiện Minh, thu offline đã xác minh, giảm nhịp 0,75, phụ đề đúng câu hỏi. Bản REVIEW chờ người dùng xem/nghe. Video không lưu git.
