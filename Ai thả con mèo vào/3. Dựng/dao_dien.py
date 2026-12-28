"""Đạo diễn chung: lời lấy thẳng từ kich-ban.md, góc máy khai theo cụm chữ trong canh_cau.py."""
import re,math,random,os
from dien import *
import canh,ron
from nhanvat import K,p,ln,el,C as NV

# ================= LỜI =================
KB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','1. Truyện','kich-ban.md')
VAI_TEN={'Cái xác':'XAC','Bà':'BA','Mẹ':'ME','Chú Lộc':'LOC','Cụ Khán':'CU','Khang':'KHANG','Thím Hợi':'HOI','Người khiêng':'KHIENG'}
def _nhai(vai,mo_ta):   # cái xác nhại giọng người khác
    if vai!='XAC': return vai
    for k,v in (('giọng chú','XAC_LOC'),('giọng cụ','XAC_CU'),('giọng mẹ','XAC_ME'),('giống thật','XAC_BA'),('như thật','XAC_BA'),('ngái ngủ','XAC_BA')):
        if k in mo_ta: return v
    return vai
def _vai(ten,c):
    if ten not in VAI_TEN: raise SystemExit('Vai lạ: '+ten)
    return VAI_TEN[ten]
def _cat(s,toi):
    r=[]
    for c in re.findall(r'[^.?!…]+[.?!…]*',s):
        c=c.strip()
        while len(c)>toi:
            cho=[m.end() for m in re.finditer(r'[,;:]',c[:-8]) if 14<m.end()<=toi] or [m.start() for m in re.finditer(' ',c[:-8]) if m.start()<=toi]
            if not cho: break
            k=min(cho,key=lambda q:abs(q-min(toi,len(c)/2))); r.append(c[:k].strip()); c=c[k:].strip()
        if c: r.append(c)
    return r
def _gop(ds,toi):
    r=[]
    for c in ds:
        if r and len(r[-1])+len(c)+1<=toi: r[-1]+=' '+c
        else: r.append(c)
    return r
NHAC_={'ấm':'am','drone trầm':'tram','căng':'cang','im lặng':'im'}
def doc_doan(n,toi=None):
    txt=open(KB,encoding='utf8').read(); than=re.split(r'^## Đoạn (\d+) .*$',txt,flags=re.M); than=than[than.index(str(n))+1]
    LOI=[]; SC=[]; NH=[]; SFX=[]; cid=None; nhac='am'; cho=[]; moi_=False
    for dg in than.split('\n'):
        m=re.match(r'\[([^\]]*)\]\s*(.*)',dg.strip())
        if not m: continue
        the,loi=m[1],m[2].strip()
        if the=='NHẠC': nhac=NHAC_.get(loi.split(',')[0].strip(),nhac)
        elif the.startswith('CẢNH'): cid=int(re.search(r'\d+',the)[0]); moi_=True
        elif the=='SFX': cho.append(loi)
        elif the=='KỂ' or the.startswith('THOẠI'):
            q=the.split('|'); vai='KE' if the=='KỂ' else _nhai(_vai(q[1].strip(),cid),q[2] if len(q)>2 else '')
            them={}
            if len(q)>2 and ('thì thào' in q[2] or 'sát tai' in q[2]): them={'kg':'ap'}
            for i,c in enumerate(_gop(_cat(loi,110),110)):
                nghi=(1.7 if cho else (.9 if moi_ and i==0 else (.35 if i else .5)))
                LOI.append((vai,'|'.join(_gop(_cat(c,46),46)),nghi,them)); SC.append(cid); NH.append(nhac)
                if cho: SFX.append((len(LOI)-1,cho)); cho=[]
                moi_=False
    if toi: LOI,SC,NH,SFX,cho=LOI[:toi],SC[:toi],NH[:toi],[x for x in SFX if x[0]<toi],[]
    return LOI,SC,NH,SFX,cho

# ================= ÁNH SÁNG =================
def _mt(i,v): return f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feColorMatrix values="{v} 0 0 0 1 0"/></filter>'
LOC=(_mt('f_dem','.54 0 0 0 0  0 .62 0 0 0  0 0 .8 0 .02 ')+_mt('f_lua','.98 0 0 0 .02  0 .8 0 0 0  0 0 .64 0 0 ')+_mt('f_am','1 0 0 0 0  0 .9 0 0 0  0 0 .76 0 0 ')
    +_mt('f_som','.8 .05 .02 0 0  .03 .78 .05 0 0  .03 .08 .76 0 .01 ')+_mt('f_lanh','.3 .42 .08 0 0  .26 .52 .1 0 .01  .28 .46 .26 0 .04 '))
def anh_sang(bg):
    if bg in('buong','buong_mo','cua','ban','nong','bep','leu'): return 'lua'
    if bg in('hien','hien_mo','lang','san_ngay','dong','dong_mo','mo','de','mo'): return 'som'
    if bg=='tranh': return 'am'
    return 'dem'
AMB_BG=dict(san='dem_lang',san_ngay='ban_ngay',ngo='mua_ngoai',ban='buong_mua',xa='xa_mua',mai='xa_mua',leu='dem_lang',dong='ban_ngay',dong_mo='ban_ngay',mo='ban_ngay',de='ban_ngay',chuong='dem_lang',tranh='dem_lang',bep='buong_mua',ngoai_cua='mua_ngoai',nong='buong_mua',buong='buong_mua',buong_mo='buong_mua',gam='buong_mua',cua='cua_mua',lang='mua_ngoai',hien='hien_mua',hien_mo='hien_mua',toi='buong_mua')
def AMB_CUA(bg): return AMB_BG.get(bg,'buong_mua')
# tiếng nền riêng: mưa phùn làng Bắc Bộ (doan.py phải nhập AMB_THEM để am.py thấy)
AMB_THEM={'dem_lang':dict(de=-12,gio=-14),'ban_ngay':dict(chim=-10,gio=-14),'xa_mua':dict(mua=-3,gio=-9),'buong_mua':dict(mua=-9,lua=-10,gio=-14),'cua_mua':dict(mua=-4,gio=-10),'mua_ngoai':dict(mua=-2,gio=-8),'hien_mua':dict(mua=-7,gio=-10,de=-20)}
F=ron.DEFS+LOC

# ================= KHUNG GÓC MÁY =================
W_,H_=1920,1080
def _ve(x,t,a,b): return x(t,a,b) if callable(x) else x
def goc(bg,than,c0=(1.02,960,540),c1=(1.11,960,540),d='',tren=None,rungm=None,amb=None):
    """than(t,a,b) -> svg; tren: lớp phủ (svg hoặc hàm)"""
    def f(t,a,b):
        u=em((t-a)/(b-a)); cam=may(u,c0,c1)
        if rungm is not None: r=rung_(t,a+rungm,9); cam=(cam[0],cam[1]+r*math.sin(t*70),cam[2])
        o={'tren':ron.toi_goc()+(_ve(tren,t,a,b) if tren is not None else '')}
        return bg,giu(*cam),F+DD+d,than(t,a,b),o
    f.bg=bg; f.amb=amb; return f
def suong_(t,y=930,o=.14): return troisuong(t,y,o)
def cg(c0=1.02,c1=1.11,x=960,y=540,x1=None,y1=None): return (c0,x,y),(c1,x if x1 is None else x1,y if y1 is None else y1)

# ---------- người ----------
def _mieng(vai,t): return min(1.0,1.7*am(vai,t)) if vai else 0.0
def nguoi1(t,a,b,q,ls):
    """một người trong cảnh. q: n,x,y,s,bieu,vai,tt,tp,dang,flip,nghieng,di=(x0,x1),run,lung,nam,opa,lech,liec"""
    q=dict(q); n=q.pop('n'); x=q.pop('x'); y=q.pop('y'); s=q.pop('s',1.2); vai=q.pop('vai',None); di=q.pop('di',None)
    run=q.pop('run',0); lung=q.pop('lung',False); nam=q.pop('nam',None); opa=q.pop('opa',1); den=q.pop('den',None); ls=q.pop('loc',ls)
    tt=q.pop('tt',(14,-8)); tp=q.pop('tp',(-14,8)); bieu=q.pop('bieu','thuong'); ng=q.pop('nghieng',0); liec=q.pop('liec',0); dang=q.pop('dang','dung'); flip=q.pop('flip',False)
    if di:
        v=kep((t-a)/max(.1,(b-a))); x=di[0]+(di[1]-di[0])*v; y-=abs(math.sin(t*5.6))*9*s
        k=math.sin(t*5.6)*16; tt=(tt[0]+k,tt[1]); tp=(tp[0]+k,tp[1])
    x+=run*math.sin(t*41); ng+=1.3*math.sin(t*1.7+x*.01)
    if lung: m=nguoi_lung(t,n,0,0,1.0); m=f'<g transform="translate({x},{y}) scale({s})">{m}</g>'
    else:
        m=ron.nguoi(n,x,y,s,tt=tt,tp=tp,nghieng=ng,flip=flip,dang=dang,bieu=bieu,mo_mieng=_mieng(vai,t) if vai else None,liec=liec,chop=chop(t,int(abs(x))%50+7),fx=q.pop('fx',0),fy=q.pop('fy',0),**q)
    if nam is not None: m=f'<g transform="rotate({nam} {x} {y})">{m}</g>'
    m=f'<g filter="url(#f_{ls})" opacity="{opa}">{m}</g>'
    bong=el(x,y+4,78*s,14*s,'#000',0,'opacity=".34"') if nam is None else ''
    return bong+m
def g_bui(c,x,y,s): return f'<g transform="translate({x},{y}) rotate({c.get("lech",0)}) scale({s})">'+p('M-40,16 C-52,-30 -26,-56 2,-56 C36,-56 52,-26 40,16Z',c['toc'],7)+ln('M-26,-6 Q0,-34 28,-6',c='#5A5058',w=4)+('' if c.get('khong_tram') else ln('M-50,-4 L52,-18',c='#D8DCDC',w=6))+'</g>'
def nguoi_lung(t,n,x,y,s):
    """người ngồi quay lưng, chân ở (0,0)"""
    c=NV[n]; toc,ao,vien,quan=c['toc'],c['ao'],c['ao2'],c['quan']
    m=f'<g transform="translate({x},{y+1.6*tho(t)}) scale({s})">'+el(0,4,130,20,'#000',0,'opacity=".4"')+p('M-96,0 C-116,-26 -72,-48 0,-48 C72,-48 116,-26 96,0Z',quan,8)
    m+=p('M-44,-178 C-78,-148 -86,-80 -78,-30 Q0,-8 78,-30 C86,-80 78,-148 44,-178Z',ao,9)+ln('M-76,-46 Q0,-22 76,-46',c=vien,w=9)
    if c.get('toc_kieu')=='tang_cau': m+=g_bui(c,0,-322,1.0)
    if c.get('toc_kieu') in('toc_dai','ma'): m+=p('M-74,-250 C-92,-170 -76,-90 -54,-60 Q0,-40 54,-60 C76,-90 92,-170 74,-250Z',toc,8)
    da='#D8A887'
    m+=p('M-24,-196 h48 v30 h-48Z',da,6)+el(-78,-228,13,19,da,6)+el(78,-228,13,19,da,6)
    m+=f'<g transform="translate(0,-238)">'+p('M-76,20 C-92,-56 -50,-90 0,-90 C50,-90 92,-56 76,20 C80,46 62,62 44,58 C20,66 -20,66 -44,58 C-62,62 -80,46 -76,20Z',toc,8)+ln('M0,-84 Q-5,-24 0,22',c='#4A3A40',w=4)
    if c.get('rau')=='dai': m+=p('M-60,44 Q-70,70 -48,76 Z M60,44 Q70,70 48,76Z',c.get('rau_mau','#D8D3C8'),4)
    m+=ln('M26,-88 C74,-80 92,-40 78,16',c='#A8CCDC',w=6,e='opacity=".6"')
    m+='</g>'+ln('M50,-176 C80,-146 86,-84 80,-36',c='#A8CCDC',w=6,e='opacity=".6"')+ln('M-50,-176 C-80,-146 -86,-84 -80,-36',c='#A8CCDC',w=5,e='opacity=".35"')
    return m+'</g>'
def T(bg,ds=(),c0=(1.02,960,540),c1=(1.11,960,540),sau=None,truoc=None,suong=None,tren=None,loc=None,amb=None):
    """toàn/trung cảnh: truoc(t,a,b) vẽ sau lưng người, sau(t,a,b) vẽ trước người"""
    ls=loc or anh_sang(bg)
    def than(t,a,b):
        s=_ve(truoc,t,a,b) if truoc else ''
        for q in ds: s+=nguoi1(t,a,b,q,ls)
        if sau: s+=_ve(sau,t,a,b)
        if suong: s+=suong_(t,suong[0],suong[1])
        return s
    return goc(bg,than,c0,c1,tren=tren,amb=amb)
def vai_ao(n,x,y,s):
    c=NV[n]
    return (f'<g transform="translate({x},{y}) scale({s/3.4:.3f})">'+p('M-640,330 C-470,190 -200,250 0,236 C220,220 520,200 690,330 C720,520 760,900 780,1500 L-740,1500 C-720,900 -690,520 -640,330Z',c['ao'],10)
        +ln('M-250,270 Q0,420 250,265',c=c['ao2'],w=26)+ln('M-420,360 q70,140 40,260 M430,340 q-60,150 -30,270',c='#0B0A0E',w=9)+(''.join(el(0,q,24,20,'#D8DCDC',7) for q in range(330,1300,120)) if c.get('com') else ln('M0,300 V1400',c=c['ao2'],w=12))+(''.join(ln(f'M{a},{y0} q{dx*3},60 {dx*5},{150+(i*37)%60}',c=('#B0262E' if i%2 else '#7E1620'),w=10) for a,y0 in((-80,352),(80,352)) for i,dx in enumerate((-10,-6,-2,2,6,10)))+''.join(el(a,352,44,26,'#E0B23E',8)+ln(f'M{a-28},352 h56',c='#8A5E16',w=6) for a in(-80,80)) if c.get('dao') else '')+'</g>')
def C(n,bieu='thuong',bg='bepron',vai=None,s=3.3,x=960,y=500,rot=0,c0=(1.02,960,540),c1=(1.11,960,540),liec=0,sau=None,truoc=None,loc=None,run=0,lech=0,doi=None,tren=None,kia=None,amb=None):
    """cận mặt một người (môi theo giọng vai). doi=(tỉ lệ thời gian, nét mới)"""
    ls=loc or anh_sang(bg)
    if NV[n].get('toc_kieu')=='tang_cau': y+=46
    def than(t,a,b):
        bb=doi[1] if doi and (t-a)/(b-a)>doi[0] else bieu
        dx=run*math.sin(t*47); dy=run*math.cos(t*39)+3*tho(t)
        head=ron.mat_nguoi(n,bieu=bb,mo_mieng=_mieng(vai,t),liec=liec+(2.5*math.sin(t*1.9) if not vai else 0),chop=chop(t,len(n)*13+int(a)%17),lech=lech)
        m=vai_ao(n,x,y,s)+f'<g transform="translate({x+dx:.1f},{y+dy:.1f}) scale({s},{s*1.08:.3f}) rotate({rot+1.2*nhieu(t,.3,len(n))+2.5*(am(vai,t) if vai else 0):.2f})">{head}</g>'
        g_=(_ve(truoc,t,a,b) if truoc else '')+f'<g filter="url(#f_{ls})">{m}</g>'
        if sau: g_+=_ve(sau,t,a,b)
        return g_
    return goc(bg,than,c0,c1,tren=tren,amb=amb)
def V(bg,ve,x=960,y=620,s=1.0,c0=(1.03,960,540),c1=(1.15,960,540),loc=None,sang=None,tren=None,rungm=None,amb=None):
    """cận đồ vật: ve(t,u) vẽ quanh gốc (0,0); u = giây từ đầu góc máy. sang=(màu,độ) quầng sáng sau đồ vật"""
    ls=loc if loc is not None else anh_sang(bg)
    def than(t,a,b):
        g_=''
        if sang: g_+=f'<ellipse cx="{x}" cy="{y}" rx="640" ry="430" fill="{sang[0]}" opacity="{sang[1]}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
        m=f'<g transform="translate({x},{y}) scale({s})">{ve(t,t-a)}</g>'
        return g_+(f'<g filter="url(#f_{ls})">{m}</g>' if ls else m)
    return goc(bg,than,c0,c1,tren=tren,rungm=rungm,amb=amb)
def DEN(chu=None,bg='toi'):
    """màn tối, thêm sương mỏng"""
    return goc(bg,lambda t,a,b:suong_(t,620,.07)+suong_(t+20,820,.05),(1.0,960,540),(1.06,960,540))

# ================= CẮT CẢNH =================
def _chu(s): return re.findall(r'\w+',s.lower())
def _phong(f,a0,k):
    """nửa sau của một cảnh dài: cùng hình, máy quay áp sát hơn (giữ nguyên nhịp chuyển động)"""
    def g(t,a,b):
        n,c,d,s,o=f(t,a0,b); return n,giu(c[0]*k,c[1],c[2]-14),d,s,o
    g.bg=f.bg; g.amb=f.amb; return g
def _theo_cau(M,ds,SC,NH,LOI,dau_):
    """cắt cảnh theo canh_*.py. Khóa là SỐ CẢNH trong kịch bản (vào đúng lúc đọc câu đầu của cảnh)
    hoặc cụm chữ (vào khi đọc tới cụm đó); 'cụm+0.3' = sau khi đọc xong cụm 0,3 giây."""
    import json,sys; from nap import RA
    W=[(w,b,k) for v,c,b,k in json.load(open(RA+'/dong.json'))['tu'] for w in _chu(c)]
    dem=[0]
    for x in LOI: dem.append(dem[-1]+len(_chu(x[1].replace('|',' '))))
    ra=[]; i=0
    for cum,f in ds:
        if isinstance(cum,int):
            if cum not in SC: continue
            i=dem[SC.index(cum)]
            if i>=len(W): break
            t0=W[i][1]-.15
        else:
            c,_,tre=cum.partition('+'); q=_chu(c); n=len(q)
            j=next((j for j in range(i,len(W)-n+1) if [w[0] for w in W[j:j+n]]==q),None)
            if j is None: raise SystemExit(f'Không thấy cụm chữ “{c}” (sau chữ thứ {i}) trong lời kể')
            i=j+1; t0=(W[j+n-1][2]+float(tre)) if tre else W[j][1]-.12
        if not ra: t0=0
        elif t0-ra[-1][0]<.75: continue
        ra.append((t0,f))
    while len(ra)>1 and M.tong-ra[-1][0]<.75: ra.pop()
    r=[]
    for (a,f),(b,_) in zip(ra,ra[1:]+[(M.tong,None)]):
        if b-a>5.4:
            moc=[w[1]-.1 for w in W if a+2.0<w[1]<b-1.8]
            if moc:
                m=min(moc,key=lambda x:abs(x-(a+b)/2)); r+=[(a,f),(m,_phong(f,a,1.16))]; continue
        r.append((a,f))
    out=[]
    for a,f in r:
        k=max([k for k in dau_ if dau_[k][0]<=a+.6] or [0])
        out.append((a,f,f.amb or AMB_CUA(f.bg),NH[k]))
    return out
# tiếng động theo nhãn [SFX] của kịch bản: (tệp, to, lệch trái/phải, giây so với đầu câu)
SFX_={'mèo gào':[('meo_gao',.15,-.2,-1.35)],'ngoáy trầu cạch cạch':[('ngoay_trau',.17,0,-1.1),('ngoay_trau',.14,0,.9)],'ngoáy trầu':[('ngoay_trau',.17,0,-1.1)],
 'vật kim loại lăn':[('thau',.07,.3,-.9),('thau',.04,.4,-.5)],'cuốc đất':[('cuoc',.15,-.1,-1.4),('cuoc',.13,-.1,-.6)],'mèo gừ':[('meo_gu',.11,0,-1.2)],
 'gỗ giường kẽo kẹt':[('ket',.13,-.2,-1.0)],'vỏ trứng nứt':[('nut_co',.14,0,-.5)],'chó tru':[('cho',.09,.5,-1.5)],'cào vải sột soạt':[('sot',.13,.2,-1.0),('sot',.11,.2,-.4)],
 'hơi thở':[('tho_so',.09,.3,-1.3)],'móng cào vách':[('sot',.14,-.7,-1.5),('sot',.14,0,-.9),('sot',.14,.7,-.3)],'tim đập':[('tim',.17,0,-1.4),('tim',.19,0,-.7)],
 'gõ chiếu':[('go',.08,0,-.7),('go',.08,0,-.3)],'hít hơi dài':[('hit',.17,0,-1.3)],'gậy gõ cửa':[('go',.15,0,-1.4),('go',.15,0,-1.0),('go',.15,0,-.6)],
 'trống mõ xa':[('mo',.08,.4,-1.3),('mo',.08,.4,-.8),('mo',.08,.4,-.3)],'vỗ hai cái':[('go_khe',.14,0,-.9),('go_khe',.14,0,-.45)],'ngáy khẽ':[('ngay',.11,0,-1.3),('ngay',.09,0,2.6)],
 'gỗ gãy':[('tre_ket',.19,.2,-1.0),('nut_co',.16,.2,-.45)],'sấm':[('sam',.2,.2,-1.2)],'lược sừng chải tóc':[('sot',.11,0,-1.1),('sot',.09,0,-.5)],'then gỗ kéo':[('tre_ket',.16,0,-1.3)],
 'gõ chậu thau dồn':[('thau',.17,0,-1.5),('thau',.17,0,-1.15),('thau',.18,0,-.8),('thau',.18,0,-.45),('thau',.19,0,-.12)],'vải quật':[('vai',.18,0,-.8)],
 'cuốc chạm sành':[('cuoc',.13,0,-1.0),('go',.14,0,-.45)],'chum sành vỡ':[('sanh',.2,0,-1.2)],'giường gỗ kẽo kẹt':[('ket',.13,0,-1.1)],'đèn phụt tắt':[('tat',.14,0,-.5)],
 'gà gáy':[('ga',.13,.3,-1.5)],'mưa đổ mạnh':[('mua_hien',.16,0,-1.5)],'diêm xòe':[('diem',.16,0,-.8)],'ngói rơi vỡ':[('sanh',.11,-.3,-.9)],'tiếng ru xa':[],
 'cổ kêu răng rắc':[('nut_co',.17,0,-.9),('nut_co',.15,0,-.45)],'giọt nước':[('giot',.2,0,-.7)],'nắp gỗ đóng':[('go',.2,0,-.8),('tum',.14,0,-.75)],
 'đập thình thình':[('tum',.17,0,-1.3),('tum',.17,0,-.8),('tum',.18,0,-.3)],'gõ quan tài':[('go_khe',.16,0,-1.5),('go_khe',.16,0,-1.1)],'ho sặc':[('ho',.15,.2,-1.2)],
 'cối đá đặt xuống':[('tum',.2,0,-.9)],'im bặt':[],'trống đám ma chậm':[('trong_ma',.11,0,-1.6),('trong_ma',.09,0,2.6)],'mưa rơi':[('mua_hien',.09,0,-1.4)],'then gỗ':[('tre_ket',.14,0,-1.0)],
 'hơi thở lạnh':[('tho_so',.11,-.3,-1.3)],'móng cào gỗ':[('sot',.15,0,-1.4),('sot',.13,0,-.8)],'vỡ lớp niêm':[('nut_co',.17,0,-.8)],
 'gõ nan tre':[('go_khe',.13,0,-.9),('sot',.1,0,-.4)],'tiếng guốc':[('buoc',.1,.4,-1.3),('buoc',.1,.4,-.7)],'gà gáy xa':[('ga',.06,.5,-1.3)]}
def lam(so,toi=None):
    LOI,SC,NH,SFX,cuoi=doc_doan(so,toi)
    def _dau(M):
        d={}
        for s in M.PD: d.setdefault(s['doan'],[]).append(s['bd'])
        return d
    def canh_(M):
        from canh_cau import CAU
        if so not in CAU: raise SystemExit(f'Đoạn {so} chưa có góc máy trong canh_cau')
        return _theo_cau(M,CAU[so],SC,NH,LOI,_dau(M))
    def tieng(M):
        r=[]
        from canh_cau import TIENG
        if so not in (1,2):   # đoạn 1-2 khai tiếng tay; các đoạn sau lấy theo nhãn [SFX]
            d=_dau(M)
            for k,ds in SFX:
                for ten_sfx in ds:
                    if ten_sfx not in SFX_: print('  chưa có tiếng cho nhãn SFX:',ten_sfx)
                    r+=[(ten,d[k][0]+lech,to,lr) for ten,to,lr,lech in SFX_.get(ten_sfx,[]) if k in d]
        if so in TIENG:
            import json; from nap import RA
            W=[(w,b_) for v,c,b_,k in json.load(open(RA+'/dong.json'))['tu'] for w in _chu(c)]
            for cum,tre,ten,to,lr in TIENG[so]:
                q=_chu(cum); j=next((j for j in range(len(W)) if [w[0] for w in W[j:j+len(q)]]==q),None)
                if j is None: raise SystemExit(f'TIENG: không thấy cụm chữ “{cum}”')
                r.append((ten,W[j][1]+tre,to,lr))
        return [(x[0],max(.05,min(x[1],M.tong-.3)),*x[2:]) for x in r]
    return LOI,canh_,tieng,lambda M:[]
