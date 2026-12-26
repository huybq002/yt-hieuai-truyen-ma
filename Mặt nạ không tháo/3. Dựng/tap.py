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
