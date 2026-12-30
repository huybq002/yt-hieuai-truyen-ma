"""Demo 30 giây; lời trích nguyên văn mở đầu kịch bản đã chốt."""
from canh_cau import CAU,TIENG,moc as at
LOI=[
('KE','Đêm đó, trong nhà tôi có năm người.',.2),
('KE','Nhưng trên vách lại có sáu cái bóng.',.28),
('LANH','Chị Hai. Đừng nhúc nhích.',.28),
('KE','Chị nghe lời tôi, đứng yên như tượng.',.12),
('KE','Cái bóng sau lưng chị vẫn cúi xuống.',.2),
('KE','Rồi nó đưa một bàn tay lên, chụp lấy chiếc khăn tang trên đầu chị.',.18),
('KE','Mấy chục năm qua, tôi vẫn nhớ bàn tay đó.',.26),
('KE','Không phải vì nó dài tới tận sàn.',.18),
('KE','Mà vì chính miệng tôi đã giúp nó mọc ra.',.12)]
MO_DEN=False;TAT_DEN=False;DUOI=.2
AMB_THEM={'tang_nhe':dict(de=-17,gio=-20,lua=-17)}
def canh(M):return [(at(M,k),g,a,n) for k,g,a,n in CAU]
def tieng(M):return [(ten,max(0,at(M,k)+delta),vol,pan) for k,delta,ten,vol,pan in TIENG]
def ma(M):return []
def chu_man(M):return [(9.5,13.4,['Truyện hư cấu, sáng tác để giải trí.','Không dành cho trẻ em.'],140)]
