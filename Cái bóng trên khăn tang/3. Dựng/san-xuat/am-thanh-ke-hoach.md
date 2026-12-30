# Phân lớp nhạc và hiệu ứng toàn tập — kế hoạch sản xuất
Mốc từng cảnh và câu ghi trong manifest.json; chưa trộn âm thanh toàn tập. Dùng kho CC0 của dự án đã nghiên cứu ở V2, không lấy nhạc của kênh khác. Nhạc nguyên gốc engine/am.py, chia theo các chỉ dẫn NHẠC trong manifest (im/trầm/ấm) chứ không đổi tùy tiện mỗi góc.
 
| Cụm hiệu ứng trong kịch bản | Tệp/kỹ thuật dự kiến | Giấy phép/nguồn |
|---|---|---|
| Vải kéo, sột, nút bung, giấy | cloth_cc0; sot (giấy nếu không có bản riêng) | CC0 https://freesound.org/s/789039/ (Mediasaur); sot tổng hợp |
| Gỗ kêu, cửa, gỗ nứt | creak_cc0, ket, go | CC0 https://freesound.org/s/502505/ (Rudmer_Rotteveel), https://freesound.org/s/216881/ (CastIronCarousel), https://freesound.org/s/144943/ (Adam_N) |
| Mưa mái, mưa xa, mái lá, dế | rain_cc0, de, gio | CC0 https://freesound.org/s/610543/ (xkeril); https://freesound.org/s/134772/ (kvgarlic); https://freesound.org/s/135447/ (ciccarelli) |
| Chèo, nước vỗ, giọt, cá quẫy | cheo, giot, tum; suoi.ogg từ tập Nắm cơm sau lễ bỏ mả nếu thích hợp | tổng hợp nguyên gốc; CC0 https://freesound.org/s/403048/ (teadrinker); sửa mức, không giả tiếng cá cụ thể nếu không hợp |
| Chân ướt, dép trượt, gỗ | buoc, creak_cc0 | CC0 https://freesound.org/s/166510/ (Yoyodaman234), https://freesound.org/s/502505/ |
| Móng và gỗ cào | go.ogg riêng của Nắm cơm sau lễ bỏ mả, chép tên khác nếu dùng | CC0 https://freesound.org/s/104008/ (RutgerMuller) |
| Chìa kim loại, chén chạm | mo/go tổng hợp riêng, chỉnh màu âm khi có góc phù hợp | tổng hợp nguyên gốc; chưa tìm thấy bản thu CC0 riêng phù hợp |
| Xì xào không rõ lời | xi_xao.ogg kho Nắm cơm, ưu tiên nhỏ và không làm giả thoại nghe rõ | CC0 https://freesound.org/s/424866/ (pedrovb) |
| Lửa bén vải | lua, queo | CC0 https://freesound.org/s/363092/ (FractalStudios), tổng hợp |
| Chim buổi sáng | nền ngay_nuoc, không dùng cú đêm thay chim sáng | engine |
| Hơi thở, tiếng thở dài | tho, tránh tiếng la lớn | CC0 https://freesound.org/s/252222/ (Reitanna) |

Trong lúc có lời, giọng luôn lớn hơn tổng nền/nhạc/SFX; đo mỗi 0,5 giây bằng stem. Toàn tập -14 LUFS ±0,5, đỉnh ≤ -1 dBTP. Chưa kiểm âm lượng bản phim toàn tập; chỉ V3 đã có số đo trước đó.
