"""Tiếng động đoạn 2–34: số đoạn → 'cụm chữ|trễ|tiếng|độ to|trái-phải' (trễ tính từ chữ đầu của cụm)."""
CAU={}
T='''
2
Bản tôi ở|0|ga_lang|.05|.4
người ta mới làm lễ|.6|trong|.07|-.2
được đặt tên âm|.5|chieng|.07|0
Không có tên|.1|tram|.09|0
hồn không tên|.2|gio_rit|.07|-.2
xin mượn mặt người|.3|tram|.10|0
3
đánh trống|.1|trong|.10|-.2
đánh chiêng|.1|chieng|.09|.2
gõ đũa ba cái|.1|go_khe|.11|-.1
gõ đũa ba cái|.45|go_khe|.11|-.1
gõ đũa ba cái|.8|go_khe|.11|-.1
gõ muôi lên đầu|.2|go_khe|.13|.1
thầy đắp chăn khi|.1|vai|.07|0
thầy cũng lắc đầu|.3|hu|.05|.3
Ba mùa đông Ba lần|0|hu|.06|-.3
4
Có người tới|0|la_buoc|.06|.5
lấy khăn che|.2|vai|.09|0
lấy nón che|.3|vai|.06|0
Một lần tôi nấp|.3|la|.07|-.4
Thầy chẳng rửa|1.5|nho_giot|.08|0
bíu vào thành chậu|.2|ket|.06|0
khoắng tay cho nước|0|cha_nuoc|.12|0
bụi nứa rung|.1|tre_ket|.09|-.4
Con thấy gì|-.4|tram|.09|0
5
Vách sau nhà|.2|tram|.09|0
miệng hơi hé|.4|ket|.06|.1
hai hốc mắt nó vẫn|.5|nho_giot|.09|0
phả ra hơi trắng|.2|tho_nang|.09|0
đồ của thầy cũ|0|van_san|.05|.2
Đừng động vào đinh|-.3|tram|.09|0
hay đứng sủa|.2|sua|.14|-.3
Đang ngủ nó cũng|.3|sua|.12|-.3
Đừng bao giờ đeo|-.5|tram|.10|0
6
đặt một bát cơm|.2|bat_dua|.09|0
Phùng ơi Cơm đây|-.4|gio_rit|.05|.3
đi rừng rồi không về|0|la_buoc|.07|.3
đốt đuốc tìm|0|xi_xao|.06|0
ngã vào hòn bếp|.2|nut|.09|0
khẽ ho hai tiếng|.2|ho|.13|.2
cúi mặt đi nhanh|.1|la_buoc|.06|.2
Bà gọi|.3|hu|.05|-.2
7
đi lấy nước về|0|la_buoc|.05|-.3
Ống nước tuột|.25|tre_ket|.12|-.1
Ống nước tuột|.45|cha_nuoc|.15|0
Ống nước tuột|.9|cha_nuoc|.09|.2
Ta chỉ sợ mất|-.2|tram|.09|0
bát rượu nguội|.2|bat_dua|.06|.2
Tôi quay đi mất|.3|chay|.07|.3
8
sang bản bên cúng|.3|la_buoc|.06|.2
Đèn đừng để tắt|-.3|gio_rit|.04|.3
Đèn lay|.1|hu|.07|-.3
Nó rên|.15|ren|.13|-.2
gầm giường|.1|van_san|.07|-.3
Tôi gỡ nó xuống|.3|que|.08|0
Tôi úp lên mặt|.6|tho_nang|.08|0
gian nhà đầy người|0|thi_tham|.09|0
quay sang tôi|.1|tram|.11|0
cùng đứng dậy|.2|van_san|.09|-.2
Cho xin cái mũi|-.2|thi_tham|.11|-.4
xin cái miệng|0|thi_tham|.11|.4
9
giật ra|.05|go_khe|.12|0
chạy ra chậu nước|.1|chay|.08|-.2
cười chậm hơn|.3|nho_giot|.09|0
cười chậm hơn|.8|tram|.11|0
nhìn lưng tôi|.2|tram|.09|0
treo vội nó|.25|ket|.09|0
Sợi dây tự quấn|.4|ket|.10|.15
Nó ngửa cổ|.6|ren|.07|-.3
10
tôi chào mẹ|0|ga_lang|.06|.4
lùi một bước|.2|van_san|.09|.2
cái sàng che|.1|que|.06|0
gõ lên trán|.4|go_khe|.15|0
cốc một tiếng|.1|go_khe|.18|0
gầm vào chính mặt|.1|gam|.14|-.2
11
Tôi ra đường|0|xi_xao|.06|0
dạt cả sang bên|.1|la_buoc|.06|-.4
ném đất rồi chạy|.1|chay|.08|.4
vỗ nước lên mặt|.1|cha_nuoc|.12|0
vỗ nước lên mặt|.55|cha_nuoc|.10|-.1
vỗ nước lên mặt|1.0|cha_nuoc|.12|.1
Nước lặng|.2|nho_giot|.10|0
nhìn lên tôi|-.3|tram|.13|0
trùm kín mặt|.2|vai|.09|0
12
chạy sang nhà thầy|0|chay|.09|-.2
có một chấm đen|-.1|tram|.08|0
Chấm đen nhích|.3|que|.05|.1
miệng gỗ mím lại|0|ket|.09|0
đụng rương|.15|go|.13|.2
tiếng gõ khe khẽ|.2|go_khe|.14|.3
tiếng gõ khe khẽ|.7|go_khe|.14|.3
tiếng gõ khe khẽ|1.2|go_khe|.14|.3
13
Đèn leo lét|.1|van_san|.04|.2
tóc bắt đầu mọc|.2|la|.05|0
bò xuống vách|0|que|.06|0
Một nắm tóc|.2|vai|.06|0
trong vách có tiếng thì thầm|0|thi_tham|.09|.3
Cho tôi mượn|-.1|thi_tham|.12|-.4
hai tiếng tách|.5|go_khe|.10|.3
hai tiếng tách|.9|go_khe|.10|.3
đã biết nhắm mắt|.2|tram|.11|0
gợn lên như|.1|nut|.08|0
Móng tay tôi|0|tram|.09|0
14
Sáng hôm sau|0|ga|.06|.4
Nó ấm Trán|.2|tim|.14|0
Nó ấm Trán|1.1|tim|.14|0
Nó đang tập nói|.2|tho_nang|.06|0
một tiếng mẹ|.1|ket|.09|0
Vừa kéo|.1|nut|.13|0
Rồi nó mở mắt|-.3|tram|.13|0
soi vào nước|.2|nho_giot|.08|0
hai cái hốc đen|-.2|tram|.12|0
15
đi quanh bản tìm|0|la_buoc|.06|-.2
gõ cửa từng nhà|.2|go|.09|-.3
gõ cửa từng nhà|.7|go|.07|.3
Trời sập tối|0|hu|.06|.2
Trời sập tối|1.5|chim_dem|.05|.6
Qua nhà thầy|.2|van_san|.06|-.3
ôm lấy cả vách|.2|van_san|.08|0
thẳng vào tôi|-.2|tram|.12|0
16
treo lên vách|.2|ket|.07|.15
Cái miệng há ra|.2|nhai|.11|0
ngậm lấy thìa|.1|thia|.08|.1
Miếng thịt ngon|.5|thia|.07|0
mẹ lấy lược|.3|luoc|.09|0
Mẹ vừa chải|.2|luoc|.09|0
đôi đũa rơi|.5|go_khe|.12|-.1
đôi đũa rơi|.75|go_khe|.08|-.15
nhặt đũa đem rửa|.6|cha_nuoc|.07|.3
viết lên nền đất|.3|que|.09|-.2
mỗi nét như đục|0|que|.08|-.2
cầm chổi quét|.3|que|.11|0
17
Ra khỏi nhà tôi|0|van_san|.07|0
Then cửa cài lại|.3|go|.14|0
Then cửa cài lại|.6|tre_ket|.07|0
cười không tiếng|.3|tram|.10|0
dưới cái mặt phồng|.1|nut|.14|0
Năm ngón tay thò|.1|nut|.12|.1
đặt lên tóc mẹ|.2|tram|.13|0
Đêm ấy rét|0|hu|.08|-.2
như gõ đũa|.2|go_khe|.07|0
như gõ đũa|.6|go_khe|.07|0
như gõ đũa|1.0|go_khe|.07|0
18
Sáng ngày thứ ba|0|ga_lang|.06|.4
đánh rơi cả tay nải|.6|vai|.12|0
Con đeo nó rồi|-.4|tram|.08|0
đã cứng gần hết|.2|nut|.07|0
19
xếp ba hạt ngô|.3|go_khe|.08|-.1
xếp ba hạt ngô|.8|go_khe|.08|0
xếp ba hạt ngô|1.3|go_khe|.08|.1
Ai đeo nó ăn|-.2|tram|.09|0
lấy chỗ của con|.2|tram|.12|0
Mặt đi theo tên|-.2|chieng|.07|0
trước gà gáy|.2|ga|.09|.4
20
Thầy ngập ngừng|0|van_san|.04|0
một người đang ngủ|.3|tram|.12|0
khoắng tay vào chậu|.2|cha_nuoc|.13|0
khoắng tay vào chậu|.8|cha_nuoc|.09|.1
như thể vừa đeo|.2|van_san|.07|0
đứt làm đôi|-.2|tram|.12|0
21
mời thầy cả|.3|la_buoc|.05|-.4
Lại nó à|-.3|gio_rit|.04|0
chuẩn bị cả năm|0|chat|.07|-.3
một buổi chiều|0|chat|.07|.3
Ba cây đèn dựng|.2|bat_dua|.09|0
thắp thử từng cây|.2|nut|.04|0
miệng tôi thành gỗ|.2|nut|.10|0
khoác lên vai|.1|vai|.09|0
22
Tôi lẻn về|0|van_san|.06|-.3
mở không một tiếng|0|tre_ket|.04|-.2
Nó ngáp một cái|.2|tho_nang|.07|0
Lấy ta đi|-.2|thi_tham|.07|0
liếc xuống mẹ|.2|ket|.08|0
giữ trên mặt mẹ|.3|tim|.14|0
giữ trên mặt mẹ|1.2|tim|.16|0
Hơi thở của mẹ|.1|tho_nang|.06|0
lùi ra cửa|.2|van_san|.08|0
nghiến răng|.1|que|.14|0
23
cất nó vào rương|.3|go|.08|0
Tôi mở nắp|.2|tre_ket|.12|0
tất cả cùng mở mắt|.6|go_khe|.10|-.4
tất cả cùng mở mắt|.75|go_khe|.10|.4
tất cả cùng mở mắt|.9|go_khe|.10|0
tất cả cùng mở mắt|.9|tram|.12|0
Ba mươi cái|0|tram|.09|0
đã mòn nhẵn|.2|que|.05|0
Ta khắc để|-.6|go|.12|0
24
kéo đến xem lễ|0|xi_xao|.08|0
đứng chật sân|.1|xi_xao|.07|-.3
lăn ra dưới chân|.2|go_khe|.13|0
lăn ra dưới chân|.5|go_khe|.08|.1
Ai đẽo mặt|-.2|tram|.11|0
Cả sân quay sang|.1|van_san|.07|0
ho hai tiếng|.3|ho|.16|.2
ngẩng phắt lên|.2|tram|.11|0
25
ba mươi năm trước|0|chuong|.07|0
hai thằng lẻn vào|.2|van_san|.07|-.3
Nó đeo thử|.3|go_khe|.10|0
Rồi nó soi nước|.2|nho_giot|.09|0
giật được gỗ|.1|nut|.12|0
cầm đuốc đuổi|.1|chay|.09|.3
ngủ ngoài nương|0|hu|.07|-.3
ngủ ngoài nương|1.2|chim_dem|.05|.5
26
Đêm thứ ba thằng|0|tram|.10|0
miệng còn cười|.2|tho_nang|.05|.2
nó úp xuống|.6|go_khe|.13|0
đi vào rừng|.1|la_buoc|.07|.3
đốt đuốc đi tìm|.1|xi_xao|.06|0
Ta tên là Phùng|-.6|tram|.12|0
27
làm lễ cấp sắc|.1|chieng|.08|-.2
đặt bát cơm chờ|.1|bat_dua|.08|.2
Lúc nhắm mắt|0|tho|.07|0
nấp sau gốc mận|.1|la|.04|-.4
ăn sạch bát cơm|.2|nhai|.09|0
Chỉ trong nước|.1|nho_giot|.09|0
Ba năm ta hoãn|-.1|tram|.07|0
28
Trống nổi lên|0|trong|.16|-.3
Trống nổi lên|.9|chieng|.13|.3
vai trái vai phải|.3|trong|.10|-.2
vừa đi vừa đọc|.2|chieng|.09|.2
cái rương bật nắp|.3|go|.18|0
cái rương bật nắp|.45|tre_ket|.10|0
Một người bằng gỗ bước|.2|nut|.14|0
mang mặt tôi|.2|tram|.13|0
Mẹ tin nó|.2|tram|.07|0
29
không biết đọc tên|.2|tim|.14|0
không biết đọc tên|1.2|tim|.16|0
Gà ngoài chuồng|.5|ga|.12|.4
chỉ vào nó|.1|tram|.09|0
gõ đũa xuống mâm|.1|go_khe|.09|0
Gõ Gõ Gõ|0|go_khe|.19|0
Tay mẹ khựng|0|chuong|.06|0
rít lên|.1|khuc|.16|0
chồm sang mẹ|.1|nut|.15|0
đứng chắn ở giữa|.1|van_san|.09|0
30
đọc tên âm|.1|chieng|.10|0
rút khỏi ruộng|.1|nho_giot|.06|0
đèn đứng thẳng|.2|chuong|.07|0
ngồi xuống trước nó|.2|van_san|.06|0
Tên này là của|-.2|tram|.09|0
Ta đáng|-.2|gio_rit|.05|0
31
Thầy cả đọc Nốt|.1|chieng|.10|0
Vân gỗ lan lên|.1|nut|.11|0
đang cười|-.2|chuong|.06|0
Thầy khóc|.5|nho_giot|.07|0
đi theo khói hương|0|chuong|.10|0
đi theo khói hương|.5|hu|.04|.3
32
Tôi chạy ra|0|chay|.08|-.3
rụt tay lại|.1|vai|.06|0
Rồi thầy ho|1.0|ho|.17|0
Cái tật thì không|-.2|tram|.08|0
Ba ngọn đèn lại|.2|trong|.10|-.2
Ba ngọn đèn lại|1.0|chieng|.09|.2
Vân gỗ rút đi|.2|chuong|.08|0
ăn cơm chưa|.7|bat_dua|.05|0
33
Sáng ra thầy rửa|0|ga_lang|.06|.4
vỗ bằng cả hai|0|cha_nuoc|.12|0
vỗ bằng cả hai|.5|cha_nuoc|.10|.1
Thầy để nó trong|.2|nho_giot|.08|0
hỏi nhau|0|xi_xao|.06|-.2
nhổ cái đinh|.3|ket|.08|0
nhổ cái đinh|.8|go_khe|.09|0
cho vào bếp|.1|nut|.08|0
không phải ăn trộm|.2|bat_dua|.06|0
34
Tết năm ấy|0|ga_lang|.06|.4
bưng gà|.1|ga|.05|.2
Một người lạ mở cửa|.3|tre_ket|.09|0
gọi đúng ông|-.1|chuong|.06|0
rửa mặt rồi nhìn|.1|cha_nuoc|.07|0
gõ đũa ba cái|.1|go_khe|.11|0
gõ đũa ba cái|.5|go_khe|.11|0
gõ đũa ba cái|.9|go_khe|.11|0
ra sau nhà rửa|.2|cha_nuoc|.07|-.2
khoắng cho nước đục|.2|cha_nuoc|.12|0
lấy khăn che mặt|.1|vai|.08|0
từ lâu rồi kia|1.0|go_khe|.14|0
từ lâu rồi kia|1.3|tram|.12|0
'''
TIENG={}
n=None
for d in T.strip().split('\n'):
    if '|' not in d: n=int(d); TIENG[n]=[]; continue
    c,tre,ten,to,lr=d.split('|'); TIENG[n].append((c,float(tre),ten,float(to),float(lr)))
