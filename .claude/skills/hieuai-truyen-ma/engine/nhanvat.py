"""Bộ nhân vật dùng chung – nét dày, đầu to, màu phẳng. Mỗi bộ phận là một nhóm riêng có điểm xoay tại (0,0)."""
K='#17100F'
DEFS='''
<pattern id="ran" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#F0E8D8"/><rect width="10" height="20" fill="#26242B" opacity=".62"/><rect width="20" height="10" fill="#26242B" opacity=".62"/></pattern>
<pattern id="ranDo" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#F3E6D6"/><rect width="10" height="20" fill="#A52F35" opacity=".66"/><rect width="20" height="10" fill="#A52F35" opacity=".66"/></pattern>
'''
# Mỗi nhân vật chỉ là một dòng thuộc tính. Thêm người mới bằng them_nv(), không sửa các hàm vẽ bên dưới.
#  toc_kieu : thanh mot ma batu dua | toc_dai be_gai dan_ong ong_gia mo_qua
#  ao_kieu  : baba (bà ba cài nút, 2 túi) canh (áo cánh nâu miền Bắc) the (áo the thầy cúng) thun (áo thun có miếng vá) rach (áo ướt rách của ma)
#  khan     : co (khăn rằn quấn cổ) vai (khăn rằn vắt vai) | doi: non_la khan_xep | rau: ria dai
C={
 'thanh':dict(ten='Thạnh',tuoi='16 tuổi, người kể chuyện',da='#F2CDAA',toc='#1E1614',ao='#8C5B36',ao2='#6B4325',quan='#33363F',cao=1.0,toc_kieu='thanh',ao_kieu='baba',khan='co',chan_tran=1),
 'mot':dict(ten='Mót',tuoi='8 tuổi, em trai',da='#F8DCC0',toc='#2A1B16',ao='#E2A93A',ao2='#B98224',quan='#3F6E6A',cao=.74,toc_kieu='mot',ao_kieu='thun',tay_ngan=1,chan_tran=1,tan_nhang=1),
 'ma':dict(ten='Má',tuoi='38 tuổi, má của hai anh em',da='#F7DFCB',toc='#1B1417',ao='#77507E',ao2='#573860',quan='#1E1B24',cao=1.0,toc_kieu='ma',ao_kieu='baba',khan='vai',not_ruoi=1),
 'batu':dict(ten='Bà Tư Kiến',tuoi='ngoài 70, bà mụ vườn',da='#EDCDB2',toc='#DCD6CB',ao='#4C5A50',ao2='#36423A',quan='#1D1B21',cao=.86,toc_kieu='batu',ao_kieu='baba',mat_gia=1,may_mau='#EFEAE0'),
 'dua':dict(ten='Đứa nhỏ gốc gáo',tuoi='chừng 7 tuổi, ma da',da='#E2F0EA',toc='#132025',ao='#AFC3B4',ao2='#7F9A8E',quan='#4C6460',cao=.72,toc_kieu='dua',ao_kieu='rach',tay_ngan=1,chan_tran=1,la_ma=1,hoa_toc=1),
}
C['ongke']=dict(C['thanh'],ten='Thạnh lúc già (người kể)',tuoi='ngoài 60',toc='#CFCBC2',ao='#4A5563',ao2='#333D4A',da='#E6BF9C',toc_bong='#F3F0E8',gia=1)
# người mẫu cho các vùng khác (dùng thẳng hoặc làm gốc cho them_nv)
C['bacu']=dict(C['batu'],ten='Bà cụ miền Bắc',tuoi='ngoài 70',ao='#6E4A34',ao2='#4F3323',toc_kieu='mo_qua',ao_kieu='canh')
C['congai']=dict(C['ma'],ten='Con gái lớn',tuoi='18–22 tuổi',ao='#B5523B',ao2='#86382A',toc_kieu='toc_dai',ao_kieu='canh',khan=None,not_ruoi=0,cao=.96)
C['begai']=dict(C['mot'],ten='Bé gái',tuoi='6–9 tuổi',ao='#C9605A',ao2='#963F3C',quan='#2C3440',toc_kieu='be_gai',ao_kieu='canh',tan_nhang=0,cao=.72)
C['cha']=dict(C['thanh'],ten='Đàn ông trung niên',tuoi='35–45 tuổi',ao='#5E6B4A',ao2='#434E34',toc_kieu='dan_ong',rau='ria',khan=None)
C['onggia']=dict(C['thanh'],ten='Ông già',tuoi='ngoài 70',da='#EBC7A6',toc='#E4DFD4',ao='#6E4A34',ao2='#4F3323',toc_kieu='ong_gia',ao_kieu='canh',rau='dai',mat_gia=1,may_mau='#EFEAE0',khan=None,cao=.94)
C['thay']=dict(C['onggia'],ten='Ông thầy',tuoi='ngoài 60',ao='#2B2733',ao2='#17141C',quan='#E8E2D4',ao_kieu='the',doi='khan_xep',toc_kieu='dan_ong',toc='#CFCBC2',cao=1.0)
C['hongai']=dict(C['congai'],ten='Hồn con gái (ma)',tuoi='không rõ',da='#DDE8E2',toc='#10171C',ao='#D9DED6',ao2='#A9B5AD',quan='#8C9A94',ao_kieu='rach',la_ma=1)
def them_nv(ma,goc='thanh',**k):
    """them_nv('lan',goc='ma',ten='Lan',ao='#B5523B',ao2='#86382A',toc_kieu='toc_dai',khan=None) – lấy một người có sẵn làm gốc rồi đổi thuộc tính"""
    C[ma]=dict(C[goc],**k); return ma
DA_MA='#DCE6D6'
def g(i,x,t=''): return f'<g id="{i}"'+(f' transform="{t}"' if t else '')+f'>{x}</g>'
def p(d,f,w=8,e=''): return f'<path d="{d}" fill="{f}" stroke="{K}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {e}/>'
def ln(d,c=K,w=6,e=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def el(x,y,rx,ry,f,w=0,e=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{K}" stroke-width="{w}" {e}/>'
MAT=39
# ---- bộ phận mặt (vẽ quanh gốc 0,0) ----
def mat(kieu,s):
    if kieu=='mo': return el(0,0,8.5,12.5,K)+el(-2.5,-5,3,4,'#fff')
    if kieu=='cuoi': return ln('M-15,7 Q0,-14 15,7',w=7)
    if kieu=='nham': return ln('M-14,0 Q0,9 14,0',w=6.5)
    if kieu=='to': return el(0,0,18.5,19.5,'#fff',7)+el(0,0,5,5.5,K)
    if kieu=='buon': return el(0,3,8,10.5,K)+el(-2.5,-1,2.8,3.4,'#fff')+ln(f'M{-13},{-9-s*3} Q0,-14 13,{-9+s*3}',w=5)
    if kieu=='gian': return el(0,3,8.5,9.5,K)+el(-2.5,0,2.6,3,'#fff')
    if kieu=='gia': return ln(f'M-14,{-5-s*4} Q0,-13 14,{-5+s*4}',w=6)+el(0,2,7,7.5,K)+el(-2,-1,2.3,2.6,'#fff')+ln('M-11,15 Q0,19 11,15',c='#A77B5A',w=3.5)
    if kieu=='ma': # hốc tối + vòng nước sáng: dấu riêng của ma da
        return el(0,2,25,31,'#0B1618',7)+''.join(f'<ellipse cx="0" cy="{4}" rx="{r}" ry="{r*1.12:.1f}" fill="none" stroke="#8FF0DA" stroke-width="{w}" opacity="{o}"/>' for r,w,o in((15,2.6,.4),(9,2.8,.75)))+el(0,4,3.4,3.8,'#D9FFF4')+ln(f'M{-8*s},35 q{4*s},14 0,27',c='#123036',w=5)
MAY={'thuong':'M-15,2 Q0,-7 15,1','lo':'M-15,6 Q-2,-6 14,-7','gian':'M-16,9 Q-2,0 15,-8','cuoi':'M-14,0 Q0,-9 14,0','ma':'M-13,-1 Q0,-5 13,-1'}
def may(k,s,c):
    q=MAY[k] if k!='lo' else 'M14,6 Q2,-6 -14,-7'
    return f'<g transform="scale({s},1)">'+(ln(q,w=13) if c=='#EFEAE0' else '')+ln(q,c=c,w=8 if c!='#EFEAE0' else 6)+'</g>'
MIENG={
 'thuong':ln('M-11,0 Q0,5 11,-1',w=6),
 'cuoi':p('M-20,-5 Q0,3 20,-5 Q14,13 0,13 Q-14,13 -20,-5Z','#7E1F22',5.5),
 'noi1':p('M-12,-3 Q0,-7 12,-3 Q8,7 0,7 Q-8,7 -12,-3Z','#7E1F22',5.5),
 'noi2':p('M-14,-7 Q0,-13 14,-7 Q14,15 0,16 Q-14,15 -14,-7Z','#7E1F22',5.5)+'<path d="M-7,10 Q0,3 7,10 Q4,13.5 0,13.5 Q-4,13.5 -7,10Z" fill="#E07A6C"/>',
 'noi3':el(0,1,8,10,'#7E1F22',5.5),
 'so':el(0,4,12,16,'#7E1F22',6),
 'buon':ln('M-13,6 Q0,-7 13,6',w=6),
 'ma':ln('M-37,-13 Q-22,7 0,8 Q24,8 41,-17',c='#0B1618',w=7)+ln('M-42,-17 l8,7 M36,-20 l10,5',c='#0B1618',w=5)+ln('M-18,-1 l-2,10 M-4,3 l0,11 M11,3 l1,10 M25,-4 l4,9',c='#0B1618',w=4),
}
MUI=ln('M3,-8 C10,0 8,9 -3,9',w=6)
def toc(c):
    t=c['toc']; n=c['toc_kieu']; bg=c.get('toc_bong')
    if n=='thanh': return (p('M-104,6 C-126,-70 -78,-132 0,-132 C80,-132 124,-70 104,6 C98,34 -98,34 -104,6Z',t),
        p('M-97,14 C-108,-20 -118,-62 -88,-98 C-60,-130 -20,-138 14,-134 C34,-148 62,-142 72,-126 C112,-102 116,-40 98,12 C94,-14 88,-34 76,-46 C58,-34 36,-38 24,-54 C6,-40 -18,-40 -30,-54 C-52,-40 -82,-34 -97,14Z',t)+ln('M-66,-92 Q-34,-116 4,-114',c=bg or '#55433C',w=5))
    if n=='mot': return (p('M-98,4 C-114,-62 -70,-116 0,-116 C70,-116 114,-62 98,4 C90,22 -90,22 -98,4Z',t),
        p('M-95,-2 C-106,-70 -62,-118 -12,-118 C-22,-142 -6,-160 16,-156 C6,-148 8,-136 12,-124 C22,-140 40,-142 50,-134 C38,-130 34,-124 34,-114 C82,-102 106,-60 95,-2 C88,-30 74,-48 52,-56 C18,-66 -20,-66 -52,-56 C-76,-48 -88,-30 -95,-2Z',t)+ln('M-60,-84 Q-34,-100 -8,-100',c=bg or '#6A4A3B',w=5))
    if n=='ma': return (p('M-100,20 C-124,-70 -76,-132 0,-132 C76,-132 124,-70 100,20 C86,46 -86,46 -100,20Z',t)+p('M58,30 C86,2 136,14 134,56 C132,94 76,98 58,66Z',t)+ln('M76,44 Q104,32 112,58',c=bg or '#57404A',w=5),
        p('M-98,18 C-118,-70 -74,-132 0,-132 C74,-132 118,-70 98,18 C92,-22 62,-58 2,-84 C-58,-58 -92,-22 -98,18Z',t)+ln('M-70,-62 Q-42,-96 -6,-108 M30,-100 Q62,-84 78,-56',c=bg or '#57404A',w=5))
    if n=='batu': return (p('M-98,14 C-118,-66 -72,-124 0,-124 C72,-124 118,-66 98,14 C86,36 -86,36 -98,14Z',t),
        p('M-96,10 C-110,-60 -70,-116 0,-116 C70,-116 110,-60 96,10 C88,-22 58,-44 0,-58 C-58,-44 -88,-22 -96,10Z',t)+p('M-104,-26 C-110,-100 -60,-142 0,-142 C60,-142 110,-100 104,-26 C72,-60 36,-74 0,-76 C-36,-74 -72,-60 -104,-26Z','url(#ranDo)')+p('M94,-40 C120,-66 150,-56 156,-26 C134,-24 112,-24 98,-30Z','url(#ranDo)',7)+p('M96,-34 C122,-22 134,4 124,32 C106,20 94,0 90,-22Z','url(#ranDo)',7))
    if n=='toc_dai': # con gái / đàn bà trẻ: tóc dài xoã sau lưng, rẽ ngôi giữa
        return (p('M-102,20 C-126,-70 -76,-132 0,-132 C76,-132 126,-70 102,20 C112,70 116,120 98,164 C88,146 76,118 66,84 L-66,84 C-76,118 -88,146 -98,164 C-116,120 -112,70 -102,20Z',t)+ln('M-88,60 Q-96,100 -94,132 M88,60 Q96,100 94,132',c=bg or '#57404A',w=5),
            p('M-98,44 C-118,-66 -74,-132 0,-132 C74,-132 118,-66 98,44 C96,0 78,-50 4,-92 C-76,-50 -94,0 -98,44Z',t)+ln('M-66,-70 Q-40,-100 -8,-110 M28,-102 Q60,-88 76,-60',c=bg or '#57404A',w=5))
    if n=='be_gai': # bé gái: tóc ngang vai, mái bằng, hai chùm buộc
        b_=c.get('day_toc','#C9433F')
        return (p('M-104,-30 C-150,-44 -160,10 -140,52 C-126,40 -112,20 -100,0Z',t)+p('M104,-30 C150,-44 160,10 140,52 C126,40 112,20 100,0Z',t)+p('M-100,16 C-118,-66 -72,-118 0,-118 C72,-118 118,-66 100,16 C90,36 -90,36 -100,16Z',t),
            p('M-96,10 C-112,-66 -68,-120 0,-120 C68,-120 112,-66 96,10 C92,-14 88,-30 80,-42 C30,-50 -30,-50 -80,-42 C-88,-30 -92,-14 -96,10Z',t)+ln('M-58,-84 Q-30,-102 2,-102',c=bg or '#6A4A3B',w=5)+''.join(f'<circle cx="{x}" cy="-30" r="11" fill="{b_}" stroke="{K}" stroke-width="6"/>' for x in(-104,104)))
    if n=='dan_ong': # đàn ông trung niên: tóc ngắn chải lệch
        return (p('M-100,2 C-120,-68 -74,-126 0,-126 C74,-126 120,-68 100,2 C92,22 -92,22 -100,2Z',t),
            p('M-97,4 C-112,-66 -70,-130 -4,-130 C70,-134 114,-70 97,4 C94,-20 86,-40 70,-58 C30,-50 -20,-60 -44,-84 C-58,-62 -84,-40 -97,4Z',t)+ln('M-30,-108 Q10,-122 50,-104',c=bg or '#55433C',w=5))
    if n=='ong_gia': # ông già hói đỉnh, tóc bạc hai bên
        return (p('M-100,20 C-122,-24 -108,-64 -90,-70 C-60,-60 60,-60 90,-70 C108,-64 122,-24 100,20 C90,34 -90,34 -100,20Z',t),
            p('M-96,14 C-118,-16 -112,-60 -90,-68 C-78,-56 -80,-34 -86,-18Z',t)+p('M96,14 C118,-16 112,-60 90,-68 C78,-56 80,-34 86,-18Z',t)+ln('M-20,-84 Q2,-92 26,-84',c='#A77B5A',w=4))
    if n=='mo_qua': # đàn bà miền Bắc xưa: khăn vấn mỏ quạ
        k_=c.get('khan_mau','#26212B')
        return (p('M-108,40 C-128,-70 -78,-136 0,-136 C78,-136 128,-70 108,40 C96,86 60,104 0,108 C-60,104 -96,86 -108,40Z',k_),
            p('M-104,52 C-124,-66 -74,-134 0,-134 C74,-134 124,-66 104,52 C98,10 70,-44 0,-90 C-70,-44 -98,10 -104,52Z',k_)+ln('M-62,-84 Q-30,-112 0,-116 Q34,-112 64,-82',c=bg or '#4A4252',w=5)+p('M-40,82 Q0,104 40,82 L26,112 Q0,122 -26,112Z',k_,7))
    return (p('M-104,30 C-124,-70 -76,-132 0,-132 C76,-132 124,-70 104,30 C116,74 110,120 96,152 C90,118 78,96 64,84 L-62,84 C-74,100 -84,124 -90,162 C-112,120 -116,74 -104,30Z',t),
        p('M-100,44 C-120,-66 -72,-134 0,-134 C74,-134 120,-66 100,44 C98,62 94,72 88,80 C88,36 84,2 74,-26 C70,-12 64,-4 56,2 C54,-18 48,-32 38,-42 C34,-30 28,-22 18,-18 C18,-34 12,-46 4,-54 C-2,-36 -12,-26 -26,-20 C-24,-34 -28,-44 -34,-50 C-40,-32 -50,-18 -64,-10 C-64,-22 -66,-30 -70,-36 C-82,-8 -86,30 -88,88 C-96,74 -98,60 -100,44Z',t)+ln('M-62,-92 Q-32,-114 4,-114',c=bg or '#345459',w=5)
        +('' if not c.get('hoa_toc') else p('M40,-118 C42,-150 76,-164 98,-144 C98,-120 70,-102 40,-118Z','#5E9A4C',6)+p('M30,-124 C6,-146 18,-174 42,-178 C54,-156 50,-134 30,-124Z','#78B25C',6)+''.join(f'<ellipse cx="{60+a}" cy="{-112+b}" rx="12" ry="8" transform="rotate({r} {60+a} {-112+b})" fill="#B596DA" stroke="{K}" stroke-width="4"/>' for a,b,r in((0,0,20),(15,8,70),(2,16,-30),(-12,9,40)))+f'<circle cx="62" cy="-103" r="5" fill="#F6D65C"/>'))
MAT_MAT='M-94,-16 C-98,-70 -60,-98 0,-98 C60,-98 98,-70 94,-16 C108,22 92,62 42,76 C14,83 -14,83 -42,76 C-92,62 -108,22 -94,-16Z'
def dau(n,mat_='mo',may_='thuong',mieng_='thuong',fx=0,fy=0,ma=False,giot=True,chop=0,msy=1,tang=False,gia=False):
    c=dict(C[n]); lm=bool(c.get('la_ma')); nhap=ma and not lm; gia=gia or bool(c.get('gia'))
    if nhap: c['da']=DA_MA
    if ma or lm: mat_='ma' if mat_!='nham' else mat_; mieng_='ma' if mieng_=='thuong' else mieng_; may_='ma' if nhap else may_
    elif c.get('mat_gia') and mat_=='mo': mat_='gia'
    a,b=toc(c); brow=c.get('may_mau') or c['toc']
    nen=p(MAT_MAT,c['da'])
    if c.get('mat_gia'): nen+=ln('M-74,30 Q-62,38 -56,50 M74,30 Q62,38 56,50 M-22,-34 Q0,-40 22,-34',c='#A77B5A',w=4)
    dt=''
    if not(ma or lm):
        dt+=f'<ellipse cx="{-60+fx*.6}" cy="28" rx="15" ry="9" fill="#E0664E" opacity=".28"/><ellipse cx="{60+fx*.6}" cy="28" rx="15" ry="9" fill="#E0664E" opacity=".28"/>'
        if c.get('not_ruoi'): dt+=f'<circle cx="{26+fx}" cy="50" r="4" fill="{K}"/>'
        if c.get('tan_nhang'): dt+=''.join(f'<circle cx="{x+fx}" cy="{y}" r="2.8" fill="#B5754E"/>' for x,y in((-62,20),(-52,25),(-60,32),(54,22),(63,28)))
    else: dt+=ln('M-84,-8 q14,12 8,30 q10,8 6,20 M82,0 q-12,14 -6,28',c='#5E9189',w=4,e='opacity=".75"')
    f=dt
    wy=(-31 if c['toc_kieu'] in('thanh','batu') else -36) if mat_!='ma' else -44
    for side,s in(('trai',-1),('phai',1)):
        f+=g(f'may-{side}',may(may_,s,brow),f'translate({s*MAT+fx},{wy+fy})')
        f+=g(f'mat-{side}',mat('nham' if chop>.7 and mat_!='ma' else mat_,s),f'translate({s*MAT+fx:.2f},{-6+fy+chop*3:.2f}) scale(1,{max(.1,1-.9*chop) if (chop<=.7 or mat_=="ma") else 1:.3f})')
    f+=g('mui',MUI if mat_!='ma' else ln('M3,-5 C8,0 6,6 -3,6',c='#123036',w=5),f'translate({fx*1.25},{22+fy})')+g('mieng',MIENG[mieng_],f'translate({fx*1.15:.2f},{49+fy:.2f}) scale(1,{msy:.3f})')
    if gia: f+=ln('M-76,26 Q-64,36 -58,50 M76,26 Q64,36 58,50 M-26,-40 Q0,-47 26,-40 M-20,-52 Q0,-57 20,-52',c='#A77B5A',w=4)+p(f'M{-26+fx},38 Q{fx},28 {26+fx},38 Q{30+fx},46 {22+fx},44 Q{fx},36 {-22+fx},44 Q{-30+fx},46 {-26+fx},38Z','#D8D3C8',3.5)
    if c.get('rau')=='ria': f+=ln(f'M{-24+fx},36 Q{-8+fx},28 {fx},34 Q{8+fx},28 {24+fx},36',c=c.get('rau_mau',c['toc']),w=6)
    if c.get('rau')=='dai': f=f'<g transform="translate({fx},0)">'+p('M-34,60 Q-30,44 0,66 Q30,44 34,60 C36,110 14,150 0,164 C-14,150 -36,110 -34,60Z',c.get('rau_mau','#E9E5DA'),6)+ln('M-12,84 Q-10,118 -2,140 M12,84 Q10,118 2,140',c='#BDB7A8',w=3.5)+'</g>'+f
    if c.get('doi')=='non_la': b+=p('M0,-214 L172,-70 Q0,-24 -172,-70Z','#DDC288',8)+ln('M0,-206 L-92,-56 M0,-206 L-30,-48 M0,-206 L34,-48 M0,-206 L96,-56',c='#B2935A',w=4)+ln('M-116,-110 Q0,-82 116,-110',c='#B2935A',w=4)
    if c.get('doi')=='khan_xep': b+=p('M-102,-50 C-108,-104 -60,-136 0,-136 C60,-136 108,-104 102,-50 C60,-84 -60,-84 -102,-50Z','#1F1B26',8)+ln('M-92,-72 Q0,-124 92,-72 M-80,-92 Q0,-134 80,-92',c='#4B4458',w=5)
    if (ma or lm) and giot: b+=g('giot-nuoc',''.join(f'<path d="M{x},{y} q-9,14 0,20 q9,-6 0,-20z" fill="#BFF3E8" stroke="{K}" stroke-width="4"/>' for x,y in((-72,78),(66,84),(-4,90))))
    if tang: b+=p('M-101,-44 C-62,-78 62,-78 101,-44 L99,-18 C60,-52 -60,-52 -99,-18Z','#F3F0E4',7)+p('M96,-40 q26,8 30,44 l-16,4 q-4,-26 -20,-32Z','#F3F0E4',6)
    return g('toc-sau',a)+g('khuon-mat',nen)+g('net-mat',f)+g('toc-truoc',b),c
# ---- tay chân, thân ----
def cap(l,w,c,v=True): 
    return (ln(f'M0,0 L0,{l}',w=w+16) if v else '')+ln(f'M0,0 L0,{l}',c=c,w=w)
def tay(c,side,a1,a2,n,cam='',manh=False):
    s=-1 if side=='trai' else 1; ngan=bool(c.get('tay_ngan')); L1,L2=(48,44)
    q=f'translate(0,{L1}) rotate({a2})'
    ban=f'<circle r="15" fill="{c["da"]}" stroke="{K}" stroke-width="8"/>'
    if ngan: cang=cap(L2,17,c['da'])+g(f'ban-tay-{side}',cam+ban,f'translate(0,{L2+10})')
    else: cang=g(f'ban-tay-{side}',cam+ban,f'translate(0,{L2+20})')+f'<path d="M-15,0 L-22,{L2+4} Q0,{L2+15} 22,{L2+4} L15,0Z" fill="{c["ao"]}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'+ln(f'M-19,{L2-5} Q0,{L2+4} 19,{L2-5}',c=c['ao2'],w=6)
    w=32 if not ngan else 30
    mau=ln(f'M0,0 L0,{L1}',c=c['ao'],w=w) if not ngan else f'<path d="M-15,-4 L-21,{L1-2} Q0,{L1+9} 21,{L1-2} L15,-4Z" fill="{c["ao"]}"/>'+ln(f'M-19,{L1-9} Q0,{L1} 19,{L1-9}',c=c['ao2'],w=5)
    vien=ln(f'M0,0 L0,{L1}',w=w+16) if not ngan else f'<path d="M-15,-4 L-21,{L1-2} Q0,{L1+9} 21,{L1-2} L15,-4Z" fill="{K}" stroke="{K}" stroke-width="16" stroke-linejoin="round"/>'
    if manh:
        tran=ban; ban=''
        cg=cap(L2,17,c['da']) if ngan else cang.split('</g>',1)[1]
        return dict(canh=vien+mau,canhmau=mau,cang=cg,ban=tran,L1=L1,ban_y=L2+(10 if ngan else 20),ngan=ngan)
    if ngan: inn=g(f'cang-tay-{side}',cang,q)+g(f'canh-tay-{side}',vien+mau)
    else: inn=g(f'canh-tay-{side}-vien',vien)+g(f'cang-tay-{side}',cang,q)+g(f'canh-tay-{side}',mau)
    return g(f'tay-{side}',inn,f'translate({s*46},26) rotate({a1})')
def than(n,c):
    s=p('M-32,-12 C-54,4 -64,34 -68,74 L-74,146 Q0,164 74,146 L68,74 C64,34 54,4 32,-12Z',c['ao'])+ln('M-68,137 Q0,154 68,137',c=c['ao2'],w=9)
    k=c['ao_kieu']
    if k=='baba':
        s+=p('M-26,-12 L0,26 L26,-12Z',c['da'],7)+ln('M0,26 L0,148',w=5)+''.join(f'<circle cx="0" cy="{y}" r="6" fill="{K}"/>' for y in(48,80,112))+ln('M-52,100 h28 v26 M52,100 h-28 v26',w=5)
    elif k=='canh': s+=p('M-26,-12 L0,30 L26,-12Z',c['da'],7)+ln('M0,30 L0,148',w=5)+''.join(ln(f'M-9,{y} h18',c=c['ao2'],w=5) for y in(56,84,112))
    elif k=='the': s+=p('M-24,-12 L-4,14 L26,-10 L12,-16Z','#F1EBDD',6)+ln('M-4,14 Q30,30 50,70 L58,148',w=5)+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#C9A24A"/>' for x,y in((12,24),(36,46),(52,84)))
    elif k=='thun': s+=ln('M-30,-8 Q0,24 30,-8',c=c['ao2'],w=9)+ln('M-30,-8 Q0,30 30,-8',w=5)+p('M20,86 l32,-4 l4,30 l-33,5z','#C9613F',5)+ln('M26,78 l3,14 M40,76 l2,14 M18,104 l12,-2',c='#F6E7C2',w=3.6)
    else: s+=ln('M-30,-8 Q0,26 30,-8',w=5)+ln('M-46,60 q10,24 2,50 M-10,84 q8,26 -2,56 M36,66 q-8,30 4,60',c=c['ao2'],w=5)+'<path d="M-76,118 C-40,104 40,130 76,112 L79,145 Q0,162 -79,145Z" fill="#3E6A60" opacity=".45"/>'
    return s
def khan(n):
    s=''
    if n=='co': s+=g('khan-ran',p('M-46,-14 C-24,10 24,10 46,-14 C58,0 50,20 30,27 C10,34 -14,34 -32,27 C-52,20 -58,0 -46,-14Z','url(#ran)',7)+p('M16,26 C28,50 32,80 26,108 L-2,102 C6,74 4,50 -4,30Z','url(#ran)',7)+ln('M3,108 l-2,11 M12,110 l-1,11 M21,111 l0,11',c='#F0E8D8',w=4))
    if n=='vai': s+=g('khan-ran',p('M-64,10 C-52,-10 -36,-14 -24,-8 C-34,40 -38,90 -34,128 L-72,122 C-74,80 -72,40 -64,10Z','url(#ran)',7))
    return s
def chan(n,c,dang):
    q=c['quan'];da=c['da']
    if dang=='ngoi':
        return p('M-66,128 C-120,132 -140,160 -128,180 C-112,200 112,200 128,180 C140,160 120,132 66,128Z',q)+p('M-8,176 C-40,160 -84,162 -96,176 C-100,192 -60,198 -8,192Z',da,7)+p('M8,176 C40,160 84,162 96,176 C100,192 60,198 8,192Z',da,7)
    if dang=='quy':
        return p('M-70,124 C-104,140 -106,186 -84,192 L84,192 C106,186 104,140 70,124Z',q)+ln('M0,150 L0,190',w=5)
    return ''.join(g(f'chan-{sd}',(p('M-17,38 L-17,60 L17,60 L17,38Z',da,7) if c.get('chan_tran') else '')+p(f'M{-20-6*(s<0)},64 C{-22-6*(s<0)},50 {22+6*(s>0)},50 {20+6*(s>0)},64 Q{s*3},72 {-20-6*(s<0)},64Z',da,7)+p('M-31,-14 L-30,48 Q0,55 30,48 L31,-14Z',q),f'translate({s*33},146)') for sd,s in(('trai',-1),('phai',1)))
def nv(n,dang='dung',tt=None,tp=None,camt='',camp='',nghieng=0,ngua=0,tay_truoc=True,phai_tren=False,**f):
    if tt is None and tp is None: tay_truoc=False
    tt=tt or (27,-19); tp=tp or (-27,19)
    d,c=dau(n,**f); s=c['cao']; h=1 if s>.8 else .93
    P=tay(c,'phai',*tp,n,camp); A=tay(c,'trai',*tt,n,camt)+('' if phai_tren else P)
    b=g('chan',chan(n,c,dang))+g('than',than(n,c)); b=(b+A if tay_truoc else A+b)+khan(c.get('khan'))
    return f'<g class="nv"><g transform="scale({s})"><g transform="rotate({ngua} 0 170)">{b}</g></g><g transform="rotate({ngua} 0 {170*s})">'+g('dau',d,f'rotate({nghieng}) translate(0,{-70*h}) scale({h})')+'</g>'+(f'<g transform="scale({s})">{P}</g>' if phai_tren else '')+'</g>'

DAY={'dung':214,'ngoi':196,'quy':196}
def dat(n,x,y,s=1,flip=False,e='',**k):
    o=DAY[k.get('dang','dung')]*C[n]['cao']
    return f'<g transform="translate({x},{y}) scale({-s if flip else s},{s}) translate(0,{-o})" {e}>{nv(n,**k)}</g>'
def mat_rieng(n,x,y,s,**k): return f'<g transform="translate({x},{y}) scale({s})">{dau(n,**k)[0]}</g>'
