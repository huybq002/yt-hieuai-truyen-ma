# Hình: nhân vật, nền, màu, ánh sáng

Xem trước: `assets/nhan-vat/bang-nhan-vat.png`, `assets/nhan-vat/bang-net-mat-dang.png`, `assets/bang-nen.png`, `assets/anh-mau/` (ảnh chuẩn phong cách).

## Kiểu rợn (mặc định cho mọi tập mới)
Luật người dùng đặt (24/12/2026): **đồ họa phải ghê rợn hơn, cả nhân vật lẫn bối cảnh**. Không hỏi lại. Đồ nghề ở `engine/ron.py` (`import ron`, thêm `ron.DEFS` vào `<defs>`):
- **Ma:** `ron.dau_ma` (cận mặt), `ron.ma_doi` (toàn thân gầy, tay ngón dài, tay: buong|voi|vai): hốc mắt sâu, đốm sáng nhỏ, miệng há lệch, răng người hỏng, da xám nứt, tóc bết. Không dùng mắt tròn xoáy nước, miệng cười khâu chỉ.
- **Người:** `ron.nguoi` (đầu nhỏ, thân dài, không má hồng, quầng mắt, nửa mặt chìm trong bóng), `so=True` khi hoảng.
- **Bối cảnh:** tối, một nguồn sáng, cây khẳng khiu (`ron.cay`), trăng, sương (`ron.suong`), lá khô, chi tiết lạ giấu trong góc tối (đốm mắt dưới gầm sàn). Viền sáng lạnh `url(#r_vien)`. Phủ `ron.phu()` (tối bốn góc + nhiễu phim) lên trên cùng.
- **Nơi/đồ riêng:** `ron.canh_nha_mo`, `ron.canh_cau_thang`, `ron.tuong` (tượng nhà mồ), `ron.com`. Truyện khác thì vẽ thêm cùng tinh thần này.
- **Nhà mồ, tượng Tây Nguyên** (đối chiếu ảnh baophapluat.vn, 24/12/2026): nhà mồ mái dốc, nóc võng hai đầu vểnh, hoa văn đỏ đen, cột trang trí cao; tượng đẽo từ nguyên khúc gỗ, đứng trên khúc gỗ tròn, gò mày liền sống mũi; mới đẽo thì gỗ sáng (`moi=True`), lâu năm mới xám, rêu.
- Cảnh ban ngày êm ấm vẫn được sáng, để lúc tối xuống mới tương phản; nhân vật vẫn dáng `ron.nguoi`.

Các xưởng góc máy cũ (`MaHien`, `MaCan`, `dat_nguoi`, `Can`) và bảng nhân vật đầu to là **kiểu cũ**: tập mới dùng hàm trong `ron.py`.

Đã dùng khi dựng (mẫu: `Nắm cơm sau lễ bỏ mả/3. Dựng/doan-01/doan.py`):
- Cận mặt người sợ: `ron.mat_nguoi(n, so=True, mo_mieng=0…1, liec=…)` (mắt hẹp có mí, má hóp, mồ hôi). Đừng phủ `r_ban` lên mặt người: thành vết mốc.
- Lần đầu cho thấy ma: `ron.ma_doi(..., cui=1, sang=0, mieng=0)`; chỉ lộ mặt ở cận cảnh lúc nó cất tiếng.
- Góc đêm dễ bị tự soi báo quá tối: thêm vệt trăng (`r_mo30`, `screen`) và quầng nhạt sau đầu ma.
- Giọng đọc sai dấu: khai `DOC={chữ: cách viết}` trong `tap.py`. Tạo giọng xong, xoá `giong/*.chu.json` rồi `tm.py chep` để có giờ chữ thật.

## Tay (người dùng bắt lỗi 27/12/2026; 28/12/2026 gửi clip mẫu: "tay tôi muốn nó như clip")
- Cánh tay như **ống cao su**: to đều từ vai tới cổ tay, khuỷu bo cong, viền đậm, một vệt sáng và một vệt tối chạy dọc. Không nét ngang cắt qua khuỷu, cổ tay; không loe to về phía vai.
- Bàn tay **tròn mập, ngón ngắn bo tròn**, nhỏ hơn đầu rõ rệt. Tay mở: lòng tròn + bốn ngón tách nhau + ngón cái. Tay nắm: khối tròn, ba nét gập ngắn. Bàn tay ma cùng kiểu, ngón dài hơn, móng là chấm tím.
- `ron.tay_mem` đã theo kiểu này; bàn tay cận cảnh: chép `ban_om`, `ong_tay` (hinh.py) và `mong_tay` (do_vat.py) của tập "Ai thả con mèo vào". Đạo cụ cầm tay không được vẽ thêm ống áo riêng đè lên người (thành ba tay). Sau khi dựng phải phóng to cảnh có tay để xem.
Ma, hồn không mặt dùng `ma_so.khong_mat` (gầy, tay dài, đầu trơn rạn), đừng vẽ bóng tròn trơn: trông như con ky bowling.

## Luật vẽ (kiểu cũ, chỉ để sửa các tập đã làm)
- Hình phẳng một lớp màu, **viền gần đen K `#17100F`**. Người: viền 8; nhà cửa, đồ vật: 4–6; càng xa càng mảnh (`manh(svg,.62–.8)`).
- Đầu to gần nửa người, má phính, mắt chấm, mũi một nét, thân hình chuông, tay ngắn. Nhận ra nhau bằng **tóc + màu áo**: hai người cùng khung không được trùng màu.
- Nền sơ sài, dồn chi tiết vào đồ vật có vai trò (đèn, khăn, nồi). Đồ vật quan trọng phải có cảnh cận riêng.
- Ma: mặt trắng xanh, hốc mắt đen có vòng nước sáng, miệng méo khâu chỉ, đầu hơi nghiêng. Người bị nhập: `ma=True`. Người sống thì mặt có cảm xúc, ma thì mặt rỗng.
- Con ma lần đầu thấy xa, mặt cúi; chỉ lộ mặt ở nấc thứ ba (giữ cả ở kiểu rợn).

## Bảng màu
| Không khí | Màu |
|---|---|
| Bếp lửa, đèn dầu | `#131014` → `#261F1C` → `#4A3D30` → `#A08A68`; lửa `#F5862A` `#FFC445` `#FFF0B0`; quầng `#F08A34` |
| Đêm trăng | trời `#1B2749`→`#48667E`; nước `#54798A`→`#1B3844`; trăng `#F1F2DC`; cây `#33503F`, `#2F4A3C` |
| Ngày u buồn | trời `#A9B4B4`→`#D9D8C6`, giảm đậm màu còn .6–.75 |
| Ngày yên vui | `#E8BC80` `#F8E2B6` `#D9A93F` `#A9AE55`; Bắc Bộ `#AFC6CF` `#C9B24A` `#9DB055` |
| Ma | da `#E2F0EA`, nước `#8FF0DA` `#7BE3CF`, tóc `#132025` |
| Chữ | kể trắng `#FFFFFF`; thoại kem `#FFEFC4`; nhãn cam `#F2B552`; viền `#120B08` |

Cảnh vui: sáng, nhiều màu. Cảnh sợ: rút về một tông, chừa **một điểm sáng**. Đừng để đêm tối thui: trung bình khung ≥ 10/100, mặt người luôn rõ (xem trên điện thoại). Màu chói nhất khung phải là thứ muốn người xem nhìn.

## Ánh sáng
1. Phủ tối bằng `nhan('url(#toi)')` với `rg('toi', tâm sáng, bán kính, …)`, tâm đặt đúng chỗ lửa/trăng/đèn.
2. Quầng nhiều vòng: `quang(x,y,(620,440,290,170),'#96683E',.085)` cho lửa; `'#3E6A86',.10` cho trăng.
3. Người vẽ **sau** lớp tối, qua bộ lọc riêng (`anh=` trong góc máy): `lua_phai`/`lua_trai` (lửa bên phải/trái), `lua_xa`, `trang`, `ngay`, `ngay_mua`, `ma`.
4. Đang mưa thì không vẽ trăng sáng; đèn tắt thì quầng cũng tắt.

## Dùng người có sẵn
`nv(mã, …)` vẽ quanh gốc; `dat(mã,x,y,cỡ,flip=…)` đặt chân tại (x,y). Thông số:
`dang` dung|ngoi|quy · `mat_` mo cuoi nham to buon gian gia · `may_` thuong lo gian cuoi · `mieng_` thuong cuoi noi1 noi2 noi3 so buon · `fx,fy` hướng nhìn (±15) · `nghieng` độ nghiêng đầu · `tt,tp` (góc cánh tay, góc khuỷu) trái/phải: buông ±(27,-19), chắp `tt=(-12,-72),tp=(12,72)`, giơ `tp=(-140,-20),phai_tren=True` · `camt,camp` svg vật cầm trong tay · `tang` khăn tang · `ma` bị nhập · `chop` 0–1.
Nằm đắp mền: `nam(t,'mot',x,y,s,…)` trong dien.py; trên phản của `bactrong` đặt ở 1445,790 cỡ 1.2, người ngồi cạnh 1140,935, người ngồi trên phản y≈837.
Vật cầm tay xoay theo cánh tay: vật phải treo thẳng (gàu, đèn) thì bọc thêm `rotate(-tổng góc tay)`, xem `g_di` trong ví dụ miền Bắc.

## Người mới (làm trong `tap.py`)
```python
them_nv('lan',goc='congai',ten='Lan',ao='#3E6C74',ao2='#2A4C52',quan='#2B2430')
```
Thuộc tính: `da toc toc_bong ao ao2(viền áo, đậm hơn) quan cao(1.0=người lớn, .72=trẻ) toc_kieu(thanh mot ma batu dua toc_dai be_gai dan_ong ong_gia mo_qua) ao_kieu(baba canh the thun rach) khan(co vai) doi(non_la khan_xep) rau(ria dai) rau_mau mat_gia gia not_ruoi tan_nhang tay_ngan chan_tran la_ma hoa_toc khan_mau day_toc may_mau`.
Cần kiểu tóc/áo chưa có (váy Thái, khăn Mông…): **tra ảnh tham khảo trước**, thêm nhánh vào `toc()`/`than()` cùng cỡ nét, rồi xem thử cả 4 nét mặt. Trang phục dân tộc sai là lỗi nặng: không chắc thì báo người dùng.

## Nền có sẵn
Miền Tây: `dem` đồng nước đêm, nhà sáng lửa · `bep` trong nhà bếp cà ràng (chỗ đặt: người ngồi trái 548,872 cỡ 1.34; bếp 900,826; người nằm 1395,816) · `bepmo` · `tho` bàn thờ · `gao`/`gaomo` gốc gáo dưới trăng (mặt nước y≈800) · `lang` làng ngập ban ngày · `gian`/`giandem` giàn quan tài · `denmo` · `ongmo` (cho người kể).
Bắc Bộ: `giengdem`/`giengmo` giếng làng, cây đa (thành giếng ở 870,850; đất đứng y≈900–1000) · `langbac` làng ban ngày · `matgieng`/`matgiengmo` nhìn thẳng xuống lòng giếng (dùng với `Soi`) · `bactrong`/`bacmo` trong nhà tranh (đèn đặt trên kỷ 950,800; phản bên phải y≈800).

Chưa có: miền Trung, biển đảo, rừng núi, nhà sàn vùng cao, chùa, chợ, phố. Truyện ở những nơi này phải vẽ nền mới, tính thêm công và nói trước với người dùng.

Đồ vật ghép cảnh (engine/canh.py): `nha` nhà sàn lá, `nhatranh`, `dua`, `gao`, `cayda`, `buitre`, `bui`, `dien` điên điển, `lucbinh`, `gieng`, `chum`, `xuong`, `nguoixom`, `caran`, `denbao`, `lua`, `khoi`, `gon`, `sao`, `rung` dãy cây xa, `suong`; `quantai` trong nen.py.

## Nền mới
Viết hàm trong `3. Dựng/nen_tap.py`, đăng ký vào `N`, chạy `tm.py nen <đoạn>`, rồi **mở ảnh ra xem**. Trình tự một nền: trời (`lg`) → dãy cây xa → mặt đất/nước → nhà, cây → đồ vật → `manh(.8)` → phủ tối → trăng/đèn/quầng → sương. Chừa khoảng trống cho người đứng và 200 px đáy cho phụ đề. Mỗi nơi chính làm thêm bản `…mo` (`blur`) cho cận cảnh. Thứ động (lửa, khói, đom đóm, nước) không vẽ vào nền.
Một tập 35 phút nên có 6–9 nơi chính, quay nhiều góc, đổi ngày/đêm/mưa.
