# Tiến độ – Cái bóng trên khăn tang

- Tập 4, Thần trùng miền Tây (hư cấu từ quan niệm dân gian về trùng tang).
- Người kể Tư Lành, tình cảm chị em dâu. Đích 35 phút, 16:9.
- Chế độ: người dùng đã chốt ý tưởng, chờ duyệt bản kịch bản hoàn chỉnh.

## Việc
- [x] 1. Ý tưởng – đã chọn
- [x] 2. Dàn ý, bảng điềm và nguồn kiểm chứng
- [x] 3. Bản thảo đủ 7 phần, 125 cảnh, 6005 đơn vị lời đọc
- [x] 4. Bộ sản xuất bản kế hoạch và lời đọc sạch
- [x] 5. Đoạn thử 30 giây 1080p (giọng nháp Sound, chờ người dùng duyệt)
- [ ] 6. Giọng thật VieNeu (chưa tạo)
- [ ] 7. Dựng từng đoạn 1080p
- [ ] 8. Ghép, tự soi, giao

Mốc thời gian 35 phút là ước tính, cần điều chỉnh sau khi tạo giọng. Chưa xác minh trang phục tang lịch sử theo từng vai bằng ảnh, chưa tạo âm thanh, hình nền hay ảnh bìa. Chỉ lưu kịch bản và tài liệu chuẩn bị.

## Demo 30 giây
- Đã xuất đủ 30,000 giây, 1920×1080, H.264/AAC, 30 fps (hình vẽ 15 fps), 900 khung; đo -14,0 LUFS, true peak -1,3 dBFS.
- Dùng nhân vật kiểu rợn của engine và vẽ nền riêng; 9 góc máy. Giữ lời mở đầu và câu lật.
- VieNeu chưa có mô hình tại phiên này; người dùng đã đồng ý giọng nháp Sound cho hai vai. Chưa xác nhận phát âm bằng tai, chưa dò chữ tự động.
- Chromium không chạy được; bản demo raster SVG qua FFmpeg/librsvg. Các script và nguồn âm thanh trong 3. Dựng/demo-30s và 3. Dựng/am-thanh.
- MP4 giao qua ChatGPT, không đưa vào git theo quy tắc repo. Chưa tạo giọng VieNeu hoặc dựng cả tập.

## Demo V2 – 30/12/2026
- Nâng cấp đồ họa/giữ phong cách 2D kiểu rợn, 11 góc máy, render thật 30 FPS.
- Đã nghiên cứu, tải và dùng thêm CC0 từ Freesound: sàn gỗ cọt kẹt, vải sột soạt, mưa trên mái; giữ nguồn và tác giả. Tăng lớp nước, gió, sấm, cào gỗ, nhịp tim; mix stereo, xử lý giọng và cân động.
- Giữ nguyên giọng nháp Sound đã được duyệt dùng; không tạo giọng thật, chưa dựng 35 phút. Chờ phản hồi demo V2.

- 30/12/2026: đổi tiêu đề góc trái demo thành “Truyện Ma”; giữ 30 giây/1080p/30 FPS và âm thanh V2. Đã đọc hướng dẫn main 9bf9b50, chưa dựng lại toàn bộ hình theo mẫu mới.

## Demo V3 – mẫu dựng Người gõ cửa xin ngải
- Kết cấu sản xuất mới: `3. Dựng/tap.py`, `nen_tap.py`, `canh_cau.py`, `doan-01/doan.py`; engine moc/khung/am, không dùng lại frame V2.
- Giữ câu lật năm người/sáu bóng trong 10 giây đầu, 12 góc máy, ma không mặt và chuyển động tay liền khối. Tiêu đề Truyện Ma.
- Nền/nhạc drone/SFX trong mixer hiện hành, 3 SFX CC0 mưa mái/gỗ/vải đã xác minh ở V2. Cân giọng với tổng nền+nhạc+SFX: trên 13 dB tại các cửa sổ 0,5 giây có RMS giọng trên -32 dBFS (31 cửa sổ).
- Hai WAV Sound nháp cũ, timing ước lượng, chưa chạy VieNeu và ASR; render fallback librsvg thay Chromium. Sản phẩm demo không lưu git. Xem hướng dẫn tái dựng trong `3. Dựng/doan-01/README.md`.

## Sản xuất toàn tập — V3 đã được duyệt (30/12/2026)
- [x] Người dùng chốt V3 (phong cách hình, 1080p/30 FPS).
- [x] Tách kịch bản nguyên văn: 125 cảnh, 7 phần, 42 đoạn, 458 dòng lời, 6005 từ cách trắng.
- [x] Xác minh 9 preset VieNeu v3 Turbo; tạo giọng thật hai vai đoạn 01.
- [ ] Thu đủ 42 đoạn (chỉ 01 có đủ giọng; bị chặn telemetry ở đoạn 02).
- [ ] ASR, soát giọng, xác định thời lượng và cân nhịp; mốc hiện chỉ ước lượng.
- [ ] Đạo diễn và vẽ từng cụm lời (đã chuẩn bị code mở đầu, chưa soi); render từng đoạn.
- [ ] Ghép, kiểm 1080p 30 FPS, âm lượng, bộ đăng YouTube và ảnh bìa.

Checkpoint riêng trong `3. Dựng/san-xuat`; demo V3 không thay đổi. Chưa có bản video toàn tập. Cần tiếp tục trên môi trường VieNeu/ONNX được xác nhận an toàn, chặn telemetry; chưa thay giọng hoặc phát hành video.

## 31/12/2026 — Tiếp tục từ checkpoint
- [x] Phục hồi hai tệp giọng VieNeu đoạn 01; không đọc thay giọng.
- [x] Chỉnh nhịp kể 193 chữ/phút, 14 góc máy, xây nền ban ngày và phối âm theo cửa sổ 0,5 giây.
- [x] Chuẩn bị 12 góc máy theo lời đoạn 02, xem 7 ảnh thử các đạo cụ.
- [ ] ASR và nghe/duyệt đoạn 01; thu đủ 41 đoạn còn lại, dựng và soi theo repo.

- Đã xuất và lưu bản kiểm đoạn 01 (VieNeu thật): 1920×1080, 30 FPS, 982 khung, 32,733 giây; AAC stereo 48 kHz, -14,0 LUFS, đỉnh -2,0 dBFS. MP4 không đưa vào git. Bản kiểm chưa ASR, chưa thay thế bản duyệt V3 hay bản hoàn chỉnh của tập.
