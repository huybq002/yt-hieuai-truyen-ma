# Demo V3 (30 giây)
Dựa trên main `9bf9b50` và cấu trúc dựng của **Người gõ cửa xin ngải**: tap, nen_tap, canh_cau, doan-01/doan, engine moc/khung/am. Đây là cảnh mới theo câu chuyện này; không sao chép cảnh mẫu.
 
- Mở ngay tay bóng trên khăn, lật từ năm người sang sáu bóng trước giây 10; 12 góc máy đã định theo cụm lời. Giữ branding Truyện Ma.
- Trình diễn với hai WAV Sound nháp đã được người dùng đồng ý ở V1 (nữ kể, nữ thoại), không lưu các WAV riêng lên repo. `nap_giong_nhap.py` nhận 2 đường dẫn theo thứ tự kể, thoại; timing chữ là ước lượng, không phải kết quả ASR.
- Quy trình chuẩn vẫn là VieNeu, dò chữ, mix và Chromium theo AGENTS.md. Môi trường demo thiếu VieNeu/Chromium; dùng engine hiện tại tạo frame SVG và FFmpeg/librsvg thay Chromium. Không tuyên bố đã kiểm duyệt VieNeu hoặc chuẩn phát âm.
- 1920×1080, 30 FPS thật, 900 khung, stereo 48 kHz. Không dựng phần còn lại.

Chạy từ thư mục này (cần numpy, scipy, ffmpeg có librsvg; truyền đường dẫn tuyệt đối):
```sh
python nap_giong_nhap.py /path/narrator.wav /path/dialogue.wav
python ../../../.claude/skills/hieuai-truyen-ma/engine/moc.py
python ../../../.claude/skills/hieuai-truyen-ma/engine/am.py
python render_librsvg.py /tmp/demo-video.mp4
bash mux_demo.sh /tmp/demo-video.mp4 /tmp/demo-final.mp4
```
