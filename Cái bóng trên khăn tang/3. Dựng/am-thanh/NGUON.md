# Nguồn âm thanh demo 30 giây

- Gió nền: assets/am-thanh/gio.ogg (CC0, ciccarelli, Windy Canyon.wav) https://freesound.org/s/135447/
- Cọt kẹt gỗ: assets/am-thanh/ket.ogg (CC0, CastIronCarousel, opening squeaky wooden door.wav) https://freesound.org/s/216881/
- Mưa, nước vỗ, tiếng vải: tổng hợp nguyên gốc bằng mix_demo.py theo phương pháp engine/am.py; không lấy nhạc, tiếng của kênh khác.
- Nhạc: drone nguyên gốc tổng hợp riêng (repo đã dùng quy trình này cho tập trước), không giai điệu có sẵn.
- Giọng: bản nháp Sound tiếng Việt (hai vai nữ do người dùng đồng ý), thay VieNeu do môi trường thiếu mô hình. Bản WAV nguồn và dữ liệu tiếp tục là tài liệu riêng, không đưa vào repo public.
- Chưa lấy thêm bản CC0 mới; dùng kho hợp pháp hiện có của dự án.

## Demo V2 (30/12/2026) – tìm nguồn mở và phối nhiều lớp

Tất cả bản thu mới dưới đây là SFX (không phải nhạc), được trang Freesound xác nhận CC0, cho phép dùng thương mại và sửa đổi. Đã tải bản nghe công khai HQ MP3 (128 kb/s); chưa lấy WAV gốc yêu cầu đăng nhập. File mưa dùng 35 giây đầu, giải mã đủ 35 giây rồi chuyển OGG.

| Tệp đã dùng | Nguồn gốc | Tác giả | Giấy phép | Dùng ở đâu |
|---|---|---|---|---|
| creak_cc0.mp3 | https://freesound.org/people/Rudmer_Rotteveel/sounds/502505/ – Wood Creak Single V1 | Rudmer_Rotteveel | CC0 | 12,53s, sàn gỗ rên |
| cloth_cc0.mp3 | https://freesound.org/people/Mediasaur/sounds/789039/ – Fabric_Foley_2 | Mediasaur | CC0 | 6,13; 16,2; 19,36s, tay bóng chạm khăn |
| rain_cc0.ogg | https://freesound.org/people/xkeril/sounds/610543/ – Rain on roof (interior perspective) | xkeril | CC0 | nền mưa thưa dần khi bóng tiến lại |

Dùng thêm của kho repo: gió (135447), dế (134772), sấm (414064), xương rắc (257926); nước (403048), gỗ cào (104008), thở (386573) từ Nắm cơm sau lễ bỏ mả, xem NGUON.md tương ứng. Nhạc drone, nhịp tim, âm hút và tiếng trầm tổng hợp riêng. Giọng Sound nháp của V1 giữ nguyên, xử lý EQ/giảm sib/ghìm đỉnh, không phát sinh vai mới.

### Mốc phối và tìm cho cả tập
- Phần 1/2: mưa mái, nước rạch, mái chèo, dế/chim, chén gõ, chìa va, khăn, gỗ, tiếng người mơ hồ; ưu tiên tiếng mới CC0 kể trên và nước/chim/gõ trong kho.
- Phần 3/4: gỗ cào, vải, cửa, màn tre, mưa, chìa đồng, bước chân đất ướt, nước giọt: ưu tiên thu thật CC0, từ kho gỗ/gió/tiếng chân đã có. Chưa lấy âm thanh kim loại và chèo riêng.
- Phần 5/6/7: nước, mưa, tiếng người mơ hồ, vải bung, lửa, gỗ nứt; dùng kho CC0 đã có và thu thêm đúng sự việc khi triển khai. Bản full chưa dựng.
- Freesound: chọn cụ thể từng file CC0, còn CC BY phải xin duyệt ghi công. Sonniss GDC bundle cho phép đồng bộ thương mại nhưng không phải CC0, không phát tán tệp hiệu ứng độc lập; không đưa vào kho nguồn mở. https://sonniss.com/gdc-bundle-license/
- Nguồn mở khác đã tìm: https://freesound.org/people/khenshom/sounds/527698/ (Fabric Rustle and Shuffle, CC0) có thể dùng bổ sung; https://freesound.org/people/Erbsland-Music/sounds/428603/ (Strong Rain on Roof from Inside of the Room, CC0) dự phòng. Chưa tải các tệp này.

## Demo V3
Dùng lại các nguồn CC0 đã kiểm ở V2 (không có bản thu mới): `cloth_cc0.ogg` và `creak_cc0.ogg` là chuyển đổi từ chính hai file MP3 kể trên để mixer mới nạp trực tiếp, không nâng chất lượng nguồn lên WAV gốc. Mưa dùng `rain_cc0.ogg`. Các cue vải/gỗ chạy theo cụm lời trong `canh_cau.py`, nền và nhạc nguyên gốc theo engine/am.py. Giữ hai WAV Sound nháp cũ, không commit WAV riêng.
