"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Mặt nạ không tháo'
# Giọng VieNeu. Người kể giữ nguyên như tập trước; giọng nhân vật người dùng chọn 26/12/2026, đọc chậm
def _v(goc,giong,**k): return vai(goc,ncc='VieNeu',giong=giong,**k)
VAI={'KE':_v('KE','Thiện Minh',cao=1.0,nhip=.82),
     'ME':_v('TRAI','Ngọc Linh',ten='MẸ',cao=.95,nhip=.80),
     'THAY':_v('TRAI','Thiền Tâm Đức',ten='THẦY',cao=.95,nhip=.82),
     'PHU':_v('TRAI','Hải Đăng',ten='PHÚ',cao=1.0,nhip=.82),
     'MAT':_v('TRAI','Hải Đăng',ten='CÁI MẶT',cao=.93,nhip=.76,kg='ap'),
     'BAMAY':_v('TRAI','Đoan Trang',ten='BÀ MẨY',cao=.91,nhip=.78),
     'THAYCA':_v('TRAI','Phạm Tuyên',ten='THẦY CẢ',cao=.92,nhip=.80),
     'LANG':_v('TRAI','Xuân Vĩnh',ten='TRƯỞNG BẢN',cao=.96,nhip=.86,kg='ngoai'),
     'KHONG':_v('TRAI','Phạm Tuyên',ten='NGƯỜI KHÔNG MẶT',cao=.86,nhip=.76,kg='ap'),
     'LIN':_v('TRAI','Quốc Tuấn',ten='LÌN',cao=1.02,nhip=.82)}
NEN_NGAY=()
THANG_NHAC='nui'
DOC={}
HAT_NHAC=131
# ---------- người Dao: khăn đỏ, áo chàm viền đỏ, tua đỏ (dựa theo mô tả trên báo, không gắn với một nhóm Dao cụ thể) ----------
import nhanvat as _nv,ron as _ron
from nhanvat import p as _p,ln as _ln,el as _el
_toc0,_than0,_mat0=_nv.toc,_nv.than,_ron.mat_nguoi
def _toc(c):
    if c['toc_kieu']!='khan_do': return _toc0(c)
    a,b=_toc0(dict(c,toc_kieu='ma'))
    do,dam,sam='#A01F2A','#6E121C','#4E0C14'
    # khăn đỏ vấn nhiều lớp, mặt trên gấp phẳng, rộng hơn đầu
    kh=_p('M-112,-40 C-118,-80 -108,-112 -96,-124 L96,-124 C108,-112 118,-80 112,-40 C70,-78 34,-84 0,-70 C-34,-84 -70,-78 -112,-40Z',do,8)
    kh+=_ln('M-108,-66 C-70,-102 -34,-106 0,-94 C34,-106 70,-102 108,-66',c='#E8DCC0',w=5)+''.join(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{m}" transform="rotate(45 {x} {y})"/>' for x,y,m in((-84,-96,'#E0B23E'),(-56,-108,'#3E8A5A'),(-28,-110,'#E0B23E'),(0,-108,'#E8DCC0'),(28,-110,'#E0B23E'),(56,-108,'#3E8A5A'),(84,-96,'#E0B23E')))
    kh+=_p('M-150,-134 L-128,-196 Q0,-212 128,-196 L150,-134 Q0,-112 -150,-134Z',dam,9)+_p('M-128,-196 Q0,-212 128,-196 L96,-176 Q0,-188 -96,-176Z',do,6)
    kh+=_ln('M-138,-150 Q0,-130 138,-150',c='#E0B23E',w=6)+_ln('M-128,-168 '+' '.join(f'L{x},{-158 if i%2 else -176}' for i,x in enumerate(range(-112,130,16))),c='#E8DCC0',w=4)+_ln('M-60,-176 L-44,-124 M60,-176 L44,-124',c=sam,w=5)
    for sx in(-1,1):   # tua chỉ đỏ buông hai góc khăn
        kh+=''.join(_ln(f'M{sx*(142-i*4)},-134 C{sx*(158-i*3)},-80 {sx*(128-i*5)},-30 {sx*(140-i*6)},{20+((i*7)%5)*11}',c=(do if i%2 else dam),w=4) for i in range(7))+_el(sx*136,-132,10,9,'#E0B23E',4)
    xam=_ln('M-80,-40 q-20,44 -8,96 M-66,-46 q-12,26 -10,56 M82,-38 q18,40 8,90',c='#A8A29A',w=4)
    return a,b+xam+kh
def _than(n,c):
    s=_than0(n,c)
    if c.get('dao'):
        s+=_ln('M-34,-10 L0,46 L34,-10',c='#A8222C',w=17)+''.join(_ln(f'M{x},44 q{x*.2+dx:.0f},18 {x*.3+dx*2:.0f},{34+(dx%3)*5}',c='#C02A34',w=3) for x in(-12,0,12) for dx in(-4,0,4))+_el(0,48,13,8,'#E0B23E',3)+_ln('M-70,108 Q0,126 70,108',c='#A8222C',w=13)
    return s
def _mat(n,*a,**k):
    d=_mat0(n,*a,**k); t=_nv.C[n].get('net_them')
    return d.replace('<g id="net-mat">','<g id="net-mat">'+t) if t else d
_nv.toc=_toc; _nv.than=_ron.than=_than; _ron.mat_nguoi=_mat
_VAN=('<g opacity=".85">'+''.join(f'<path d="{d}" fill="none" stroke="#54321A" stroke-width="{w}" stroke-linecap="round"/>' for d,w in(
    ('M-84,-40 C-50,-62 -20,-30 0,-52 C24,-76 54,-42 86,-58',4),('M-78,-60 C-40,-84 -10,-58 10,-74 C36,-90 60,-66 76,-80',3),
    ('M-86,14 C-66,0 -40,10 -42,30 C-44,48 -72,46 -70,30 C-68,20 -56,20 -56,30',4),('M-92,32 C-84,64 -52,80 -26,70',3),('M-90,-6 C-64,-22 -30,-8 -26,18 C-22,44 -34,58 -14,82',3),
    ('M88,8 C66,-4 42,12 46,30 C50,48 76,44 72,28 C68,18 58,22 60,30',4),('M92,36 C80,66 50,82 26,72',3),('M90,-8 C62,-20 32,-4 28,20 C24,46 40,60 18,84',3),
    ('M-44,-90 C-56,-40 -40,0 -52,40 C-58,70 -48,90 -38,100',3),('M46,-90 C58,-40 42,0 54,40 C60,68 48,88 38,100',3),('M-4,30 C-12,50 2,62 -6,96',2.6),('M-70,-70 C-84,-30 -66,-10 -80,30',2.6),('M72,-68 C86,-28 68,-8 82,32',2.6),
    ('M-16,-84 C-6,-58 -18,-40 -8,-16',3),('M16,-86 C8,-60 20,-38 10,-14',3),('M-46,84 C-20,96 22,96 48,82',3)))+'</g>')
_NAM=dict(ao='#232842',ao2='#7E2028',quan='#15161E',ao_kieu='canh',khan=None,not_ruoi=0)
them_nv('me',goc='ma',ten='Mẹ',toc_kieu='khan_do',dao=1,da='#E6C4A8',ao='#1C1F38',ao2='#8E2430',quan='#14151E',ao_kieu='canh',khan=None,not_ruoi=0,mat_gia=0,may_mau='#4A3A36')
them_nv('phu',goc='thanh',ten='Phú',toc_kieu='dan_ong',da='#B98F68',net_them=_VAN,may_mau='#2A1A10',**_NAM)
# ================= NHÂN VẬT CẢ TẬP =================
def _mat_gan(x,y,r=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#1C100C"/>'
_RUOI_PHU=_mat_gan(22,56,5.5)            # nốt ruồi bên mép trái (bên phải người xem)
_RUOI_THAY=_mat_gan(52,14,5.5)           # nốt ruồi dưới mắt trái
_may_dut=lambda da: f'<path d="M34,-50 l14,24" stroke="{da}" stroke-width="11" fill="none"/><path d="M36,-44 l9,16" stroke="#8A4A3A" stroke-width="3.5" fill="none"/>'
_cam_vuong='<path d="M-72,42 L-56,70 L-24,80 M72,42 L56,70 L24,80" stroke="#7A4A36" stroke-width="5" fill="none" stroke-linecap="round"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#5A463C"/>' for x in range(-36,40,9) for y in(66,73))
def _v_(a): return _VAN.replace('opacity=".85"',f'opacity="{a}"')
_AO_NAM=dict(ao_kieu='canh',khan=None,not_ruoi=0,quan='#15161E')
them_nv('phu_sach',goc='thanh',ten='Phú',toc_kieu='dan_ong',da='#EBC09A',ao='#232842',ao2='#7E2028',net_them=_RUOI_PHU,may_mau='#2A1A10',**_AO_NAM)
them_nv('phu_van1',goc='phu_sach',da='#D3A57E',net_them=_v_(.34))
them_nv('phu_ao',goc='phu',ao='#2B2630',ao2='#15131A')                                   # khoác áo thầy
them_nv('phu_gia',goc='phu_sach',ten='Phú lúc già',toc='#C9C4BA',may_mau='#C9C4BA',mat_gia=1,da='#DDB08C',rau='ria',rau_mau='#C9C4BA')
them_nv('thay',goc='cha',ten='Thầy',toc='#524C4A',da='#D9A77E',ao='#2B2733',ao2='#5E1E26',net_them=_RUOI_THAY,may_mau='#3A302C',rau=None,**_AO_NAM)
them_nv('thay_go',goc='thay',da='#B08660',net_them=_VAN)
them_nv('thay_nua',goc='thay',da='#C49A72',net_them=_v_(.45))
them_nv('thay_that',goc='thay',ten='Thầy Phùng',da='#DCAE86',net_them=_may_dut('#DCAE86')+_cam_vuong,mat_gia=1,may_mau='#2E2420')
them_nv('lin_tre',goc='thanh',ten='Lìn',toc_kieu='thanh',da='#EDC39E',ao='#3A3550',ao2='#8E2430',net_them=_RUOI_THAY,may_mau='#1E1614',**_AO_NAM)
them_nv('phung_tre',goc='thanh',ten='Phùng',toc_kieu='dan_ong',da='#DDAE88',ao='#24383A',ao2='#8E5A24',net_them=_may_dut('#DDAE88'),may_mau='#140E0C',**_AO_NAM)
them_nv('nguoigo',goc='thanh',ten='Người gỗ',toc_kieu='ma',toc='#0E0B0B',da='#8A5A34',ao='#231812',ao2='#4A2E1A',net_them=_VAN+_RUOI_PHU,may_mau='#2A160A',ao_kieu='rach',khan=None,not_ruoi=0,quan='#1A120C',chan_tran=1)
them_nv('nguoigo_lin',goc='nguoigo',net_them=_VAN+_RUOI_THAY)
them_nv('thaycu',goc='onggia',ten='Thầy cũ',ao='#3A3040',ao2='#1E1826',khan=None,doi=None)
them_nv('thayca',goc='onggia',ten='Thầy cả Tẩn',ao='#17131C',ao2='#8E2430',quan='#121016',rau='dai',khan=None,doi=None,ao_kieu='canh')
them_nv('lang',goc='cha',ten='Trưởng bản',ao='#1E2A38',ao2='#6A2A30',da='#C99672',rau='ria',rau_mau='#1E1614',**{k:v for k,v in _AO_NAM.items()})
them_nv('me_tre',goc='ma',ten='Mẹ',toc_kieu='khan_do',dao=1,da='#F0CDB0',ao='#1C1F38',ao2='#8E2430',quan='#14151E',ao_kieu='canh',khan=None,not_ruoi=0)
them_nv('melin',goc='batu',ten='Mẹ Lìn',toc='#B8B2A8',da='#D8A982',ao='#2A2438',ao2='#8E2430',ao_kieu='canh')
them_nv('bamay',goc='batu',ten='Bà Mẩy',da='#C99E7E',ao='#1D2236',ao2='#7E2028',quan='#121218',ao_kieu='canh',cao=.84)
them_nv('co',goc='congai',ten='Cô gái',toc_kieu='toc_dai',da='#F0CBAA',ao='#2A2E4E',ao2='#B0303A')
them_nv('tre1',goc='mot',ten='Trẻ',ao='#3A4268',ao2='#8E2430',quan='#1C1E28',ao_kieu='canh',chan_tran=1)
them_nv('tre2',goc='begai',ten='Trẻ',ao='#5A2A40',ao2='#C0903A',quan='#1C1E28')
them_nv('phu_be',goc='mot',ten='Phú nhỏ',ao='#232842',ao2='#8E2430',quan='#15161E',ao_kieu='canh',chan_tran=1,tan_nhang=0)
them_nv('tro',goc='mot',ten='Trò',toc='#141010',ao='#24383A',ao2='#8E5A24',quan='#15161E',ao_kieu='canh',tan_nhang=0,cao=.82)
them_nv('nam1',goc='cha',toc='#1E1614',ao='#2C3A4A',ao2='#8E2430',da='#D29C74',**_AO_NAM)
them_nv('nam2',goc='thanh',toc_kieu='dan_ong',ao='#3A2E28',ao2='#6A2A20',da='#C88E66',**_AO_NAM)
them_nv('nu1',goc='me_tre',ao='#28304A',da='#E2B490')
them_nv('nu2',goc='ma',toc_kieu='mo_qua',khan_mau='#1E1A28',ao='#3A2438',ao2='#8E5A24',quan='#141218',ao_kieu='canh',khan=None,not_ruoi=0,da='#D8A67E')
them_nv('phu_khong_ruoi',goc='phu_sach',net_them='')
them_nv('phu_van2',goc='phu_sach',da='#BC9068',net_them=_v_(.72))
them_nv('me_dem',goc='ma',ten='Mẹ',toc='#77706C',da='#DDB896',ao='#1C1F38',ao2='#8E2430',quan='#14151E',ao_kieu='canh',khan=None,not_ruoi=0,may_mau='#4A3A36')
them_nv('bamay_tre',goc='me_tre',ten='Mẹ Phùng',toc_kieu='mo_qua',khan_mau='#4A2A3A',dao=0,da='#E2B490')

# vết đứt lông mày phải vẽ SAU nét mặt, kẻo bị nét lông mày che mất
import ron as _ron,ma_so as _ma_so
_net_ron_goc=_ron.net_ron
def _net_ron(n,*a,**k):
    g=_net_ron_goc(n,*a,**k)
    if n in('phung_tre','thay_that'):
        da=_nv.C[n]['da']
        g+=f'<path d="M30,-56 l24,40" stroke="{da}" stroke-width="12" fill="none"/><path d="M34,-49 l15,26" stroke="#8A3A2A" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if n in('nguoigo_cuoi','nguoigo_ran'):   # người gỗ lộ mặt thật: hốc mắt đen, miệng rạn tới mang tai
        g+=_ma_so.cuoi_ran(0,0,1,.5 if n=='nguoigo_cuoi' else 1.0)
    return g
_ron.net_ron=_net_ron

# người gỗ bước ra từ rương: thân và tay bằng gỗ, mặt là mặt người
def _mat_nguoi_tren(da): return f'<path d="{_ron.MAT_MAT}" fill="{da}"/>'
them_nv('nguoi_go_mat',goc='nguoigo',ten='Cái mặt',toc_kieu='dan_ong',net_them=_mat_nguoi_tren('#EBC09A')+_RUOI_PHU,may_mau='#2A1A10')
them_nv('nguoi_go_lin_mat',goc='nguoigo',ten='Lìn',toc_kieu='thanh',net_them=_mat_nguoi_tren('#EDC39E')+_RUOI_THAY,may_mau='#1E1614')
them_nv('nguoigo_cuoi',goc='nguoi_go_mat')
them_nv('nguoigo_ran',goc='nguoi_go_mat')
