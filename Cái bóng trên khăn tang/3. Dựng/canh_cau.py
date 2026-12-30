"""Góc máy theo từng cụm chữ, học cấu trúc tập Người gõ cửa xin ngải.
Không lấy nội dung hay nhân vật tập mẫu. Tay bóng liền một khối; không lộ mặt ma.
"""
import math,random
import canh,ron,ma_so
from dien import em,kep,giu,nhieu,tho,chop,am,mua
from nhanvat import p,ln,el,C as NV
from canh import rect,rg,denbao
def mt(i,v):return f'<filter id="{i}" color-interpolation-filters="sRGB" x="-30%" y="-30%" width="160%" height="160%"><feColorMatrix values="{v} 0 0 0 1 0"/></filter>'
F=ron.DEFS+mt('f_lua','.94 0 0 0 .035  0 .78 0 0 .025  0 0 .66 0 .015 ')+mt('f_bong','0 0 0 0 .027  0 0 0 0 .021  0 0 0 0 .035 ')+rg('halo_moi',940,765,860,[(0,'#E6A453',.27),(.44,'#B86C3D',.10),(1,'#100B17',0)])+rg('lamp_close',940,500,650,[(0,'#E8A65A',.36),(1,'#ECB478',0)])+rg('v_moi',960,540,1100,[(0,'#0A0B16',0),(.66,'#0A0B16',0),(1,'#0A0B16',.55)])
def G(svg,t):return f'<g transform="{t}">{svg}</g>'
def light(svg):return f'<g filter="url(#f_lua)">{svg}</g>'
def cast(svg,o=.78):return f'<g opacity="{o}" filter="url(#f_bong)">{svg}</g>'
def goc(than,c0=(1.0,960,540),c1=(1.10,960,540),bg='gian_tang',amb=None):
    def f(t,a,b):
        u=em((t-a)/max(.01,b-a)); cam=tuple(x+(y-x)*u for x,y in zip(c0,c1))
        return bg,giu(*cam),F,than(t,a,b),{'tren':rect(0,0,1920,1080,'url(#v_moi)')}
    f.bg=bg;f.amb=amb;return f
def lamp(t,x=945,y=875,s=1.0):
    f=1+.13*nhieu(t,4.3,1)
    a=denbao(0,0,1,False)
    a+=f'<path d="M-7,-55 Q-24,-75 {4*nhieu(t,6):.1f},{-105*f:.1f} Q16,-85 8,-55Z" fill="#F4AB4F"/><path d="M-3,-55 Q-9,-71 2,-89 Q8,-70 4,-55Z" fill="#FFF4CC"/>'
    a+=ln('M22,-111 L10,-98 l7,12 -12,15',c='#D4C4A0',w=2.2)
    return G(a,f'translate({x},{y}) scale({s})')
def mot_nguoi(n,x,y,z,t,still=False):
    return light(ron.nguoi(n,x,y+(0 if still else 1.6*tho(t,int(x)%7)),z,bieu='so',tang=True,liec=-5 if n=='hanh' else 5,nghieng=-2 if still else 1.2*nhieu(t,.6,int(x)%7),chop=chop(t,int(x)%15+5),mo_mieng=0))
def head(n,x,y,s,t,speak=False,old=False):
    c=NV[n]; k=s/3.4
    # neck connected to shoulders; cloth folds and front seam; full torso extends past frame.
    b=p('M-104,176 L104,176 L126,275 Q0,325 -126,275Z',c['da'],8)
    b+=p('M-660,360 C-520,250 -270,238 -117,242 Q0,325 117,242 C260,238 520,250 660,360 L790,1200 H-790Z',c['ao'],10)
    b+=ln('M-119,245 Q0,335 119,245 M0,320 V1200',c=c['ao2'],w=15)
    b+=ln('M-430,340 Q-375,470 -408,650 M430,340 Q375,470 408,650',c=c['ao2'],w=12)
    b+=''.join(el(0,380+i*105,9,10,'#C9BEA5',3) for i in range(5))
    # correct proportions: neck/shoulders scaled along the face, no separate head floating.
    b=G(b,f'translate({x},{y}) scale({k})')
    h=ron.mat_nguoi(n,bieu='so',mo_mieng=min(.75,1.6*am('LANH',t)) if speak else .02,liec=5 if n.startswith('lanh') else -6,tang=not old,chop=chop(t,17 if n=='hanh' else 6))
    return light(b+G(h,f'translate({x},{y+2*tho(t):.1f}) scale({s},{s*1.06:.3f}) rotate({1.1*nhieu(t,.4,2):.1f})'))
def soft_hand(x,y,z,t,curl=0):
    # Rounded palm with five smoothly joined fingers; longer supernatural fingers, purple nail tips.
    u=em(curl); fingers=[(-26,-10,-80,-43),(-13,-23,-103,-72),(6,-25,-102,-97),(22,-16,-76,-111),(29,3,-31,-77)]
    parts=[]
    for i,(a,b,c,d) in enumerate(fingers):
        xx=c+u*(12+i*2);yy=d+u*(16+i*3)
        parts.append(f'<path d="M{a},{b} Q{(a+xx)*.59:.1f},{(b+yy)*.52-12:.1f} {xx:.1f},{yy:.1f}" stroke="#14131B" stroke-width="{20-i*.9}" stroke-linecap="round" fill="none"/><ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="5.4" ry="7.5" fill="#3B2B43" opacity=".8"/>')
    return G(''.join(parts)+p('M-35,-14 Q-16,-39 14,-31 Q42,-19 39,12 Q36,42 12,47 Q-17,46 -36,20Z','#14131B',4)+ln('M18,35 Q36,16 22,-6',c='#504756',w=3,e='opacity=".6"'),f'translate({x},{y}) scale({z})')
def arm(t,sx,sy,hx,hy,z=1,curl=0):
    d=f'M{sx},{sy} C{sx-110*z},{sy+25*z} {hx+145*z},{hy+85*z} {hx},{hy+20*z}'
    return f'<path d="{d}" stroke="#14131B" stroke-width="{52*z}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="#514C60" stroke-width="{5*z}" fill="none" opacity=".38" stroke-linecap="round"/>'+soft_hand(hx,hy,z,t,curl)
def ghost(t,x,y,s,bend=0,stretch=False):
    g=ma_so.khong_mat(t,x,y,s,tay="buong",seed=13,go=False,nghieng=-12-19*bend)
    if stretch:
        # Replace exactly the stock screen-left arm with the continuous stretched arm.
        original=ron._khuc(-92,-420,-132,-292,20,13)+ron._khuc(-132,-292,-118,-166,13,10)+ron.ban_tay(-118,-166,92,1.0)
        if original not in g: raise RuntimeError("Stock ghost arm changed; inspect engine")
        g=g.replace(original,"",1)
    return cast(g,.93)
def entity(t,x=1310,y=822,s=1.06,bend=0,reach=0,floor=False,stretch=False):
    # Faceless ghost from current engine; hair/head tilted so it reads as a shadow, not a bowling pin.
    # Stay a shadow on the wall, no face or graphic violence.
    z=ghost(t,x,y,s,bend,stretch or bool(reach or floor))
    if reach or floor:
        hx=x-260*reach;hy=y-440*s+120*bend
        if floor:hx=x-185;hy=y-8
        z+=arm(t,x-92*s,y-420*s,hx,hy,1.0,.5 if reach>.6 else 0)
    return z
PPL=[('mabay',260,882,1.18),('duoc',520,888,1.34),('lanh',790,902,1.18),('hanh',1130,890,1.29),('thanh4',1540,889,1.25)]
def shadows(t):
    q=''
    for i,(n,x,y,z) in enumerate(PPL):
        q+=cast(ron.nguoi(n,x-22,807,z*1.26,bieu='so',tang=True,nghieng=-3),.64)
    return q
def whole(t,a,b):
    s=shadows(t)+entity(t,1360,820,1.0,bend=0)
    s+=''.join(el(x,y+1,61,13,'#15151D',0,'opacity=".54"')+mot_nguoi(n,x,y,z,t,n=='hanh') for n,x,y,z in PPL)
    s+=p('M856,882 H1032 L1085,915 H824Z','#4E392D',5)+rect(861,915,18,80,'#342C29')+rect(1031,915,18,80,'#342C29')
    return s+rect(0,0,1920,1080,'url(#halo_moi)')+lamp(t)+mua(t,.07,26)
def wall(t,a,b):return shadows(t)+entity(t,1365,820,1.03,bend=em((t-12.5)/3.1))+lamp(t)+rect(0,0,1920,1080,'url(#halo_moi)')
def close_hanh(t,a,b):
    u=em((t-15.6)/4.0); q=entity(t,1530,874,1.20,bend=.8,stretch=True)
    q+=head('hanh',775,425,3.0,t)
    hx=1410-390*u;hy=280+35*u
    q+=arm(t,1420,370,hx,hy,1.0,u)
    # Visible knot and crossed stitch — later evidence. No separate limb floating in frame.
    q+=G(p('M-4,-13 Q35,10 75,61 L55,83 Q17,39 -18,23Z','#D4CDBB',4)+ln('M7,5 l34,46 M38,15 l-28,29',c='#978D7C',w=3),f'translate(1010,322) rotate({4*math.sin(t*2.1):.2f})')
    return q
def hook(t,a,b):
    # cold open: a hand creeping over headband, before count reveals what's wrong.
    q=head('hanh',760,440,3.12,t)+entity(t,1530,910,1.20,bend=.4,stretch=True)
    q+=arm(t,1420,406,1140-70*em((t-a)/max(.3,b-a)),310,1.05,.24)
    return q
def whisper(t,a,b):return head('lanh',830,440,3.18,t,True)+cast(ron.nguoi('hanh',1590,1080,2.6,bieu='so',tang=True),.30)
def cloth_macro(t,a,b):
    u=em((t-a)/max(.4,b-a))
    # close scarf stays on the head, nose and neck still visible, arm reaches down from right.
    q=head('hanh',700,660,4.2,t)+entity(t,1575,1010,1.3,bend=1,stretch=True)
    q+=arm(t,1455,464,1040-65*u,318+7*u,1.35,u)
    q+=ln('M875,356 l38,26 M914,356 l-39,28',c='#A99A87',w=5)
    return q
def remembrance(t,a,b):
    # older Tư Lành as a person in her own memory, not a cropped floating head.
    return rect(0,0,1920,1080,'#11212C','opacity=".38"')+head('lanh_gia',950,435,3.08,t,False,True)
def floorhand(t,a,b):
    s=ghost(t,1350,817,1.1,.5,True)
    s+=arm(t,1249,355,1040-65*em((t-a)/(b-a)),799,1.05,1)
    return s+lamp(t,580,870,.66)
def end(t,a,b):
    s=head('lanh',870,430,3.1,t)+entity(t,1440,865,1.05,bend=1,reach=.9)
    # last line guilt: the shadow beside the narrator is growing; pull to darkness after word.
    fade=.77*em((t-29.15)/.85)
    return s+rect(0,0,1920,1080,'#070C15',f'opacity="{fade:.3f}"')
# Keys match existing approved opening; + offset on word start, not arbitrary equal-duration shots.
CAU=[
 ('@0',goc(hook,(1.10,1000,520),(1.22,995,505)),'mua_dem','im'),
 ('@1.55',goc(whole,(1,960,540),(1.06,960,540)),'tang_nhe','im'),
 ('Nhưng trên vách',goc(wall,(1.02,960,490),(1.16,1090,475)),'tang_nhe','mo'),
 ('Chị Hai.',goc(whisper,(1.01,960,540),(1.09,960,510)),'tang_nhe','im'),
 ('Chị nghe lời',goc(whole,(1.05,960,540),(1.17,1090,540)),'tang_nhe','mo'),
 ('Cái bóng sau',goc(wall,(1.10,1065,490),(1.19,1160,470)),'tang_nhe','tram'),
 ('Rồi nó đưa',goc(close_hanh,(1.0,960,540),(1.10,960,540)),'tang_nhe','cang'),
 ('bàn tay#16',goc(close_hanh,(1.20,1130,455),(1.28,1100,440)),'tang_nhe','cang'),
 ('khăn tang#17',goc(cloth_macro,(1.05,960,490),(1.17,1000,450)),'tang_nhe','im'),
 ('Mấy chục năm',goc(remembrance,(1,960,540),(1.08,960,520)),'tang_nhe','tram'),
 ('Không phải vì',goc(floorhand,(1.03,960,540),(1.15,1090,600)),'tang_nhe','cang'),
 ('Mà vì chính',goc(end,(1,960,540),(1.10,960,520)),'tang_nhe','tram'),
]
# Effect cues are keyed to the same words as shot changes, with small lead/lag.
TIENG=[
 ('@0',0,'cloth_cc0',.09,.65),('@0',.12,'tram',.105,0),('@0',.1,'rain_cc0',.034,0),
 ('Nhưng trên vách',.25,'creak_cc0',.085,.5),('Chị Hai.',-.15,'cloth_cc0',.055,.25),
 ('Cái bóng sau',.35,'creak_cc0',.065,.6),('Rồi nó đưa',.12,'whoosh',.06,.5),
 ('bàn tay#16',.22,'cloth_cc0',.065,.6),('khăn tang#17',.03,'cloth_cc0',.115,.2),
 ('khăn tang#17',.35,'tram',.10,.1),('Mấy chục năm',.2,'tho',.035,-.25),
 ('Không phải vì',.1,'creak_cc0',.055,.2),('Mà vì chính',.35,'tram',.07,0)]
def moc(M,k):
    if k.startswith('@'):return float(k[1:])
    if '#' in k:
        word,after=k.split('#'); return M.chu(word.split()[-1],float(after))
    return M.cau(k)
