# Tiến độ

- Loại ma: ma đói về nhà sau lễ bỏ mả
- Vùng – thời kỳ – mùa: làng Jrai, Tây Nguyên, khoảng năm mươi năm trước, mùa khô
- Tình cảm: vợ chồng, ân hận
- Người kể: cậu Đin (em vợ), nay đã già
- Thời lượng: khoảng 29 phút (đo theo giọng thật)
- Chế độ: đã duyệt dựng cả tập

## Việc
- [x] 1. Ý tưởng (đã ghi vào sổ tập)
- [x] 2. Dàn ý + bảng điềm + bảng kiểm chứng
- [x] 3. Kịch bản: đủ 27 đoạn, 162 cảnh, đã duyệt
- [ ] 4. Bộ sản xuất: câu rào, nhân vật, bối cảnh đã làm; tiêu đề, mô tả, tag, thumbnail để đăng YouTube chưa làm
- [x] 5. Đoạn thử 30 giây (đã duyệt)
- [x] 6. Giọng thật (VieNeu, đủ 27 đoạn; máy nghe lại khớp ~95%)
- [x] 7. Dựng từng đoạn (1080p)
- [x] 8. Ghép, tự soi, giao (29:21, -14 LUFS; chờ người dùng xem và nghe)

## Bảng đoạn
| Đoạn | Phút | Nội dung | Lời | Giọng | Hình | Soi |
|---|---|---|---|---|---|---|
| 1 | 0:54 | Còn cơm không | ✓ | ✓ | ✓ | ✓ |
| 2 | 1:18 | Nhà tôi | ✓ | ✓ | ✓ | ✓ |
| 3 | 0:51 | Cây rìu | ✓ | ✓ | ✓ | ✓ |
| 4 | 0:51 | Đặt cơm | ✓ | ✓ | ✓ | ✓ |
| 5 | 1:01 | Thầy dạy tạc | ✓ | ✓ | ✓ | ✓ |
| 6 | 0:53 | Chòi rẫy | ✓ | ✓ | ✓ | ✓ |
| 7 | 0:59 | Một năm nuôi mả | ✓ | ✓ | ✓ | ✓ |
| 8 | 1:13 | Khuôn mặt trên gỗ | ✓ | ✓ | ✓ | ✓ |
| 9 | 1:10 | Bỏ mả | ✓ | ✓ | ✓ | ✓ |
| 10 | 0:48 | Nắm cơm thứ nhất | ✓ | ✓ | ✓ | ✓ |
| 11 | 1:21 | Cái bát sạch | ✓ | ✓ | ✓ | ✓ |
| 12 | 1:04 | Một bữa một đoạn | ✓ | ✓ | ✓ | ✓ |
| 13 | 1:25 | Mẹ của ông Kha | ✓ | ✓ | ✓ | ✓ |
| 14 | 0:54 | Cơm nhạt | ✓ | ✓ | ✓ | ✓ |
| 15 | 1:14 | Ngã ba suối | ✓ | ✓ | ✓ | ✓ |
| 16 | 1:08 | Hỏi thăm | ✓ | ✓ | ✓ | ✓ |
| 17 | 0:58 | Phần của cha | ✓ | ✓ | ✓ | ✓ (1 góc tối có chủ ý) |
| 18 | 1:12 | Mẹ khóa gạo | ✓ | ✓ | ✓ | ✓ |
| 19 | 1:13 | Đi thế | ✓ | ✓ | ✓ | ✓ |
| 20 | 1:00 | Đêm ấy | ✓ | ✓ | ✓ | ✓ |
| 21 | 1:00 | Cái then cửa | ✓ | ✓ | ✓ | ✓ |
| 22 | 0:52 | Cách trả | ✓ | ✓ | ✓ | ✓ |
| 23 | 1:10 | Đêm thứ bảy | ✓ | ✓ | ✓ | ✓ (1 góc hơi tối) |
| 24 | 1:20 | Bàn tay | ✓ | ✓ | ✓ | ✓ (mặt nửa tối có chủ ý) |
| 25 | 1:35 | No rồi | ✓ | ✓ | ✓ | ✓ (lưng chị Len hơi tối) |
| 26 | 0:49 | Gà gáy | ✓ | ✓ | ✓ | ✓ |
| 27 | 0:57 | Nhiều năm sau | ✓ | ✓ | ✓ | ✓ (kết tắt đèn) |

## Ghi chú cho lần làm tiếp

- Giọng: giữ cách đọc như tập "Đứa em cõng về". Chỉ giao bản 1080p.
- Hình: kiểu rợn (`engine/ron.py`). Góc máy đoạn 2–27 ở `3. Dựng/canh_bang.py`, đạo cụ ở `hinh_tap.py`, cách ghép ở `dao_dien.py`; đoạn 1 viết riêng trong `doan-01/doan.py`.
- Tiếng: CC0 trong `3. Dựng/am-thanh/` (xem NGUON.md); nhạc và dế, gió, lửa là tiếng tự tổng hợp của skill.
- Giọng nằm trong git, video thì không (dựng lại được từ giọng và mã).
- Gửi trong app có giới hạn dung lượng (gặp 500 MB, sau đó 400 MB). Đã gửi bản nén 1080p, video 1550k, 2 lượt, khoảng 384 MB; bản gốc khoảng 1 GB nằm ở `2. Video/`.
- Câu nên nhờ người dùng nghe: tên “Len” máy dễ nghe thành “lên”.
