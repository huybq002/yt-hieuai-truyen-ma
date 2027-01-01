# V5 — Giọng kể VoxCPM2 (nhánh thử nghiệm)

Quyết định người dùng 01/01/2027: ưu tiên VoxCPM2 thay VieNeu, nhân bản một mẫu giọng phù hợp kể truyện ma. Người dùng chọn nhánh thử nghiệm trước; không merge main khi chưa duyệt.

## Chọn mẫu
- Mẫu thử HieuAI-Nam-Bo-01: giọng tổng hợp từ VoxCPM2 V5 (không bắt chước người thật). WAV mono 48 kHz 5,44 giây; SHA256 5a095dda5ca53ceaa482c716d15af06a835bd427aa0ea666ada695ebec90f620. Chờ chủ kênh nghe, chốt âm sắc và vùng miền. Giữ nguyên mẫu đã duyệt cho mọi tập; cùng giọng cho câu hỏi mở đầu và thân truyện.
- Kho ứng viên: DongLao/DongLaoAudio-Vi-5000h, Apache-2.0, 4.998 giọng tổng hợp, có hỗ trợ zero-shot. Chỉ chọn vài đoạn sạch và tra nguồn/giấy phép, không tải toàn bộ 661 GB. https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- VieNeu v3 Turbo: preset được tác giả xác nhận có đồng ý sử dụng AI cho mục đích thương mại. Có thể xét làm ứng viên, nhưng cần theo đúng phạm vi cấp phép khi dùng cho model khác. https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Không dùng VIVOS/TQD (CC BY-NC-SA) cho sản phẩm thương mại; không lấy giọng MC/kênh YouTube nếu không có quyền. Ghi nguồn, phép, checksum từng WAV; không dùng nền/nhạc trong mẫu.
- Mẫu giọng từ người dùng: cần xác nhận quyền clone, không suy ra quyền từ việc file công khai.

## Chạy
Cài model/runtime đã pin bằng setup-voxcpm2.sh (Linux CPU). Chỉ tải khi được duyệt; chạy giọng hoàn toàn offline trong network namespace riêng. Cần Python 3.11+, ffmpeg, curl, unshare, khoảng 4 GB đĩa trống để cài model/runtime. Model Q8_0 + projector BF16. Không dùng dịch vụ đám mây khi tổng hợp.

Tạo JSON theo voices-v5.example.json (đường dẫn WAV tính tương đối từ JSON); điền đủ vai, đánh dấu approved=true chỉ khi chủ kênh đã nghe và chốt. Mặc định thử nghiệm:
```bash
python3 scripts/giong_voxcpm2.py /duong-dan/doan-01 --voices /duong-dan/voices.json --cache /duong-dan/model-cache --trial
```
Khi giọng đã được duyệt, bỏ --trial; lệnh ghi giong/<VAI>.mp3 theo chuẩn engine, không ghi đè giọng cũ. Có thể gọi qua tm.py giong-vox. Cần chạy tm.py chep rồi soát ASR, nghe tay. Không dùng soat_giong.py --doc-lai (vẫn là VieNeu); lỗi câu phải sinh lại bằng VoxCPM2 với cùng mẫu, không tự đổi nguồn giọng. Không trộn thử nghiệm với giong/ chính thức.

Chỉ dẫn diễn xuất trên từng câu — dict(voxcpm_style='hushed suspense, slower, pause before final words'). Giữ nguyên lời và phụ đề; không cắt bỏ câu để đạt thời lượng. Không kéo đều tốc độ tất cả câu. Câu hỏi mở đầu sau intro phải cùng mẫu KE. V3 hình, V4 âm thanh, intro cố định, 1080p 30FPS không đổi. Không chạy lại tập đã hoàn thành nếu chưa được yêu cầu.

Tài liệu VoxCPM2: https://github.com/OpenBMB/VoxCPM ; https://voxcpm.readthedocs.io/en/latest/cookbook.html (mẫu tham chiếu từ 5 giây trở lên). Bộ chạy hiện đã xác minh trên Linux CPU, không tuyên bố đã kiểm thử toàn bộ 35 phút.
