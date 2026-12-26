"""Đoạn 12–22."""
from chung import *
import canh_2 as Q
CAU={}; TIENG={}
# ================= 12 – ĐÊM THỨ NHẤT =================
def _hainam(t,a,b,kp=None,ki=None,xp=640,xi=1280,**kw):
    return mau('dem',D.nam_tren(t,[('pan',xp,dict(bieu='so',chop=0,**(kp or {}))),('trong',xi,dict(bieu='nham',**(ki or {})))],**kw))
def _hiennuoc(t,a,b,mx=8):   # bậc thang nữ ướt dần từ dưới lên, không thấy người
    u=(t-a)/max(.1,b-a)*9; s=''
    for i in range(9):
        k=8-i; o=em(u-k)
        if o>.02:
            y=D.bac_y(i); s+=el(960,y+20,190+i*14,16+i,'#9CC8D8',0,f'opacity="{.4*o:.2f}"')+D.dau_chan(900 if i%2 else 1020,y+14,.8+.06*i,.8*o,-1 if i%2 else 1)
            if k==int(u): s+=el(960,y+22,300,20,'#000',0,f'opacity="{.4*(1-abs(u-k-.5)):.2f}"')
    return s+suong_(t,980,.3)
def _haichan_cua(t,a,b):   # khe dưới cửa liếp: hai bàn chân trần
    r=1.8*math.sin(t*43); s='<rect width="1920" height="1080" fill="#0B0C10"/>'+p('M300,-20 H1620 V690 H300Z','#2E2118',14)+''.join(ln(f'M{360+i*110},-20 V690',c='#1A110B',w=8) for i in range(12))
    s+='<rect x="300" y="696" width="1320" height="190" fill="#4A6A7C"/>'+f'<g transform="translate({r:.1f},0)">'+''.join(p(f'M{x-46},690 L{x-40},800 C{x-70},840 {x-72},872 {x-40},880 L{x+40},880 C{x+72},872 {x+70},840 {x+40},800 L{x+46},690Z','#CDBBAC',9)+''.join(el(x-38+q*19,872,10,12,'#CDBBAC',5) for q in range(5)) for x in(880,1040))+'</g>'
    s+=p('M-20,886 H1940 V1100 H-20Z','#3A2A1E',10)+el(960,910,300,20,'#9CC8D8',0,'opacity=".45"')+''.join(VI.giot(t,x,700,892,1.4,ph,.9) for x,ph in((820,0),(960,.6),(1110,1.0)))
    return mau('dem',s)
def _panquay(t,a,b): u=em(u_(t,a,b)*1.3); return Q_mat2(t,'pan','so',-8+16*u)
def Q_mat2(t,n,bieu,liec,x=960,rot=0,ls='dem'):   # cận mặt nằm nhìn từ trên (có gối, vai, chăn)
    return mau(ls,D.nam_tren(t,[(n,x,dict(bieu=bieu,liec=liec,chop=0))],s=3.0,y=430))
def _vonam(t,a,b,vai=None,bieu='sung'): return mau('dem',D.nam_tren(t,[('trong',960,dict(bieu=bieu,chop=0,mo_mieng=_mieng(vai,t) if vai else .1))],s=3.0,y=430))
def _taygo(t,a,b,roi=False):
    u=t-a; v=em((u-.9)/1.0) if roi else 0; s=''
    s+='<g filter="url(#r_mo3)">'+H.tay_da_mat(960,560,1.25,0,.35 if roi else .1).replace('#8A8C86','#A8D4E2')+'</g>'
    s+=f'<g opacity="{.8*(1-v):.2f}" filter="url(#r_mo3)">'+H.tay(960+(10*math.sin(t*20) if not roi else 90*v),660+80*v,1.3,2,da='#1A2026',ao='#10141A',nam=.1)+'</g>'
    return s+''.join(ln(f'M{x},{y} q4,60 -2,{h+20*math.sin(t+x)}',c='#A8D4E2',w=6,e='opacity=".6"') for x,y,h in((910,620,170),(960,640,240),(1010,630,190)))
def _xuongthang(t,a,b): return VI.bong_cua(t,960,846+240*u_(t,a,b),1.16*(1-.2*u_(t,a,b)),.86*(1-u_(t,a,b)))+suong_(t,960,.2)
def _dauchan(t,a,b):
    s=''
    for i in range(9):
        y=D.bac_y(i); s+=D.dau_chan(850 if i%2 else 910,y+12,.85+.06*i,.85,-1 if i%2 else 1)+g(1050 if i%2 else 1110,y+22,1,180,D.dau_chan(0,0,.85+.06*i,.7,1 if i%2 else -1))
    return s
def _motdau(t,a,b): return p('M-20,420 H1940 V760 H-20Z','#8A6A46',12)+ln('M0,450 H1920',c='#B08C60',w=9)+el(960,590,330,60,'#6A8A94',0,'opacity=".5"')+g(960,600,1,90,D.dau_chan(0,0,3.6,.95))
CAU[12]=[
 ('Đêm ấy tôi nằm',goc('san_tre',_hainam,(1.0,960,540),(1.06,960,520))),
 ('nghe nước nhỏ',goc('nhabep',lambda t,a,b:Q._aobep(t,a,b,'dem'),(1.05,1160,560),(1.2,1240,640))),
 ('Rồi có người lên',goc('ngoai',lambda t,a,b:_hiennuocxa(t,a,b),(1.1,960,700),(1.3,960,760),amb='dem_kho')),
 ('Cầu thang bên đàn bà',goc('bac_nu',lambda t,a,b:_hiennuoc(t,a,b+2.5),(1.0,960,560),(1.05,960,540))),
 ('Tôi đếm theo',C('pan','so','san_tre',s=2.7,y=500,liec=-7)),
 ('Bảy',goc('bac_nu',lambda t,a,b:_hiennuoc(t,a-4.5*(b-a)/2.5,b),(1.2,960,420),(1.35,960,330))),
 ('Anh ơi',goc('toi',_haichan_cua,(1.0,960,560),(1.18,960,680),amb='nha_dem')),
 ('Tôi lạnh toát',goc('san_tre',_panquay,(1.0,960,540),(1.08,960,520))),
 ('Vợ tôi đang nằm',goc('san_tre',lambda t,a,b:_hainam(t,a,b,kp=dict(liec=8)),(1.1,1000,520),(1.3,1160,500))),
 ('Tôi quay sang',goc('san_tre',lambda t,a,b:_hainam(t,a,b,kp=dict(liec=8)),(1.4,1200,500),(1.6,1260,490))),
 ('Mắt mở to',goc('san_tre',_vonam,(1.05,960,520),(1.2,960,480))),
 ('Đừng thưa',goc('san_tre',lambda t,a,b:_vonam(t,a,b,'TRONG'),(1.2,960,480),(1.35,960,470))),
 ('Tôi không thưa',goc('san_tre',lambda t,a,b:Q_mat2(t,'pan','nham',0),(1.05,960,540),(1.12,960,520))),
 ('Bước chân ấy đứng',goc('cua',_taygo,(1.05,960,560),(1.15,960,580))),
 ('rồi đi xuống',goc('cua',_xuongthang,(1.0,960,540),(1.05,960,560))),
 ('Sáng ra',goc('bac_ngay',_dauchan,(1.0,960,560),(1.08,960,540))),
 ('Nhỏ',goc('bac_ngay',_motdau,(1.0,960,580),(1.12,960,600))),
 ('Tôi thấy quen',C('pan','buon','bac_ngay',s=2.7,y=500,liec=-4)),
]
def _hiennuocxa(t,a,b):
    u=u_(t,a,b); return ''.join(el(960,1060-i*62,70-i*3,9,'#9CC8D8',0,f'opacity="{.6*em(u*7-i):.2f}"') for i in range(6))+suong_(t,1000,.2)
TIENG[12]=[('nghe nước nhỏ',0,'nho_giot',.12,.2),('nghe nước nhỏ',1.0,'nho_giot',.10,.2)]+[('Rồi có người lên',.0,'buoc_uot',.10,-.4),('Cầu thang bên đàn bà',.0,'buoc_uot',.12,-.3),('Bảy',-.1,'buoc_uot',.14,-.2)]+[('Tôi lạnh toát',-.1,'tram',.12,0),('Mắt mở to',-.1,'tim',.12,0),('Bước chân ấy',.1,'go_khe',.12,-.2),('rồi đi xuống',0,'buoc_uot',.08,-.4),('Sáng ra',-.3,'ga_lang',.06,.4)]
# ================= 13 – NGƯỜI HỌC LÀM VỢ =================
def _tuottoc(t,a,b,lan=2):   # quấn lên lại tuột xuống
    ky=(b-a)/lan; u=((t-a)%ky)/ky; v=em(u/.55) if u<.55 else 1-em((u-.62)/.14)
    m=vai_ao('trong',960,560,2.6)+f'<g transform="translate(960,560) scale(2.6)">{ron.mat_nguoi("trong",bieu="thuong",chop=0,liec=0)}</g>'
    top=330-40*v; m+=p(f'M{860},{top+40:.0f} C{800-20*v:.0f},{top-80*v:.0f} {900},{top-150*v:.0f} 960,{top-150*v:.0f} C1020,{top-150*v:.0f} {1120+20*v:.0f},{top-80*v:.0f} 1060,{top+40:.0f} Q960,{top+80:.0f} 860,{top+40:.0f}Z',NV['trong']['toc'],9)
    if v<.9: m+=''.join(ln(f'M{960+q*(70+i*22)},{top+10:.0f} C{960+q*(210+i*20)},{top+60:.0f} {960+q*(226+i*16)},{top+260:.0f} {960+q*(196+i*20)},{top+120+(420+i*36)*(1-v):.0f}',c=NV['trong']['toc'],w=26) for i in range(4) for q in(-1,1))
    for sx in(-1,1): m+=H.tay(960+sx*(190+70*(1-v)),top+60+90*(1-v),.95,-sx*24,da='#EBC8AA',ao='#2B3350',nam=.5,flip=sx>0)
    return mau('ngay',m)
def _nhintrom(t,a,b):   # nửa mặt sau khe liếp, tay làm theo
    m=vai_ao('trong',700,560,2.7)+f'<g transform="translate(700,560) scale(2.7)">{ron.mat_nguoi("trong",bieu="sung",liec=8,chop=0)}</g>'
    for sx in(-1,1): m+=_ong(f'M{700+sx*320},980 Q{700+sx*460},640 {700+sx*(150+16*math.sin(t*2.2)):.0f},{300+20*math.cos(t*2.2):.0f}','#2B3350',74)+el(700+sx*(150+16*math.sin(t*2.2)),296+20*math.cos(t*2.2),42,38,'#EBC8AA',8)
    s=mau('dem',m)+''.join(p(f'M{x},-20 h34 v1130 h-34Z','#2A1C12',7) for x in range(1130,1940,92))
    return s
def _chiham(t,a,b):  # chị hàng xóm búi tóc, nhìn qua khe liếp
    k=2.2; s=mau('ngay',ron.nguoi('chi',960,1000,1.75,tt=(172+6*math.sin(t*k),-46),tp=(-172-6*math.sin(t*k),46),bieu='cuoi',chop=chop(t,9)))
    return s+''.join(p(f'M{x},-20 h46 v1130 h-46Z','#1A110B',9) for x in range(-60,1990,190))
def _anlam(t,a,b,kieu):
    f=lambda q:max(0,math.sin(max(0,q)*2.1)); v1,v2=f(t-a),f(t-a-.5)
    if kieu=='bat':
        s=mau('ngay',ron.nguoi('pan',700,960,1.5,dang='quy',tt=(20,-60-40*v1),tp=(-20,60+40*v1),bieu='so',liec=7)+ron.nguoi('trong',1220,960,1.48,dang='quy',tt=(20,-60-40*v2),tp=(-20,60+40*v2),bieu='sung',liec=-7,chop=0))
        for x,v in((700,v1),(1220,v2)): s+=mau('ngay',H.bat(x,800-140*v,.72,1))
        return s+mau('ngay',D.mam(960,980,.8))
    s=mau('ngay',ron.nguoi('pan',700,960,1.5,dang='quy',tt=(20,-60),tp=(-20-140*v1,60-10*v1),bieu='so',liec=7)+ron.nguoi('trong',1220,960,1.48,dang='quy',tt=(20,-60),tp=(-20-140*v2,60-10*v2),bieu='sung',liec=-7,chop=0))
    return s+mau('ngay',D.mam(960,980,.8))
def _chamhon(t,a,b): return Q._choplech(t,a,b,'ngay',m0=.3,m1=.75)
def _bamang(t,u,can=0): return D.bat_nuoc(t,-40,140,1.5,.0)+mau('',''.join(g(-40+i*52-104,64-(i%2)*24,.62,20*i-40,p('M-40,60 L0,-90 L40,60Z','#E6E4B0',7)) for i in range(5)))+H.tay(250,110,1.1,-62,da='#D2AC90',ao='#33304A',nam=.35,flip=True)
def _nhaimang(t,a,b):
    n=abs(math.sin(t*7)); m=vai_ao('trong',960,470,3.1)+f'<g transform="translate(960,470) scale(3.1)">{ron.mat_nguoi("trong",bieu="sung",mo_mieng=.2+.6*n,chop=0)}</g>'
    m+=g(1000,820,1.15,-34+3*n,mang(0,210,1.5).replace('stroke-width="8"','stroke-width="9"'))+H.tay(1180,980,1.3,-40,da='#EBC8AA',ao='#2B3350',nam=.65,flip=True)
    m+=''.join(f'<path d="M0,0 l26,-8 l-6,16Z" fill="#8A6A42" stroke="#14100E" stroke-width="3" transform="translate({900+i*34+30*math.sin(t*3+i):.0f},{640+((t*260+i*90)%420):.0f}) rotate({t*160+i*60:.0f})"/>' for i in range(6))
    return mau('am',m)
def _bongtuong(t,a,b,dem=4,cui=0.0,k=1.0,nhin=True):
    """vách bếp: bóng Pản, mẹ, vợ và cái bóng thứ hai"""
    s=ho_(t,960,900,700,340,.3)
    if dem>=1: s+=D.bong_ma(t,640,790,1.0,'nam',.6)
    if dem>=2: s+=D.bong_ma(t,1560,790,.95,'bui',.58)
    if dem>=3: s+=D.bong_ma(t,1130,790,.98,'bui',.6)
    if dem>=4: s+=f'<g transform="rotate({-26*cui:.1f} 1130 790)">'+D.bong_ma(t,1100,790,1.05,'xoa',.72,0,1.2+.75*k)+'</g>'
    m=ron.nguoi('pan',640,1000,1.15,dang='quy',bieu='so',liec=6,fy=-6)+ron.nguoi('trong',1120,1000,1.1,dang='quy',bieu='sung',chop=0)+ron.nguoi('me',1560,1000,1.1,dang='quy',bieu='thuong')
    return s+mau('am',m)
CAU[13]=[
 ('Hôm sau Ín dậy sớm',T('ban',c0=(1.0,900,560),c1=(1.1,880,620),amb='ngay_kho')),
 ('Cô ấy ngồi búi tóc',goc('nha_ngay',lambda t,a,b:_tuottoc(t,a,b,1),(1.0,960,540),(1.06,960,520))),
 ('Quấn lên lại tuột',goc('nha_ngay',lambda t,a,b:_tuottoc(t,a,b,2),(1.1,960,520),(1.15,960,500))),
 ('Cả buổi sáng',C('trong','thuong','nha_ngay',s=2.9,y=500)),
 ('Rồi tôi thấy cô ấy',goc('nha_ngay',_nhintrom,(1.0,960,540),(1.1,860,520))),
 ('chị hàng xóm',goc('san2',_chiham,(1.05,960,560),(1.12,960,520))),
 ('tay làm theo',goc('nha_ngay',_nhintrom,(1.15,760,500),(1.3,720,480))),
 ('Bữa cơm tôi nâng',goc('nha_ngay',lambda t,a,b:_anlam(t,a,b,'bat'),(1.05,960,640),(1.12,960,640))),
 ('Tôi gãi tai',goc('nha_ngay',lambda t,a,b:_anlam(t,a,b,'tai'),(1.12,960,640),(1.2,960,630))),
 ('Chỉ chậm hơn tôi',goc('nha_ngay',_chamhon,(1.1,960,500),(1.2,960,480))),
 ('Mẹ luộc măng',VR('nha_ngay',_bamang,x=1000,y=600,loc='ngay')),
 ('Cô ấy không ăn',C('trong','sung','nha_ngay',s=2.8,y=500,liec=6)),
 ('Cô ấy nhặt cây măng',VR('bep_am',lambda t,u:g(0,-60*em(u/1.2),1,0,D.mang_tay(0,0,1.6)+H.tay(150,240,1.3,-46,da='#EBC8AA',ao='#2B3350',nam=.65,flip=True)),x=960,y=560,loc='am')),
 ('nhai cả bẹ',goc('bep_am',_nhaimang,(1.05,960,560),(1.2,980,620))),
 ('Tối đến tôi nhìn',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,0),(1.0,960,560),(1.05,960,520),amb='nha_dem')),
 ('Tôi có một cái bóng',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,1),(1.4,700,640),(1.5,680,620),amb='nha_dem')),
 ('Mẹ có một cái bóng',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,2),(1.4,1500,640),(1.5,1530,620),amb='nha_dem')),
 ('Vợ tôi có hai',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,4,0,.15+.85*em((t-a)/1.2)),(1.25,1120,600),(1.05,1080,520),amb='nha_dem')),
 ('Cái bóng thứ hai',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,4),(1.5,1110,480),(1.5,1090,240),amb='nha_dem')),
 ('Nó đang cúi xuống',goc('bep_am',lambda t,a,b:_bongtuong(t,a,b,4,em(u_(t,a,b)*1.2)),(1.1,900,520),(1.3,780,480),amb='nha_dem')),
]
TIENG[13]=[('Quấn lên lại',0,'vai',.04,0),('chị hàng xóm',0,'cuoi',.03,.5),('Cô ấy nhặt',.1,'xeo',.05,0),('nhai cả bẹ',-.15,'nhai',.15,0),('nhai cả bẹ',.4,'khuc',.09,.1),('Vợ tôi có hai',-.1,'tram',.15,0),('Nó đang cúi',0,'van_san',.10,.2)]
# ================= 14 – BẾN NƯỚC =================
def _hangnuoc(t,a,b,xa=False):
    s=''; u=u_(t,a,b)
    for i,n in enumerate(('nu3','bacu2','chi','bacu2','trongb')):
        x=1500-i*250+150*u; y=960+i%2*10-abs(math.sin(t*5+i))*6; s+=ron.nguoi(n,x,y,1.05,tt=(26,-90),tp=(-20,10),bieu='cuoi' if n!='trongb' else 'thuong',chop=0 if n=='trongb' else chop(t,i+3))+g(x-46,y-250,.62,-12,H.ong_nuoc())
    return mau('som',s)
def _lenrinh(t,a,b): return mau('som',ron.nguoi('pan',960,1100,1.8,bieu='so',liec=7))+R.bui(t,.3)
def _chovay(t,a,b): return mau('som',D.cho(t,1060,880,1.9,0,vay=True,quay=True))+Q.lung_(t,'pan',500,1040,1.35,.7,'som')
def _choep(t,a,b): u=em((t-a)/.5); return mau('som',D.cho(t if u<1 else 0,1060,880,1.9,u))+mau('som',ron.nguoi('trongb',460,1040,1.4,bieu='sung',liec=8,chop=0))
def _chocan(t,a,b): return mau('som',g(-1500+4*math.sin(t*30),-1310,3.0,0,D.cho(0,800,800,1.0,1.0,quay=True).replace('',''),))
def _cuimuc(t,a,b,bong=True):  # năm người cúi xuống mặt nước, mặt soi trong nước
    s=''; ds=('nu3','nam_','chi','trongb','bacu2'); ds=('nu3','bacu2','chi','trongb','bacu2')
    for i,n in enumerate(ds):
        x=360+i*300; bi='thuong' if n!='trongb' else 'sung'
        s+=mau('som',ron.nguoi(n,x,770,.95,dang='quy',tt=(20,-20),tp=(-20,20),bieu=bi,fy=12,chop=0 if n=='trongb' else chop(t,i)))
        if bong: s+=f'<g opacity=".62" transform="translate({x+5*math.sin(t*2+i):.1f},{866}) scale(.62,-.56)" filter="url(#r_mo3)">'+mau('som',f'<g transform="scale(1,-1)">'+vai_ao(n,0,0,1.0)+ron.mat_nguoi(n,bieu=bi)+'</g>')+'</g>'
    return s
NUOC_='<filter id="nuoc3" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".008 .04" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="22"/></filter>'
def _matnuoc(ds,bieu='sung'):   # cận mặt nước; ds = [(giây, nhân vật)], khuôn mặt đổi theo
    def f(t,a,b):
        u=t-a; n=[q for q in ds if q[0]<=u][-1]; k=1-em((u-n[0])/.35); s='<rect width="1920" height="1080" fill="#29484E"/>'+NUOC_
        s+=f'<g filter="url(#nuoc3)" opacity="{1-.55*k:.2f}"><g filter="url(#f_lanh2)" transform="translate(0,{12*k*math.sin(t*40):.1f})">'+LANH2+vai_ao(n[1],960,500,2.8)+f'<g transform="translate(960,500) scale(2.8)">{ron.mat_nguoi(n[1],bieu=bieu if n[1]!="bacu2" else "thuong",chop=0)}</g></g></g>'
        s+=''.join(f'<ellipse cx="960" cy="560" rx="{r}" ry="{r*.5:.0f}" fill="none" stroke="#CFE8EC" stroke-width="5" opacity="{.5*(1-(r-100)/1000):.2f}"/>' for r in[100+((t*160+q*330)%1000) for q in range(3)])
        return s+''.join(ln(f'M{(i*331)%1800},{(i*173)%1080} h{120+i%4*60}',c='#A8CCD2',w=5,e='opacity=".3"') for i in range(16))
    return f
BO=p('M-20,850 Q500,800 960,836 T1940,820 V1100 H-20Z','#3E4A34',10)+''.join(ln(f'M{(i*131)%1920},{880+(i*47)%180} q5,-18 14,-24',c='#5E7048',w=5) for i in range(70))
def _haichi(t,a,b,ai): 
    return BO+mau('som',ron.nguoi('chi',760,1010,1.6,bieu='cuoi',liec=7,mo_mieng=_mieng('CHI',t),tt=(30,-60))+ron.nguoi('trongb',1190,1010,1.55,bieu='cuoi' if ai=='IN' else 'sung',liec=-7,chop=0,mo_mieng=_mieng('TRONG',t) if ai=='IN' else .1))
def _cuoio(t,a,b): return BO+mau('som',''.join(ron.nguoi(n,x,y,1.3,bieu='cuoi' if n!='trongb' else 'thuong',mo_mieng=.5+.5*math.sin(t*10+x) if n!='trongb' else None,nghieng=6*math.sin(t*6+x) if n!='trongb' else 0,chop=0) for n,x,y in(('nu3',380,980),('chi',700,990),('trongb',1010,1010),('bacu2',1320,990),('nu3',1600,980))))
CAU[14]=[
 ('Sáng sau',goc('ban',_hangnuoc,(1.0,960,560),(1.1,980,620))),
 ('Tôi lén đi theo',goc('rung_tre',_lenrinh,(1.05,960,600),(1.15,960,560))),
 ('Con chó đầu bản',goc('ban',_chovay,(1.05,960,680),(1.12,980,700))),
 ('Thấy vợ tôi',goc('ban',_choep,(1.05,900,680),(1.15,940,700))),
 ('Chó sủa người lạ',goc('ban',lambda t,a,b:mau('som',D.cho(t,960,980,3.4,1.0,quay=True)),(1.0,960,640),(1.12,1000,740))),
 ('Con chó ấy không biết',goc('ban',lambda t,a,b:mau('som',D.cho(t,900,980,3.4,1.0,quay=True)),(1.12,1000,740),(1.25,1060,770))),
 ('Năm người cúi',goc('ben_nuoc',lambda t,a,b:_cuimuc(t,a,b),(1.0,960,560),(1.06,960,620))),
 ('Mặt nước có năm',goc('ben_nuoc',lambda t,a,b:_cuimuc(t,a,b),(1.4,900,820),(1.4,1000,840))),
 ('Tôi nhìn khuôn mặt thứ năm',goc('toi',_matnuoc([(0,'trongb')]),(1.05,960,540),(1.12,960,520),amb='ngay_nuoc')),
 ('Đó là mặt chị',goc('toi',_matnuoc([(0,'trongb'),(.3,'chi')]),(1.1,960,520),(1.2,960,500),amb='ngay_nuoc')),
 ('Chớp mắt một cái',goc('toi',_matnuoc([(0,'chi'),(.7,'bacu2')]),(1.1,960,520),(1.2,960,500),amb='ngay_nuoc')),
 ('Vợ tôi đang thử',goc('toi',_matnuoc([(0,'nu3'),(.55,'chi'),(1.05,'bacu2'),(1.5,'nu3'),(1.95,'chi')]),(1.05,960,530),(1.2,960,500),amb='ngay_nuoc')),
 ('Như người ta ướm áo',goc('ben_nuoc',lambda t,a,b:_cuimuc(t,a,b),(1.7,1200,680),(1.9,1260,660))),
 ('Rồi dừng lại',goc('toi',_matnuoc([(0,'chi'),(.35,'trongb')],'cuoi'),(1.1,960,520),(1.3,960,490),amb='ngay_nuoc')),
 ('Ín hôm nay',goc('ben_nuoc',lambda t,a,b:_haichi(t,a,b,'CHI'),(1.1,900,600),(1.2,840,560))),
 ('Ín hôm nay',goc('ben_nuoc',lambda t,a,b:_haichi(t,a,b,'IN'),(1.25,1130,560),(1.5,1180,500))),
 ('Mọi người cười ồ',goc('ben_nuoc',_cuoio,(1.05,960,600),(1.12,980,620))),
 ('Không phải đùa',C('pan','so','rung_tre',s=2.7,y=500,liec=6,run=1.2,sau=lambda t,a,b:R.bui(t,.75))),
 ('Cô ấy vừa lấy',C('trongb','cuoi','ben_nuoc',s=2.8,y=500,c0=(1.05,960,540),c1=(1.25,960,500))),
]
TIENG[14]=[('Sáng sau',0,'cuoi',.05,.2),('Con chó đầu bản',.2,'cho',.07,.2),('Năm người cúi',0,'cha_nuoc',.10,0),('Đó là mặt chị',.2,'tram',.12,0),('Chớp mắt',.6,'whoosh',.05,0),('Vợ tôi đang thử',.4,'nho_giot',.08,0),('Mọi người cười',-.1,'cuoi',.13,0),('Không phải đùa',-.1,'tram',.10,0)]
# ================= 15 – CÁI SẸO Ở CẰM =================
def _mevay(t,a,b): return ho_(t,560,870,440,320)+mau('am',ron.nguoi('me',760,970,1.45,dang='quy',tp=(-110+10*math.sin(t*5),-10),bieu='thuong',liec=5)+ron.nguoi('trongb',1240-60*u_(t,a,b),990,1.4,bieu='thuong',chop=0,liec=-6))
def _somat(vung,seo=0.0,bieu='thuong',liec=0,vai=None,yb=0,cuoi=False):
    """cận mặt nó, mười ngón tay nhăn đặt lên. vung(u)-> độ cao tay (-1 trán .. 1 cằm)"""
    def f(t,a,b):
        u=u_(t,a,b); q=vung(u) if callable(vung) else vung; y=470+q*215; rong=250-90*kep(q,0,1)*1.0
        m=vai_ao('trongb',960,470,3.0)+f'<g transform="translate(960,470) scale(3.0)">{ron.mat_nguoi("trongb",bieu=bieu,liec=liec(u) if callable(liec) else liec,mo_mieng=_mieng(vai,t) if vai else None,chop=0)}</g>'
        o=seo(t-a) if callable(seo) else seo
        if o>0: m+=ln('M992,664 q22,14 46,6',c='#9A5A4A',w=13,e=f'opacity="{o:.2f}"')+ln('M996,662 q22,12 40,6',c='#F0D0BC',w=5,e=f'opacity="{o:.2f}"')
        for sx in(-1,1): m+=H.tay(960+sx*(rong+150),y+130,.92,-sx*58,da='#D2AC90',ao='#33304A',nam=.12+.05*math.sin(t*3),flip=sx>0)
        return mau('am',m)
    return f
def _taygiau(t,u):
    v=em((u-1.1)/1.0); r=6*math.sin(t*38); return H.tay(r,-250+240*v,1.2,184,da='#D2AC90',ao='#33304A',nam=.4)+p('M-700,60 Q-200,0 0,40 Q260,0 700,70 V700 H-700Z','#33304A',11)+ln('M-690,96 Q0,60 690,104',c='#171C30',w=12)
def _ghetai(t,a,b): return mau('am',ron.nguoi('pan',1080,1050,1.7,bieu='so',liec=-7,nghieng=4)+ron.nguoi('me',820,1050,1.65,bieu='so',nghieng=16,mo_mieng=_mieng('ME',t),tp=(-120,-50),liec=6))
def _gotay(t,a,b): u=em(u_(t,a,b)); return mau('ngay',ron.nguoi('me',640,1000,1.5,bieu='buon',tp=(-70*(1-u)-14,8))+ron.nguoi('pan2',1000+360*u,1010,1.55,bieu='so',tt=(70*(1-u)+14,-8),liec=8))
CAU[15]=[
 ('Trưa hôm ấy',goc('bep_am',_mevay,(1.05,980,620),(1.15,960,620))),
 ('để mẹ sờ mặt',C('me','thuong','bep_am',s=2.7,y=500)),
 ('Mẹ sờ từ trán',goc('bep_am',_somat(-.62),(1.05,960,500),(1.1,960,480))),
 ('Xuống mắt',goc('bep_am',_somat(lambda u:-.5+.5*em(u*2)),(1.1,960,500),(1.15,960,500))),
 ('Mẹ gật gù',C('me','cuoi','bep_am',s=2.7,y=500,rot=4)),
 ('Tới cằm',goc('bep_am',_somat(lambda u:.2+.6*em(u*1.5)),(1.15,960,560),(1.4,970,640))),
 ('Cái sẹo ở cằm',C('me','thuong','bep_am',vai='ME',s=2.7,y=500)),
 ('Hồi mới về',goc('bep_am',_somat(.8),(1.5,970,680),(1.8,980,700))),
 ('Cô ấy không trả lời',goc('bep_am',_somat(.8,bieu='sung'),(1.1,960,520),(1.2,960,480))),
 ('Cô ấy đưa mắt',goc('bep_am',_somat(.8,bieu='sung',liec=lambda u:9*em((u-.1)*4)),(1.25,960,460),(1.4,960,440))),
 ('Và ngay dưới',goc('bep_am',_somat(.8,seo=lambda u:em((u-1.0)/2.0)),(1.6,980,690),(2.1,1000,705))),
 ('Đây mà mẹ',goc('bep_am',_somat(.8,seo=1,bieu='cuoi',vai='TRONG'),(1.1,960,540),(1.2,960,540))),
 ('Mẹ cười',C('me','cuoi','bep_am',s=2.7,y=500)),
 ('rồi giấu bàn tay',VR('bep_am',_taygiau,x=960,y=560,loc='am')),
 ('Con Ín làm gì',goc('bep_am',_ghetai,(1.15,960,560),(1.35,950,500))),
 ('Tôi bảo mẹ già',goc('nha_ngay',_gotay,(1.05,960,600),(1.12,1000,600))),
 ('Tôi nói thế',C('pan2','so','cua',s=2.9,y=500,liec=-6)),
]
TIENG[15]=[('Tới cằm',.5,'tram',.10,0),('Và ngay dưới',.6,'xeo',.07,0),('Và ngay dưới',0,'tim',.13,0),('rồi giấu',.2,'vai',.07,0),('Con Ín làm gì',-.1,'tram',.12,0)]
# ================= 16 – RÀO GAI =================
def _gai(t,x0,x1,y0,y1,n=22,seed=3,mo=0.0):
    """cành gai tre khô đan chéo"""
    r=random.Random(seed); s=''
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); l=r.uniform(200,420); a=r.choice((-1,1))*r.uniform(12,40)+(180 if r.random()<.5 else 0)
        o=1 if i/n>=mo else 0
        if not o: continue
        m=ln(f'M{-l/2:.0f},0 Q0,{r.uniform(-30,30):.0f} {l/2:.0f},0',c='#14100A',w=20)+ln(f'M{-l/2:.0f},0 Q0,0 {l/2:.0f},0',c='#6E5A34',w=11)
        for k in range(7): q=-l/2+l*(k+.5)/7; sg=(-1)**k; m+=p(f'M{q-7:.0f},0 L{q+16:.0f},{sg*46} L{q+8:.0f},0Z','#A08850',4)
        s+=g(x,y,1,a+.6*math.sin(t*1.3+i),m)
    return s
def _raothang(t,a,b): return _gai(t,640,1280,180,960,int(6+22*u_(t,a,b)))
def _panrao(t,a,b): return _gai(t,1400,1600,600,880,12)+Q.lung_(t,'pan',1330,1010,1.15,0,'ngay')+mau('ngay',g(1420,700,1,20+8*math.sin(t*4),''))
def _chatgai(t,u):
    k=abs(math.sin(t*3.2)); return _gai(t,-300,500,-160,260,12,9)+H.tay(-230,300-60*k,1.15,40-26*k,da='#E2B48E',ao='#2A3448',nam=.7)+g(-120,120-120*k,1,-30+40*k,p('M-20,-20 L240,-60 Q300,-40 280,10 L-20,24Z','#9AA4A6',9)+p('M-150,-14 h140 v32 h-140Z','#5A3A22',8))
def _metay(t,u): v=em(u/1.0); k=em((u-1.2)/.25); return H.tay(-420+300*v-260*k,120,1.2,84,da='#D2AC90',ao='#33304A',nam=.1+.4*k)+_gai(t,60,620,-260,360,16,5)
def _mecua(t,a,b): return VI.bong_cua(t,960,846,0,.0)+mau('dem',ron.nguoi('me',960,1010,1.6,dang='quy',bieu='gian',tp=(-84,-20),mo_mieng=_mieng('ME',t),liec=6))+_gai(t,1220,1700,420,900,14,7)
def _gaisuong(t,a,b,gan=0,o=1.0):
    u=u_(t,a,b); x=960; y=880; s=f'<g opacity="{o:.2f}">'+mau('dem',ron.nguoi('uot',x+2*math.sin(t*31),y,1.15+gan,bieu='buon',tt=(6,-40),tp=(-6,40),mo_mieng=_mieng('NGOAI',t),chop=chop(t,12)))+'</g>'
    return s+suong_(t,880,.5)+_gai(t,440,1480,560,1060,26,11)+suong_(t+7,1000,.4)
def _changai(t,a,b):
    r=2.2*math.sin(t*41); s=''.join(bchan(x+r,900,1.5,'#CDBBAC',True) for x in(860,1060))+p('M700,-20 H1220 L1200,420 L1160,392 L1120,436 L1070,400 L1010,440 L950,404 L880,440 L820,398 L770,430 L720,400Z','#12141F',11)
    s=p('M-20,900 H1940 V1100 H-20Z','#4A3826',10)+el(960,918,360,26,'#9CC8D8',0,'opacity=".4"')+s
    return mau('dem',s)+_gai(t,200,1720,760,1040,24,13)+''.join(VI.giot(t,x,430,912,1.5,ph,1.0) for x,ph in((800,0),(960,.6),(1130,1.0)))
def _depbo(t,u): return ''.join(g(x,y,1.3,r,el(0,14,150,42,'#000',0,'opacity=".4"')+p('M-150,0 C-150,-52 -60,-60 0,-44 C70,-60 150,-46 150,2 C150,50 60,50 0,38 C-60,54 -150,46 -150,0Z','#A08850',9)+ln('M-30,-44 Q30,-4 90,-46 M-30,40 Q30,0 90,44',c='#5A3A22',w=14)) for x,y,r in((-170,40,-14),(210,110,22)))+ron._la_kho(200,14,3)*0
def _bittai(t,a,b,quat=False):
    x=960; m=vai_ao('pan2',x,500,2.9)+f'<g transform="translate({x+3*math.sin(t*40):.1f},500) scale(2.9)">{ron.mat_nguoi("pan2",bieu="khoc" if not quat else "gian",mo_mieng=_mieng("PAN",t) if quat else .1,chop=0)}</g>'
    if not quat:
        for sx in(-1,1): m+=H.tay(x+sx*400,720,1.2,-sx*36,da='#CDB49C',ao='#2A3448',nam=.08,flip=sx>0)
    return mau('dem',m)
def _lui(t,a,b): u=em(u_(t,a,b)); return f'<g opacity="{1-.8*u:.2f}" filter="url(#r_mo3)">'+mau('dem',ron.nguoi('uot',960,880-90*u,1.15-.4*u,bieu='buon',tt=(6,-40),tp=(-6,40)))+'</g>'+suong_(t,860,.6)+suong_(t+5,700,.3+.5*u)+_gai(t,440,1480,560,1060,26,11)
def _chopdeu(t,a,b): return Q._choplech(t,a,b,'lua','trongb',m0=1.5,m1=1.5).replace('zzz','')
def _saulung(t,a,b): return ho_(t,560,880,460,320)+mau('lua',ron.nguoi('trongb',1240,960,1.35,dang='quy',bieu='cuoi',liec=-7,chop=0))+mau('dem',R.dung_lung('pan',560,1120,1.9,t)) if False else ho_(t,560,880,460,320)+mau('lua',ron.nguoi('trongb',1260,950,1.3,dang='quy',bieu='cuoi',liec=-7,chop=0))+mau('dem',ron.nguoi('pan2',700,1120,1.95,bieu='so',liec=7))
CAU[16]=[
 ('Tôi sợ',C('pan2','so','cua',s=2.9,y=500,liec=-7,run=1.5)),
 ('Nhưng tôi lại sợ nhầm',T('nhabep',[N_('trongb',1180,960,1.4,dang='quy',bieu='thuong')],truoc=lambda t,a,b:D.bong_ma(t,1200,790,1.0,'bui',.5)+D.bong_ma(t,1170,790,1.05,'xoa',.5,0,1.7),c0=(1.1,1100,600),c1=(1.2,1160,560))),
 ('Tôi tin cái thứ',goc('nhabep',lambda t,a,b:VI.bong_cua(t,960,846,1.16,.0)+Q._mequay(t,a,b).replace('zz','') if False else mau('lua',ron.nguoi('trongb',960,1000,1.6,bieu='thuong',chop=0))+suong_(t,700,.5*u_(t,a,b)),(1.1,960,600),(1.2,960,560))),
 ('Tôi chặt gai tre',VR('luy_tre',_chatgai,x=940,y=560,loc='som')),
 ('rào kín cầu thang',goc('bac_ngay',_raothang,(1.0,960,560),(1.06,960,560))),
 ('Mày rào ai',goc('cua',_mecua,(1.15,1000,640),(1.3,1000,600))),
 ('Rào ma chứ',C('pan2','gian','cua',vai='PAN',s=2.8,y=500)),
 ('Đêm thứ hai',T('san2_dem',c0=(1.2,1400,700),c1=(1.4,1460,740),sau=lambda t,a,b:_gai(t,1420,1570,610,890,12)+suong_(t,860-260*u_(t,a,b),.7)+suong_(t+9,960-200*u_(t,a,b),.6))),
 ('Tôi nghe gai gãy',goc('bac_nu',lambda t,a,b:_gai(t,560,1360,260,1000,26,11)+suong_(t,900,.4),(1.2,960,640),(1.35,960,660),rungm=.4)),
 ('Gai đấy anh',goc('bac_nu',_gaisuong,(1.05,960,560),(1.2,960,520))),
 ('Em không có dép',goc('toi',_changai,(1.0,960,560),(1.15,960,680),amb='dem_kho')),
 ('Tôi nhớ đôi dép',VR('rung_tre_dem',_depbo,x=940,y=700,loc='dem')),
 ('Tôi gạt ý nghĩ',goc('nhabep',_bittai,(1.05,960,540),(1.12,960,520))),
 ('Tôi quát',C('pan2','gian','cua',s=2.8,y=500)),
 ('Đi đi',goc('cua',lambda t,a,b:_bittai(t,a,b,True),(1.15,960,520),(1.35,960,500),rungm=.1)),
 ('Bên ngoài im',goc('bac_nu',lambda t,a,b:_gaisuong(t,a,b),(1.1,960,520),(1.3,960,470),amb='im')),
 ('Im rất lâu',C('uot','buon','bac_nu',s=2.7,y=500,loc='dem',sau=lambda t,a,b:''.join(VI.giot(t,x,y,y+320,1.7,ph,1.1) for x,y,ph in((800,640,0),(1110,650,.8))),amb='im')),
 ('Vâng',goc('bac_nu',_lui,(1.1,960,560),(1.0,960,560),amb='im')),
 ('Sau lưng tôi',goc('nhabep',_saulung,(1.05,960,620),(1.2,1060,600))),
 ('hai mắt chớp cùng',goc('nhabep',lambda t,a,b:Q._choplech(t,a,b,'lua','trongb',.45,.45),(1.1,960,500),(1.25,960,480))),
]
TIENG[16]=[('Tôi chặt gai',0,'chat',.12,0),('rào kín',.2,'nut',.06,.2),('Đêm thứ hai',0,'gio_rit',.06,0),('Tôi nghe gai gãy',.3,'nut',.13,-.3),('Tôi nghe gai gãy',.75,'nut',.10,-.2),('Em không có dép',0,'nho_giot',.09,0),('Vâng',.5,'buoc_uot',.07,-.4),('hai mắt chớp',0,'tram',.13,0)]
# ================= 17 – DƯỚI SÀN =================
def _panngu(t,a,b): return _hainam(t,a,b,ki=dict(chop=0))
def _xuyensan(t,a,b):   # máy trôi qua sàn xuống gầm: mặt cắt ngang
    v=em(u_(t,a,b)*1.2); return ''
def _gamnhin(t,a,b,ai=True,ngua=0.0):
    s=''
    if ai: s+=mau('dem',ron.nguoi('uot',960,980,1.75,bieu='buon',fy=-14-6*ngua,tt=(8,-30),tp=(-8,30),mo_mieng=_mieng('NGOAI',t),chop=chop(t,5)))+''.join(VI.giot(t,x,y,990,1.5,ph,1.0) for x,y,ph in((860,720,0),(1060,760,.7)))
    return s+suong_(t,960,.35)
def _changam(t,a,b):
    x=300+660*em(u_(t,a,b)*1.25); m=''
    for k in(0,1): q=t*5.2+k*3.14; go=max(0,math.sin(q))*(1 if u_(t,a,b)<.8 else 0); m+=bchan(x+k*150-60+30*math.cos(q),930-50*go,1.25,'#CDBBAC',True)
    return mau('dem',m+p(f'M{x-160:.0f},-20 H{x+190:.0f} L{x+176:.0f},620 Q{x+14:.0f},650 {x-150:.0f},620Z','#12141F',11)+ln(f'M{x-148:.0f},596 Q{x+14:.0f},626 {x+174:.0f},596',c='#6A2A34',w=12))+el(x,950,240,18,'#9CC8D8',0,'opacity=".25"')
def _khesan(t,a,b,vai=None):   # qua khe sàn: tóc ướt, vầng trán
    m='<rect width="1920" height="1080" fill="#050608"/>'+mau('dem',vai_ao('uot',960,640,3.2)+f'<g transform="translate(960,620) scale(3.2)">{ron.mat_nguoi("uot",bieu="buon",fy=-8,mo_mieng=_mieng(vai,t) if vai else 0,chop=chop(t,4))}</g>')
    x=-60; r=random.Random(3)
    while x<1980: w=r.randint(200,240); m+=p(f'M{x},-20 h{w} v1130 h-{w}Z',r.choice(('#2E2418','#352A1C','#2A2116')),9)+ln(f'M{x+w*.3:.0f},-20 v1130',c='#4E3E28',w=7)+''.join(ln(f'M{x+3},{y} q{w/2:.0f},14 {w-6},0',c='#120C07',w=9) for y in(r.randint(80,300),r.randint(700,980))); x+=w+92
    return m
def _namnghieng(t,a,b,gang=True,bam=0.0,taykhac=0.0,tayanh=0.0,duoi=True):
    """mặt cắt ngang: trên sàn anh nằm ngửa, dưới sàn cô đứng"""
    s='<rect width="1920" height="1080" fill="#0A0C12"/>'+f'<ellipse cx="1500" cy="260" rx="700" ry="400" fill="#5A2A12" opacity=".35" filter="url(#r_mo30)"/>'
    s+=mau('dem',g(960,430,1.7,0,p('M-420,40 C-420,-20 -380,-40 -330,-40 L-330,60 L-410,60Z','#5A4A3A',7))+f'<g transform="translate(420,380) rotate(-90) scale(1.35)">{ron.mat_nguoi("pan",bieu="so",liec=4,chop=0)}</g>'+p('M540,300 C700,250 1000,270 1300,330 L1900,360 V500 H560 C530,440 520,360 540,300Z','#2A3448',10)+p('M1000,300 C1200,270 1500,310 1940,330 V500 H1000Z','#3A2A34',10))
    s+=mau('dem',''.join(p(f'M{x},{500-(26*bam if i==4 else 0):.0f} h176 v56 h-176Z','#54422A',8)+el(x+176,528-(26*bam if i==4 else 0),13,28,'#2A2014',5) for i,x in enumerate(range(-40,1960,200))))
    if duoi:
        s+=mau('dem',ron.nguoi('uot',900,1360,1.9,bieu='buon',fy=-16,tp=(-178,0),tt=(8,-20),chop=0))
    return s+suong_(t,1020,.3)
def _ngonduoi(t,u,ds=(.5,1.15)): # từ dưới: đầu ngón tay ấn thanh tre
    k=xung(u,ds,.14); m=''.join(p(f'M{x},{-190-(70*k if i==3 else 0):.0f} h270 v120 h-270Z','#54422A',9)+ln(f'M{x+14},{-160-(70*k if i==3 else 0):.0f} h240',c='#7A6240',w=8) for i,x in enumerate((-980,-700,-420,-140,140,420,700)))
    m+=g(0,300-70*k,1,0,H.tay(0,60,1.35,0,da='#CDBBAC',ao='#1E2438',nam=.62)+_ong('M-10,-60 L-6,-250','#CDBBAC',38)+el(-6,-262,14,16,'#EADCD0',4))
    return m+''.join(VI.giot(t,x,80,460,1.4,ph,1.1) for x,ph in((-60,0),(70,.7)))
def _tayngan(t,u): r=5*math.sin(t*36); return p('M-1000,170 H1000 V320 H-1000Z','#54422A',10)+ln('M-980,196 H980',c='#7A6240',w=9)+H.tay(-40+r,-330+60*em(u/1.2),1.15,176+r*.3,da='#E2B48E',ao='#2A3448',nam=.3)
def _tayno(t,a,b):   # nhìn từ trên: tay nó vươn qua ngực anh
    v=em(u_(t,a,b)*1.1); x=1280-900*v; return _hainam(t,a,b,kp=dict(liec=-4),ki=dict())+mau('dem',_ong(f'M1160,760 Q{(1160+x)/2:.0f},{690} {x+80:.0f},800','#2B3350',74)+H.tay(x+90,800,.8,-82,da='#EBC8AA',ao='#2B3350',nam=.15))
def _nobam(t,u): k=xung(u,(.55,1.35),.2); return p(f'M-1000,{170+22*k:.0f} H1000 V{320+22*k:.0f} H-1000Z','#54422A',10)+ln(f'M-980,{196+22*k:.0f} H980',c='#7A6240',w=9)+H.tay(20,-250+36*k,1.2,178,da='#EBC8AA',ao='#2B3350',nam=.5)+g(16,-250+36*k,1,0,_ong('M0,120 L4,390','#EBC8AA',36)+el(4,402,13,15,'#F6E0CA',4))
def _nocuoi(t,a,b,vai=None): return mau('dem',D.nam_tren(t,[('trong',960,dict(bieu='cuoi',liec=-8,chop=0,mo_mieng=_mieng(vai,t) if vai else .15))],s=3.0,y=430))
def _ghetaipan(t,a,b): 
    return mau('dem',D.nam_tren(t,[('pan',760,dict(bieu='so',liec=0,chop=0)),('trong',1230,dict(bieu='cuoi',liec=-9,chop=0,mo_mieng=_mieng('TRONG',t)),f'<g transform="rotate(-24)">{ron.mat_nguoi("trong",bieu="cuoi",liec=-9,chop=0,mo_mieng=_mieng("TRONG",t))}</g>')],s=2.2,y=440))
CAU[17]=[
 ('Tôi nằm xuống',goc('san_tre',_panngu,(1.0,960,540),(1.1,760,500))),
 ('Nhà sàn thì',goc('toi',lambda t,a,b:_namnghieng(t,a,b,duoi=False),(1.0,960,420),(1.0,960,660),amb='nha_dem')),
 ('Rồi tôi nghe',goc('gam',_changam,(1.05,900,640),(1.1,960,660))),
 ('Bước chân dừng',goc('gam',lambda t,a,b:_gamnhin(t,a,b),(1.0,960,600),(1.12,960,520))),
 ('Anh ơi',goc('toi',lambda t,a,b:_khesan(t,a,b,'NGOAI'),(1.0,960,540),(1.15,960,500),amb='nha_dem')),
 ('Em đứng dưới này',goc('toi',lambda t,a,b:_khesan(t,a,b,'NGOAI'),(1.3,960,480),(1.45,960,470),amb='nha_dem')),
 ('Hơi bếp nó ấm',goc('gam',lambda t,a,b:ho_(t,960,140,700,330,.22)+_gamnhin(t,a,b),(1.3,960,460),(1.5,960,420))),
 ('Thanh tre dưới lưng',goc('toi',lambda t,a,b:_namnghieng(t,a,b,bam=xung(t-a,(.7,))),(1.0,960,560),(1.1,900,560),amb='nha_dem')),
 ('Một cái',VR('gam',_ngonduoi,y=560,loc='dem',amb='nha_dem')),
 ('Bấm hai cái',C('pan2','khoc','san_tre',s=2.8,y=500,loc='dem')),
 ('Tay tôi đưa ra',VR('nhabep',_tayngan,y=560,loc='dem',amb='nha_dem')),
 ('Tôi suýt nữa',VR('nhabep',_tayngan,y=560,loc='dem',c0=(1.2,940,640),c1=(1.4,930,680),amb='nha_dem')),
 ('Có một bàn tay khác',goc('san_tre',_tayno,(1.0,960,560),(1.1,880,620))),
 ('Bàn tay của người nằm',goc('san_tre',_nocuoi,(1.05,960,520),(1.15,960,490))),
 ('Nó bấm xuống',VR('nhabep',_nobam,y=560,loc='dem',amb='nha_dem')),
 ('Đúng như tôi',goc('san_tre',_nocuoi,(1.25,960,480),(1.4,960,470))),
 ('Không phải tay anh',goc('toi',lambda t,a,b:_khesan(t,a,b,'NGOAI'),(1.2,960,480),(1.3,960,470),amb='nha_dem')),
 ('Bước chân dưới gầm',goc('gam',lambda t,a,b:f'<g opacity="{1-.7*u_(t,a,b):.2f}">'+Q.lung_(t,'in_lung',960+420*u_(t,a,b),960-60*u_(t,a,b),1.3-.5*u_(t,a,b),1)+'</g>'+suong_(t,940,.4),(1.0,960,600),(1.08,1100,620))),
 ('Còn người bên cạnh',goc('san_tre',_ghetaipan,(1.05,980,540),(1.2,1000,500))),
 ('Em làm đúng',goc('san_tre',_ghetaipan,(1.3,1040,480),(1.55,1100,460))),
]
TIENG[17]=[('Tôi nằm xuống',.3,'nho_giot',.07,.3),('Rồi tôi nghe',0,'buoc_uot',.12,0),('Hơi bếp',0,'lua_gan',.05,.2),('Thanh tre',.5,'tre_ket',.13,0),('Một cái',.38,'tre_ket',.15,0),('Hai cái',.2,'tre_ket',.15,0),('Tay tôi đưa',0,'tim',.14,0),('Có một bàn tay khác',0,'vai',.08,.3),('Có một bàn tay khác',0,'tram',.12,0),('Nó bấm xuống',.42,'tre_ket',.14,.1),('Nó bấm xuống',1.22,'tre_ket',.14,.1),('Bước chân dưới gầm',0,'buoc_uot',.07,-.4)]
# ================= 18 – CHẬU NƯỚC =================
def _luockhuya(t,a,b): return VI.bong_vach(t,1240,800,.95,.42)+ho_(t,560,900,380,210,.26)+mau('dem',VI.ngoi_chai(t,1080,960,1.42,VI.nhip(t)))+_chausan(t,1440,960)
def _chausan(t,x,y,s=1.0): return g(x,y,s,0,el(0,14,170,30,'#000',0,'opacity=".4"')+p('M-150,-40 Q-140,24 0,30 Q140,24 150,-40Z','#5A3A22',9)+el(0,-40,152,36,'#6A4628',8)+el(0,-40,130,27,'#1E3A44',0)+el(-20,-44,34,9,'#D8E8E0',0,f'opacity="{.6+.2*math.sin(t*2):.2f}"'))
def _panngoi(t,a,b): return mau('dem',ron.nguoi('pan2',960,1060,1.8,dang='quy',bieu='so',liec=8,chop=chop(t,4))+p('M560,1100 C600,900 760,840 960,860 C1160,840 1320,900 1360,1100Z','#3A2A34',11))
def _chautrang(t,a,b): return '<path d="M1180,-20 L1290,-20 L1560,900 L1300,900Z" fill="#9CC4DA" opacity=".22" filter="url(#r_mo9)"/>'+mau('dem',VI.ngoi_chai(t,820,1010,1.7,VI.nhip(t)))+_chausan(t,1400,950,1.7)
def _chau18(kieu):
    """chậu nhìn từ trên; kieu: 'mat' mặt Ín · 'nhan' mặt nhẵn, chỉ hai mắt · 'mieng' miệng hiện dần"""
    def f(t,a,b):
        ds,s=VI.chau(t,None); s_=ds and ''
        i=s.index('<g filter="url(#nuoc)">'); j=s.index('</g></g><ellipse cx="960" cy="560"',i)
        if kieu!='mat':
            m=0 if kieu=='nhan' else em((t-a-.7)/2.6)
            nd=vai_ao('trong',960,540,2.7)+p('M700,330 C660,520 640,760 660,900 L1260,900 C1280,760 1260,520 1220,330 C1180,180 740,180 700,330Z','#0D0B0D',9)+g(960,520+3*tho(t),2.5,0,D.mat_nhan(t,1,m))+p('M690,420 C690,-90 1230,-90 1230,420 C1190,250 1110,190 960,196 C810,190 730,250 690,420Z','#0D0B0D',7)
            s=s[:i]+'<g filter="url(#nuoc)"><g filter="url(#f_lanh2)" opacity=".94">'+nd+s[j:]
        return '<rect width="1920" height="1080" fill="#0B0807"/>'+f'<defs>{LANH2}{ds}</defs>'+s+VI.toc_ru(t,1560)
    return f
def _quaylung(t,a,b): return ho_(t,140,760,460,420,.26)+mau('dem',VI.ngoi_chai(a,980,1500,3.15,.55,bong_=False))
def _trumchan(t,a,b): u=em(u_(t,a,b)*1.6); return mau('dem',D.nam_tren(t,[('pan',960,dict(bieu='nham' if u>.4 else 'so',chop=0))],s=2.6,y=430)+p(f'M400,{860-300*u:.0f} Q960,{790-300*u:.0f} 1520,{860-300*u:.0f} L1560,1200 H360Z','#3A2A34',11)+''.join(el(x,866-300*u,46,34,'#E2B48E',8) for x in(700,1220)))
CAU[18]=[
 ('Khuya hôm ấy',goc('san_tre',lambda t,a,b:Q_mat2(t,'pan','so',7),(1.0,960,540),(1.1,960,520))),
 ('Ín ngồi quay lưng',goc('nhabep',_luockhuya,(1.0,1000,560),(1.12,1080,580))),
 ('chải tóc trong tối',goc('nhabep',lambda t,a,b:mau('dem',VI.ngoi_chai(t,980,1500,3.15,VI.nhip(t),bong_=False)),(1.0,960,540),(1.08,980,500))),
 ('Bên cạnh cô ấy',goc('nhabep',_chautrang,(1.05,1060,640),(1.25,1240,700))),
 ('Trăng lọt',goc('nhabep',_chautrang,(1.5,1360,780),(1.8,1400,820))),
 ('Cô ấy quay lưng lại',goc('nhabep',_quaylung,(1.05,960,540),(1.12,980,500))),
 ('Vậy mà cái mặt',goc('toi',_chau18('mat'),(1.0,960,540),(1.14,960,520),amb='nha_dem')),
 ('Đó không phải',C('pan2','sung','nhabep',s=2.8,y=500,loc='dem',liec=7,run=1.3)),
 ('Nó nhẵn như',goc('toi',_chau18('nhan'),(1.05,960,540),(1.2,960,520),amb='nha_dem')),
 ('có hai con mắt',goc('toi',_chau18('nhan'),(1.6,960,490),(2.0,960,480),amb='nha_dem')),
 ('Rồi một cái miệng',goc('toi',_chau18('mieng'),(1.4,960,560),(1.75,960,620),amb='nha_dem')),
 ('Anh chưa ngủ',goc('nhabep',_quaylung,(1.1,960,520),(1.3,980,420))),
 ('Tôi nằm xuống',goc('san_tre',_trumchan,(1.0,960,540),(1.06,960,560))),
 ('Cái áo trên sào',goc('nhabep',lambda t,a,b:Q._aobep(t,a,b,'dem'),(1.1,1160,560),(1.25,1240,620))),
 ('Áo còn ướt',VR('nhabep',Q._gauao,y=460,loc='dem',c0=(1.05,960,580),c1=(1.15,960,620))),
 ('Tôi bắt đầu hiểu',goc('san_tre',lambda t,a,b:Q_mat2(t,'pan','sung',0),(1.0,960,540),(1.14,960,500))),
 ('và tôi không muốn',goc('san_tre',lambda t,a,b:Q_mat2(t,'pan','nham',0),(1.15,960,500),(1.2,960,490))),
]
TIENG[18]=[('Khuya hôm ấy',-1.4 if False else 0,'luoc',.13,.2),('Ín ngồi quay',.3,'luoc',.12,.1),('Cô ấy quay lưng lại',.2,'luoc_ngung',.12,.1),('Vậy mà',-.1,'tram',.15,0),('có hai con mắt',0,'tim',.13,0),('Rồi một cái miệng',.3,'xeo',.07,0),('Cái áo trên sào',.2,'nho_giot',.12,.2)]
# ================= 19 – MẸ LÒA MÀ THẤY =================
def _medau(t,a,b): return mau('dem',ron.nguoi('me',760,1010,1.6,dang='quy',tp=(-88,-14),bieu='thuong',liec=6))+mau('am',D.bat_nuoc(t,1066,800,.7))+_gai(t,1010,1500,420,980,18,7)+suong_(t,960,.3)
def _batgai(t,u,voi=0.0): return _gai(t,-100,760,-330,380,16,5)+D.bat_nuoc(t,120,20,1.25,1-voi)+H.tay(-150,190,1.2,58,da='#D2AC90',ao='#33304A',nam=.45)+_gai(t,-200,700,120,460,7,8)
def _batvoi(t,a,b): return ''
def _mechi(t,u): return H.tay(-480+40*math.sin(t*2),-60,1.2,112,da='#D2AC90',ao='#33304A',nam=.0)
def _chithang(t,a,b):
    s=_hiennuoc(t,a-20,b-19); return s+mau('dem',H.tay(420,420,1.25,112+3*math.sin(t*2),da='#D2AC90',ao='#33304A',nam=.25))
def _khuyu(t,a,b): return mau('dem',ron.nguoi('pan2',860,1010,1.65,dang='quy',bieu='khoc',tp=(-90,-10),nghieng=8,fy=8))+_gai(t,1010,1560,460,1000,18,7)
def _tungai(t,u): return _gai(t,-560,560,-260,300,18,5)+H.tay(-40,250,1.3,6+1.5*math.sin(t*30),da='#E2B48E',ao='#2A3448',nam=.75)+ron._mo('M-90,40 q70,30 150,4 q-20,40 -80,36Z','#3A2A20',.55,3)
def _haicap(t,a,b): return VI.bong_cua(t,560,846,1.1,.8)+ho_(t,1650,900,300,200)+mau('lua',ron.nguoi('trong',1400,940,1.2,dang='quy',bieu='sung',chop=0))+mau('dem',R.dung_lung('pan',960,1120,1.8,t))
CAU[19]=[
 ('Gần sáng',goc('cua',_medau,(1.05,960,640),(1.12,980,640))),
 ('Mẹ luồn tay',VR('cua',_batgai,x=900,y=560,loc='dem')),
 ('Trong tay mẹ',VR('cua',_batgai,x=900,y=560,loc='am',c0=(1.2,980,540),c1=(1.4,1010,530))),
 ('Bát nước vơi',VR('bac_nu',lambda t,u:_batgai(t,u,.75*em((u-.3)/1.6)),x=900,y=560,loc='am',c0=(1.3,1000,540),c1=(1.45,1015,530))),
 ('Bên ngoài chỉ có sương',goc('bac_nu',lambda t,a,b:_gai(t,560,1360,560,1000,16,11)+suong_(t,500,.7)+suong_(t+4,760,.7)+suong_(t+9,960,.7),(1.0,960,540),(1.1,960,520))),
 ('Mẹ cho cái gì',C('pan2','so','cua',vai='PAN',s=2.7,y=500)),
 ('Tao cho con dâu',C('me','khoc','cua',vai='ME',s=2.7,y=500,loc='dem')),
 ('Nó đếm bậc',goc('bac_nu',_chithang,(1.05,960,560),(1.12,960,520))),
 ('Con kia có đếm',C('me','gian','cua',vai='ME',s=2.9,y=490,loc='dem')),
 ('Tôi nhìn chín bậc',goc('bac_nu',lambda t,a,b:_hiennuoc(t,a-20,b-19),(1.1,960,640),(1.2,960,520))),
 ('Rồi tôi nhìn sang',T('san2_rang',c0=(1.7,520,720),c1=(1.9,480,720))),
 ('Vợ mày về',C('me','khoc','cua',vai='ME',s=3.1,y=490,loc='dem',c0=(1.05,960,540),c1=(1.2,960,500))),
 ('Tôi khuỵu xuống',goc('cua',_khuyu,(1.05,960,660),(1.2,980,700))),
 ('Người ngoài kia mới',VR('cua',_tungai,x=960,y=560,loc='dem')),
 ('là vợ tôi',C('uot','buon','bac_nu',s=2.7,y=500,loc='dem',sau=lambda t,a,b:suong_(t,820,.5))),
 ('Còn người tôi ôm',goc('haiben',lambda t,a,b:_haicap(t,a,b),(1.05,1040,600),(1.25,1240,620))),
]
TIENG[19]=[('Mẹ luồn tay',.2,'nut',.05,.2),('Bát nước vơi',.2,'uong',.08,-.2),('Bên ngoài chỉ',0,'gio_rit',.06,0),('Tôi nhìn chín bậc',.2,'nho_giot',.09,0),('Vợ mày về',-.1,'tram',.10,0),('Tôi khuỵu',.1,'nut',.13,0),('Còn người tôi ôm',-.1,'tram',.13,0)]
# ================= 20 – TÔI BUÔNG TAY =================
def _nhamo(t,a,b): return ho_(t,560,880,440,300)+mau('am',ron.nguoi('mo',760,960,1.55,dang='quy',bieu='thuong',liec=6,tt=(40,-60),tp=(-40,60))+ron.nguoi('pan2',1200,980,1.5,dang='quy',bieu='buon',fy=10,liec=-4))+D.soi_chi('M690,800 q70,40 140,0',6)
def _keoin(t,a,b):   # nó kéo Ín lùi về hốc, tay vẫn bám
    u=em(u_(t,a,b)); x=1060+60*u
    s=f'<g opacity=".75" filter="url(#r_mo3)">'+D.suong_ng(t,x+230,1010,1.12,tay=1)+'</g>'
    s+=mau('som',ron.nguoi('in',x,990,1.4,bieu='so',tt=(76,-6),tp=(-30,-30),nghieng=7,liec=-7,mo_mieng=.5+.3*math.sin(t*9)))+D.tay_tre(x+120,730,.46,160,cang=0)+D.tay_tre(x+110,820,.46,176,cang=0)
    s+=mau('som',ron.nguoi('pan',x-370-40*u,1000,1.45,bieu='so',tp=(-76,6),tt=(30,-20),nghieng=-5,liec=7)); return s+suong_(t,900,.6)+suong_(t+7,620,.4)
def _bamluon(t,u): return D.nam_tay(t,0,0,1.25,bam=xung(u,(.25,.55,1.15,1.45,2.05,2.35,2.95,3.25)))
def _momo(t,u): return D.nam_tay(t,0,0,1.25,mo=.05+.95*em((u-.2)/1.4))
def _bochay(t,a,b):
    u=u_(t,a,b); k=1.9-1.1*u; x=700-240*u; f=t*13
    s=f'<g opacity="{1-.5*u:.2f}" transform="rotate(-6 {x:.0f} 900)">'+mau('som',R.dung_lung('pan',x,1040-120*u,1.7-.9*u,t*2.6,di=1.4))+'</g>'
    return s+mau('som',H.tay(1500,1010,1.7,-62+3*math.sin(t*14),da='#EBC8AA',ao='#2B3350',nam=.12+.1*math.sin(t*6)))+suong_(t,900,.5)+suong_(t+9,640,.3)
def _movai(t,a,b): return ho_(t,560,880,440,300)+mau('am',ron.nguoi('mo',800,980,1.7,tp=(-102,-8),bieu='nham',liec=0,mo_mieng=0)+ron.nguoi('pan2',1110,1000,1.6,bieu='khoc',fy=10))
def _haicho(t,a,b): return suong_(t,900,.3)
CAU[20]=[
 ('Tôi chạy sang',goc('ban',lambda t,a,b:Q._chanchay(t,a,b,'som',v=13),(1.0,960,560),(1.06,960,580),amb='ngay_kho')),
 ('Ông đang ngồi đợi',goc('bep_am',_nhamo,(1.05,960,640),(1.15,900,620))),
 ('Hôm ấy',C('mo','thuong','bep_am',vai='MO',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Lúc nãy tôi kể',C('pan2','buon','bep_am',s=2.8,y=500,liec=-4,run=1.2)),
 ('Không phải thế',C('pan2','khoc','bep_am',s=3.0,y=500,c0=(1.05,960,540),c1=(1.2,960,500))),
 ('Hôm ấy trong sương',goc('trang_',lambda t,a,b:trang(t,1.0),(1.0,960,540),(1.15,960,540))),
 ('có bàn tay thứ ba',VR('trang_',Q._taythuba,y=560,loc='som')),
 ('Nó kéo Ín',goc('trang_',_keoin,(1.0,960,560),(1.05,1000,560))),
 ('Ín bám lấy',VR('trang_',lambda t,u:D.nam_tay(t,-60*math.sin(t*8)*.2,0,1.25,bam=.8,uot=True),y=560,loc='som')),
 ('Cô ấy bấm tay tôi',VR('trang_',_bamluon,y=560,loc='som',c0=(1.1,960,540),c1=(1.5,980,500))),
 ('Đừng bỏ em',C('in','so','trang_',vai='IN',s=3.0,y=480,sau=lambda t,a,b:trang(t,.35),run=2,c0=(1.05,960,540),c1=(1.25,960,500))),
 ('Tôi không tuột tay',VR('trang_',lambda t,u:D.nam_tay(t,0,0,1.25),y=560,loc='som',amb='im')),
 ('Tôi buông',VR('trang_',_momo,y=560,loc='som',c0=(1.3,940,520),c1=(1.45,940,500),amb='im')),
 ('Tôi buông tay vợ tôi',goc('trang_',_bochay,(1.05,960,580),(1.0,960,560))),
 ('rồi tôi chạy',goc('trang_',lambda t,a,b:Q._chanchay(t,a,b,'som')+suong_(t,900,.5),(1.0,960,560),(1.06,960,560))),
 ('Ông mo không mắng',goc('bep_am',_movai,(1.1,940,560),(1.25,900,500))),
 ('Vía rơi ở hốc đá',C('mo','buon','bep_am',vai='MO',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('mà chú gọi ở đầu bản',goc('dau_ban',Q._goisuong('pan','so'),(1.1,900,560),(1.2,840,540))),
 ('Nó nghe làm sao',T('hoc_dem',[N_('in',960,846,.95,dang='quy',bieu='khoc')],c0=(1.3,960,660),c1=(1.6,960,680),suong=(900,.4))),
]
TIENG[20]=[('Tôi chạy sang',0,'chay',.10,0),('Hôm ấy trong sương',-.2,'gio_rit',.08,0),('có bàn tay thứ ba',.2,'tram',.14,0),('Nó kéo Ín',0,'la_buoc',.12,.2),('Cô ấy bấm tay',0,'tim',.16,0),('Tôi buông tay',0,'chay',.14,-.2),('rồi tôi chạy',0,'chay',.13,0)]
# ================= 21 – THỨ CHƯA AI GỌI =================
def _vetro(t,u): # vòng tròn vẽ trên tro bếp
    v=em(u/2.2); s=p('M-620,-260 H620 L700,330 H-700Z','#3A2A1C',12)+p('M-560,-210 H560 L620,280 H-620Z','#8A857A',9)+''.join(el(math.cos(i*2.4)*(80+i*7),math.sin(i*2.4)*(40+i*3)+30,6,3,'#6A655C',0) for i in range(70))
    a=v*6.28; X,Y=300*math.sin(a),30-160*math.cos(a)
    if v>0: s+=f'<path d="M0,-130 A300,160 0 {1 if v>.5 else 0} 1 {X:.0f},{Y:.0f}" fill="none" stroke="#2E2A26" stroke-width="20" stroke-linecap="round"/>' if v<.995 else '<ellipse cx="0" cy="30" rx="300" ry="160" fill="none" stroke="#2E2A26" stroke-width="20"/>'
    if u>2.5: s+=el(0,30,26,16,'#2E2A26',0); X,Y=0,30
    return s+g(X,Y,1,0,H.tay(130,250,1.15,-32,da='#DDB08C',ao='#1C2032',nam=.55,flip=True))
def _trongoc(t,a,b,mat=0,ngua=0.0,rung_=0,nguoiqua=True,sau=''):   # trong hốc nhìn ra, dáng gầy ngồi co
    s=''
    if nguoiqua:
        for i in range(3):
            x=880+((t*120+i*260)%660); s+=f'<g opacity="{.8*math.sin(3.14*kep((x-880)/660)):.2f}">'+D.g(x,760,.5,0,p('M-46,0 L-52,-230 Q0,-300 52,-230 L46,0Z','#26343A',5)+el(0,-318,46,52,'#26343A',5))+'</g>'
    s+=D.suong_ng(t,560,980,1.35,'ngoi',nghieng=(26-60*ngua))
    return mau('lanh_',s) if False else f'<g opacity=".95">{s}</g>'+sau
def _muaqua(t,a,b): # mùa này mùa khác ngoài cửa hốc
    u=u_(t,a,b); mu=('#5E7A42','#C89A4A','#7FA8C4','#E8E8E0'); i=int(u*3.99); return f'<ellipse cx="1170" cy="520" rx="270" ry="250" fill="{mu[i]}" opacity=".45" filter="url(#r_mo30)"/>'+_trongoc(t,a,b)
def _haingoi(t,a,b): return D.suong_ng(t,620,985,1.2,'ngoi',nghieng=24)+mau('som',ron.nguoi('in',1060,970,1.5,dang='quy',tt=(0,-70),tp=(0,70),bieu='khoc',nghieng=8,mo_mieng=.3+.3*math.sin(t*3)))
def _ngang(t,a,b,mieng=0): u=em(u_(t,a,b)*1.6); return g(960,560,2.5,-34*(1-u)+4*u,f'<g transform="translate(0,120)">'+p('M-30,-60 h60 l10,120 h-80Z','#A9B498',5)+p('M-150,200 C-150,90 -80,50 0,50 C80,50 150,90 150,200 L160,400 H-160Z','#96A286',6)+'</g>'+D.mat_nhan(t,0,mieng))
def _bangon(t,u): return H.tay(0,330,1.5,0,da='#DDB08C',ao='#1C2032',nam=0)
def _haiInthe(t,a,b):  # trong kia rõ dần, ngoài kia mờ dần
    u=em(u_(t,a,b)); s=mau('am',vai_ao('trongb',520,540,2.2)+g(520,540,2.2,0,ron.mat_nguoi('trongb',bieu='cuoi',chop=0)))
    m=vai_ao('uot',1400,540,2.2)+g(1400,540,2.2,0,D.mat_phan('uot',1-.9*u,1-.7*u,1-.8*u,1-.5*u,bieu='buon'))
    return ho_(t,480,860,420,340)+s+'<rect x="950" y="-10" width="20" height="1100" fill="#14100C"/>'+'<rect x="970" y="0" width="950" height="1080" fill="#0A1220" opacity=".75"/>'+mau('dem',m)+suong_(t,960,.3)
def _aotra(t,a,b): return Q._aobep(t,a,b)+ho_(t,560,870,440,320)
CAU[21]=[
 ('Vậy cái gì',C('pan2','so','bep_am',vai='PAN',s=2.7,y=500,liec=-6)),
 ('Cái ở trong hốc',VR('bep_am',_vetro,y=600,loc='am')),
 ('Rừng có những thứ',C('mo','so','bep_am',vai='MO',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Chưa từng làm người',goc('hoc_trong',lambda t,a,b:_ngang(t,a,b),(1.0,960,560),(1.14,960,520))),
 ('Nó ngồi trong hốc ấy',goc('hoc_trong',_muaqua,(1.0,900,560),(1.12,820,600))),
 ('Nghe người ta gọi',goc('hoc_trong',_trongoc,(1.3,1100,580),(1.45,1140,560))),
 ('Chưa một ai gọi nó',goc('hoc_trong',lambda t,a,b:_trongoc(t,a,b,nguoiqua=False),(1.4,620,560),(1.6,570,520))),
 ('Đêm Ín ngồi trong hốc',goc('hoc_trong',_haingoi,(1.05,880,620),(1.15,860,620))),
 ('Nó nghe Ín gọi',goc('hoc_trong',_haingoi,(1.5,1020,620),(1.6,900,600))),
 ('Rồi tôi gọi',goc('dau_ban',Q._goisuong('pan','so'),(1.1,900,560),(1.22,840,540))),
 ('Nó tưởng tôi gọi',goc('hoc_trong',_ngang,(1.05,960,540),(1.25,960,480))),
 ('Thân chỉ chứa',C('mo','so','bep_am',vai='MO',s=2.7,y=490,truoc=ho(300,900,520,420))),
 ('Quá gà gáy',goc('bep_am',_haiInthe,(1.0,960,560),(1.06,960,560))),
 ('ngoài kia sẽ quên',C('uot2','buon','bac_nu',s=2.7,y=500,loc='dem',sau=lambda t,a,b:suong_(t,700,.7)+suong_(t+9,520,.4))),
 ('Ra đúng chỗ',VR('bep_am',lambda t,u:Q._buocchi(t,u)+D.soi_chi(f'M200,130 q60,200 -40,330 q-120,120 60,240',9),x=860,y=480,loc='am')),
 ('Nói thật với nó',C('mo','thuong','bep_am',vai='MO',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Nó chịu thì nắm tay',VR('hoc_dem',Q._nam([]),y=560,loc='dem')),
 ('Còn cái ở trong nhà',C('pan2','so','bep_am',vai='PAN',s=2.7,y=500,liec=-6)),
 ('Đánh không được',C('mo','buon','bep_am',vai='MO',s=2.8,y=490,truoc=ho(300,900,520,420))),
 ('Nó phải tự tay',goc('bep_am',_aotra,(1.1,1140,560),(1.25,1240,560))),
]
TIENG[21]=[('Cái ở trong hốc',.2,'que',.07,0),('Chưa từng làm người',-.1,'tram',.12,0),('Nghe người ta gọi',0,'xi_xao',.04,.4),('Đêm Ín ngồi',0,'hang_giot',.07,0),('Nó tưởng tôi gọi',0,'tho_nang',.09,0),('Quá gà gáy',0,'tram',.11,0)]
# ================= 22 – NGƯỜI VỢ TỐT HƠN =================
def _donthang(t,a,b): return mau('chieu',ron.nguoi('trongb',1493,582,.6,bieu='cuoi',chop=0)+R.dung_lung('pan',1180,1010,1.15,t))
def _gap(t,a,b): 
    v=.5-.5*math.cos((t-a)*2.2); return ho_(t,560,870,440,320)+mau('am',ron.nguoi('pan',700,970,1.5,dang='quy',bieu='so',liec=6,tt=(20,-60))+ron.nguoi('trongb',1230,970,1.45,dang='quy',tt=(50+44*v,-40),bieu='cuoi',liec=-6,chop=0)+D.mam(960,1010,.95))+ln(f'M{1120-120*v:.0f},{790-40*v:.0f} l-120,60 M{1126-120*v:.0f},{802-40*v:.0f} l-116,66',c='#A8804A',w=9)
def _mamdep(t,a,b): return mau('am',D.mam(960,640,2.3))+''.join(f'<path d="M{x},{430} q{20*math.sin(t*1.5+x):.0f},-70 0,-150" stroke="#E8ECE8" stroke-width="16" fill="none" opacity=".35" filter="url(#r_mo9)"/>' for x in(600,960,1300))
def _nuocmatnguoc(n='trongb',vai='TRONG',bieu='thuong',liec=0,s_=3.0,ls='am',bg_=None):   # nước mắt chảy ngược từ má lên mắt
    def f(t,a,b):
        m=vai_ao(n,960,520,s_)+f'<g transform="translate(960,520) scale({s_})">{ron.mat_nguoi(n,bieu=bieu,liec=liec,mo_mieng=_mieng(vai,t) if vai else None,chop=0)}</g>'
        for sx in(-1,1):
            k=((t*.42+(sx>0)*.35)%1); y=520+s_*(58-54*k); m+=ln(f'M{960+sx*s_*41},{520+s_*56:.0f} L{960+sx*s_*38},{y:.0f}',c='#CFEAF2',w=8,e='opacity=".4"')+g(960+sx*s_*(41-3*k),y,1.3*(1-.4*k),180,p('M0,-18 C10,0 10,14 0,17 C-10,14 -10,0 0,-18Z','#CFEAF2',3))
        return ho_(t,300,900,520,420)+mau(ls,m)
    return f
def _datbat(t,u): return p('M-1000,220 Q0,170 1000,220 V600 H-1000Z','#8A6438',10)+H.bat(3*math.sin(t*35),130-60*(1-em(u/1.0)),1.6,.8)+H.tay(-280+3*math.sin(t*35),230-60*(1-em(u/1.0)),1.1,54,da='#E2B48E',ao='#2A3448',nam=.45)
def _nghieng(t,a,b): return ho_(t,560,870,440,320)+mau('am',ron.nguoi('pan',780,1040,1.75,bieu='so',liec=8,dang='quy')+ron.nguoi('trongb',1100,1040,1.7,dang='quy',bieu='cuoi',nghieng=-16,liec=-8,mo_mieng=_mieng('TRONG',t),chop=0))
def _haibongnhin(t,a,b):
    q=em(u_(t,a,b)*1.6); return ho_(t,960,900,700,340,.3)+D.bong_ma(t,1130,790,1.0,'bui',.6,-9*q)+f'<g transform="rotate({-15*q:.1f} 1180 790)">'+D.bong_ma(t,1190,790,1.05,'xoa',.7,0,1.9)+'</g>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="5" fill="#E8D8A0" opacity="{.7*q:.2f}" filter="url(#r_mo3)"/>' for x,y in((1052,430),(1088,434)) if False)+mau('am',ron.nguoi('trongb',1160,1000,1.15,dang='quy',bieu='cuoi',liec=-8,mo_mieng=_mieng('TRONG',t),chop=0)+ron.nguoi('pan',600,1010,1.25,dang='quy',bieu='so',liec=8))
def _giotroi(t,u): # giọt nước rơi đúng mu bàn tay
    k=em((u-.9)/.28)**2; m=D.ao(t,0,-1130,2.2,0)+H.tay(-300,330,1.35,78,da='#E2B48E',ao='#2A3448',nam=.25)
    if u<1.18: m+=g(-150,-330+550*k,1.9,0,p('M0,-20 C10,0 11,13 0,16 C-11,13 -10,0 0,-20Z','#CFEAF2',3))
    else: r=(u-1.18)*170; m+=''.join(f'<ellipse cx="-150" cy="226" rx="{r*q:.0f}" ry="{r*q*.3:.0f}" fill="none" stroke="#CFEAF2" stroke-width="6" opacity="{max(0,1-(u-1.18)/1.4):.2f}"/>' for q in(.6,1))+''.join(ln(f'M{-150+math.cos(q)*r*.5:.0f},{220+math.sin(q)*r*.5:.0f} l{math.cos(q)*20:.0f},{math.sin(q)*20:.0f}',c='#CFEAF2',w=6,e=f'opacity="{max(0,1-(u-1.18)/.5):.2f}"') for q in(-2.6,-2,-1.4,-.8))+el(-150,226,46,12,'#A8D4E2',0,'opacity=".55"')
    return m
CAU[22]=[
 ('Chiều tôi về',goc('san2_chieu',_donthang,(1.05,1200,640),(1.2,1340,600))),
 ('Nó đứng ở đầu',goc('san2_chieu',_donthang,(2.2,1450,500),(2.6,1490,490))),
 ('Búi tóc trên đầu nó',C('trongb','cuoi','san2_chieu',s=2.4,y=560,c0=(1.05,960,500),c1=(1.3,960,340))),
 ('Mâm cơm dọn sẵn',goc('bep_am',_mamdep,(1.0,960,560),(1.1,960,600))),
 ('Nó gắp cho tôi',goc('bep_am',_gap,(1.1,960,660),(1.18,960,660))),
 ('Anh đi gặp',goc('bep_am',_nuocmatnguoc(bieu='cuoi'),(1.0,960,560),(1.15,960,520))),
 ('Em làm gì hại',VR('bep_am',_datbat,x=960,y=560,loc='am')),
 ('Em học chăm',goc('bep_am',_nuocmatnguoc(bieu='buon'),(1.15,960,520),(1.3,960,500))),
 ('Tôi không đáp',C('pan','buon','bep_am',s=2.7,y=500,liec=5)),
 ('Em ngồi cạnh cô ấy',goc('hoc_trong',_haingoi,(1.05,880,620),(1.15,840,620))),
 ('Em biết anh buông',goc('bep_am',_nghieng,(1.2,940,600),(1.45,960,540))),
 ('Cô ấy giận anh',goc('bep_am',_haibongnhin,(1.05,960,560),(1.15,1000,500))),
 ('Em không bao giờ',goc('bep_am',_nuocmatnguoc(bieu='cuoi'),(1.25,960,520),(1.45,960,500))),
 ('Mọi người ạ',C('pan','thuong','bep_am',s=2.8,y=500)),
 ('tôi đã muốn gật đầu',C('pan','buon','bep_am',s=3.0,y=500,c0=(1.05,960,540),c1=(1.2,960,520))),
 ('Rồi cái áo trên sào',VR('nhabep',_giotroi,x=960,y=560,loc='am',c0=(1.0,960,540),c1=(1.1,940,600))),
 ('Lạnh như tay',VR('trang_',Q._nam([.4,.8]),y=560,loc='som')),
]
TIENG[22]=[('Mâm cơm',0,'bat_dua',.05,0),('Anh đi gặp',-.2,'tram',.11,0),('Em làm gì hại',.8,'bat_dua',.08,-.2),('Cô ấy giận',-.1,'van_san',.09,.2),('Rồi cái áo trên sào',.95,'nho_giot',.24,0),('Lạnh như tay',-.1,'tram',.12,0)]
