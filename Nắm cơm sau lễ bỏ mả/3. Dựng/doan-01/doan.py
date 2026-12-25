"""Đoạn 1 – Còn cơm không. Góc máy dựng tay (giữ các góc của đoạn thử 30 giây đã duyệt), lời lấy đủ từ kịch bản."""
import ron,hinh_tap as HT
from dien import *
from dao_dien import lam,C,T as TOAN,V,DAUMA
import dao_dien as dd
LOI=lam(1)[0]
MO_DEN=True; TAT_DEN=False
DUOI=1.2
AMB_THEM={'dem_kho':dict(de=0,gio=1),'nha_dem':dict(lua=-6,de=-12)}
def moc(M):
    g=M.cau('Còn cơm không, Len')
    return dict(go=.35, bac=M.chu('có')-.1, go2=M.chu('gõ'), c1=M.cau('Còn cơm không?'), gai=M.cau('Gai ốc'), ro=M.cau('Đó là giọng'), chet=M.cau('Anh chết'), le=M.cau('Làng làm lễ'),
                chi=M.cau('Chị tôi không'), om=M.cau('Chị ôm nồi'), din=M.cau('Trả lời'), ghe=M.cau('Tôi ghé mắt'), duoi=M.cau('Dưới chân'), chi_co=M.cau('Chỉ có'), buc=M.cau('Bức tượng chính'),
                mo=M.chu('đẽo',M.cau('Bức tượng chính'))-.05, no=M.cau('Nó phải'), goi=g, gia=M.cau('Bây giờ'), muon=M.cau('Muốn hiểu'), tay=M.cau('Bàn tay này'))
def chu_man(M): return [(.4,5.8,['Đây là truyện hư cấu, sáng tác để giải trí. Phong tục của người Jrai chỉ được mượn làm bối cảnh;',
                                 'những điều kiêng và chuyện ma trong truyện không phải là tín ngưỡng thật của một cộng đồng nào.'])]
F=ron.DEFS; TREN=ron.toi_goc()
def ra(nen,cam_,s,d='',tren=''): return nen,giu(*cam_),F+DD+d,s,{'tren':TREN+tren}
def u_(t,a,b): return em((t-a)/(b-a))
def gon_go(t,m,x,y):   # vòng rung nơi có tiếng gõ
    s=''
    for k in(0,.42):
        u=(t-m-k)/.55
        if 0<u<1: s+=f'<ellipse cx="{x}" cy="{y}" rx="{30+170*u:.0f}" ry="{10+54*u:.0f}" fill="none" stroke="#CFE4EA" stroke-width="{7*(1-u):.1f}" opacity="{.8*(1-u):.2f}"/>'
    return s
def suong_(t,y,o=.14): return troisuong(t,y,o)
def g_nha(t,a,b):      # toàn cảnh nhà sàn, hai tiếng gõ ở bậc cuối
    u=u_(t,a,b); r=rung_(t,T['go']+.02,9)+rung_(t,T['go']+.44,9)
    return ra('thang',(1.02+.14*u,960+180*u+r*math.sin(t*70),540+120*u),gon_go(t,T['go']+.02,1170,930)+suong_(t,930)+suong_(t+40,1010,.1))
def g_bac(t,a,b):      # cận bậc thang cuối, tiếng gõ lần nữa
    u=u_(t,a,b); r=rung_(t,T['go2']+.02,9)+rung_(t,T['go2']+.44,9)
    return ra('thang',(2.05+.16*u,1190+r*math.sin(t*70),880),gon_go(t,T['go2']+.02,1180,940)+suong_(t,970,.16))
def vach_din(t,mo_mat,noi=None,run=0):
    """cận mặt Đin nằm sát vách, ánh trăng lọt qua liếp"""
    mm=min(1,.1+1.6*am(noi,t)) if noi else (.55+.08*math.sin(t*9) if mo_mat else 0)
    q=dict(so=mo_mat,quang=True,fx=-6 if noi else 0,fy=0)
    if mo_mat: q.update(mo_mieng=mm,liec=5*math.sin(t*2.6) if noi else -7,chop=chop(t,41))
    else: q.update(mat_='nham',may_='thuong',mieng_='thuong',chop=0)
    x=run*math.sin(t*47); y=run*math.cos(t*39)+3*tho(t)
    s=f'<g transform="translate({900+x:.1f},{560+y:.1f}) scale(3.4,3.75) rotate(-13)"><g filter="url(#r_vien)">{ron.mat_nguoi("din",**q)}</g></g>'
    s+=p('M300,800 C520,690 760,790 960,760 C1200,720 1480,760 1700,880 L1700,1100 L240,1100Z','#1D2733',10)+ln('M520,790 q150,90 90,260 M1080,770 q40,120 -40,300 M1420,800 q-20,120 80,260',c='#0E141C',w=9)
    s+=''.join(f'<path d="M{a},-20 l70,0 l-330,1120 l-70,0Z" fill="#9CC4DA" opacity=".08" style="mix-blend-mode:screen"/>' for a in(900,1180,1330))
    return s
def g_din1(t,a,b): u=u_(t,a,b); return ra('vach',(1.0+.08*u,960,540),vach_din(t,t>T['c1']+.32))
def g_din2(t,a,b): u=u_(t,a,b); return ra('vach',(1.75+.2*u,900,500),vach_din(t,True,run=2.2))
def g_khoi(t,a,b):     # ký ức: anh còn sống, bưng bát cơm, cười; nửa trên mặt chìm trong bóng
    u=u_(t,a,b); w=(t-a)/(b-a)
    s=ron.nguoi('khoi',900,1120,1.95,tt=(-14,-66),tp=(14,66),so=False,quang=False,mat_='mo',mieng_='cuoi',nghieng=3*math.sin(t*2.2))
    s+=f'<g opacity="{.72+.24*em((w-.45)*2):.2f}"><ellipse cx="900" cy="352" rx="112" ry="66" fill="#0B0604" filter="url(#r_mo9)"/></g>'
    s+=p('M800,742 L1000,742 Q986,824 900,828 Q814,824 800,742Z','#C9B99A',8)+el(900,742,100,20,'#EDE6D2',7)+''.join(f'<circle cx="{900+a}" cy="{734+b}" r="12" fill="#F6F1E0"/>' for a,b in((-44,2),(-20,-10),(6,-16),(30,-8),(52,3),(10,0),(-8,4)))+khoi(900,720,.5,.3)
    return ra('bepam',(1.08+.2*u,930,540),s,tren=f'<rect width="1920" height="1080" fill="#1A0A04" opacity="{.18+.22*em((w-.5)*2):.2f}"/>')
def g_motrong(t,a,b):  # khu nhà mồ: đế còn, tượng không còn
    u=u_(t,a,b); return ra('mo_trong',(1.05+.35*u,960+180*u,540+260*u),suong_(t,900,.16)+suong_(t+30,1000,.12))
def noi_com(x,y,s=1):
    return f'<g transform="translate({x},{y}) scale({s})">'+p('M-92,-30 C-118,40 -74,86 0,86 C74,86 118,40 92,-30Z','#2A2624',8)+el(0,-30,94,24,'#3B3532',8)+el(0,-32,74,15,'#120E0C',0)+''.join(f'<circle cx="{a}" cy="{-32+b}" r="7" fill="#D9D4BE"/>' for a,b in((-34,2),(-14,-3),(8,3),(30,-2),(-4,6)))+ln('M-60,20 q10,30 30,38',c='#6A6058',w=7)+'</g>'
def g_chi(t,a,b):      # chị quỳ ôm nồi cơm, môi mấp máy không ra tiếng
    u=u_(t,a,b); mm=(.6,.12,.4,.05)[int(t*7)%4]
    s=ron.nguoi('len',900,1000,1.75,dang='quy',tt=(-22,-46),tp=(22,46),so=True,mo_mieng=mm,fx=4,fy=0,liec=6,chop=0,nghieng=1.4*math.sin(t*23))+noi_com(900+2*math.sin(t*31),832,1.15)
    return ra('bepron',(1.5+.3*u,900,640-60*u),s)
def g_din3(t,a,b): u=u_(t,a,b); return ra('vach',(1.3+.12*u,880,520),vach_din(t,True,noi='DIN',run=1.2))
def khe(mo):
    """nhìn qua khe liếp: hai mảng vách tối, chừa một khe"""
    k=330+260*mo; s=''
    for a,b in((0,960-k),(960+k,1920)):
        s+=f'<rect x="{a:.0f}" y="0" width="{b-a:.0f}" height="1080" fill="#120D0B"/>'
        x=a
        while x<b: s+=f'<path d="M{x:.0f},0 V1080" stroke="#33241B" stroke-width="9"/>'; x+=78
    return s+f'<path d="M{960-k:.0f},0 q14,300 -6,540 q-12,320 8,540 M{960+k:.0f},0 q-16,320 6,560 q14,300 -8,520" stroke="#2B1F18" stroke-width="30" fill="none"/>'
CHAN=(1.75,1300,800)
def trang_():   # vệt trăng xanh đổ xuống chân thang
    return '<ellipse cx="1300" cy="880" rx="420" ry="190" fill="#9CC4DA" opacity=".28" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def g_trong(t,a,b):    # khe liếp: chân thang trống
    u=u_(t,a,b); return ra('thang',(CHAN[0]+.08*u,CHAN[1],CHAN[2]),trang_()+suong_(t,1000,.2),tren=khe(u))
def g_cotuong(t,a,b):  # tượng đã ở đó
    u=u_(t,a,b); s=ron.tuong(1330,1030,.8,tay='che',moi=True,mat_mo=0)
    return ra('thang',(1.9+.1*u,1310,790),trang_()+s+suong_(t,1000),tren=khe(1))
def g_mat(t,a,b):      # cận tượng, con mắt mở đúng chữ
    u=u_(t,a,b); m=kep((t-T['mo'])/.12); r=rung_(t,T['mo'],5)*7
    s=ron.tuong(960,1500,2.35,tay='che',moi=True,mat_mo=m)
    s+=f'<circle cx="1016" cy="370" r="{26+5*nhieu(t,3,9):.1f}" fill="#CFF5C0" opacity="{.55*m:.2f}" filter="url(#r_mo9)"/><circle cx="1016" cy="370" r="9" fill="#F8FFEA" opacity="{m:.2f}"/>'
    return ra('thang_toi',(1.0+.16*u+.05*m,1000+r*math.sin(t*90),480-60*u),s+suong_(t,1000,.1))
def g_day(t,a,b):      # cái bóng xám từ từ nhô lên sau lưng tượng
    u=(t-a)/(b-a); v=em(u*1.15)
    s=ron.ma_doi(1470,1500-460*v,.95,tay='buong',mieng=0,sang=0,cui=1)+ron.tuong(1330,1030,.8,tay='che',moi=True)
    return ra('thang',(1.75+.12*u,1350,760),s+suong_(t,1000,.18))
def g_ma(t,a,b):       # cận mặt khi nó cất tiếng
    u=(t-a)/(b-a); z=am('KHOI',t); r=3*z
    nen=f'<ellipse cx="960" cy="540" rx="520" ry="560" fill="#5F8894" opacity="{.42*em((t-a)/.7):.2f}" filter="url(#r_mo30)"/>'
    import hinh_ron
    s=nen+f'<g filter="url(#r_vien)"><g transform="translate(960,{455+4*tho(t):.1f}) scale({2.64+.6*em(u):.3f})"><g filter="url(#r_ban)">{hinh_ron.than_ma(t)}</g></g></g>'
    s+=f'<g filter="url(#sang)"><g filter="url(#r_vien)"><g transform="translate({960+r*math.sin(t*83):.1f},{455+r*math.cos(t*71)+4*tho(t):.1f}) scale({2.64+.6*em(u):.3f}) rotate({-9+2.5*nhieu(t,.5,4):.2f})"><g filter="url(#r_ban)">{ron.dau_ma(5,min(1.1,.12+1.5*z),(.85+.15*nhieu(t,3,1))*em((t-a)/.5))}</g></g></g>'
    s+='</g>'
    s+=f'<rect width="1920" height="1080" fill="#000" opacity="{.75*(1-em((t-a)/.6)):.2f}"/>'
    sang='<filter id="sang" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="linear" slope="1.5"/><feFuncG type="linear" slope="1.55"/><feFuncB type="linear" slope="1.6"/></feComponentTransfer></filter>'
    return ra('thang_toi',(1.02+.08*u,960,540),s,sang)
# ---------- góc thêm khi dựng đủ đoạn ----------
def g_vong(t,a,b):     # tiếng hỏi vọng lên: cửa trên đầu thang, than đỏ, hai chấm mắt dưới gầm
    u=u_(t,a,b); return ra('thang',(1.55+.12*u,800,520),suong_(t,930)+suong_(t+40,1010,.1))
def g_le(t,a,b):       # nhớ lại đêm bỏ mả: lửa, vòng người múa
    u=u_(t,a,b); sau,truoc=HT.mua(t,960,900,520,120,('lang','co','lang2','ba','lang','co','lang2','lang','co'),s=.6)
    return ra('le_hoi',(1.06+.1*u,960,560),f'<g filter="url(#f_lua)">{sau}</g>'+lua(960,930,1.9)+f'<g filter="url(#f_lua)">{truoc}</g>',tren='<rect width="1920" height="1080" fill="#2A4460" opacity=".2"/>')
g_om=C('len',bieu='khoc',bg='bepron',s=3.3,c0=(1.02,960,540),c1=(1.14,960,520),truoc=None,sau=noi_com(960,1010,2.3))
def g_xa(t,a,b):       # ngoài nhà mồ: chỗ tượng ngồi giờ trống, có vệt lê
    u=u_(t,a,b); return ra('mo_trong',(1.75-.55*u,1120-120*u,860-180*u),suong_(t,900,.16))
def g_bac2(t,a,b):     # hai tiếng gõ nữa, bậc thang cót két
    u=u_(t,a,b); r=rung_(t,T['goi']-1.45,9)+rung_(t,T['goi']-1.03,9)
    s=ron.tuong(1330,1030,.8,tay='che',moi=True)
    return ra('thang',(1.95+.2*u,1250+r*math.sin(t*70),840),s+gon_go(t,T['goi']-1.45,1180,940)+suong_(t,970,.16))
g_gia=V('toi',lambda t,u:HT.tay(0,200,2.1,-6,da='#D8B090',ao='#3E4A52',nam=.78+.04*math.sin(t*9)),x=960,y=560,sang=('#7A3A1A',.35),loc='lua')
g_bepgia=C('din_gia',bieu='buon',bg='bepron',s=3.1,c0=(1.0,960,540),c1=(1.12,960,520))
def g_ten(t,a,b):
    u=u_(t,a,b); o=em((t-a-.3)/.8)
    chu=(f'<g opacity="{o:.2f}"><text x="960" y="520" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans" font-size="92" font-weight="800" fill="#E8DCC0" stroke="#1A0C08" stroke-width="10" paint-order="stroke">NẮM CƠM SAU LỄ BỎ MẢ</text>'
         f'<rect x="660" y="560" width="600" height="4" fill="#8A3A24"/></g>')
    return ra('mo_trong',(1.12+.1*u,960,520),suong_(t,900,.14),tren=f'<rect width="1920" height="1080" fill="#000" opacity=".2"/>'+chu)
def canh(M):
    giua=(T['gia']+T['muon'])/2
    return [(0,g_nha,'dem_kho','im'),(T['bac'],g_bac),(T['c1']-1.9,g_vong),(T['c1']-.12,g_din1),(T['gai']-.15,g_din2,'dem_kho','mo'),(T['ro']-.1,g_khoi,'nha_dem'),(T['chet']-.15,g_motrong,'dem_kho','tram'),
            (T['le']-.15,g_le),(T['chi']-.2,g_chi,'nha_dem'),(T['om']-.12,g_om),(T['din']-.12,g_din3),(T['ghe']-.3,g_trong,'dem_kho'),(T['chi_co']-.15,g_cotuong),(T['buc']-.12,g_mat,'dem_kho','cang'),
            (T['no']-.15,g_xa,'dem_kho','tram'),(T['goi']-1.6,g_bac2),(T['goi']-.08,g_ma,'dem_kho','cang'),(T['gia']-.4,g_gia,'im','im'),(T['tay']+1.9,g_bepgia,'nha_dem'),(T['muon']+2.1,g_ten,'dem_kho','mo')]
def ma(M): return [dict(mo=T['mo'],goi=T['goi'])]
def tieng(M):
    return [('go',T['go'],.22,0),('go',T['go2'],.12,0),('ket',T['gai']-.55,.06,-.3),('ket',T['chi_co']-.45,.05,.3),('nut',T['mo']+.8,.12,.25),('tho',T['mo']+1.0,.05,.2),
            ('go',T['goi']-1.45,.2,0),('ket',T['goi']-.75,.07,0),('cong_chieng',T['le']-.3,.07,0)]
