---
name: hieuai-truyen-ma
description: HieuAI Truyện Ma – làm trọn một tập truyện ma hoạt hình 2D cho YouTube (ngang 16:9, 1–50 phút) chỉ từ loại ma + vùng miền + tình cảm muốn kể. Gồm tìm ý tưởng chưa làm, viết dàn ý và kịch bản ngôi "tôi" có phong tục kiểm chứng và điềm báo gieo–trả, bộ nhân vật đầu to viền đen và bối cảnh vẽ sẵn (miền Tây mùa nước nổi, làng quê Bắc Bộ), giọng VoxCPM2 offline đã chốt cho từng vai, phụ đề, nhịp cắt cảnh, mặt ma hiện đúng chữ, nhạc và tiếng động tự tổng hợp, −14 LUFS, dựng từng đoạn, tự soi. Dùng skill này MỖI KHI người dùng nhắc truyện ma, ma da, ma trơi, ma xó, bùa yêu, thần trùng, oan hồn, chuyện tâm linh dân gian, hoặc nói "tập mới", "tập sau", "viết tiếp phần sau", "gợi ý ý tưởng truyện" trong thư mục truyện ma – kể cả khi không gọi tên skill. KHÔNG dùng cho video giải thích sức khoẻ (hieuai-body-explainer) hay pixel art.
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
| Kênh khác đang làm gì, điểm hay, đề tài đụng hàng | `references/nghien-cuu-kenh.md` (đọc trước khi gợi ý) |
| Tập đã làm, ý đã gợi, điều phải tránh trùng | `references/so-tap.md` (đọc trước khi gợi ý, ghi lại sau khi chọn) |
| Nhân vật, nền, màu, ánh sáng; vẽ thêm người/cảnh | `references/hinh.md` + xem `assets/nhan-vat/*.png`, `assets/bang-nen.png` |
| Góc máy, hiệu ứng, nhịp cắt, mặt ma, phụ đề | `references/dung-phim.md` |
| Giọng VoxCPM2, nhân bản, QA, quyền sử dụng | `references/giong-voxcpm2.md` (VieNeu/ancavn chỉ dự phòng) |
| Nhạc, tiếng động, âm lượng | `references/am-thanh.md` |
| Bộ hồ sơ đăng YouTube, SEO, viral, Shorts và ảnh bìa | `references/bo-dang-youtube-viral.md` (bắt buộc) |
| Soi lỗi trước khi giao | `references/tu-kiem.md` |
| Rợn mà vẫn đúng quy định YouTube (đọc khi **viết kịch bản**, vẽ, đăng; kịch bản phải soát đạt mới gửi duyệt) | `references/an-toan-youtube.md` |
| Lỗi kỹ thuật đã gặp (đọc trước khi dựng cả tập) | `references/pitfalls.md` |

Thiếu Python/Playwright: nói rõ thiếu gì và **hỏi trước** rồi mới chạy bộ cài: Mac `bash SK/setup.sh`, Windows `powershell -ExecutionPolicy Bypass -File SK\setup.ps1` (chỉ lấy từ npm, PyPI chính thức).

### Máy Linux (phiên Claude Code trên mây)
Máy phiên mới còn trống: chạy `bash SK/setup-linux.sh` (được phép chạy, chỉ lấy từ PyPI/npm). Sau đó:
- Dựng hình: `PY=$HOME/.venvs/hieuai-truyen-ma/bin/python`, giọng đọc: `$HOME/.venvs/hieuai-truyen-ma-giong/bin/python`.
- Môi trường mạng cần cho phép `huggingface.co` (và các máy chủ tải file của nó) để lấy mô hình giọng, dò chữ.
- Máy không có giọng nháp `nhap` (chỉ ra tiếng ngân): đoạn thử dùng VoxCPM2 theo mẫu đã duyệt hoặc --trial để duyệt giọng.
- Video tập, nền (`3. Dựng/nen/`) và `ra/` không lưu trong git. Ngoại lệ: file intro kênh đã duyệt trong `assets/intro/` phải giữ trong git. Phiên mới dựng lại một tập: `tm.py dung-het "<tập>"` → `tm.py ghep "<tập>"` → `tm.py gui "<tập>"`. Giọng đã nằm trong git nên không phải đọc lại.
- Tập mẫu đầy đủ nhất để chép cách làm: `Nắm cơm sau lễ bỏ mả/3. Dựng/` (đạo diễn góc máy `dao_dien.py`, cảnh `canh_bang.py`, đạo cụ `hinh_tap.py`, nền riêng `nen_tap.py`, ảnh bìa `anh_bia.py`, tiếng CC0 `am-thanh/`).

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
**Bảng giữ người nghe** (`viet-truyen.md`, mục 3; người dùng đặt) điền vào `00-dan-y.md`, rồi `tm.py soat-truyen "<tập>"` phải đạt trước khi gửi kịch bản cho người dùng duyệt.

### 2. Chuyển kịch bản thành đoạn dựng
Mỗi đoạn 1–5 phút là một thư mục `3. Dựng/doan-NN/` (`tm.py them` để thêm). Trong `doan.py` khai báo: lời → mốc → góc máy → danh sách cảnh → con ma → tiếng động. `tap.py` giữ vai và nhân vật dùng chung. Chép cách làm từ `templates/vi-du-mien-bac/` (30 giây, giếng làng; chép ra thư mục làm việc rồi chạy `nhap` để có giọng).

### 2b. Âm thanh theo kịch bản (bắt buộc trước khi dựng bất kỳ video nào, kể cả đoạn thử)
Luật người dùng đặt. Đọc hết kịch bản, liệt kê nhạc nền, tiếng nền và hiệu ứng cần có; **tìm nguồn mở hợp với kịch bản đó** cho từng mục; tìm không được thì dùng tiếng sẵn của skill. Làm theo `references/am-thanh.md`, mục “Tìm âm thanh theo kịch bản”.

### 3. Đoạn thử 30 giây bằng giọng nháp (miễn phí)
Lấy 30 giây mở đầu của kịch bản, không dựng dài hơn khi chưa được duyệt. Truyện ngắn làm thử ~30 giây: một cú lật, 1–2 điềm, 6–8 câu, ~13 góc máy; ghi chú truyện nửa trang, bỏ mô tả và tag.
`tm.py giong-vox` với mẫu đã duyệt → `chep` → `nen` (nếu có nền mới) → `xem` (nhìn bảng ảnh, sửa tới khi ổn) → `dung` (30 giây mất 1–3 phút máy; đoạn dài hơn thì dùng `nhanh` để xem trước). Gửi kèm `tm.py dem` (credit). **Dừng chờ duyệt.** Nói rõ giọng nháp là giọng máy, chỉ để xem truyện và hình.

### 4. Giọng thật
**Nhánh thử nghiệm V5: người dùng chọn VoxCPM2 offline**, VieNeu chỉ dự phòng. Chạy `tm.py giong-vox <đoạn> --voices <voices.json> --cache <model-cache>` khi tất cả vai đã duyệt mẫu và có nguồn quyền rõ ràng. Với mẫu chưa duyệt dùng `--trial`, không đưa bản thử vào giọng chính. Sau đó `tm.py chep`, kiểm ASR và nghe tay. Xem `references/giong-voxcpm2.md`.
Sau `chep`, chạy `python scripts/soat_giong.py "<tập>"` (Python giọng đọc) để liệt kê câu máy nghe sai; không dùng `--doc-lai` (chức năng này còn gọi VieNeu); sinh lại câu lỗi bằng VoxCPM2, giữ mẫu và giọng các câu đúng.
`tm.py loi` ghi sẵn lời từng vai. Tạo theo `giong-ancavn.md`, lưu `giong/<VAI>.mp3`, rồi `tm.py chep`. Lời khớp dưới 0,9 thì nghe/đọc lại chữ trước khi dựng.

### 5. Dựng từng đoạn
**Hình phải cho thấy đúng chi tiết lời đang kể** (luật người dùng đặt, 25/12/2026: hình không theo lời thì người xem không sợ). Góc máy khai theo từng cụm chữ trong `canh_cau.py`, cách làm ở `references/dung-phim.md` mục “Hình theo từng cụm chữ”. Đồng thời phải đúng nguyên tắc cộng đồng YouTube (luật người dùng đặt): `references/an-toan-youtube.md`.
Cả tập: `tm.py dung-het "<tập>"` (chạy nền; đoạn chưa sửa thì giữ). Trước đó chạy `tm.py thoai` rồi `tm.py am` cho mọi đoạn: lỗi âm thanh lộ ra trong vài phút, không phải sau một giờ dựng.
`xem` → sửa → `dung` (chạy nền; khoảng 2–5 phút máy cho mỗi phút phim, cảnh soi nước chậm nhất). `dung` tự chạy tự soi. Mắt mình phải xem bảng ảnh: máy không biết nhân vật cầm hụt cái đèn hay cười lúc đang khóc. Sửa hết mục "Cần sửa" rồi mới sang đoạn sau.

### 6. Ghép và giao
`tm.py ghep "<thư mục tập>"` nối các đoạn, chỉnh âm lượng một lần cho cả phim, ra `2. Video/`. Soi theo `tu-kiem.md`. **Chỉ giao bản 1080p, không sinh bản 720p** (luật người dùng đặt). File quá nặng để gửi trong app thì `tm.py gui "<tập>"` (nén 2 lượt, vẫn 1920×1080; mặc định 380 MB). Giao video + mô tả YouTube + ảnh bìa + bảng nhân vật; nói thẳng chỗ chưa ổn và chỗ cần tai người nghe.

### 6b. Bộ đăng YouTube và ảnh bìa
Viết `2. Video/mo-ta-youtube.md` (3 tiêu đề, mô tả có câu rào và mốc thời gian theo độ dài thật của từng đoạn, không lộ kết, thẻ, lưu ý khi đăng, bảng nhân vật – giọng). Ảnh bìa **vẽ bằng chính hình của tập** (chép `anh_bia.py` của tập trước vào `3. Dựng/` rồi đổi bố cục): 2 bản A/B, 1920×1080, dưới 2 MB, chữ chính bản A tối đa 2 từ, bản B 2–5 từ (`viet-truyen.md`, mục 2), chữ không che mặt ma hay đồ vật chính. Vẽ xong phải mở ảnh xem.

**Luật bắt buộc từ 01/01/2027:** làm đủ bộ hồ sơ tối ưu khám phá/giữ chân theo `references/bo-dang-youtube-viral.md`, có cả `chien-luoc-viral.md` và `kiem-tra-dang.md`. Kiểm mốc với video cuối, giữ nguyên 1080p30. Giao full + hồ sơ + 2 ảnh bìa, không chỉ MP4. Không gọi READY nếu thiếu hoặc QA chưa đạt. Không tự đăng YouTube; không cam kết viral.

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

## Mở đầu chuẩn kênh (bắt buộc từ 31/12/2026)
- Khi viết: đặt một câu hỏi dẫn truyện độc lập trước câu kể đầu tiên, không tiết lộ đáp án.
- Khi dựng: bắt buộc dùng chính `assets/intro/Intro_Truyen_Ma_Vung_Nui_1080p30.mp4`, không dựng lại hay lấy intro từng tập; engine tự chèn và kiểm SHA-256. Intro kênh 6,4 giây (đếm 3–2–1, tên Truyện Ma – Vùng Núi), hook hỏi bằng VoxCPM2 cùng mẫu giọng kể, rồi vào truyện. Không gộp lời kể vào intro.
- Dùng `references/intro-kenh.md` và `engine/mo_dau_kenh.py` khi xuất bản full; kiểm tổng khung, phụ đề, mốc chương; không chèn lần thứ hai.
