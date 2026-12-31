# Cái bóng trên khăn tang — sản xuất toàn tập (checkpoint)
Đã chốt demo V3 ngày 30/12/2026. Đích 35 phút, 1920×1080, 30 FPS thật. Đây là nhánh công việc **chưa phải bản phim hoàn chỉnh**; không xóa hoặc thay bản demo V3 đã duyệt.

- `manifest.json`: 125 cảnh thuộc 7 phần, 42 đoạn, 458 dòng lời, 6005 đơn vị cách trắng. Kiểm tra mã và nguyên văn khớp kịch bản.
- `doan-01`…`doan-42`: lời chuẩn cho engine; mới đạo diễn góc máy của đoạn 01 (chưa soi). Các đoạn còn lại chưa có hàm cảnh, không được dựng giả bằng cảnh lặp.
- `vai_tap.py`: 9 preset có thật trong VieNeu 3.9.0, đã kiểm tên; Thiện Minh giữ giọng kể mặc định của repo. Nhân vật còn lại dùng preset Nam Bộ; giọng cụ thể/chất cảm xúc cần nghe kiểm. Thiện Minh là giọng nam Bắc, khác với chất giọng kể nữ Nam Bộ của demo, nhưng giữ luật giọng kể repo.
- `doc_tap.py`: thu theo model chính thức của repo, lưu đệm từng câu, chuẩn giong/<VAI>.mp3. Đã tạo hai tệp giọng của đoạn 01. Năm câu ở đoạn 02 mới có cache cục bộ, chưa có bộ giọng đủ đoạn. `*.chu.json` hiện chỉ là mốc sơ bộ, không phải ASR.
- `mo_dau.py`, `nen_tap.py`: mốc hình theo lời thật, lấy bố cục/trang phục/ma của V3, bổ sung chuyển hồi tưởng rạch buổi sáng. Chưa kiểm tra với ASR.
- `render_doan.py`: lựa chọn render 30 mẫu riêng/giây bằng engine khung và FFmpeg/librsvg, dành cho trường hợp Chromium không có. Chưa kiểm trên tập mới. Dùng renderer chuẩn nếu khả dụng.

## Trạng thái triển khai
Bộ cài Linux tải Chromium lỗi HTTP 403. VieNeu và model đã cài/tải và chạy thử thành công; trong lúc thu các đoạn tiếp theo tiến trình bị hệ thống bảo mật chặn vì có kết nối telemetry ngoài dự kiến đến Microsoft. Không chạy lại phần thu/dò chữ trong môi trường đó cho tới khi được phép và có môi trường model được xác nhận an toàn, chặn telemetry. Không thay giọng Sound. Không có MP4 toàn tập hoặc MP4 đoạn 01 mới; không tuyên bố ASR đã chạy.
 
Để tiếp tục trên môi trường hợp lệ: dựng từng đoạn theo manifest và cụm lời, hoàn thiện nền/đạo cụ/nhân vật còn thiếu, thu giọng các đoạn, dò chữ thật qua engine chep, kiểm từng câu, cân thời lượng gần 35 phút theo giọng thật, chạy thoai/am, xem thử từng góc, dựng 1080p 30 FPS, ghép và cân toàn tập. Chỉ khi hoàn tất kiểm tra mới giao video. Không đưa MP4 vào git. Không tự cập nhật main khi chưa có xác nhận riêng.

## Tiếp tục ngày 31/12/2026
- Máy mới mất bộ cài/model cục bộ; đã phục hồi mã và giọng VieNeu đoạn 01 từ GitHub, kiểm SHA từng file. Không chạy lại model do chưa xác nhận được môi trường an toàn đối với telemetry.
- Đoạn 01: dùng mốc chữ sơ bộ có sẵn, ghi nhận không phải ASR; chỉnh tốc độ kể .74 để đạt 193 chữ/phút; 14 góc máy, nền xóm rạch nhiều lớp. Cân âm từng cửa sổ 0,5 giây bằng `can_am.py`, tối thiểu giọng cao hơn tổng nền/nhạc/hiệu ứng 15,8 dB (54 cửa sổ có giọng RMS > -32 dBFS). Dùng nhạc nguyên gốc của engine, CC0 sẵn trong repo.
- Đoạn 02: đã chuẩn bị 12 góc máy và minh họa cảnh 004–005 theo đúng lời đã duyệt; kiểm tra 7 hình cấu trúc đạo cụ, chưa có giọng đủ đoạn, chưa ASR, chưa dựng video. Bộ lời 42 đoạn giữ nguyên.
- Renderer vẫn là fallback librsvg. Không tuyên bố đã đáp ứng kiểm ASR hay thu giọng cho 41 đoạn còn lại. Muốn tiếp tục cần môi trường VieNeu/ONNX an toàn hoặc tệp giọng VieNeu đã thu được từ máy người dùng.

- Đã xuất và lưu bản kiểm đoạn 01 (VieNeu thật): 1920×1080, 30 FPS, 982 khung, 32,733 giây; AAC stereo 48 kHz, -14,0 LUFS, đỉnh -2,0 dBFS. MP4 không đưa vào git. Bản kiểm chưa ASR, chưa thay thế bản duyệt V3 hay bản hoàn chỉnh của tập.
