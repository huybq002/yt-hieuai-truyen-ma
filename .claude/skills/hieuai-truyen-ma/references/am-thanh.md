# Nhạc, tiếng động, âm lượng

Nhạc tự tổng hợp trong `engine/am.py`. Tiếng nền và hiệu ứng ưu tiên bản thu **CC0** trong `assets/am-thanh/` (nguồn ghi ở `NGUON.md`); thêm tiếng mới chỉ lấy giấy phép CC0, ghi nguồn. Không lấy nhạc hay tiếng của kênh khác. Thứ tự quan trọng: **giọng > im lặng > tiếng động > nhạc**.

## Khai trong danh sách cảnh (cột 3, 4; bỏ trống = giữ như cảnh trước)
- Không gian: `dem_nuoc` dế, ếch, nước vỗ · `dem` · `rung_dem` · `trong_nha` lửa lách tách · `nha_den` trong nhà đèn dầu · `ngay` `ngay_nuoc` chim, gió · `ngay_mua` · `mua_dem` · `im`. Thêm riêng: `AMB_THEM={'ten':dict(de=-6,gio=0)}` (lớp: de nuoc lua mua muato gio chim).
- Nhạc: `mo` trầm rất nhẹ lúc mở · `tram` · `cang` (thêm dây cao) · `am` đàn gảy buồn + nền ấm · `am_nhe` · `im`.
- `THANG_NHAC` nam|bac|nui; `HAT_NHAC` mỗi tập một số để câu đàn khác nhau.
Nhạc đổi theo cảm xúc của đoạn, không đổi theo từng góc máy: giữ một kiểu 20–60 giây.

## Con ma
`ma(M)` lo phần lớn: tiếng nền rút 36 dB trong nửa giây, hút hơi, tiếng trầm đúng lúc mở mắt, rồi **im hẳn 0,3–1 giây trước khi ma cất tiếng**. Khoảng lặng đáng sợ hơn tiếng hù. Muốn lặng chỗ khác: `LANG_AM=[(từ,đến)]`.

## Tiếng động `tieng(M)`: `('tên', giây, độ to, trái −1…phải 1, dict(...))`
Xem tên bằng `tm.py kho`. Mỗi câu nhiều nhất 1–2 tiếng, độ to .03–.20, gắn với thứ thấy trong hình. Tiếng người khóc, la, chó sủa, gà gáy: chưa tổng hợp được cho giống, đừng giả; dùng lời kể hoặc tạo bằng giọng trên ancavn. Nếu người dùng đưa file tiếng có quyền dùng thì thêm vào `KHO`.

## Âm lượng
- Giọng là mốc; nhạc thấp hơn 14–20 dB, tiếng nền 14–20 dB; nhạc tự né thêm khi có lời. Toàn tập nhạc to/nhỏ hơn: `NHAC_DB=±3`. Người xem kênh mẫu chê nhạc quá nhỏ, nên đừng hạ quá 20.
- Bản giao **−14 LUFS ± 0,5, đỉnh ≤ −1 dBFS** (tm.py tự bù). Ghép phim: chỉnh một lần cho cả phim, không từng đoạn.
- Phim đêm khuya: không tiếng đột ngột to hơn giọng.

## Chống tiếng rè (người dùng đã chê, không để lặp lại)
- Nguyên nhân đã đo: bản trộn nhỏ hơn đích khoảng 12 dB, bù lên thì đỉnh giọng vượt trần, bộ chặn đỉnh ép gấp và liên tục → rè.
- Cách làm: ghìm đỉnh giọng từ từ trong `engine/thoai.py` trước khi trộn; bộ chặn cuối (`tm.py`) chỉ đỡ đỉnh lẻ, nhả chậm (`attack=10:release=200`). Không chỉnh cho gắt hơn.
- Sau mỗi lần `dung`/`ghep`: dòng “bộ chặn đỉnh phải ép …%” phải ≤ 1%. Cao hơn thì hạ tiếng gây đỉnh (tiếng động, giọng), không tăng ép.
- Số đo đạt vẫn chưa chắc hết rè: máy không nghe được, luôn nhờ người dùng nghe và báo giây bị rè.
