# Hướng dẫn cho AI làm video trong repo này

Kênh truyện ma hoạt hình 2D (16:9) cho YouTube. Video dựng hoàn toàn bằng mã trên máy, không cần dịch vụ tạo ảnh hay video. Đọc hết file này trước khi làm gì.

## Người dùng
Nói tiếng Việt, **không rành kỹ thuật**: trả lời đơn giản, không kể tên file mã hay lệnh.

## Đọc theo thứ tự
1. `.claude/skills/hieuai-truyen-ma/SKILL.md` – quy trình làm một tập. **Đây là hướng dẫn chính**, AI nào cũng làm theo (`SK` = thư mục này).
2. `SK/references/so-tap.md` – tập đã làm, ý đã gợi (đọc trước khi gợi ý).
3. File trong `SK/references/` theo việc đang làm (bảng trong `SKILL.md`). Trước khi dựng cả tập: `pitfalls.md`.

## Luật người dùng đã đặt (bắt buộc)
- Chỉ sinh và giao **1080p**, không làm bản 720p.
- **Kịch bản không được vi phạm quy định YouTube** – soát ngay lúc viết (`an-toan-youtube.md`), đạt mới gửi duyệt.
- **Ý tưởng phải là của mình**: không lấy đề tài hay cốt của kênh khác.
- Chọn truyện **ghê rợn**; được hư cấu phong tục cho truyện hay hơn. Đồ họa rợn ở cả nhân vật lẫn bối cảnh.
- **Mở đầu bắt buộc mọi tập:** dùng nguyên file `SK/assets/intro/Intro_Truyen_Ma_Vung_Nui_1080p30.mp4` đã duyệt (engine kiểm SHA-256, tự chèn một lần; không tự render hoặc thay bằng intro khác). Intro định danh Truyện Ma – Vùng Núi 6,4 giây (đếm 3–2–1, không lời/tình tiết), tiếp theo **một câu hỏi dẫn truyện bằng giọng VoxCPM2 cùng mẫu người kể**, rồi mới vào nội dung chính. Câu hỏi ngắn, gợi tò mò, không lộ lời giải. Xem `SK/references/intro-kenh.md` và engine `mo_dau_kenh.py`.
- **Hình phải đúng chi tiết lời đang kể.** Cận cảnh người phải liền cổ, vai, thân.
- Tay vẽ mềm: ống cong, bàn tay tròn mập ngón ngắn, không nét ngang ở khuỷu và cổ tay (`SK/engine/nhanvat.py`, `hinh.md`).
- **Nhánh thử nghiệm V5:** VoxCPM2 offline là engine ưu tiên, VieNeu chỉ dự phòng khi có duyệt. Giọng người kể cố định một mẫu được chủ kênh duyệt; xem `SK/references/giong-voxcpm2.md`. Không đổi giọng tập đã hoàn thành.
- Trước khi dựng: đọc kịch bản và **tìm nhạc nền, hiệu ứng mã nguồn mở hợp truyện** (`am-thanh.md`), không có thì dùng tiếng sẵn; ghi giấy phép ở `NGUON.md`.
- **Tiếng mưa, tiếng nền không được lấn giọng kể.**
- Bản 1080p **chuyển động thật 30 FPS** (đặt 30/12/2026, `dung-phim.md`, mục “Chuẩn chuyển động”).

## Phải dừng hỏi người dùng
- Chọn ý tưởng tập mới; duyệt kịch bản; duyệt đoạn thử 30 giây trước khi dựng cả tập.
- Cài thêm phần mềm ngoài bộ cài sẵn; tốn tiền; đăng video lên bất cứ đâu; gộp hay đẩy lên nhánh `main`.

## Cài máy
Cần Python 3, Node.js, ffmpeg và mạng tới PyPI, npm, `huggingface.co` (mô hình giọng ~2 GB, dò chữ ~1,6 GB, tải ở lần dùng đầu).

| Máy | Lệnh | Ghi chú |
|---|---|---|
| Linux (đã thử) | `bash .claude/skills/hieuai-truyen-ma/setup-linux.sh` | tạo hai môi trường ở `~/.venvs/` |
| Mac / Windows | `setup.sh` / `setup.ps1` trong cùng thư mục | chưa thử lại gần đây |

Sau khi cài trên Linux:
- `PY=$HOME/.venvs/hieuai-truyen-ma/bin/python` (dựng hình)
- `PYG=$HOME/.venvs/hieuai-truyen-ma-giong/bin/python` (giọng đọc)
- `TM=.claude/skills/hieuai-truyen-ma/scripts/tm.py`

## Dựng lại một tập đã làm
Video tập không lưu trong git; giọng, hình, tiếng thì có. Ngoại lệ duy nhất: intro cố định đã duyệt được lưu trong repo để dùng lại. Tại gốc repo:

```bash
$PY $TM dung-het "Người gõ cửa xin ngải"   # vẽ nền rồi dựng mọi đoạn; chạy nền, khoảng 2–5 phút máy cho 1 phút phim
$PY $TM ghep "Người gõ cửa xin ngải"       # xuất full sau khi chuẩn bị mo-dau/question.txt và mo-dau/hook.mp4
$PY $TM gui "Người gõ cửa xin ngải"        # nén 1080p nếu file quá nặng để gửi
```

Bị ngắt giữa chừng thì chạy lại, đoạn đã xong được giữ. Không chạy lại phần giọng cho tập cũ (mỗi lần đọc ra một khác).

## Làm tập mới
1. `$PY $TM moi . "Tên truyện"`
2. Viết dàn ý, kịch bản, điền hai bảng soát trong `1. Truyện/00-dan-y.md`, chạy `$PY $TM soat-truyen "Tên truyện"`. **Người dùng duyệt.**
3. Đoạn thử 30 giây. Dùng VoxCPM2 với mẫu đã duyệt: `$PY $TM giong-vox <thư mục đoạn> --voices <voices.json> --cache <model-cache>`, rồi `$PY $TM chep|xem|dung <thư mục đoạn>`. Mẫu chưa duyệt chỉ thử riêng với `--trial`, không đưa vào giong/ chính. **Người dùng duyệt.**
4. Đủ giọng, `dung-het`, `ghep`; soi theo `tu-kiem.md`; viết `2. Video/mo-ta-youtube.md` và 2 ảnh bìa.
4b. **Bộ hồ sơ đăng YouTube bắt buộc:** làm đủ tiêu đề/description/chapter/SEO, thumbnail A/B, bình luận ghim, Shorts, bài cộng đồng và checklist theo `SK/references/bo-dang-youtube-viral.md`; chỉ giao READY khi video cuối và hồ sơ đều đạt. Không tự đăng.
5. Cập nhật `TIEN-DO.md`, `STATE.md`, `so-tap.md`; commit và push.

Mẫu để chép: tập **“Người gõ cửa xin ngải”** (mới nhất) và `SK/templates/`.

## Các tập (tính đến 30/12/2026)
| Tập | Tình trạng |
|---|---|
| Đứa em cõng về | đã dựng và giao, chờ người dùng xem |
| Nắm cơm sau lễ bỏ mả | đã dựng |
| Hai cái vía | đã dựng |
| Mặt nạ không tháo | xong |
| Ai thả con mèo vào | xong |
| Người gõ cửa xin ngải | đã dựng và giao; `1. Truyện/kich-ban-nang-cap.md` là bản viết lại **chưa dựng** |
| Thả thang cho cha | tạm gác |
| Cái bóng trên khăn tang (Tập 4) | xong kịch bản, có demo 30 giây (V2) **chờ duyệt**; chưa có giọng thật; demo dựng bằng mã riêng trong `3. Dựng/demo-30s` |
| Tập 9 | chưa chọn ý: ba ý ở `Tập 9 - ý tưởng/y-tuong.md` |

`TIEN-DO.md` của vài tập cũ còn ô chưa đánh dấu; theo bảng này và `STATE.md`.

**Không đụng tập “Chum trong xó tối”** (đang làm ở máy khác; nhánh `claude/bold-cerf-7bbcq7` chỉ đọc).

## Git
Không đưa video vào git (`.gitignore` đã chặn). Giọng đọc thì đưa vào. Push xong mới coi là đã lưu.
