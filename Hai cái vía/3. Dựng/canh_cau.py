"""Góc máy theo TỪNG CỤM CHỮ của lời kể: CAU[đoạn] = [(cụm chữ, góc máy), …]. Hình phải cho thấy đúng điều cụm chữ đang nói.
('…+0.8', …) = 0,8 giây sau cụm chữ. TIENG[đoạn] = [(cụm chữ, trễ, tên tiếng, độ to, trái/phải), …]"""
from dao_dien import *
import hinh_tap as H,hinh_ron as R,hinh_via as VI,ron
def VR(bg,ve,**k): k.setdefault('loc',''); return V(bg,ve,**k)
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
LANH2='<filter id="f_lanh2" color-interpolation-filters="sRGB"><feColorMatrix values=".62 .1 0 0 0  0 .78 .06 0 .01  0 .1 .86 0 .05  0 0 0 1 0"/></filter>'
def bui_than(t,x,y,n=12):
    """tàn than bay lên"""
    r=random.Random(9); s=''
    for i in range(n):
        v=((t*.16+r.random())%1); X=x+r.uniform(-120,120)+26*math.sin(t*1.3+i); s+=f'<circle cx="{X:.0f}" cy="{y-360*v:.0f}" r="{3.4*(1-v)+1:.1f}" fill="#FFB05A" opacity="{.9*(1-v):.2f}"/>'
    return s
def ho_lua(t,x,y,rx,ry,o=.34): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#E8742A" opacity="{o*(.85+.3*nhieu(t,4,7)):.3f}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
CAU={}; TIENG={}

# ================= ĐOẠN 1 – HAI NGƯỜI VỢ =================
def _ngoi(t,a,b):       # toàn cảnh: ngồi quay lưng bên bếp, chải tóc
    return VI.bong_vach(t,1240,800,.95,.42)+ho_lua(t,560,900,420,230)+mau('lua',VI.ngoi_chai(t,1080,960,1.42,VI.nhip(t)))+bui_than(t,560,880)
def _toc(t,a,b):        # cận: lược kéo qua tóc, có đầu, vai, lưng
    return ho_lua(t,140,760,560,420,.4)+mau('lua',VI.ngoi_chai(t,980,1500,3.15,VI.nhip(t),bong_=False))+bui_than(t,150,900,8)
def _ngoaicua(t,a,b):   # ngoài cầu thang: Ín đứng quay lưng trước cửa, người ướt
    u=t-a
    m=mau('dem',R.dung_lung('in_lung',962,706,.98,t,om=True)+VI.vay_uot(962,706,.98))
    s=el(962,708,120,13,'#0A1016',0,'opacity=".6"')+f'<g transform="translate({1.6*math.sin(t*39):.1f},0)">{m}</g>'
    s+=''.join(VI.giot(t,962+dx,706-h,712,1.3,ph,.42) for dx,h,ph in((-58,190,.1),(60,200,.7),(-24,40,.4),(30,36,1.0)))
    return s+suong_(t,1000,.16)
def _bongcua(t,a,b):    # trong nhà: cửa liếp đóng, bóng người in lên, đổ dài vào sàn
    return VI.bong_cua(t,960,846,1.16,.86)+VI.bong_san(t,960,850,1.0)+suong_(t,980,.06)
def _chanuot(t,a,b):    # cận bàn chân trần ướt trên bậc thang, nước nhỏ, run
    rn=2.4*math.sin(t*43)
    s='<rect width="1920" height="1080" fill="#0A0D12"/>'+''.join(p(f'M-20,{y} H1940 V{y+h} H-20Z',c,10)+ln(f'M-10,{y+16} H1930',c='#7C6248',w=5)+''.join(ln(f'M{x},{y+38+q} q180,-8 360,4',c='#241810',w=5) for x,q in((90,30),(760,64),(1380,40))) for y,h,c in((560,170,'#4A3828'),(800,300,'#5C4632')))
    s+='<rect x="0" y="730" width="1920" height="74" fill="#07080B"/>'+el(960,842,430,40,'#9CC4D4',0,'opacity=".32"')+el(960,846,330,24,'#D4EEF6',0,'opacity=".22"')
    s+=f'<g transform="translate({rn:.1f},0)">'+H.chan(960,836,1.45,da='#D9BFA8',quan='#12141F')+p('M700,-60 H1220 L1200,392 Q960,440 720,392Z','#12141F',11)+ln('M722,372 Q960,420 1198,372',c='#6A2A34',w=12)+ln('M820,-20 L812,380 M960,-20 V400 M1100,-20 L1112,380',c='#262A3C',w=7)+ln('M812,560 q-8,60 4,120 M1112,540 q10,70 0,130 M842,500 q4,60 -4,110',c='#CFEAF2',w=6,e='opacity=".7"')+'</g>'
    s=f'<g filter="url(#f_dem)">{s}</g>'
    return s+''.join(VI.giot(t,x,y,852,1.5,ph,1.0) for x,y,ph in((770,424,.0),(1150,424,.6),(900,436,1.05),(1010,436,.35)))+suong_(t,1010,.12)
def _then(t,u):         # bàn tay chồng đặt lên then cửa
    v=em(u/.75); return f'<g transform="translate(0,0)">{H.then(0,0,1.5)}</g>'+H.tay(150+240*(1-v),250+250*(1-v),1.35,-14,ao='#3A4250',nam=.18+.34*em((u-.6)/.4))
def _thenrung(t,u):     # vẫn tay ấy, run, không nhấc nổi
    r=3.2*math.sin(t*46); k=8*math.sin(t*2.6); return H.then(0,0,1.5)+H.tay(150+r,250-k*.5,1.35,-14+r*.3,ao='#3A4250',nam=.56)
def _lucngung(t,a,b):   # đang chải thì lược dừng giữa chừng
    v=.18+.4*em((t-a)/.55); return ho_lua(t,140,760,560,420,.4)+mau('lua',VI.ngoi_chai(t if t-a<.5 else a+.5,980,1500,3.15,v,bong_=False))
def _chau(t,a,b):
    ds,s=VI.chau(t,'TRONG'); return '<rect width="1920" height="1080" fill="#0B0807"/>'+f'<defs>{LANH2}{ds}</defs>'+s+VI.toc_ru(t,1560)
def _hai(t,a,b):        # chồng đứng giữa: trái là bóng sau cửa, phải là người ngồi bên bếp
    s=VI.bong_cua(t,360,794,.92,.86)+VI.bong_san(t,360,800,.7,.5)
    s+=VI.bong_vach(t,1420,790,.72,.4)+ho_lua(t,1690,900,300,180)
    s+=mau('lua',VI.ngoi_chai(a+.5,1400,930,.98,.55))
    lc=-6 if t-a<1.0 else 6
    return s+mau('dem',ron.nguoi('pan',905,985,1.42,tt=(20,-14),tp=(-20,14),bieu='so',mo_mieng=0,liec=lc,chop=chop(t,31)))+bui_than(t,1690,880,8)
def _panliec(t,a,b):    # cận chồng: liếc sang cửa rồi liếc sang bếp; hai mép là hai người
    u=(t-a)/(b-a); lc=-8+16*em((u-.4)/.2)
    s=f'<g opacity="{.95-.4*em((u-.4)/.2):.2f}">'+VI.bong_cua(t,250,1010,1.7,.9)+'</g>'+ho_lua(t,1700,760,420,420,.34)+mau('lua',VI.ngoi_chai(a,1640,1300,2.0,.55,bong_=False))
    return s+mau('dem',R.nguoi_can('pan',t,s=2.0,x=930,y=470,rot=1.5*math.sin(t),bieu='so',mo_mieng=0,liec=lc,chop=0))
def _bonglech(t,a,b):   # người ngồi im mà bóng trên vách quay đầu, dài ra
    u=em((t-a)/(b-a)); s=VI.bong_vach(t,1240+30*u,800,1.0,.72,1.0+.24*u)
    return s+ho_lua(t,560,900,420,230)+mau('lua',VI.ngoi_chai(a,1080,960,1.42,.55))+bui_than(t,560,880)
def _buong(t,u):        # tay rời khỏi then, buông xuống
    v=em((u-.45)/.9); return H.then(0,0,1.5)+H.tay(150+60*v,250+330*v,1.35,-14+16*v,ao='#3A4250',nam=.5-.3*v)
def _domthan(t,a,b):
    u=t-a; o=1-.55*em((u-2.4)/1.2); q=1+.12*nhieu(t,5,3)
    s='<radialGradient id="q_than"><stop offset="0" stop-color="#D2541A" stop-opacity=".62"/><stop offset=".3" stop-color="#8A3210" stop-opacity=".36"/><stop offset="1" stop-color="#3A1206" stop-opacity="0"/></radialGradient>'+f'<ellipse cx="960" cy="785" rx="{900*q:.0f}" ry="{430*q:.0f}" fill="url(#q_than)" opacity="{o:.2f}"/><g opacity="{.55*o:.2f}"><g filter="url(#f_lua)">'+p('M560,760 L1360,760 L1470,900 L450,900Z','#2A1C14',9)+p('M640,776 L1280,776 L1350,872 L570,872Z','#4A4038',6)+'</g></g>'
    s+='<g transform="translate(960,790) scale(1.7) translate(-960,-700)">'+p('M905,706 C900,684 930,672 962,676 C1000,674 1022,690 1014,708 C1000,726 922,726 905,706Z','#4A1C10',5)+f'<path d="M924,704 C930,690 990,686 1000,702 C990,714 936,716 924,704Z" fill="#FF7A2C" opacity="{o:.2f}"/><path d="M944,702 q18,-8 36,0 q-18,8 -36,0Z" fill="#FFD48A" opacity="{o:.2f}"/></g>'
    k=em((u-1.25)/.8)
    s+=f'<text x="960" y="480" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="112" font-weight="800" letter-spacing="8" fill="#E8DCC0" stroke="#1A0C08" stroke-width="10" paint-order="stroke" opacity="{k:.2f}">HAI CÁI VÍA</text>'
    return s
CAU[1]=[
 ('Vợ tôi đang ngồi',goc('nhabep',_ngoi,(1.0,960,540),(1.16,1040,640))),
 ('chải tóc bên bếp',goc('nhabep',_toc,(1.02,960,540),(1.1,980,500))),
 ('Và ngoài cầu thang',goc('ngoai',_ngoaicua,(1.05,960,560),(1.22,962,520),amb='dem_kho')),
 ('vợ tôi đang xin vào nhà',goc('cua',_bongcua,(1.0,960,560),(1.12,960,520))),
 ('Mở cho em',goc('toi',_chanuot,(1.0,960,540),(1.1,960,600),amb='dem_kho')),
 ('Tay tôi đặt lên then cửa',VR('cua',_then,x=930,y=520,s=1.0,loc='dem',c0=(1.0,960,540),c1=(1.08,960,560),amb='nha_dem')),
 ('Tay tôi không nhấc nổi',VR('cua',_thenrung,x=930,y=520,s=1.0,loc='dem',c0=(1.12,960,560),c1=(1.2,980,570),amb='nha_dem')),
 ('nổi+0.3',goc('nhabep',_lucngung,(1.06,980,520),(1.12,1000,480))),
 ('Đừng mở',goc('toi',_chau,(1.0,960,540),(1.14,960,520),amb='nha_dem')),
 ('Hai người cùng một giọng',goc('haiben',_hai,(1.0,960,540),(1.06,930,560))),
 ('Cùng gọi tôi',goc('haiben',_panliec,(1.02,960,540),(1.1,940,500))),
 ('Chỉ một người',goc('nhabep',_bonglech,(1.04,1040,560),(1.16,1100,520))),
 ('Đêm ấy tôi đã chọn',VR('cua',_buong,x=930,y=520,s=1.0,loc='dem',c0=(1.06,960,540),c1=(1.0,960,560),amb='nha_dem')),
 ('Và tôi chọn sai',goc('toi',_domthan,(1.0,960,560),(1.06,960,560),amb='nha_dem')),
]
TIENG[1]=[
 ('Vợ tôi đang ngồi',-1.5,'luoc',.10,.1),('chải tóc bên bếp',.25,'luoc',.10,.15),
 ('Và ngoài cầu thang',-.35,'gio_rit',.05,-.2),('vợ tôi đang xin',-.1,'van_san',.07,-.2),
 ('Anh ơi',-.3,'nho_giot',.07,-.1),('Mở cho em',.6,'nho_giot',.08,.15),
 ('Tay tôi đặt',.45,'go',.07,.1),
 ('nhấc nổi',.62,'luoc_ngung',.13,.15),
 ('Đừng mở',-.12,'tram',.10,0),('Đừng mở',1.0,'nho_giot',.05,.3),
 ('Hai người cùng',-.1,'gio_rit',.045,-.5),('Chỉ một người',-.1,'van_san',.05,.5),
 ('Và tôi chọn sai',.95,'tram',.13,0),
]

import importlib
for _m in('canh_2','canh_3','canh_4'):
    try: _k=importlib.import_module(_m)
    except ModuleNotFoundError as e:
        if e.name!=_m: raise
        continue
    CAU.update(_k.CAU); TIENG.update(_k.TIENG)
