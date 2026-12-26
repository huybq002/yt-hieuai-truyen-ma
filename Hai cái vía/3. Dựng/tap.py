"""Khai báo chung của cả tập (mọi đoạn dùng chung)."""
from vai import vai
from nhanvat import them_nv
TEN='Hai cái vía'
# Giọng VieNeu (người dùng đã chốt), xử lý như tập “Đứa em cõng về”
def _v(goc,giong,**k): return vai(goc,ncc='VieNeu',giong=giong,**k)
VAI={'KE':_v('KE','Thiện Minh',cao=1.0,nhip=.82),
     # hai người vợ CÙNG một giọng (lời kể nói rõ); chỉ khác chỗ đứng: ngoài cửa vọng vào, trong nhà sát tai
     'IN':_v('TRAI','Ngọc Huyền',ten='ÍN',cao=1.0,nhip=.9,kg='phong'),
     'NGOAI':_v('MA','Ngọc Huyền',ten='NGOÀI CỬA',cao=1.0,nhip=.86,kg='xa'),
     'TRONG':_v('MA','Ngọc Huyền',ten='TRONG NHÀ',cao=1.0,nhip=.86,kg='ap'),
     'PAN':_v('TRAI','Hải Đăng',ten='PẢN',cao=1.04,nhip=.93,kg='phong'),
     'PANGIA':_v('TRAI','Thiện Minh',ten='PẢN',cao=1.0,nhip=.84,kg='ngoai'),
     'ME':_v('TRAI','Ngọc Linh',ten='MẸ',cao=.95,nhip=.86),
     'MO':_v('TRAI','Thanh Bình',ten='ÔNG MO CHỰA',cao=.95,nhip=.86),
     'LANG':_v('TRAI','Phạm Tuyên',ten='TRƯỞNG BẢN',cao=1.0,nhip=.92,kg='ngoai'),
     'CHI':_v('TRAI','Trúc Ly',ten='CHỊ HÀNG XÓM',cao=1.0,nhip=.92,kg='ngoai')}
NEN_NGAY=('ban','san2','suoi_lu','bai','rung_tre','hoc','luy_tre','ben_nuoc','nha_ngay','trang_','bac_ngay')
THANG_NHAC='nui'
DOC={}
HAT_NHAC=97
# ---------- hình người Thái: búi tóc trên đỉnh đầu, áo cóm khuy bạc, váy đen, thắt lưng xanh (chưa đối chiếu ảnh thật) ----------
import nhanvat as _nv,ron as _ron,re as _re
from nhanvat import p as _p,ln as _ln,el as _el
_toc0,_than0,_chan0,_mat0=_nv.toc,_nv.than,_nv.chan,_ron.mat_nguoi
def _toc(c):
    if c['toc_kieu']!='tang_cau': return _toc0(c)
    t=c['toc']; bg='#8A8890' if c.get('gia') else '#4A3A44'; l=c.get('lech',0); a,b=_toc0(dict(c,toc_kieu='ma'))
    a=_p('M-100,16 C-124,-70 -76,-132 0,-132 C76,-132 124,-70 100,16 C80,36 -80,36 -100,16Z',t)
    bui=f'<g transform="rotate({l} 0 -100)">'+_p('M-50,-128 C-64,-176 -34,-206 4,-206 C44,-206 66,-172 50,-126 Q0,-108 -50,-128Z',t)+_ln('M-34,-150 Q0,-186 36,-150 M-40,-134 Q2,-160 42,-134',c=bg,w=5)+('' if c.get('khong_tram') else _ln('M-66,-150 L70,-168',c='#1A1416',w=13)+_ln('M-66,-150 L70,-168',c='#D8DCDC',w=6)+_el(74,-168,11,11,'#E8ECEC',4))+'</g>'
    if l: b+=_ln('M-84,-20 q-22,50 -10,104 M88,-16 q20,46 8,92 M-70,-40 q-30,40 -26,86',c=t,w=7)
    return bui+a,b
def _than(n,c):
    s=_than0(n,c)
    if c.get('com'): s+=''.join(_el(0,y,6,5,'#D8DCDC',3) for y in(24,44,64,84,104))+_ln('M-26,-10 Q0,10 26,-10',c=c['ao2'],w=9)+_p('M-73,120 Q0,140 73,120 L75,142 Q0,162 -75,142Z',c.get('that_lung','#3E6A4A'),6)
    return s
def _chan(n,c,dang):
    if c.get('com') and dang=='dung': return ''.join(_el(x,205,20,10,c['da'],6) for x in(-24,24))+_p('M-68,134 L68,134 L62,196 Q0,208 -62,196Z',c['quan'],8)+_ln('M-61,188 Q0,200 61,188',c='#6A2A34',w=7)
    return _chan0(n,c,dang)
def _mat(n,*a,**k):
    d=_mat0(n,*a,**k); c=_nv.C[n]
    if c.get('mat_loa'): d=d.replace('fill="#1B0F0C"/>','fill="#AEB8B8"/>').replace('<circle cx="0" cy="0" r="0"','')
    o=c.get('mo_net')
    if o is not None: d=d.replace('<g id="net-mat">',f'<g id="net-mat" opacity="{o}"'+(' filter="url(#r_mo3)"' if o<.75 else '')+'>')+c.get('net_them','')
    return d
_ron._mat_goc=_mat0; _nv.toc=_toc; _nv.than=_ron.than=_than; _nv.chan=_ron.chan=_chan; _ron.mat_nguoi=_mat
AO=dict(ao='#2B3350',ao2='#171C30',quan='#14151F',ao_kieu='canh',khan=None,not_ruoi=0)
_nu=dict(AO,toc_kieu='tang_cau',com=1,vay=1)
_nam=dict(ao='#2A3448',ao2='#171E2C',quan='#1C202C',ao_kieu='canh',khan=None)
them_nv('in',goc='congai',ten='Ín',**_nu)
them_nv('pan',goc='thanh',ten='Pản',toc_kieu='dan_ong',cao=.98,**_nam)
them_nv('pan2',goc='pan',ten='Pản (mặt tái)',da='#CDB49C')
them_nv('me',goc='batu',ten='Mẹ',mat_loa=1,**dict(_nu,ao='#33304A',that_lung='#4A4A5A',toc_kieu='tang_cau',khong_tram=1)); _nv.C['me'].update(gia=0,mat_gia=1)
them_nv('mo',goc='thay',ten='Ông mo Chựa',ao='#1C2032',ao2='#0E101C',quan='#1C202C',toc='#CFCBC2')
them_nv('lang',goc='cha',ten='Trưởng bản',**dict(_nam,ao='#34405A'))
them_nv('chi',goc='congai',ten='Chị hàng xóm',**dict(_nu,ao='#4A2F44',ao2='#2C1A28',that_lung='#3A7A6A')); _nv.C['chi'].update(da='#EBC8A4')
them_nv('bacu2',goc='batu',ten='Bà cụ bản',**dict(_nu,ao='#3A4440',khong_tram=1))
them_nv('nu3',goc='chi',ten='Đàn bà bản',ao='#2F4650',ao2='#1B2A32',that_lung='#7A3A4A')
them_nv('nam2',goc='cha',ten='Trai bản',**dict(_nam,ao='#4A4434',ao2='#2E2A1E')); them_nv('nam3',goc='pan',ten='Trai bản',ao='#3E4A44',ao2='#28302C')
them_nv('pangia',goc='thay',ten='Pản già',ao='#2A3448',ao2='#171E2C',quan='#1C202C',toc='#D8D4CA',doi=None,rau='ria',rau_mau='#D8D4CA',toc_kieu='dan_ong')
them_nv('ingia',goc='bacu2',ten='Ín già',ao='#2B3350',ao2='#171C30',khong_tram=0); _nv.C['ingia']['khong_tram']=0
# hai người vợ: mặt giống hệt nhau. 'trong' khô, tóc xoã (về sau búi gọn: 'trongb'); 'uot' ướt, búi lệch, mặt mờ dần
them_nv('trong',goc='congai',ten='Người trong nhà',**dict(AO,toc='#15100F',com=1,vay=1))
them_nv('trongb',goc='in',ten='Người trong nhà (búi tóc)')
NV_UOT=dict(ao='#1E2438',ao2='#12162A',quan='#0E0F18')
them_nv('uot',goc='in',ten='Ín (ướt)',da='#DCC6B4',lech=22,**NV_UOT)
them_nv('uot2',goc='uot',ten='Ín mờ',mo_net=.5,da='#CFC2B6')
them_nv('uot0',goc='uot',ten='Ín không mặt',mo_net=0,da='#C4BFB6',net_them='<path d="M8,54 q12,2 20,-6" fill="none" stroke="#7A4A4A" stroke-width="6" stroke-linecap="round" opacity=".55" filter="url(#r_mo3)"/>')
them_nv('in_uot',goc='uot',ten='Ín (ướt)'); them_nv('in_lung',goc='uot',ten='Ín (ướt, quay lưng)',toc_kieu='bui')
them_nv('in_tran',goc='uot',ten='Ín ướt hôm suối',da='#EBCDB2',lech=8)
