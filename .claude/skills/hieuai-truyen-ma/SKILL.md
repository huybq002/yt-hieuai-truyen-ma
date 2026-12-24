---
name: hieuai-truyen-ma
description: HieuAI Truyện Ma – làm trọn một tập truyện ma hoạt hình 2D cho YouTube (ngang 16:9, 1–50 phút) chỉ từ loại ma + vùng miền + tình cảm muốn kể. Gồm tìm ý tưởng chưa làm, viết dàn ý và kịch bản ngôi "tôi" có phong tục kiểm chứng và điềm báo gieo–trả, bộ nhân vật đầu to viền đen và bối cảnh vẽ sẵn (miền Tây mùa nước nổi, làng quê Bắc Bộ), giọng ancavn.com đã chốt cho từng vai, phụ đề, nhịp cắt cảnh, mặt ma hiện đúng chữ, nhạc và tiếng động tự tổng hợp, −14 LUFS, dựng từng đoạn, tự soi. Dùng skill này MỖI KHI người dùng nhắc truyện ma, ma da, ma trơi, ma xó, bùa yêu, thần trùng, oan hồn, chuyện tâm linh dân gian, hoặc nói "tập mới", "tập sau", "viết tiếp phần sau", "gợi ý ý tưởng truyện" trong thư mục truyện ma – kể cả khi không gọi tên skill. KHÔNG dùng cho video giải thích sức khoẻ (hieuai-body-explainer) hay pixel art.
---

# HieuAI Truyện Ma

Người dùng không rành kỹ thuật. Nói tiếng Việt đơn giản, không kể tên file mã hay lệnh. Họ chỉ cần đưa **loại ma, vùng miền, tình cảm**; phần còn lại skill tự quyết và báo lại.

**Lần dùng đầu tiên:** hỏi tên kênh của người dùng rồi sửa `KENH` trong `engine/canh.py`; cho họ chọn giọng người kể (xem `references/giong-ancavn.md`).

Phong cách chuẩn: **hình rợn** (luật người dùng đặt, 24/12/2026: đồ họa phải ghê rợn hơn ở cả nhân vật lẫn bối cảnh, không kiểu dễ thương), hình phẳng viền đen, đêm tối có một nguồn sáng, kể chậm rãi. Vẽ theo `references/hinh.md`, mục “Kiểu rợn (mặc định)”. Xem `assets/anh-mau/` và `templates/vi-du-mien-bac/` trước khi dựng hình (chỉ gợi ý hay viết truyện thì chưa cần). Phong cách học từ kênh mẫu, nhưng **truyện, nhân vật, tên, hình, tiếng đều phải là của mình**.

## Bộ đồ nghề
`SK` = thư mục chứa file này. `PY=$(bash SK/scripts/tim_python.sh)`. Windows không có Git Bash thì chạy bằng PowerShell: `$PY="$env:USERPROFILE\.venvs\hieuai-truyen-ma\Scripts\python.exe"`, rồi `& $PY SK\scripts\tm.py …`. Mọi việc chạy qua một lệnh: `$PY SK/scripts/tm.py <lệnh>` (không có lệnh → in hướng dẫn; `kho` → người, nền, tiếng đang có).

| Cần gì | Đọc |
|---|---|
| Ý tưởng, dàn ý, kịch bản, câu rào, mô tả YouTube | `references/viet-truyen.md` |
| Tập đã làm, ý đã gợi, điều phải tránh trùng | `references/so-tap.md` (đọc trước khi gợi ý, ghi lại sau khi chọn) |
| Nhân vật, nền, màu, ánh sáng; vẽ thêm người/cảnh | `references/hinh.md` + xem `assets/nhan-vat/*.png`, `assets/bang-nen.png` |
| Góc máy, hiệu ứng, nhịp cắt, mặt ma, phụ đề | `references/dung-phim.md` |
| Giọng từng vai, tạo giọng trên ancavn, credit | `references/giong-ancavn.md` |
| Nhạc, tiếng động, âm lượng | `references/am-thanh.md` |
| Soi lỗi trước khi giao | `references/tu-kiem.md` |

Thiếu Python/Playwright: nói rõ thiếu gì và **hỏi trước** rồi mới chạy bộ cài: Mac `bash SK/setup.sh`, Windows `powershell -ExecutionPolicy Bypass -File SK\setup.ps1` (chỉ lấy từ npm, PyPI chính thức).

## Hai chế độ
- **Tự làm (mặc định)** khi người dùng đã cho loại ma + vùng miền + tình cảm: tự chọn ý hay nhất, đi một mạch tới *đoạn thử 30 giây bằng giọng nháp*, rồi mới dừng.
- **Duyệt từng bước** khi họ nói "chờ mình duyệt", hoặc dán bản yêu cầu có ghi dừng sau mỗi bước: dừng sau ý tưởng, dàn ý, và mỗi phần kịch bản ~5 phút.

Thiếu một trong ba thứ thì tự chọn và nói mình đã chọn gì. Thiếu cả ba, hoặc nhờ gợi ý → đưa 3 ý tưởng chưa có trong sổ và dừng cho họ chọn. Không nói độ dài → 35 phút; nói "làm thử" → **30 giây** (người dùng đã dặn: đoạn thử chỉ cần 30 giây).

**Luôn phải dừng hỏi, kể cả chế độ tự làm** (vì tốn tiền hoặc không làm lại được):
1. **Trước khi tạo giọng thật:** gửi đoạn thử 30 giây giọng nháp + tóm tắt truyện + số credit từng vai. Chỉ tạo khi họ đồng ý con số đó.
2. **Vai mới chưa có giọng:** tạo một câu thử ngắn (báo credit), cho nghe, chờ chốt.
3. **ancavn chưa đăng nhập:** dừng, nhờ họ tự đăng nhập. Không nhập mật khẩu hộ.
4. Cài thêm phần mềm; đăng video lên bất cứ đâu.

## Quy trình

### 0. Mở việc
Đọc `so-tap.md`. Nếu thư mục đang mở đã có tập dở (`TIEN-DO.md`) và người dùng nói "làm tiếp" thì đọc file đó rồi làm tiếp từ chỗ dang dở. Tập mới: `tm.py moi "<thư mục đang mở>" "<Tên truyện>"`. Tập dài kéo qua nhiều lần trò chuyện, nên **cập nhật `TIEN-DO.md` sau mỗi việc xong**.

### 1. Truyện → lưu vào `1. Truyện/`
Theo `viet-truyen.md`: ý tưởng → dàn ý từng phút + bảng điềm + bảng kiểm chứng (tra mạng thật, ghi nguồn) → kịch bản từng phần ~5 phút → bộ sản xuất. Ghi ý đã chọn và các ý bỏ lại vào `so-tap.md`.

### 2. Chuyển kịch bản thành đoạn dựng
Mỗi đoạn 1–5 phút là một thư mục `3. Dựng/doan-NN/` (`tm.py them` để thêm). Trong `doan.py` khai báo: lời → mốc → góc máy → danh sách cảnh → con ma → tiếng động. `tap.py` giữ vai và nhân vật dùng chung. Chép cách làm từ `templates/vi-du-mien-bac/` (30 giây, giếng làng; chép ra thư mục làm việc rồi chạy `nhap` để có giọng).

### 2b. Âm thanh theo kịch bản (bắt buộc trước khi dựng bất kỳ video nào, kể cả đoạn thử)
Luật người dùng đặt. Đọc hết kịch bản, liệt kê nhạc nền, tiếng nền và hiệu ứng cần có; **tìm nguồn mở hợp với kịch bản đó** cho từng mục; tìm không được thì dùng tiếng sẵn của skill. Làm theo `references/am-thanh.md`, mục “Tìm âm thanh theo kịch bản”.

### 3. Đoạn thử 30 giây bằng giọng nháp (miễn phí)
Lấy 30 giây mở đầu của kịch bản, không dựng dài hơn khi chưa được duyệt. Truyện ngắn làm thử ~30 giây: một cú lật, 1–2 điềm, 6–8 câu, ~13 góc máy; ghi chú truyện nửa trang, bỏ mô tả và tag.
`tm.py nhap` → `nen` (nếu có nền mới) → `xem` (nhìn bảng ảnh, sửa tới khi ổn) → `dung` (30 giây mất 1–3 phút máy; đoạn dài hơn thì dùng `nhanh` để xem trước). Gửi kèm `tm.py dem` (credit). **Dừng chờ duyệt.** Nói rõ giọng nháp là giọng máy, chỉ để xem truyện và hình.

### 4. Giọng thật
**Người dùng đã chốt giọng VieNeu** (miễn phí, Apache-2.0, dùng được cho video kiếm tiền): chạy `python scripts/giong_vieneu.py <đoạn> KE="Thiện Minh" …` (môi trường có `vieneu`), rồi `tm.py chep`. Không cần hỏi về ancavn hay credit. Chỉ dùng cách dưới đây khi họ đổi ý.
`tm.py loi` ghi sẵn lời từng vai. Tạo theo `giong-ancavn.md`, lưu `giong/<VAI>.mp3`, rồi `tm.py chep`. Lời khớp dưới 0,9 thì nghe/đọc lại chữ trước khi dựng.

### 5. Dựng từng đoạn
`xem` → sửa → `dung` (chạy nền; khoảng 2–5 phút máy cho mỗi phút phim, cảnh soi nước chậm nhất). `dung` tự chạy tự soi. Mắt mình phải xem bảng ảnh: máy không biết nhân vật cầm hụt cái đèn hay cười lúc đang khóc. Sửa hết mục "Cần sửa" rồi mới sang đoạn sau.

### 6. Ghép và giao
`tm.py ghep "<thư mục tập>"` nối các đoạn, chỉnh âm lượng một lần cho cả phim, ra `2. Video/`. Soi theo `tu-kiem.md`. **Chỉ giao bản 1080p, không sinh bản 720p** (luật người dùng đặt). File gốc quá nặng để gửi thì nén lại vẫn giữ 1920×1080: `ffmpeg -i <phim>.mp4 -c:v libx264 -crf 23 -tune animation -pix_fmt yuv420p -c:a copy -movflags +faststart <bản giao>.mp4`. Giao video + mô tả YouTube + bảng nhân vật; nói thẳng chỗ chưa ổn và chỗ cần tai người nghe.

### 7. Làm giàu kho
Nhân vật, nền, đồ vật mới dùng được cho tập khác thì chuyển vào `engine/` (nhanvat.py, canh.py, nen.py), vẽ lại bảng bằng `python engine/bang.py`, ghi vào `so-tap.md`. Sửa engine xong phải dựng lại thử `templates/vi-du-mien-bac` (chép ra chỗ khác, giọng nháp) để chắc không hỏng tập cũ. Người dùng chê điều gì thì ghi luật mới vào đúng file references để tập sau không lặp lại.

## Giữ lời thật
- Không nói "xong" khi mới là giọng nháp. Không khoe điều chưa đo hay chưa xem.
- Mình không nghe được như tai người: giọng, cảm xúc, nhạc phải nhờ người dùng nghe.
- Phim 35 phút cần chừng 500 góc máy. Nói trước là phải làm nhiều lượt, giao dần từng đoạn.

## Ba giai đoạn: Dựng, Fix, Done

Trạng thái video nằm trong `STATE.md` ở thư mục dự án video: giai đoạn hiện tại, thể loại, quyết định đã chốt, việc tiếp theo, và các bài học chờ ghi. Session mới thì đọc file này trước, nếu có.

`<the-loai>` là tên ngắn không dấu của thể loại video (ví dụ `lich-su`, `dong-vat`, `khoa-hoc`). Bài học của mỗi thể loại nằm trong `references/lessons/<the-loai>.md` của thư mục skill này.

1. **Dựng**: xác định thể loại, đọc đúng file bài học của thể loại đó (nếu đã có), rồi làm theo quy trình của skill.
2. **Fix**: sửa theo phản hồi. Mỗi lần người dùng chê hoặc duyệt một cải tiến, ghi ngay một dòng vào mục bài học chờ trong `STATE.md`.
3. **Done** (chỉ khi người dùng nói đã xong):
   - Gộp các bài học chờ vào `references/lessons/<the-loai>.md`. Mỗi bài 1-2 dòng: triệu chứng, cách làm đúng, lý do. Bài trùng thì sửa bài cũ, bài sai thì xóa. Bài đưa được vào code hoặc template của skill thì sửa ở đó, không ghi chữ.
   - Lỗi kỹ thuật dùng chung mọi thể loại thì ghi vào `references/pitfalls.md`.
   - Commit riêng phần skill nếu thư mục skill nằm trong git.
   - Báo cho người dùng các bài đã ghi. Chỉ sau khi ghi và commit thành công mới bảo người dùng xóa session (`/clear`, hoặc xóa trong app). Không tự xóa file video hay dự án.
