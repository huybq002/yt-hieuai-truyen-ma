# Góc máy, chuyển động, nhịp, phụ đề

Khuôn sống: `templates/vi-du-mien-bac/doan-01/doan.py` (12 góc máy / 30 giây). Mọi hàm nằm trong `engine/dien.py`.

## Nhịp
- **Không góc nào quá ~5 giây, không góc nào dưới 1,2 giây.** Trung bình 3–4,5 giây. Mỗi câu kể một hình mới. Đoạn căng 2–3 giây; đoạn buồn, kể phong tục 4–5 giây.
- Cắt sớm hơn lời 0,1–0,3 giây. Cắt thẳng là chính. Chồng mờ (`nen2`) chỉ cho đổi thời gian, hồi tưởng; tối dần cho hết chương.
- Xen cỡ cảnh: toàn → trung → cận → vật. Không hai góc liền nhau cùng nền cùng cỡ; cùng nền thì cỡ phải chênh từ 1,4 lần.
- Máy luôn trôi nhẹ (phóng 4–14% mỗi góc). Mỗi góc = **một cử động chính đúng câu kể + một thứ sống ở nền** (lửa, nước, sương, khói).

## Hình theo từng cụm chữ (bắt buộc)
Khai góc máy theo cảnh rồi chia đều thì hình lệch lời: kể “tiếng nhai” mà hình là mặt người cười. Làm như sau:
1. Tách mỗi câu kể thành các ý nhìn thấy được. “Da xám như tro. Môi tím. Con mắt đục nhìn thẳng vào bụi cây” = 3 hình: da, môi, mắt.
2. Mỗi ý một góc máy trong `canh_cau.py`: `CAU[đoạn]=[('cụm chữ y như kịch bản', góc máy), …]`; góc máy vào đúng lúc đọc tới chữ đó. `'cụm+0.75'` = 0,75 giây sau cụm (chỗ nghỉ). Tiếng động cũng gắn vào chữ: `TIENG[đoạn]=[('cụm', trễ, 'tên tiếng', độ to, trái/phải)]`.
3. Câu gợi sợ thì vào thật gần: da, móng, răng, con ngươi, hạt cơm rơi. Dùng `hinh_ron.py`; chưa có hình thì vẽ thêm, không thay bằng mặt nhân vật.
4. Động từ phải thấy được: “rụt về” thì tay rụt, “bịt tai” thì tay ở tai, “quờ vào khoảng không” thì trước tay không còn gì.
5. Kể điều người kể nghĩ hay nhớ lại (“vẫn nhớ đứa nào giả vờ ngủ”) thì cho thấy ký ức đó (phủ lạnh), không để mặt người đứng yên.
6. Kiểm: chạy `xem`, đọc phụ đề từng ảnh rồi hỏi “tắt tiếng, che chữ, người xem có đoán được câu này không?”. Không thì vẽ lại.
Mẫu: `Nắm cơm sau lễ bỏ mả/3. Dựng/canh_cau.py` đoạn 16 (32 góc / 68 giây); phần cắt cảnh theo chữ nằm ở `_theo_cau` trong `dao_dien.py` của tập đó, chép theo khi làm tập mới.

**Cận cảnh phải liền thân (người dùng bắt lỗi 25/12/2026: “có đoạn nhân vật chỉ có mỗi cái đầu”).** Không đặt `mat_nguoi` / `dau_ma` một mình lên nền. Mẫu ở tập “Nắm cơm sau lễ bỏ mả”, `hinh_ron.py`: `nguoi_can` (đầu + vai áo, xoay cả nhóm khi nằm), `than_ma` (cổ, xương đòn, ngực của ma); `hinh_tap.py`: `tay`, `tay_ma`, `chan` đã kéo dài ra ngoài khung. Ngoại lệ duy nhất: phóng to tràn khung (một con mắt, cái miệng).

## Nhịp hù (bắt buộc, người dùng đặt 27/12/2026)
Người xem bỏ đi nếu mấy phút đầu chỉ kể chuyện nền. Truyện dân gian, được thêm chi tiết hư cấu để dọa.
- Phút đầu và **mỗi phần kể nền** phải có một nhịp hù: tiếng gõ, lời xin từ ngoài vách, đồ vật tự động đậy, mắt mở trong bóng tối, dấu tay ướt, bóng dưới nước làm khác người thật.
- Đồ sẵn trong `engine/ma_so.py`: `giat` (ống kính chồm, rung, chớp đỏ sẫm), `tat_den`, `loi_dau_tay`, `khong_mat` / `dau_tron` (người không mặt), `cuoi_ran` (mặt người rạn thành mặt gỗ cười), `mat_trong_toi`.
- Cú giật kèm tiếng nổ trầm đúng mốc; mỗi phút nhiều nhất một, hai cú, trước đó để yên lặng. Lạm dụng thì hết sợ.
- Mặt “dọa” phải khác hẳn mặt thường (hốc đen, miệng rạn, cổ xoay); nhân vật ác mà vẫn cười hiền thì người xem không thấy gì.
- Vẫn theo `an-toan-youtube.md`: không máu, không vết thương, ma không chạm vào trẻ con.

## Ba chỗ người xem tua lại (người dùng đặt 29/12/2026)
- Chỗ **đọc luật, phá luật, lật sự thật**: nhiều góc máy nhất, đồ vật và mặt hiện rõ, không để tối đến mức không thấy.
- Đọc luật “một, hai, ba” thì mỗi món một góc cận riêng; lúc phá món nào, chiếu lại đúng góc ấy.
- **Đồng hồ đếm phải nhìn thấy:** mỗi nấc nhích hiện chữ nhỏ bằng `chu_man` (“CÒN BA ĐÊM”, “MỘT TRONG BA”) kèm cận cảnh vật đang đếm. Chữ 2–4 tiếng, hiện 2–3 giây, không che mặt.

## Mốc từ giọng thật
Trong `doan.py` không gõ số giây tay (giọng thật sẽ khác giọng nháp):
`M.cau('Đó là')` lúc bắt đầu dòng phụ đề · `M.cau('Mót ơi',1)` lần thứ hai · `M.het('…')` lúc dứt câu · `M.chu('cất',sau)` lúc nói một chữ. Cất vào `moc(M)` rồi dùng `T['tên']` trong góc máy; hàm góc máy tạo bằng xưởng mà cần `T` thì bọc: `def g(t,a,b): return MaHien('gao',T['nguoc'],T['mo'])(t,a,b)`.

## Xưởng góc máy
| Hàm | Dùng khi |
|---|---|
| `Toan(nền,(phóng,x,y)đầu,(phóng,x,y)cuối,lop=,nguoi=,sau=,tren=,vang=,phu=)` | toàn/trung cảnh. `nguoi=[dict(nv='thanh',x=,y=,s=1.3,anh='lua_xa',noi='THANH',dang='ngoi',mat_='buon',moc=[(giây,dict(mat_='to'))])]` |
| `Can(nền mờ,'thanh',vai='THANH',moc=[(0,dict(mat_='buon')),(T['x'],dict(mat_='to',may_='lo'))],L='lua_trai')` | cận mặt đang nói/phản ứng |
| `MaXa(nền,x,y,s=.92)` → `MaHien(nền,nguoc,mo)` → `MaCan(nền mờ,'MA')` | ba nấc lộ mặt ma. `nuoc=False` nếu đứng trên đất; `ten='hongai'` hoặc ma khác |
| `Soi([dict(nv='hon',x=1285,y=478,s=1.75,loc='lanh',mo=T['mo']),dict(nv='ti',x=610,y=650,s=2.1,chim=False)],(phóng,x,y)đầu,cuối)` | bóng người dưới mặt giếng (nền `matgieng`): `mo` giây mở mắt, `ro` độ rõ (số hoặc hàm của t), `loc` lanh/thuong/am, `noi` vai đang nói |
| `CanVat(nền mờ,lambda t: denbao(0,0,1),s=3)` | cận đồ vật; `lac` = đung đưa |
| `NguoiKe()` | người kể lúc già bên đèn: mở chương, câu "biết trước tương lai", kết |
| `Cat((0,g1),(T['x'],g2))` | gộp nhiều góc vào một mục |

Lớp hiệu ứng `lop=[(tên,…)]`: `lua(x,y,s)` `khoi(x,y,s)` `tan(x,y)` tàn lửa · `domdom([(x,y,rộng,cao)…])` · `gon(x,y,r)` `nuoc([(x,y,dài)…])` · `suong(y)` · `la(số)` · `den(x,y,s)` đèn dầu sống. Mưa: `tren=lambda t:mua(t,.35)`. Quầng thở: `vang=(x,y,r,màu,độ)`. Tự viết góc máy riêng: hàm trả `(nền,giu(phóng,x,y),defs,svg,{})`.
Đồ vật người cầm/chạm: tính cho tay chạm thật rồi xem ảnh; tập 1 từng bị hụt tay khỏi cái đèn.

## Mặt ma
1. Xa, tối, mặt cúi (`MaXa`). 2. Ngước lên; đom đóm tắt trước 0,5 giây; **mở mắt trùng đúng chữ báo hiệu** trong lời kể (`mo=M.chu('cất')-.05`). 3. Im lặng hẳn ~1 giây, cận mặt, ma cất tiếng (miệng theo giọng). 4. Tối đen ~1,3 giây, tiếng trầm, rồi sang cảnh yên.
Khai báo trong `ma(M)`: `dict(mo=,goi=,toi=(từ,đến))`; tiếng nền và nhạc tự rút trước đó. Mỗi 5–7 phút nhiều nhất một lần lộ mặt; còn lại dùng bóng, tiếng, đồ vật tự chuyển. Chuyện kể quay lưng thì hình phải quay lưng.

## Cử động sẵn có
Thở, chớp mắt không đều, môi đổi 12 lần/giây theo độ to của giọng (đóng/mở, chưa theo từng âm), đầu gật nhẹ khi nói, lửa bập bùng, đèn lụi rồi bùng, xuồng dập dềnh (`xuongnguoi`). Không có bước chân thật: đi lại bằng trượt + nhún, quay cận mặt, hoặc cắt sang lúc đã tới nơi. Tránh cảnh ôm, vật lộn, chạy toàn thân; gợi bằng bóng, bàn tay, tiếng động.

## Phụ đề
Giữa đáy, cả câu hiện cùng lúc, mờ vào 0,1 giây, sớm hơn giọng 0,05 giây. Kể: trắng 39 px vừa. Thoại: kem 43 px, rất đậm nghiêng, trong “ ”, nhãn tên cam nhỏ phía trên (`ten` trong VAI). Nền ngày có dải tối phía sau. Câu > 66 ký tự tự xuống hai dòng; tốt hơn là tự ngắt bằng `|` ở chỗ nghỉ hơi. Phụ đề chép đúng lời đọc, kể cả từ địa phương.
Tên kênh góc trên trái, tên truyện nhỏ bên dưới; ẩn lúc tối đen. `chu_man(M)` cho câu rào và mốc thời gian ("Ba năm sau"): `(từ,đến,[dòng…],y)`; đổi `y` (mặc định 190) khi chữ đè lên trăng hay mặt người.
Mở đoạn bằng tối dần sáng mất ~0,9 giây: cảnh đầu nên dài trên 2 giây. Tắt cuối mất 1,5 giây: cảnh cuối phải vào trước lúc tắt ít nhất 1 giây.

## Dựng
Đoạn 1–5 phút (dài hơn thì file tạm quá lớn). Chạy `dung` ở chế độ nền. Đoạn giữa phim: `MO_DEN=TAT_DEN=False; DUOI=.6`. Cảnh đầu đoạn sau nên khác nền với cảnh cuối đoạn trước để chỗ nối không lộ. Dung lượng ~45 MB mỗi phút: kiểm tra ổ đĩa trước khi dựng phim dài.

## Chuẩn chuyển động (người dùng yêu cầu 30/12/2026)
Bản 1080p phải render chuyển động thật 30 FPS (30 mẫu thời gian riêng mỗi giây), không vẽ 15 FPS rồi lặp khung. Mỗi cảnh có chuyển động chính đúng lời kể và chuyển động phụ tự nhiên; ưu tiên nền nhiều chi tiết, ánh sáng có chiều sâu và cận cảnh vật quan trọng.

## Mở đầu mọi tập
Chèn đúng file intro đã duyệt `assets/intro/Intro_Truyen_Ma_Vung_Nui_1080p30.mp4` (6,4 giây, không dựng lại) → câu hỏi dẫn truyện (giọng VieNeu, phụ đề khớp câu hỏi, hình liên quan) → cảnh/lời kể đầu tiên nguyên vẹn. Bắt buộc xuất phim qua kiểm tra `engine/mo_dau_kenh.py`; xem `intro-kenh.md`.
