"""Các cảnh hồi tưởng đám tang: chỉ dựng shot đã được đạo diễn trong bảng.
Mỗi dòng là một bố cục cụ thể, đạo cụ và mốc lời. Các cảnh dài chia thành hai góc.
"""
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
import math,random
from canh import p,ln,el,rect,xuong
from dien import em,tho,nhieu
from canh_cau import G,goc,lamp,head,cast,entity,soft_hand
from hoi_tuong import nguoi,boat,dock
import ron
V={'KE':'lanh','LANH':'lanh','HANH':'hanh','DI':'dinam','MA':'mabay','THANH':'thanh4','DUOC':'duoc','TIA':'tiabay','SAU':'ongsau'}
def cloth(x,y,z,t,marks=0,stitch=False):
    q=p('M-180,-110 Q-30,-145 180,-105 L170,140 Q0,118 -163,142Z','#D8D1BB',6)
    for k in range(9):
        xx=-155+k*37;q+=ln(f'M{xx},-110 Q{xx+7},10 {xx-4},130',c='#A59E8F',w=2,e='opacity=".55"')
    for k in range(6):q+=ln(f'M-160,{-85+k*42} Q0,{-78+k*42} 165,{-84+k*42}',c='#B3AB99',w=2,e='opacity=".45"')
    if stitch:
        q+=ln('M-21,25 l38,42 M17,25 l-38,42',c='#6A4E3C',w=5)
        q+=ln('M-22,22 l38,42 M14,23 l-38,42',c='#B29B78',w=1)
    if marks:
        for k in range(marks):
            xx=10+k*29; yy=28-k*14
            q+=p(f'M{xx-12},{yy+30} Q{xx-20},{yy-35} {xx-3},{yy-72} Q{xx+8},{yy-81} {xx+12},{yy-63} L{xx+17},{yy+28}Z','#171B21',0,'opacity=".88"')
    return G(q,f'translate({x},{y}) scale({z}) rotate({2*math.sin(t*.7):.2f})')
def key(x,y,z):
    return G(el(-85,0,38,30,'#A18B4A',5)+el(-85,0,17,13,'#504838',3)+p('M-52,-13 H94 L115,-4 L104,21 H79 V35 H52 V14 H-52Z','#B5A365',6)+ln('M-45,-6 H82',c='#D8C58A',w=4),f'translate({x},{y}) scale({z}) rotate(-13)')
def box(x,y,z,opened=True):
    q=p('M-124,-45 L124,-45 L124,88 Q0,105 -124,88Z','#695139',7)
    q+=p('M-124,-45 L-80,-82 H143 L124,-45Z','#8C704D',6)
    if opened:q+=p('M-124,-45 L-98,-145 H143 L124,-45Z','#503E2D',7)+p('M-102,-35 L102,-35 L78,-5 H-82Z','#2B251D',5)
    q+=rect(-13,12,26,22,'#AA8C4B','stroke="#53452D" stroke-width="4"')
    return G(q,f'translate({x},{y}) scale({z})')
def cup(x,y,z=1):
    return G(p('M-44,-28 Q-44,42 -32,44 H32 Q44,34 44,-28Z','#8B9D9D',4)+el(0,-28,44,12,'#788983',4)+el(0,-28,35,7,'#BACAC0',0)+ln('M43,-15 Q86,-14 70,28 Q57,38 42,21',c='#A7A99D',w=8),f'translate({x},{y}) scale({z})')
def kettle(x,y,z,t):
    return G(el(0,0,82,59,'#9F9C84',5)+el(0,-50,54,15,'#717367',4)+ln('M-48,-44 Q0,-145 48,-44',c='#51483A',w=9)+p('M70,-15 Q113,-25 130,-69 L148,-64 Q142,5 77,22Z','#9F9C84',6)+el(0,-67,14,12,'#6F6552',4),f'translate({x},{y}) scale({z})')
def shirt(x,y,z):
    return G(p('M-98,-74 L-35,-112 Q0,-88 35,-112 L100,-73 L153,-8 L100,31 L80,8 V120 H-84 V8 L-105,31 L-155,-8Z','#8C806E',5)+ln('M-35,-112 Q0,-70 35,-112 M0,-80 V119',c='#534A40',w=4)+ln('M-78,102 H78',c='#AC9A7B',w=3),f'translate({x},{y}) scale({z})')
def rain(t):
    return ''.join(ln(f'M{(i*103+t*41)%1920:.1f},{(i*149+t*390)%1080:.1f} l-14,50',c='#92A7AB',w=2,e='opacity=".26"') for i in range(52))
def table(x=960,y=770,z=1):
    return G(p('M-320,-25 H320 L350,23 H-350Z','#785B3D',5)+rect(-285,24,32,165,'#4B382B')+rect(253,24,32,165,'#4B382B'),f'translate({x},{y}) scale({z})')
def coffin(x=960,y=680,z=1):
    return G(p('M-340,-66 L-296,-115 H278 L349,-54 L321,105 H-312Z','#47372D',7)+p('M-340,-66 L-296,-115 H278 L349,-54 L-302,-53Z','#6B5140',6)+ln('M-311,30 H320',c='#937454',w=5)+cloth(25,-82,.6,0),f'translate({x},{y}) scale({z})')
def prop(name,x,y,z,t):
    if name.startswith('cloth'):
        mark=int(name[-1]) if name[-1].isdigit() else 0;return cloth(x,y,z,t,mark,True)
    if name=='key':return key(x,y,z)
    if name=='box':return box(x,y,z)
    if name=='shutbox':return box(x,y,z,False)
    if name=='cup':return cup(x,y,z)
    if name=='kettle':return kettle(x,y,z,t)
    if name=='shirt':return shirt(x,y,z)
    if name=='lamp':return lamp(t,x,y,z)
    if name=='coffin':return coffin(x,y,z)
    if name=='table':return table(x,y,z)
    if name=='needle':return G(ln('M-75,35 L75,-38',c='#D8D4CC',w=5)+el(68,-34,9,4,'#1D1B20',1)+ln('M72,-34 Q92,48 -45,52',c='#A08A6B',w=3),f'translate({x},{y}) scale({z})')
    if name=='grave':
        return G(p('M-200,80 Q-150,-52 0,-82 Q150,-52 200,80Z','#827558',5)+p('M-66,-80 V-192 Q0,-236 66,-192 V-80Z','#8E9284',5)+ln('M-33,-156 H33 M-23,-136 H23',c='#524F40',w=3),f'translate({x},{y}) scale({z})')
    if name=='branch':return G(ln('M-115,32 L110,-27 M5,0 L-21,-49 M-45,12 l-30,40',c='#634C34',w=8),f'translate({x},{y}) scale({z})')
    if name=='bag':return G(p('M-80,-30 Q0,-62 80,-30 L94,72 Q0,112 -94,72Z','#A28B66',5)+ln('M-65,-25 Q0,-131 65,-25',c='#67513B',w=8),f'translate({x},{y}) scale({z})')
    if name=='basin':
        return G(el(0,0,145,56,'#96A8A1',5)+p('M-145,0 Q-126,113 0,116 Q126,113 145,0Z','#748B84',5)+el(0,1,129,42,'#7A9EA0',3)+''.join(el(math.cos(i)*90,math.sin(i*2)*22,11,8,'#D9E1D4',0) for i in range(10)),f'translate({x},{y}) scale({z})')
    if name=='mirror':return G(el(0,0,120,165,'#806750',7)+el(0,0,109,151,'#91A5A5',4)+ln('M-65,-95 L32,-132 M-85,-36 L42,-125',c='#BFCBC2',w=8,e='opacity=".45"'),f'translate({x},{y}) scale({z})')
    if name=='bed':
        return G(p('M-360,-60 H360 L420,25 H-420Z','#887854',6)+p('M-420,25 H420 V57 H-420Z','#5B4A35',5)+rect(-375,55,29,120,'#534431')+rect(345,55,29,120,'#534431')+''.join(ln(f'M{x},-60 l60,85',c='#5A4B35',w=3) for x in range(-340,350,40)),f'translate({x},{y}) scale({z})')
    if name=='net':return G(p('M-275,110 V-185 L0,-245 L275,-185 V110Z','#B8C1B3',2,'opacity=".22"')+''.join(ln(f'M{x},-185 V110',c='#ADB4A8',w=1,e='opacity=".3"') for x in range(-260,270,25)),f'translate({x},{y}) scale({z})')
    if name=='fire':
        q=p('M-150,75 L-125,-40 H125 L150,75Z','#665143',5)+p('M-78,65 V16 Q0,-40 78,16 V65Z','#211C19',4)
        for i in range(3):
            xx=(i-1)*46;h=56+12*math.sin(t*8+i);q+=p(f'M{xx-15},55 Q{xx-30},18 {xx},{55-h} Q{xx+30},20 {xx+17},55Z','#DA833E',2)
        return G(q,f'translate({x},{y}) scale({z})')
    if name=='envelope':
        return G(p('M-155,-88 H155 V88 H-155Z','#CBB387',5)+ln('M-155,-88 L0,10 L155,-88',c='#957C55',w=4)+f'<text x="0" y="56" text-anchor="middle" fill="#3F372C" font-size="25" font-style="italic">Tiền để má xài</text>',f'translate({x},{y}) scale({z})')
    if name=='notebook':return G(p('M-160,-95 Q-65,-115 0,-85 Q65,-115 160,-95 V90 Q65,65 0,95 Q-65,65 -160,90Z','#C6B78F',5)+ln('M0,-85 V95',c='#81704D',w=5)+''.join(ln(f'M-140,{y} h116 M20,{y} h117',c='#9A8E6C',w=2) for y in range(-60,75,25)),f'translate({x},{y}) scale({z})')
    if name=='money':return G(p('M-101,-60 H101 V60 H-101Z','#C6AD7B',5)+ln('M-101,-60 L0,10 L101,-60',c='#8A7451',w=4),f'translate({x},{y}) scale({z})')
    if name=='rope':return G(''.join(f'<ellipse cx="0" cy="{i*7}" rx="{78-i*3}" ry="{25-i}" stroke="#A48B64" stroke-width="8" fill="none"/>' for i in range(8)),f'translate({x},{y}) scale({z})')
    raise ValueError(name)
# Bố cục: mode|nhân vật (vai theo thứ tự trái→phải)|đạo cụ|tiếng động; dấu * là cận cảnh vật.
# Gắn các đạo cụ lớn vào mặt bàn, cận cảnh tả chi tiết thay vì phóng nhân vật.
DATA={
4:[
'storm|TIA|lamp|rain_cc0','river|HANH SAU TIA|none|cheo','kneel|MA DUOC LANH|none|buoc','group|MA HANH DI|kettle cup|go','coffin|HANH LANH DUOC THANH MA|coffin|cloth_cc0','sew|HANH|cloth0 needle|cloth_cc0','sew|HANH LANH|cloth0 needle|cloth_cc0','sew|HANH LANH|cloth0 needle|','macro||cloth0 needle|cloth_cc0','macro||cloth0 needle|cloth_cc0'],
5:['kneel|MA HANH|cup kettle|go','kneel|MA HANH|cup|','kneel|MA HANH|cup|','kneel|MA HANH|cup|cloth_cc0','pair|LANH THANH|key|','macro||key|go','pair|LANH THANH|key|','face|LANH|none|','pair|DI LANH|none|','face|DI|none|','pair|DI LANH|none|','face|LANH|none|'],
6:['pair|DI LANH|box|','face|LANH|none|','macro||box|','face|LANH|none|','group|DI MA LANH|box|buoc','sew|HANH|lamp|cloth_cc0','face|HANH|none|','macro||cloth1|whoosh','macro||cloth1|','door|LANH HANH|lamp|buoc','pair|LANH HANH|cup|'],
7:['group|MA DI|box|','pair|MA DI|box|','group|MA DI HANH LANH|box|go','pair|DI HANH|money|','pair|DI HANH|box|','door|HANH|kettle|buoc','group|HANH MA DI|cup|','face|DI|none|','face|DI|none|','group|DI MA HANH|none|','macro||cloth1|whoosh'],
8:['pair|LANH HANH|cloth1|','face|HANH|none|','sew|LANH HANH|cup cloth1|cloth_cc0','macro||cloth0|','macro||cloth1|','macro||cloth1|whoosh','door|LANH|none|gio_lua','face|LANH|none|','face|HANH|none|','sew|HANH|cloth1|cloth_cc0','macro||cloth3|tram'],
9:['door|THANH DUOC|rope|','pair|DUOC THANH|rope|','pair|THANH DUOC|rope|','macro||rope|sot','group|DUOC HANH THANH|cup|','pair|HANH DUOC|box|','face|DUOC|none|','face|HANH|none|','face|HANH|none|','face|DUOC|none|','macro||cup|go','door|LANH|none|','pair|DUOC HANH|cup|'],
10:['door|HANH|cloth3|buoc','macro||cloth3|tram','macro||cloth3|cloth_cc0','face|LANH|none|','storm|HANH LANH|lamp|rain_cc0','sew|HANH LANH|shirt|cloth_cc0','sew|HANH LANH|shirt|','face|LANH|none|','macro||shirt needle|cloth_cc0','sew|HANH|shirt needle|','macro||shutbox shirt|go'],
11:['sew|MA HANH|shirt|','sew|MA HANH|shirt|','face|MA|none|','kneel|HANH|shirt|cloth_cc0','sew|HANH|shirt|cloth_cc0','pair|LANH HANH|none|','face|HANH|none|','pair|LANH HANH|none|','face|HANH|none|','shade|LANH HANH|lamp|','shade|HANH|lamp|','shade|HANH|cloth3 lamp|whoosh','shade|LANH HANH|lamp cloth3|tram'],
12:['kneel|LANH HANH|none|','shade|LANH HANH|lamp|','ghost|HANH|lamp|tram','shade|LANH HANH|lamp|go','pair|LANH HANH|lamp|','shade|LANH HANH|lamp|','face|HANH|none|','macro||cloth4|whoosh','pair|LANH HANH|cloth4|','ghost|HANH|cloth4|cloth_cc0','macro||cloth0|','ghost|HANH|none|tram']
}
from canh_phan_sau import DATA as PHAN_SAU
DATA.update(PHAN_SAU)

def scene(mode,roles,props,role,idx):
    def f(t,a,b):
        u=em((t-a)/max(.1,b-a));q=''
        if mode=='macro':
            for k,pp in enumerate(props):
                x=(1000 if pp=='needle' else 915) if 'needle' in props and any(p.startswith('cloth') for p in props) else 960+(k-(len(props)-1)/2)*500;q+=table(960,845,1.85) if k==0 else ''
                q+=prop(pp,x,515 if pp.startswith('cloth') else 630,1.9 if len(props)>1 else 2.65,t)
            return q
        if mode=='face' and roles:return head(V[roles[0]],960,300,2.75,t,role==roles[0])
        if mode=='river':
            # Actual hull and its occupants; oar follows the hand of the person at stern.
            xx=540+620*u; yy=820+3*math.sin(t*2)
            riders=''
            for k,v in enumerate(roles):
                rx=(k-(len(roles)-1)/2)*95
                riders+=nguoi(V[v],rx,10,.43 if v=='TIA' else .48,t,v if role==v else None,dang='quy',tang=False,bieu='buon')
                if v=='SAU':riders+=ln(f'M{rx-20},-75 l{-120+18*math.sin(t*2):.1f},140',c='#785638',w=7)
            return rect(0,0,1920,1080,'#2A3B45','opacity=".32"')+xuong(xx,yy,1.85,riders)+rain(t)
        if mode=='storm':q+=rain(t)
        if mode in ('dock','grave'):q+=dock() if mode=='dock' else p('M0,775 Q960,640 1920,775 V1080 H0Z','#6C7754',3)
        if mode=='wash':q+=table(960,780,.9)
        if mode in ('bed','noshade','weakshade','oldshade'):q+=prop('bed',960,850,1.1,t) if 'bed' in props else ''
        if mode in ('shade','ghost','ghostfade','fireghost','noshade','weakshade','oldshade'):
            for k,v in enumerate(roles):
                x=960+(k-(len(roles)-1)/2)*min(440,1400/max(1,len(roles)-1))
                if mode=='noshade' and v=='HANH':continue
                q+=cast(ron.nguoi(V[v],x-110,726,.95 if len(roles)>4 else 1.38,tang=False,bieu='so'),.30 if mode=='weakshade' and v=='HANH' else .90)
            if mode in ('ghost','ghostfade','fireghost'):
                q+=f'<g opacity="{1-u*.91 if mode=='ghostfade' else .98:.2f}">'+entity(t,1310,810,1.07,bend=.2+.6*u,reach=.3+.6*u,stretch=False)+'</g>'
        if mode in ('sew','group','coffin') and props and 'coffin' not in props:q+=table(960,760,.85)
        if mode=='kneel' and any(p in ('cup','kettle','envelope') for p in props):q+=table(960,805,.75)
        for k,v in enumerate(roles):
            x=960+(k-(len(roles)-1)/2)*min(420,1390/max(1,len(roles)-1))
            if mode=='door':x+=110*(u-.5)
            z=1.28 if len(roles)<3 else 1.08 if len(roles)<5 else .86
            y=868 if mode!='coffin' else 922
            extra={'bieu':'buon','tang':v not in ('MA','DI','SAU','TIA'),'liec':4 if k==0 else -4}
            if mode in ('sew','kneel','bed','wash'):extra['dang']='quy'
            if mode.startswith('old'):extra['tang']=False
            if mode in ('sew','pair','kneel','wash') and props and len(roles)<=2:
                extra['voi_phai' if k==0 else 'voi_trai']=(960+(k-(len(roles)-1)/2)*75,720)
            q+=nguoi(('lanh_gia' if v=='LANH' else 'hanh_gia' if v=='HANH' else V[v]) if mode.startswith('old') else V[v],x,y,z,t,v if role==v else None,**extra)
        for k,pp in enumerate(props):
            x=960+(k-(len(props)-1)/2)*180
            if pp=='bed' and mode in ('bed','noshade','weakshade','oldshade'):continue
            if pp=='grave':q+=prop(pp,960,805,1.2,t)
            elif pp=='coffin':q+=coffin(960,880,1.2)
            else:q+=prop(pp,x,755 if pp=='lamp' else 730,.63 if pp.startswith('cloth') else .80,t)
        return q
    return f
def get_cuts(M,no):
    from nap import doan
    rows=DATA[no]
    if len(rows)!=len(doan.LOI):raise ValueError(f'Doan {no}: thiếu đạo diễn {len(rows)}/{len(doan.LOI)}')
    times=[0]+[M.DO[i]['bd'] for i in range(1,len(rows))]+[M.tong]
    cuts=[]
    for i,row in enumerate(rows):
        mode,r,props,fx=row.split('|'); roles=r.split(); pp=[] if props=='none' else props.split(); role=doan.LOI[i][0]
        fn=scene(mode,roles,pp,role,i)
        bg='rach_sang' if mode in ('river','dock','grave') else 'bep' if mode in ('wash','fire','fireghost') else 'gian_tang'
        amb='mua_dem' if mode in ('storm','river') else 'ngay_nuoc' if mode in ('dock','grave') else 'trong_nha' if mode in ('fire','fireghost','wash') else 'nha_den'
        music='im' if mode in ('ghost','ghostfade','fireghost','noshade') else 'cang' if mode in ('shade','macro') and any(p.startswith('cloth') and p!='cloth0' for p in pp) else 'tram' if no>=6 else 'am_nhe'
        a,b=times[i:i+2];count=max(1,math.ceil((b-a)/5.25))
        for k in range(count):
            t=a+(b-a)*k/count
            base=1.0 if mode in ('macro','face','group','coffin','river') else 1.06
            center=(960,540) if mode in ('face','macro') else (970 if k%2 else 950,610 if mode=='sew' else 540)
            cuts.append((t,goc(fn,(base+.10*k,*center),(base+.10*k+.06,*center),bg=bg),amb,music))
    return cuts
def get_fx(M,no):
    return [(row.split('|')[-1],min(M.tong-.1,M.DO[i]['bd']+.22),.045 if row.split('|')[-1]!='tram' else .09,(-.15 if i%2 else .15)) for i,row in enumerate(DATA[no]) if row.split('|')[-1] and row.split('|')[-1]!='rain_cc0']
def get_ma(M,no):
    return []
def bind(no):
    return lambda M:get_cuts(M,no),lambda M:get_fx(M,no),lambda M:get_ma(M,no)
