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

## V4 âm thanh và VieNeu offline (31/12/2026)
Người dùng đã duyệt V4, giữ hình V3 và VieNeu, 1080p30. Đã tải riêng model, xác minh kernel network namespace chỉ có loopback và không có đường ra mạng; inference đọc giọng/dò chữ chỉ chạy qua chay_offline.sh với môi trường sạch. Kiểm thử 01: ASR KE 96,7%, LANH 100%; 02: KE 92,5%, HANH 90%, LANH 87,5% (một từ miền Nam lẹ/lẽ, cần nghe kiểm; chưa duyệt). Dùng bộ phối mới horror-sound-designer; Pedalboard 0.9.22 đã cài và thử trên stem 01, giọng vượt tổng lớp phụ ít nhất 16,5 dB ở 54 cửa sổ có lời. Không đổi nội dung hình V3; không tải nhạc từ bên ngoài. SuperCollider/Audacity chưa cài do máy không có quyền quản trị; bộ tổng hợp gốc là phương án offline đang dùng. Freesound thêm vào danh sách nguồn cần nghe/tải; tệp CC0 hiện có đã ghi nguồn.

Không được coi checkpoint này là bản full, các đoạn chưa có đạo diễn vẫn chờ hoàn thiện; demo V3 đã chốt không bị sửa.

## Checkpoint tiếp theo (31/12/2026)
- Thu đủ 42/42 đoạn, 140 file giọng theo vai, tất cả dùng VieNeu offline. Đã lưu bản checkpoint riêng **Cai_bong_tren_khan_tang_VieNeu_42_doan_checkpoint.zip** (SHA-256 09655a1a34b6cd720baeb2059c7103152cdba2f6cd41ad4076f9bbe86b64d453) gồm MP3, timestamps và báo cáo ASR có tại thời điểm chụp. Chưa đưa đủ file giọng vào git; không đọc lại nếu phục hồi được checkpoint. Dò chữ vẫn tiếp tục và các câu dưới 90% hoặc rất ngắn cần nghe kiểm (không coi timestamps sơ bộ là ASR).
- Đã có bảng đạo diễn cho 42 đoạn, 458 dòng lời (mỗi dòng có bố cục nhân vật, đạo cụ, môi trường và cue; nhiều góc khi câu dài). Đoạn 01–03 đã dựng 1080p 30 FPS; 02 có một câu cần nghe kiểm. Đã thêm dựng tiếp có checkpoint và ghép full REVIEW; phần còn lại cần xem từng cảnh, sửa tay, render và kiểm audio. Không đánh dấu phim xong hay đã đạt V3 ở tất cả cảnh. Nền mưa V4 ưu tiên bản thu CC0 rain_cc0 (mở opt-in AM_V4 cho riêng tập).
- Kết quả đoạn 03: 56,33 giây, 1690 khung 1920x1080/30, -13,98 LUFS và -1,65 dBTP; giọng kể 194 chữ/phút. Đoạn 02: 40,83 giây, 191 chữ/phút, cần nghe chữ lẹ/lẽ. Đoạn 01: 32,73 giây. Các bản giao từng đoạn là bản xem, master full chỉ một lần.
- Dùng chay_offline.sh cho TTS/ASR, khôi phục đúng thư mục giong từ checkpoint, tiếp tục dò chữ và dựng qua dung_v4.sh, ghép chỉ khi đủ 42 video. Không đưa video lên main/git.

## Checkpoint render V4 — tiếp tục 31/12/2026
- Đã dò chữ offline toàn bộ 140/140 file vai; phần KE đạt ngưỡng 90% ở 42/42 đoạn; 44 file vai chưa đạt ngưỡng hoặc câu quá ngắn cần nghe kiểm. Bộ lời/giọng thật không đổi. 429 bố cục SVG đã qua kiểm tra cấu trúc, chưa duyệt hình/nghe toàn tập.
- Render 13/42 video tại thời điểm cập nhật (606,133 giây, 1920×1080, 30/1 FPS; PCM khớp tuyệt đối từng mốc khung). Đoạn 14 đang chạy. `render_nhanh.py` lưu nền 2x và dựng lớp chuyển động độc lập ở mỗi frame, thử so với librsvg toàn khung sai khác rất nhỏ (MAE 0,063–0,194/255); `TM_RENDER_LEGACY=1` cho lựa chọn cũ. Không lặp frame từ 15 FPS.
- `nhip_v4.py` thêm khoảng nghỉ 0,45 giây mỗi câu ở đoạn 13–42 và cân nhịp kể, phối lại toàn bộ stem đúng timeline để gần đích 35 phút; không kéo dài bằng nội suy hình hoặc sửa lời.
- `ghep_v4.py` chỉ ghép đủ 42 video và PCM đúng 1600 mẫu mỗi khung, nối hình không mã hóa lại, master hai lượt một lần trên toàn tập (-14 LUFS, đích -2 dBTP). Thử trên 2 đoạn: 2207 khung, 73,567 giây, 30/1 FPS, -14,11 LUFS, -1,92 dBTP. Có chế độ test-count chỉ ghi tệp tên TEST. Không coi bản thử là bản full.
- Kết quả đi tiếp trên production, chưa cập nhật main hoặc giao bản full.

- Cập nhật tối ưu tiếp: cache lớp phụ đề/logo đúng trạng thái (6 cache tối đa mỗi worker); thử 180 khung, giảm thời gian 18%, sai khác tối đa 1/255. Tái sử dụng surface/raw buffer để tránh copy toàn khung; thử 90 khung, thêm khoảng 9% tốc độ, so sánh điểm ảnh khớp tuyệt đối; xuất thử 30 khung đạt đúng 1920×1080/30. `nhip_v4.py` có khóa tiến trình để chuẩn bị nhịp sớm song song không ghi đè timeline đang được render.
- 15/42 video đã xong; phần phối có đủ 42/42. Dự kiến 35 phút 20 giây (chưa phải thời lượng thực cuối). Bản lưu checkpoint hình 01–15 chứa video và mốc, giọng gốc có checkpoint riêng. Vẫn cần nghe kiểm và ghép đủ.

## Master toàn tập — 31/12/2026
- Tất cả 42 timeline/PCM đã khóa: 63.808 khung, 2.126,933 giây (35:26,93); mỗi khung 1.600 mẫu stereo 48 kHz. `master_v4.py` chuẩn hóa 42 đoạn một lần, tạo AAC 192 kbit/s với metadata SHA của từng PCM và audio. Kiểm tra đã đạt -14,03 LUFS / -1,93 dBTP. `ghep_v4.py` dùng file master đã xác minh, nếu thiếu/sai SHA thì phối lại từ PCM; không mã hóa lại hình.
- `render_sprite.py` dùng cache lớp SVG nhân vật ở 2x, giữ đúng thời gian camera, tọa độ, mắt/miệng, hiệu ứng và mọi khung 30 FPS. Kiểm thử 120 mẫu giảm thời gian CPU 44% (30,69→17,01 giây); thử thêm cảnh 22,31,40 có MAE 0,018–0,069/255, RMSE dưới 0,62; xuất thử 30 khung 1080p đúng 30/1. Có `TM_RENDER_SPRITES=0` để dùng compositor trước, `TM_RENDER_LEGACY=1` cho SVG toàn khung.
- Tại thời điểm lưu đã xuất 22/42 đoạn, chưa phải video full. Không đăng tải tự động; giữ REVIEW tới khi duyệt kỹ 44 file lời thoại cần nghe kiểm.
