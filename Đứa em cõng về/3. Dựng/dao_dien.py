"""Đạo diễn chung cho đoạn 2–21: lời lấy thẳng từ kich-ban.md, góc máy khai trong canh_bang.py."""
import re,math,random,os
from dien import *
from nhanvat import K,p,ln,el,dau,nv

# ============ LỜI ============
KB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','1. Truyện','kich-ban.md')
def _vai(t):
    for k,v in(('Bà','BA'),('Mẹ','ME'),('Páo','PAO'),('Sùng','SUNG'),('Ông Sử','SU'),('Người bản','BAN'),('Cái mang','GIA')):
        if t.startswith(k): return v
    raise SystemExit('Vai lạ: '+t)
def _cat(s,toi):
    """cắt câu dài: theo dấu chấm, rồi dấu phẩy, rồi giữa hai chữ"""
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
    LOI=[]; SC=[]; NH=[]; SFX=[]; cid=None; nhac='am'; cho_sfx=[]; moi=False
    for dg in than.split('\n'):
        m=re.match(r'\[([^\]]*)\]\s*(.*)',dg.strip())
        if not m: continue
        the,loi=m[1],m[2].strip()
        if the=='NHẠC': nhac=NHAC_.get(loi.split(',')[0].strip(),nhac)
        elif the.startswith('CẢNH'): cid=int(re.search(r'\d+',the)[0]); moi=True
        elif the=='SFX': cho_sfx.append(loi)
        elif the=='KỂ' or the.startswith('THOẠI'):
            vai='KE' if the=='KỂ' else _vai(the.split('|')[1].strip())
            for i,c in enumerate(_gop(_cat(loi,110),110)):
                nghi=(1.9 if cho_sfx else (.95 if moi and i==0 else (.35 if i else .55)))
                LOI.append((vai,'|'.join(_gop(_cat(c,46),46)),nghi)); SC.append(cid); NH.append(nhac)
                if cho_sfx: SFX.append((len(LOI)-1,cho_sfx)); cho_sfx=[]
                moi=False
    cuoi=cho_sfx
    return LOI,SC,NH,SFX,cuoi

# ============ NÉT MẶT, ÁNH SÁNG ============
F=dict(thuong={},cuoi=dict(mat_='cuoi',mieng_='cuoi'),vui=dict(mat_='mo',mieng_='cuoi'),so=dict(mat_='to',may_='lo',mieng_='so'),lo=dict(mat_='mo',may_='lo',mieng_='buon'),
 buon=dict(mat_='buon',may_='lo',mieng_='buon'),gian=dict(mat_='gian',may_='gian',mieng_='buon'),nham=dict(mat_='nham'),ngu=dict(mat_='nham',may_='thuong'),khoc=dict(mat_='nham',may_='lo',mieng_='buon',giot=True),
 tro=dict(mat_='to',may_='thuong',mieng_='thuong'),huyt=dict(mieng_='noi3'),mim=dict(mat_='buon',may_='lo',mieng_='thuong'),la=dict(mat_='to',may_='thuong',mieng_='cuoi'))
NOI=dict(ba='BA',me='ME',pao='PAO',may='GIA',sung='SUNG',su='SU',ban='BAN',banu='BAN',paogia='KE')
TRONG=('nhamong','nhamongmo'); NGAY_=('sanngay','nuongn','cho','moda')
def _goc(bg): return bg[:-2] if bg.endswith('mo') else bg
def _as(bg,x=960):
    if bg in TRONG: return 'lua_phai' if x<1120 else 'lua_trai'
    return 'ngay' if _goc(bg) in NGAY_ else 'trang'
def _den(t,bg):
    """quầng lửa trong nhà"""
    if bg in TRONG: return quangdong('lq',1122 if bg=='nhamong' else 1400,900,820,'#FF8A2E',.15+.05*nhieu(t,1.9,2)),rect(0,0,W,H,'url(#lq)')
    return '',''
def _gan(f,bg): f.bg=bg; return f
def AMB_CUA(bg): return 'nha_den' if bg in TRONG else ('ngay' if _goc(bg) in NGAY_ else 'dem')

# ============ XƯỞNG GÓC MÁY ============
def C(nv_,face='thuong',bg='nhamongmo',s=3.0,x=960,y=690,L=None,z=(1.03,1.14),them=None,nghieng=0,fx=4,glow=None,moc=None):
    """cận một người (môi tự mấp máy khi vai đó nói)"""
    def f(t,a,b):
        q=dict(chop=chop(t,31+len(nv_)),fx=fx+3*nhieu(t,.5,2),fy=3); q.update(F[face])
        if moc and t>=a+moc[0]: q.update(F[moc[1]])
        v=NOI.get(nv_)
        if v and am(v,t)>.04: m,sy=moi(v,t,q.get('mieng_','thuong')); q.update(mieng_=m,msy=sy)
        q['nghieng']=nghieng+1.5*nhieu(t,.3,2)+2*(am(v,t) if v else 0)
        d0,s0=_den(t,bg); d=DD+anh('cu',L or _as(bg,x))+d0
        if glow: d+=quangdong('cg',*glow); s0+=rect(0,0,W,H,'url(#cg)')
        s0+=f'<g transform="translate({x},{y+3*tho(t):.1f}) scale({s})" filter="url(#cu)">{nv(nv_,**q)}</g>'+(them(t,a) if them else '')
        u=em((t-a)/(b-a)); return bg,may(u,(z[0],960,540),(z[1],960,520)),d,s0,{}
    return _gan(f,bg)
def T_(bg,ds=(),c0=(1.02,960,560),c1=(1.12,960,570),sau=None,truoc=None,fog=None,glow=None,mo=None):
    """toàn / trung cảnh. ds: (nv,x,y,s,nét mặt,dáng,thông số thêm)"""
    def f(t,a,b):
        d0,s0=_den(t,bg); d=DD+d0; 
        if glow: d+=quangdong('cg',*glow); s0+=rect(0,0,W,H,'url(#cg)')
        if truoc: s0+=truoc(t,a)
        nguoi=[]
        for q in ds:
            n,x,y,s=q[:4]; face=q[4] if len(q)>4 else 'thuong'; dang=q[5] if len(q)>5 else 'dung'; k=dict(q[6]) if len(q)>6 else {}
            o=dict(nv=n,x=x,y=y,s=s,dang=dang,anh=k.pop('L',None) or _as(bg,x if isinstance(x,(int,float)) else 960),noi=NOI.get(n)); o.update(F[face]); o.update(k); nguoi.append(o)
        dd,ss=dat_nguoi(t,nguoi) if nguoi else ('',''); d+=dd; s0+=ss
        if sau: s0+=sau(t,a)
        if fog: s0+=troisuong(t,fog[0],fog[1])+troisuong(t+31,fog[0]+170,fog[1]*.7)
        return bg,may((t-a)/(b-a),c0,c1),d,s0,{}
    return _gan(f,bg)

def lung_(t,x,y,s,kieu='may',rung=0,cui=0):
    """người ngồi quay lưng"""
    toc,ao,vien,quan=dict(may=('#171012','#34406A','#B8453C','#232535'),ba=('#A84B4B','#262B44','#4C5270','#17151C'),pao=('#1E1614','#2F3550','#A8403A','#22242E'),me=('#27304E','#2E3150','#A8403A','#1E1B24'),lu=('#1E1614','#3A2F3E','#584A5C','#201E28'))[kieu]
    q=rung*math.sin(t*38)*4; m=f'<g transform="translate({x+q:.1f},{y+1.5*tho(t,x):.1f}) scale({s})">'+el(0,4,120,18,'#000',0,'opacity=".4"')+p('M-92,0 C-112,-24 -70,-44 0,-44 C70,-44 112,-24 92,0Z',quan,8)
    m+=p('M-42,-168 C-70,-140 -78,-80 -72,-30 Q0,-8 72,-30 C78,-80 70,-140 42,-168Z',ao,9)+ln('M-70,-44 Q0,-22 70,-44',c=vien,w=10)+ln('M0,-150 V-52',c='#1B2136',w=6)
    m+=f'<g transform="translate(0,{-232+cui}) rotate({rung*math.sin(t*19)*2:.2f})">'+p('M-112,30 C-132,-70 -74,-122 0,-122 C74,-122 132,-70 112,30 C118,62 96,86 66,80 C30,94 -30,94 -66,80 C-96,86 -118,62 -112,30Z',toc,9)+ln('M0,-116 Q-6,-30 0,30',c='#4A3A40',w=5)
    if kieu=='may': m+=''.join(f'<circle cx="{a}" cy="22" r="13" fill="#C9433F" stroke="#17100F" stroke-width="6"/>' for a in(-86,86))
    if kieu=='ba': m+=''.join(ln(f'M{a},-112 Q{a*1.15},-20 {a*.8},72',c='#EDE3D0',w=9) for a in(-72,-24,24,72))+''.join(ln(f'M-116,{b} Q0,{b+22} 116,{b}',c='#EDE3D0',w=9) for b in(-60,-10))+p('M-30,52 C-80,100 -30,118 0,70 C30,118 80,100 30,52Z','#A84B4B',7)+el(0,56,22,18,'#A84B4B',7)
    return m+'</g></g>'
def B(kieu='may',bg='nhamongmo',x=960,y=990,s=2.3,rung=0,cui=0,L=None,them=None,z=(1.04,1.16),giot=None):
    def f(t,a,b):
        d0,s0=_den(t,bg); d=DD+d0+anh('bk',L or _as(bg,x))
        s0+=f'<g filter="url(#bk)">{lung_(t,x,y,s,kieu,rung*em((t-a-.5)/.6),cui)}</g>'+(them(t,a) if them else '')
        return bg,may((t-a)/(b-a),(z[0],960,560),(z[1],960,540)),d,s0,{}
    return _gan(f,bg)
def V(ve,bg='nhamongmo',x=960,y=600,s=1.0,glow=('#FFB24A',.22),z=(1.04,1.16),toi=None):
    """cận một đồ vật / cảnh vẽ riêng: ve(t,u) vẽ quanh gốc 0,0; u = giây từ đầu góc máy"""
    def f(t,a,b):
        d0,s0=_den(t,bg); d=DD+d0+quangdong('gc',x,y,900,glow[0],glow[1]*(1+.14*nhieu(t,2.4,3)))+anh('vv',L_ if False else ((.93,.89,.84),-30,.4) if bg in TRONG else _as(bg))
        s0+=(rect(0,0,W,H,toi) if toi else '')+rect(0,0,W,H,'url(#gc)')+f'<g transform="translate({x},{y}) scale({s})"><g filter="url(#vv)">{ve(t,t-a)}</g></g>'
        return bg,may((t-a)/(b-a),(z[0],960,540),(z[1],960,540)),d,s0,{}
    return _gan(f,bg)
L_=None
def E(nv_='may',bg='nhamongmo',do=True,uot=False,face='tro',s=9.5,L=None):
    """cận đôi mắt"""
    def f(t,a,b):
        u=(t-a)/(b-a); k=s+.9*em(u); d=DD+anh('ey',L or ((.34,.36,.48),0,0),40)+quangdong('gr',960,500,900,'#C8401E' if do else '#7BE3CF',.10+.03*nhieu(t,2,3))
        q=dict(F[face]); q.pop('chop',None)
        x=rect(0,0,W,H,'#08060A')+f'<g filter="url(#ey)"><g transform="translate(960,560) scale({k:.2f})">{dau(nv_,chop=chop(t,7) if uot else 0,giot=False,**q)[0]}</g></g>'+rect(0,0,W,H,'url(#gr)')
        if do: x+=''.join(f'<circle cx="{960+i*39*k:.1f}" cy="{560-6*k:.1f}" r="{3.2*k:.1f}" fill="#FF3B1E" opacity="{.75+.2*nhieu(t,3,2):.2f}"/>' for i in(-1,1))
        if uot:
            for i in(-1,1):
                g=kep((t-a-.6-(i>0)*.5)/2.2); x+=f'<path d="M{960+i*44*k:.0f},{560+8*k+200*g*g:.0f} q-30,50 0,70 q30,-20 0,-70z" fill="#BFE8F0" stroke="{K}" stroke-width="7" opacity="{em(g*5):.2f}"/>'
        return bg,(1.0,960,540),d,x,{}
    return _gan(f,bg)
def Dn(bg='nuong',mo=.82):
    """màn gần như tối, chỉ còn sương"""
    def f(t,a,b): return bg,may((t-a)/(b-a),(1.02,960,560),(1.10,960,560)),DD,rect(0,0,W,H,'#04060A',f'opacity="{mo}"')+troisuong(t,520,.14)+troisuong(t+20,760,.10),{}
    return _gan(f,bg)

# ============ CẮT CẢNH ============
def _bump(f,k):
    def g(t,a,b):
        n,c,d,s,o=f(t,a,b); return n,giu(c[0]*k,c[1],c[2]-14),d,s,o
    g.bg=f.bg; return g
def lam(so):
    from canh_bang import BANG
    LOI,SC,NH,SFX,cuoi=doc_doan(so); bang=BANG[so]
    thieu=[c for c in dict.fromkeys(SC) if c not in bang]
    if thieu: raise SystemExit(f'Đoạn {so} thiếu góc máy cho cảnh {thieu}')
    def canh(M):
        sub=M.PD; dau_={}
        for i,s in enumerate(sub): dau_.setdefault(s['doan'],[]).append(s['bd'])
        ds=list(dict.fromkeys(SC)); bd={c:(0 if i==0 else max(0,dau_[SC.index(c)][0]-.35)) for i,c in enumerate(ds)}
        ra=[]
        for i,c in enumerate(ds):
            a=bd[c]; b=bd[ds[i+1]] if i+1<len(ds) else M.tong
            moc=[x-.12 for j,l in enumerate(SC) if l==c for x in dau_[j]]
            cat=[a]
            while b-cat[-1]>5.3:
                s=cat[-1]; q=[x for x in moc if s+2.2<=x<=s+5.3 and b-x>=1.6]
                cat.append(q[-1] if q else s+min(4.3,(b-s)/2))
            shots=bang[c]
            for k,t0 in enumerate(cat):
                f=shots[k%len(shots)]
                if k>=len(shots): f=_bump(f,1.13 if (k//len(shots))%2 else 1.06)
                j=max([j for j,l in enumerate(SC) if l==c and dau_[j][0]<=t0+.6] or [SC.index(c)])
                ra.append((t0,f,AMB_CUA(f.bg),NH[j]))
        return ra
    def tieng(M):
        dau_={}
        for s in M.PD: dau_.setdefault(s['doan'],s['bd'])
        r=[]
        for j,mo_ta in SFX: r+=_tieng(mo_ta,dau_[j]-1.75)
        r+=_tieng(cuoi,M.tong-2.2)
        return [(x[0],max(.05,min(x[1],M.tong-.3)),*x[2:]) for x in r]
    return LOI,canh,tieng
def _tieng(ds,t):
    r=[]
    for s in ds:
        s=s.lower(); xa='xa' in s or 'đáp' in s
        def huyt(tt,**k): r.append(('huyt',tt,.05 if xa else .13,.6 if xa else -.1,dict(dict(f=1400,hut='hụt' in s or 'phì' in s or 'đứt' in s),**k)))
        if 'thứ nhất' in s or 'huýt đơn' in s or 'một tiếng huýt, ' in s: r.append(('huyt1',t,.13,0))
        elif 'thứ hai' in s: r.append(('huyt1',t,.13,0))
        elif 'thứ ba' in s: r.append(('huyt1',t,.14,0,dict(dai=1.3)))
        elif 'huýt già' in s or 'huýt của bà' in s: r.append(('huyt',t,.06 if xa else .14,-.4 if xa else 0,dict(f=1050,run=True)))
        elif 'vô số' in s or 'bên trái' in s:
            r+=[('huyt',t+i*.22,.07,pan,dict(f=1300+90*i)) for i,pan in enumerate((-.8,.8,0,-.4,.5))]
        elif 'huýt' in s: huyt(t)
        elif 'ba nốt' in s: huyt(t)
        if 'chiêng' in s: r+=[('chieng',t,.10,-.5),('chieng',t+1.1,.07,.4)]
        if 'khèn' in s: r.append(('khen',t,.05,.3))
        if 'gió' in s and 'huýt' not in s: r.append(('gio_lua',t,.08,-.3))
        if 'củi' in s or 'than xèo' in s: r.append(('xeo',t+.2,.09,.1))
        if 'tát' in s: r.append(('tat',t+1.2,.30,0))
        if 'móng tay' in s: r+=[('cao',t+i*.55,.12,.3) for i in range(3)]
        if 'gầm gừ' in s: r.append(('gru',t,.09,-.2))
        if 'chó rít' in s or 'chó sủa' in s: r.append(('cho',t,.07,-.3))
        if 'gà' in s: r.append(('ga',t,.09,.3))
        if 'ho già' in s: r+=[('ho',t-.2,.10,-.4),('ho',t+.9,.08,.6)]
        if 'cổ kêu' in s: r+=[('khuc',t+.3*i,.12,.2) for i in range(3)]
        if 'chân nhỏ' in s: r+=[('buoc',t+.42*i,.05,.4) for i in range(5)]
        if 'hơi thở' in s and 'huýt' not in s: r.append(('tho',t,.06,0))
        if 'đá lăn' in s: r+=[('buoc',t+.16*i,.09,-.3+.15*i) for i in range(4)]+[('tho',t+.8,.05,0)]
        if 'tiếng người' in s and 'khèn' not in s: r.append(('gio_lua',t,.04,0))
    return r
