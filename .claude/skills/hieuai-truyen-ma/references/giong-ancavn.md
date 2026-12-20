# Giọng và ancavn.com

## Giọng gợi ý (phải cho người dùng nghe và chốt lại)
| Vai mẫu | Nhà cung cấp · giọng · mô hình | Cài đặt | Xử lý sau (engine tự làm) |
|---|---|---|---|
| `KE` người kể | **Người dùng tự chọn** (giọng trầm, chậm, ấm) | hợp với giọng đã chọn | chỉnh `nhip` sao cho ra 185–195 chữ/phút |
| `MA` má / ma mượn giọng má | ElevenLabs · Lam Vy – Emotional Storyteller · Eleven v3 | thẻ diễn cảm, xem dưới | cao ×.98, nhịp ×.84, vọng xa (`xa`) hoặc áp sát (`ap`) |
| `TRE` trẻ em | ElevenLabs · Maria Nguyen · Eleven v3 | mặc định | cao ×1.07, nhịp ×.86 |
| `TRAI` con trai 16 | ElevenLabs · Cuong · Eleven v3 | mặc định | nhịp ×.94 |

Mã giọng nằm trong `engine/vai.py`. Chốt xong giọng người kể thì ghi vào `KE` trong vai.py và giữ một giọng cho cả kênh. Trong tap.py: `VAI={'KE':vai('KE'),'LAN':vai('TRE',ten='LAN')}`.
Dự phòng: kể – Quang Toan, Sơn, Dam; trẻ – Thảo; trai trẻ – Phan Anh; má – Thanh Ngọc.
Chưa có giọng chốt cho: ông/bà già, đàn ông trung niên, con gái, ông thầy. Lúc làm nháp cứ mượn giọng gần nhất và ghi rõ: `vai('MA',ten='BÀ',nhap_cao=.86,ncc='CHƯA CHỐT',giong='cần giọng bà cụ miền Bắc')`, `tm.py dem` sẽ hiện chỗ chưa chốt. Sau khi người dùng duyệt truyện: chọn 1–2 ứng viên, tạo **một câu thử ngắn**, gửi nghe, chờ chốt, rồi ghi thêm vào `engine/vai.py` và bảng này.

**Vùng miền:** truyện miền nào thì thoại giọng miền đó. Mình không nghe được âm sắc, nên mỗi giọng mới phải hỏi người dùng "nghe có đúng giọng miền … không?".

**Thẻ diễn cảm (Eleven v3)** viết tiếng Anh trong ngoặc vuông, không bị đọc ra: `[calling softly from far away, very slowly] Mót ơiiiii… [pause] Ra đây… với má… [long pause] [whispers, very slowly] Mót… ơiiii…`. Hữu ích: `[crying]` `[scared, whispering]` `[angry]` `[sighs]` `[long pause]`. Để trong tuỳ chọn câu: `dict(tts='[whispers] …')`; phụ đề vẫn lấy câu thường. Thẻ cũng tính ký tự. MiniMax không dùng thẻ này.

## Credit
**1 ký tự = 1 credit**, cả ElevenLabs lẫn MiniMax (đã đối chiếu 12/2026; màn hình có thể hiện mức khác, lấy số trên nút lúc tạo làm chuẩn). Phim 35 phút ≈ 29.000–31.000 credit. `tm.py dem <đoạn>` in số theo từng vai. **Luôn báo tổng và chờ đồng ý trước khi bấm Tạo**; câu thử cũng báo. Gom lời một vai trong một đoạn vào một file để đỡ lệch giọng. Đọc sai vài chữ thì tạo lại riêng câu đó, không tạo lại cả file.

## Tạo trên ancavn (Claude in Chrome)
Nạp công cụ một lần bằng ToolSearch (kèm `browser_batch`), gộp thao tác.
1. Mở **tab mới** `https://ancavn.com/app`. Không đụng tab người dùng đang mở. Chưa đăng nhập → dừng, nhờ họ tự đăng nhập. Trang báo "Ứng dụng tải không thành công" → tải lại trang. Tab bị đóng hai lần liền → dừng và hỏi.
2. Trang nhớ lựa chọn cũ. Trước mỗi lần tạo phải **chụp lại và đọc**: nhà cung cấp, tên giọng, mô hình, ngôn ngữ, tốc độ/cao độ, số ký tự · credit.
3. Giọng người dùng tự nhân bản (nếu có) ở mục *Giọng đã nhân bản*. Mục *Nâng cao* có thanh Tốc độ/Cao độ/Âm lượng; bấm đúng vào thanh rồi dùng phím ←/→ (mỗi nấc 0,01). Phím mũi tên khi chưa chọn thanh sẽ nhảy sang tab Lịch sử.
4. Đặt tên task không dấu (`tm-tap02-d01-KE`). Vào ô lời: Cmd+A rồi gõ nội dung `giong/<VAI>.txt` (do `tm.py loi` ghi; các câu cách nhau một dòng trống, ≤ 4.000 ký tự mỗi khối).
5. So số ký tự với `tm.py dem`, đã được đồng ý thì bấm Tạo.
6. Tab Lịch sử → *Chi tiết* → chép **Task ID** → tải: `curl -fsSL "https://api.ancavn.com/audio/<TaskID>.mp3" -o "giong/KE.mp3"` (nút tải trong Chrome không lưu được file). Nhiều khối: `KE-1.mp3`, `KE-2.mp3`. File trên web tự xoá sau 48 giờ nên tải ngay.
7. Trả các thanh về mức cũ của người dùng (xem và ghi lại trước khi chỉnh), đóng tab mình mở.
8. `tm.py chep` → `tm.py thoai`: khớp lời ≥ 0,9 và người kể 185–195 chữ/phút. Lệch nhịp thì sửa `nhip` trong tap.py.

Không nhập mật khẩu, không mua credit hộ. Giọng nhân bản của người khác cần họ đồng ý trước khi đăng: nhắc người dùng một lần trước khi đăng tập.

## Giọng nháp
`tm.py nhap` dùng giọng tiếng Việt có sẵn của máy (Mac: Linh, Windows: An), miễn phí, đổi cao thấp cho từng vai. Chỉ để duyệt truyện, hình, nhịp. Máy chưa có giọng thì lệnh tự thay bằng tiếng ngân (phụ đề và nhịp cắt vẫn chạy) và in cách thêm giọng: báo người dùng, đừng giao bản tiếng ngân như bản nghe thử. Vai nào có file trong `giong/` thì engine dùng giọng thật, vai chưa có vẫn lấy giọng nháp, nên tạo giọng thật từng vai một được; mốc cảnh theo chữ nên không phải sửa lại.
