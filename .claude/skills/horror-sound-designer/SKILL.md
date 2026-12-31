---
name: horror-sound-designer
description: Design and verify cinematic horror sound for Hiếu AI Truyện Ma and similar narrated videos. Use when researching CC0 effects, scoring an episode, cueing ambience/Foley, improving sound quality, balancing against VieNeu narration, or preparing a 1080p 30 FPS final mix.
---

# Horror sound designer V4

Giữ giọng kể VieNeu và hình đã duyệt; không thay giọng, lời, góc máy để giải quyết lỗi âm thanh. Đọc skill hieuai-truyen-ma, đặc biệt references/am-thanh.md và tu-kiem.md.

1. Đọc toàn bộ kịch bản. Mỗi cảnh ghi không gian, cảm xúc, điểm im, Foley gắn đúng cụm lời, vị trí và khoảng cách. Không dùng jumpscare âm lượng lớn. Một đến hai hiệu ứng mỗi câu; ưu tiên im lặng trước khi bóng hiện.
2. Tìm tiếng thu thật CC0; kiểm từng trang gốc, nghe thử, lưu tác giả, URL, giấy phép, tên và biến thể vào NGUON.md. Không đưa các bản chỉ cho đồng bộ phim (vd Sonniss) vào kho CC0. Không lấy nhạc của kênh khác. Nhạc nguyên gốc từ engine của repo; Sound có thể tạo stems riêng khi được phép dùng dịch vụ mạng, không gửi giọng hay kịch bản riêng lên đó. Không thay VieNeu.
3. Lưu OGG theo tên engine. Dùng nhiều biến thể bước chân/vải/gỗ, tránh loop dễ nhận ra; lấy phần sạch, crossfade 1–3 s. Không khẳng định WAV gốc khi chỉ có bản preview MP3. Tham khảo references/nguon.md.
4. Dùng engine với 4 stem gi_giong, gi_nen, gi_nhac, gi_sfx ở 48 kHz stereo. Đặt Foley đúng mốc ASR đã xác nhận. Chạy scripts/mix_v4.py <ra> để áp dụng EQ, giới hạn khoảng âm, và duck theo từng 0,5 s trên tổng tiếng phụ; mix-v4.wav giữ nguyên số mẫu. Nếu thiếu Pedalboard, script dừng thay vì bỏ qua xử lý. Dùng cùng mixer cho mỗi đoạn trước ghép.
5. Không chuẩn hóa từng đoạn để tránh nhạc nhảy. Ghép full rồi chuẩn hóa hai lượt FFmpeg -14 LUFS ±0,5, true peak ≤ -1 dBTP; kiểm lại file encode. Kiểm giọng cao hơn mọi tiếng phụ ≥14 dB ở cửa sổ có lời, không clipping, không rớt mẫu, không xung lớn bất ngờ. Mở nghe các mốc im, mưa, thoại và cao trào; không gọi đạt chất lượng nghe chỉ nhờ số đo.
6. Ghi dữ liệu QA thực tế, cue chưa thử, giới hạn nguồn, trạng thái từng đoạn. Không tuyên bố đã render toàn tập nếu thiếu cảnh, vai, ASR hoặc đoạn lỗi. Không tự push main.

Công cụ: FFmpeg; NumPy/SciPy; Pedalboard (GPLv3); SuperCollider tùy chọn để soạn nhạc offline, Audacity tùy chọn kiểm tay. Chỉ cài từ nguồn chính thức, không cần dịch vụ nhạc khác. Gói model chỉ tải riêng, suy luận giọng/ASR trong mạng bị cách ly và kiểm chứng. 
