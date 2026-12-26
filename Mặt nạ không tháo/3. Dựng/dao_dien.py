"""Đạo diễn chung: lời lấy thẳng từ kich-ban.md, góc máy khai theo cụm chữ trong canh_cau.py."""
import re,math,random,os
from dien import *
import canh,ron
from nhanvat import K,p,ln,el,C as NV

# ================= LỜI =================
KB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','1. Truyện','kich-ban.md')
VAI_TEN={'Mẹ':'ME','Thầy':'THAY','Phú':'PHU','Cái mặt':'MAT','Bà Mẩy':'BAMAY','Thầy cả Tẩn':'THAYCA','Trưởng bản':'LANG','Người không mặt':'KHONG','Lìn':'LIN'}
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
def doc_doan(n):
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
            q=the.split('|'); vai='KE' if the=='KỂ' else _vai(q[1].strip(),cid)
            them={}
            if len(q)>2 and ('thì thào' in q[2] or 'sát tai' in q[2]): them={'kg':'ap'}
            for i,c in enumerate(_gop(_cat(loi,110),110)):
                nghi=(1.7 if cho else (.9 if moi_ and i==0 else (.35 if i else .5)))
                LOI.append((vai,'|'.join(_gop(_cat(c,46),46)),nghi,them)); SC.append(cid); NH.append(nhac)
                if cho: SFX.append((len(LOI)-1,cho)); cho=[]
                moi_=False
    return LOI,SC,NH,SFX,cho

# ================= ÁNH SÁNG =================
def _mt(i,v): return f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feColorMatrix values="{v} 0 0 0 1 0"/></filter>'
LOC=(_mt('f_dem','.54 0 0 0 0  0 .62 0 0 0  0 0 .8 0 .02 ')+_mt('f_lua','.98 0 0 0 .02  0 .76 0 0 0  0 0 .58 0 0 ')+_mt('f_am','1 0 0 0 0  0 .9 0 0 0  0 0 .76 0 0 ')
    +_mt('f_ngay','.88 .06 .02 0 0  .03 .85 .03 0 0  .02 .05 .78 0 0 ')+_mt('f_chieu','.94 0 0 0 .02  0 .7 0 0 0  0 0 .6 0 0 ')+_mt('f_som','.8 .05 .02 0 0  .03 .78 .05 0 0  .03 .08 .76 0 .01 ')
    +_mt('f_lanh','.3 .42 .08 0 0  .26 .52 .1 0 .01  .28 .46 .26 0 .04 '))
def anh_sang(bg):
    if bg in('nha_dao','vach','nha_dao_mo'): return 'lua'
    if bg in('nen_chieu',): return 'am'
    if bg in('san2_chieu',): return 'chieu'
    if bg in('ban','ben_nuoc','rung_tre','hoc','suoi_lu','luy_tre','trang_','bac_ngay'): return 'som'
    if bg in('san2','bai','nha_ngay'): return 'ngay'
    return 'dem'
AMB_BG=dict(nha_dao='nha_dem',nha_dao_mo='nha_dem',vach='nha_dem',nen_chieu='nha_dem',nhabep='nha_dem',haiben='nha_dem',cua='nha_dem',san_tre='nha_dem',bep_am='trong_nha',nha_ngay='ngay_kho',ban='ngay',san2='ngay',bai='ngay',suoi_lu='ngay_nuoc',ben_nuoc='ngay_nuoc',rung_tre='rung_mua',hoc='rung_im',
    luy_tre='ngay',trang_='rung_im',bac_ngay='ngay',rung_tre_dem='rung_dem',hoc_dem='rung_dem',hoc_trong='rung_im',dau_ban='dem_kho',toi='nha_dem',san2_rang='dem_kho',san2_chieu='ngay_kho')
def AMB_CUA(bg): return AMB_BG.get(bg,'dem_kho')
# lớp tiếng nền riêng của làng mùa khô (doan.py phải nhập AMB_THEM để am.py thấy)
AMB_THEM={'dem_kho':dict(de=0,gio=1),'nha_dem':dict(lua=-6,de=-12),'ngay_kho':dict(chim=-3,gio=-2),'gio_kho':dict(gio=3,chim=-12),'rung_mua':dict(chim=-8,gio=0),'rung_im':dict(gio=-9)}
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

# ---------- tượng ----------
def TG(bg,x=960,y=900,s=1.2,tay='che',c0=(1.02,960,540),c1=(1.14,960,540),mo=None,moi=True,dung=0,quay=0,sau=None,truoc=None,suong=(960,.14),loc=None,tren=None,flip=False,amb=None):
    """tượng. mo: None = mắt tối, số = mở mắt ở (mo) giây sau đầu góc. dung/quay: số hoặc (từ,đến,giây bắt đầu,giây dài)"""
    def gt(v,t,a):
        if isinstance(v,tuple): return v[0]+(v[1]-v[0])*em((t-a-v[2])/v[3])
        return v
    def than(t,a,b):
        m=0 if mo is None else kep((t-a-mo)/.14)
        g_=_ve(truoc,t,a,b) if truoc else ''
        tg=ron.tuong(x,y,s,tay=tay,moi=moi,mat_mo=m,dung=gt(dung,t,a),quay=gt(quay,t,a),flip=flip,vien=(loc or anh_sang(bg)) in('dem','lanh'))
        g_+=f'<g filter="url(#f_{loc})">{tg}</g>' if loc else tg
        if sau: g_+=_ve(sau,t,a,b)
        if suong: g_+=suong_(t,suong[0],suong[1])
        return g_
    return goc(bg,than,c0,c1,tren=tren,amb=amb)

# ---------- ma ----------
def ma_ve(t,x,y,s,vai=None,tay='buong',cui=1,sang=0,ngoi=False,flip=False,mieng=None):
    mm=mieng if mieng is not None else (min(1.0,.12+1.5*am(vai,t)) if vai else .1)
    return ron.ma_doi(x,y+4*math.sin(t*1.3),s,tay=tay,cui=cui,sang=sang,mieng=mm if cui<1 else 0,ngoi=ngoi,flip=flip)
SANG_MA='<filter id="sang" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="linear" slope="1.45"/><feFuncG type="linear" slope="1.5"/><feFuncB type="linear" slope="1.56"/></feComponentTransfer></filter>'
def DAUMA(bg='thang_toi',vai=None,s=3.3,x=960,y=570,nua=False,hien=.55,c0=(1.02,960,540),c1=(1.1,960,540),to=1.0,toi_dau=True,truoc=None,sau=None):
    """cận mặt ma; nua = chỉ ló nửa mặt từ sau mép tối bên trái"""
    def than(t,a,b):
        u=(t-a)/(b-a); z=am(vai,t) if vai else 0; r=3*z
        import hinh_ron
        S=s*.8; Y=y-115; than_=f'<g filter="url(#r_vien)"><g transform="translate({x:.1f},{Y+4*tho(t):.1f}) scale({S+.6*to*em(u):.3f})"><g filter="url(#r_ban)">{hinh_ron.than_ma(t)}</g></g></g>'   # cổ, vai, ngực: đầu không trôi
        nen=f'<ellipse cx="{x}" cy="540" rx="520" ry="560" fill="#5F8894" opacity="{.4*em((t-a)/.7):.2f}" filter="url(#r_mo30)"/>'
        dau=f'<g filter="url(#sang)"><g filter="url(#r_vien)"><g transform="translate({x+r*math.sin(t*83):.1f},{Y+r*math.cos(t*71)+4*tho(t):.1f}) scale({S+.6*to*em(u):.3f}) rotate({-9+2.5*nhieu(t,.5,4):.2f})"><g filter="url(#r_ban)">{ron.dau_ma(5,min(1.1,.12+1.5*z),(.85+.15*nhieu(t,3,1))*em((t-a)/hien))}</g></g></g></g>'
        g_=(_ve(truoc,t,a,b) if truoc else '')+nen+than_+dau
        if nua: g_+=f'<path d="M0,0 H{x-20} Q{x+40},540 {x-60},1080 H0Z" fill="#050608" filter="url(#r_mo9)"/>'
        if sau: g_+=_ve(sau,t,a,b)
        if toi_dau: g_+=f'<rect width="1920" height="1080" fill="#000" opacity="{.75*(1-em((t-a)/hien)):.2f}"/>'
        return g_
    return goc(bg,than,c0,c1,d=SANG_MA)
def tay_xam(x0,y0,x1,y1,x2,y2,s=1.2,goc_=90):
    """một cánh tay ma: vai (x0,y0) → khuỷu (x1,y1) → cổ tay (x2,y2) rồi bàn tay"""
    return f'<g filter="url(#r_vien)"><g filter="url(#r_ban)">{ron._khuc(x0,y0,x1,y1,30*s,18*s)}{ron._khuc(x1,y1,x2,y2,18*s,13*s)}{ron.ban_tay(x2,y2,goc_,s*1.15)}</g></g>'

# ================= CẮT CẢNH =================
def _chu(s): return re.findall(r'\w+',s.lower())
def _theo_cau(M,ds,SC,NH,dau_):
    """cắt cảnh theo từng cụm chữ (canh_cau.py): góc máy vào đúng lúc đọc tới cụm chữ, sớm hơn 0,12 giây"""
    import json; from nap import RA
    W=[(w,b,k) for v,c,b,k in json.load(open(RA+'/dong.json'))['tu'] for w in _chu(c)]
    ra=[]; i=0; ds=list(ds)
    for cum,f in ds:
        c,_,tre=cum.partition('+'); q=_chu(c); n=len(q)
        j=next((j for j in range(i,len(W)-n+1) if [w[0] for w in W[j:j+n]]==q),None)
        if j is None: raise SystemExit(f'Không thấy cụm chữ “{c}” (sau chữ thứ {i}) trong lời kể')
        i=j+1; t0=(W[j+n-1][2]+float(tre)) if tre else W[j][1]-.12
        if not ra: t0=0
        k=max([k for k in dau_ if dau_[k][0]<=t0+.6] or [0])
        ra.append((t0,f,f.amb or AMB_CUA(f.bg),NH[k]))
    for (a,*_),(b,*_),(cum,_) in zip(ra,ra[1:]+[(M.tong,)],ds):
        if b-a<.7: raise SystemExit(f'Góc máy “{cum}” chỉ dài {b-a:.2f} giây, gộp lại')
        if b-a>5.2: import sys; print(f'  góc máy “{cum}” dài {b-a:.1f} giây: nên chia thêm',file=sys.stderr)
    return ra
def _bump(f,k):
    def g(t,a,b):
        n,c,d,s,o=f(t,a,b); return n,giu(c[0]*k,c[1],c[2]-14),d,s,o
    g.bg=f.bg; g.amb=f.amb; return g
def lam(so):
    LOI,SC,NH,SFX,cuoi=doc_doan(so)
    def _dau(M):
        d={}
        for s in M.PD: d.setdefault(s['doan'],[]).append(s['bd'])
        return d
    def canh_(M):
        try: from canh_cau import CAU
        except ImportError: CAU={}
        if so in CAU: return _theo_cau(M,CAU[so],SC,NH,_dau(M))
        raise SystemExit(f'Đoạn {so} chưa có góc máy trong canh_cau')
        from canh_bang import BANG
        bang=BANG[so]; thieu=[c for c in dict.fromkeys(SC) if c not in bang]
        if thieu: raise SystemExit(f'Đoạn {so} thiếu góc máy cho cảnh {thieu}')
        dau_=_dau(M); ds=list(dict.fromkeys(SC)); bd={c:(0 if i==0 else max(0,dau_[SC.index(c)][0]-.35)) for i,c in enumerate(ds)}
        ra=[]
        for i,c in enumerate(ds):
            a=bd[c]; b=bd[ds[i+1]] if i+1<len(ds) else M.tong
            moc=[x-.12 for j,l in enumerate(SC) if l==c for x in dau_[j]]
            cat=[a]
            while b-cat[-1]>5.2:
                s=cat[-1]; q=[x for x in moc if s+2.2<=x<=s+5.2 and b-x>=1.6]
                cat.append(q[-1] if q else s+min(4.2,(b-s)/2))
            shots=bang[c]
            if len(shots)>len(cat) and b-a>=2.6*len(shots):   # đủ dài thì dùng hết các góc đã khai
                cat=[a]
                for k in range(1,len(shots)):
                    muc=a+(b-a)*k/len(shots); q=[x for x in moc if abs(x-muc)<1.5 and x-cat[-1]>=1.8 and b-x>=1.8]
                    cat.append(min(q,key=lambda x:abs(x-muc)) if q else muc)
            for k,t0 in enumerate(cat):
                f=shots[k%len(shots)]
                if k>=len(shots): f=_bump(f,1.14 if (k//len(shots))%2 else 1.06)
                j=max([j for j,l in enumerate(SC) if l==c and dau_[j][0]<=t0+.6] or [SC.index(c)])
                ra.append((t0,f,f.amb or AMB_CUA(f.bg),NH[j]))
        return ra
    def ma(M):
        from canh_bang import MA_CANH
        dau_=_dau(M); r=[]
        for c,co_mo in MA_CANH.get(so,()):
            js=[j for j,l in enumerate(SC) if l==c]
            if not js: continue
            a=max(0,dau_[js[0]][0]-.35)
            goi=next((dau_[j][0] for j in js if LOI[j][0] in('KHOI_MA','KHOI')),None)
            m={}
            if co_mo: m['mo']=a+.9
            if goi is not None: m['goi']=goi
            if m: r.append(m)
        return r
    def tieng(M):
        dau_={k:v[0] for k,v in _dau(M).items()}
        r=[]
        for j,mo_ta in SFX:
            for s in mo_ta: r+=_tieng(s,dau_[j]-1.55)
        for s in cuoi: r+=_tieng(s,M.tong-2.6)
        try: from canh_cau import TIENG
        except ImportError: TIENG={}
        if so in TIENG:
            import json; from nap import RA
            W=[(w,b_) for v,c,b_,k in json.load(open(RA+'/dong.json'))['tu'] for w in _chu(c)]
            for cum,tre,ten,to,lr in TIENG[so]:
                q=_chu(cum); j=next((j for j in range(len(W)) if [w[0] for w in W[j:j+len(q)]]==q),None)
                if j is None: raise SystemExit(f'TIENG: không thấy cụm chữ “{cum}”')
                r.append((ten,W[j][1]+tre,to,lr))
        return [(x[0],max(.05,min(x[1],M.tong-.3)),*x[2:]) for x in r]
    return LOI,canh_,tieng,ma
def _tieng(s,t):
    """đổi mô tả [SFX] trong kịch bản thành tiếng"""
    return []   # tập này khai tiếng theo cụm chữ trong TIENG
    s=s.lower(); r=[]
    def co(*k): return any(x in s for x in k)
    if 'gõ vào' in s or s.startswith('hai tiếng gõ') or 'ngón tay gõ' in s: r.append(('go',t+.1,.16 if 'khẽ' in s else .22,0))
    if co('cót két'): r.append(('ket',t+.5,.07,-.2))
    if co('lửa nổ','lửa tí tách','củi nổ'): r+=[('nut',t+.3,.025,.3),('xeo',t+.9,.03,.2)]
    if co('suối','róc rách'): r.append(('suoi',max(.05,t-.6),.07,-.3))
    if co('quạ'): r.append(('qua',t,.05,.5))
    if co('đẽo liên hồi','đẽo gấp'): r+=[('riu',t,.09,-.2),('chat',t+1.9,.10,.1)]
    elif co('đẽo gỗ'): r.append(('riu',t,.07,-.3))
    if co('rìu trượt'): r+=[('chat',t+.2,.17,0),('nut',t+.45,.10,.1)]
    if co('gãy giòn'): r.append(('khuc',t+.45,.12,0))
    if co('gió hú'): r.append(('hu',t,.08,-.2))
    if co('gió rít'): r.append(('hu',t,.11,.2))
    if co('gió qua lá'): r+=[('hu',t,.045,.3),('la',t+.8,.05,-.2)]
    if co('chim đêm'): r.append(('chim_dem',t+1.4,.05,.6))
    if co('cồng chiêng','trống'): r.append(('cong_chieng',max(.05,t-.5),.13,0))
    if co('chiêng ngừng'): r=[('chieng',t,.06,0)]
    if co('ngáy'): r.append(('ngay',t,.05,.4))
    if co('cào đất'): r.append(('que',t+.3,.08,0))
    if co('chày giã'): r+=[('chay_gia',t,.11,-.2),('chay_gia',t+4.5,.08,-.2)]
    if co('gỗ cọ'): r.append(('nghien',t+.2,.12,.2))
    if co('chân chạy'): r+=[('chay',t,.12,0),('tim',t+.6,.14,0),('tim',t+1.45,.16,0),('tim',t+2.2,.18,0),('tim',t+2.9,.18,0)]
    elif co('tim đập'): r+=[('tim',t+.8,.20,0)]
    if co('xì xào'): r.append(('xi_xao',t,.06,0))
    if co('nhai'): r.append(('nhai',t+.4,.09,.2))
    if co('nuốt khan'): r.append(('nuot',t+2.6,.08,.2))
    if co('kẽ răng'): r.append(('whoosh',t+.3,.05,0))
    if co('thở dài'): r.append(('tho',t+.6,.09,.2))
    if co('tiếng thở nặng'): r.append(('tho_nang',t,.12,.6))
    if co('tiếng thở') and 'nặng' not in s: r.append(('tho_nang',t+.8,.05,0))
    if co('gỗ lê'): r+=[('le_go',t,.13,-.5),('le_go',t+2.3,.16,-.2)]
    if co('móng cào'): r+=[('cao',t+.2,.09,-.7),('cao',t+1.2,.10,0),('cao',t+2.2,.12,.6)]
    if co('gỗ nứt'): r+=[('nut',t,.13,0),('khuc',t+.5,.11,.1),('khuc',t+1.0,.09,-.1)]
    if co('gỗ khép'): r.append(('mo',t+.4,.10,0,dict(f=240)))
    if co('bát gỗ'): r.append(('mo',t+.3,.09,0,dict(f=300)))
    if co('gà trống'): r+=[('ga',t,.14,-.2),('ga_lang',t+1.3,.08,.4)]
    if co('chân trẻ'): r+=[('buoc',t+.2*i,.06,.2) for i in range(7)]
    return r
