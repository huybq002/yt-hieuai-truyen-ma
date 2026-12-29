# Demo mở đầu 30 giây

Bám ba cảnh đầu của kịch bản; giữ cả câu mở và câu lật “Mà vì chính miệng tôi đã giúp nó mọc ra.” Nhân vật được tạo bằng ron.py, nền nhà ven rạch, vách gỗ và bóng thứ sáu vẽ riêng. 9 góc máy, phụ đề tiếng Việt và câu rào ở đầu.

Phiên Linux không có Chromium chạy được/VieNeu. Vì vậy dùng thư viện raster SVG (librsvg qua FFmpeg) thay bước Chromium, giữ xuất 1920×1080; hình chuyển động ở 15 fps và xuất 30 fps. Giọng tạm Sound đã được người dùng đồng ý, chưa phải giọng sản xuất VieNeu. Nhạc/SFX dùng cách tổng hợp của repo và âm thanh CC0 sẵn có.

## Dựng lại
- Cài phông Be Vietnam Pro từ kho assets/phong (nếu máy chưa có).
- `python render_demo.py visual.mp4 15` (cần ffmpeg có decoder librsvg).
- Chuẩn bị bản giọng riêng của người kể 30 giây và Tư Lành 3 giây. Giữ mốc của TIMING trong canh_demo.py (voice prompt và timing ghi trong script).
- `python mix_demo.py narration.wav whisper.wav mix.wav` (cần NumPy, SciPy, FFmpeg).
- Chuẩn hóa -14 LUFS, đỉnh tối đa -1 dBTP; ghép AAC và H.264, giữ đúng 30 giây.
- Không lưu MP4 hoặc WAV riêng tư vào git. Dùng bản giao trong ChatGPT để duyệt trước khi dựng cả tập.

Các mốc phụ đề giọng nháp căn theo khoảng âm lượng đo được; chưa có mô hình nhận diện để xác nhận từng chữ. Duyệt bằng tai người dùng trước khi khóa giọng.
