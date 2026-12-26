"""Nền riêng của tập. Chạy: tm.py nen <đoạn>. Nhà đất người Dao vẽ theo mô tả chung (vách đất, vách ván ngăn buồng, bếp giữa nhà, ngô treo gác, bàn thờ); chi tiết trong nhà chưa đối chiếu ảnh thật."""
from nen import *
import ron,random

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def lop(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def van(x0,x1,y0,y1,seed=3,mau=('#2E1F16','#35241A','#271A12')):
    """vách ván đứng, vân gỗ và mắt gỗ"""
    R=random.Random(seed); s=rect(x0,y0,x1-x0,y1-y0,'#0C0806'); x=x0
    while x<x1:
        w=R.randint(96,140); s+=p(f'M{x},{y0-10} H{x+w} V{y1} H{x}Z',R.choice(mau),7)
        for k in range(3):
            a=x+R.randint(16,w-16); b=R.randint(y0,y1-260); s+=ln(f'M{a},{b} c{R.randint(-10,10)},80 {R.randint(-12,12)},160 {R.randint(-6,6)},{R.randint(200,340)}',c='#170E09',w=3)
        if R.random()<.5:
            a=x+w//2; b=R.randint(y0+80,y1-120); s+=el(a,b,13,26,'#160D08',0)+f'<ellipse cx="{a}" cy="{b}" rx="24" ry="44" fill="none" stroke="#170E09" stroke-width="3"/>'
        x+=w+5
    return s
def dat_vach(x0,x1,y1,seed=4):
    """vách đất trình tường: lớp nện ngang, vết nứt"""
    R=random.Random(seed); s=rect(x0,0,x1-x0,y1,'#4A3324')
    for y in range(120,y1,118): s+=ln(f'M{x0},{y} q{(x1-x0)//4},{R.randint(-8,8)} {(x1-x0)//2},0 t{(x1-x0)//2},0',c='#2E1E14',w=6)
    s+=''.join(el(R.randint(x0,x1),R.randint(30,y1-20),R.randint(3,9),R.randint(2,6),R.choice(('#6A4C34','#2A1A10')),0) for _ in range(150))
    s+=''.join(ln(f'M{(a:=R.randint(x0+40,x1-60))},{(b:=R.randint(60,y1-200))} l{R.randint(-18,18)},40 l{R.randint(-14,14)},34 l{R.randint(-20,20)},46',c='#1E120B',w=3) for _ in range(6))
    return s
def ngo(x,y,s=1.0,seed=1):
    """chùm ngô treo gác"""
    R=random.Random(seed); g=ln('M0,-90 L0,0',c='#0E0907',w=7)
    for i in range(9):
        a=R.randint(-70,70); b=R.randint(0,70); g+=f'<g transform="translate({a},{b}) rotate({-a*.45:.0f})">'+p('M-17,0 C-20,54 -9,96 0,104 C9,96 20,54 17,0 Q0,-12 -17,0Z',R.choice(('#A8781E','#8E641A','#B8862A')),5)+ln('M-7,14 V86 M6,14 V86',c='#5E4010',w=3)+p('M-17,0 q-24,-28 -14,-46 q18,10 22,38Z','#8A7A4A',4)+'</g>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def ban_tho(x,y,s=1.0):
    g=p('M-190,0 H190 V26 H-190Z','#2A1A10',8)+p('M-96,-190 H96 V-8 H-96Z','#7E1C1C',7)+''.join(ln(f'M{a},-170 v140',c='#C9A24A',w=6) for a in(-58,-20,20,58))
    g+=p('M-44,-6 Q-40,-44 0,-44 Q40,-44 44,-6Z','#4A4038',6)+''.join(ln(f'M{a},-44 l{a//3},-76',c='#8A6A3A',w=4)+el(a+a//3,-120,4,4,'#FF9A3C',0) for a in(-18,0,18))
    g+=''.join(p(f'M{a-20},-6 Q{a-18},14 {a},14 Q{a+18},14 {a+20},-6Z','#B8AE96',4) for a in(-130,130))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def san_dat(y=820,seed=9):
    R=random.Random(seed); s=rect(0,y,W,H-y,'#241811')+ln(f'M0,{y} H1920',c='#120B07',w=9)
    s+=''.join(el(R.randint(0,1920),R.randint(y+16,1070),R.randint(4,22),R.randint(2,7),R.choice(('#35241A','#1A100B')),0) for _ in range(170))
    return s
def bep_da(x,y,s=1.0):
    """bếp giữa nhà: ba hòn đá, củi, than (ngọn lửa vẽ động trong cảnh)"""
    g=el(0,10,250,60,'#140D09',0)+''.join(ln(f'M{a},{b} l{c},{d}',c='#2E1C10',w=26) for a,b,c,d in((-190,30,170,-26),(180,34,-160,-30),(-20,50,26,-52)))
    g+=''.join(el(a,b,r,r*.6,'#FF8A34',0)+el(a,b-2,r*.5,r*.3,'#FFD27A',0) for a,b,r in((-44,14,16),(-6,6,19),(32,16,17),(60,6,11)))
    g+=''.join(p(f'M{a-52},{b} C{a-56},{b-66} {a-18},{b-90} {a+10},{b-84} C{a+52},{b-74} {a+58},{b-14} {a+50},{b}Z','#3E3A38',9) for a,b in((-170,40),(168,42),(10,-6)))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def nha_dao():
    """trong nhà đất: bên trái vách đất và bàn thờ, bên phải vách ván ngăn buồng"""
    s=dat_vach(0,1190,830)+van(1190,1920,0,830,21)+p('M-10,-10 H1930 V70 H-10Z','#140D09',8)+''.join(p(f'M{a},60 h34 v80 h-34Z','#1A110B',6) for a in(90,560,1040,1560))
    s+=p('M-10,120 H1930 V150 H-10Z','#1E130C',7)+''.join(ngo(x,200,k,x) for x,k in((180,1.0),(380,.86),(960,.92),(1110,.8),(1760,.9)))+ban_tho(660,430,1.0)+p('M1170,0 H1212 V830 H1170Z','#1A110B',8)
    s+=san_dat(820)+lop('ld1',330,930,1000,'#D8641E',.5)+bep_da(300,930,.92)+rect(0,0,W,H,'#05030A','opacity=".16"')
    return xong(s,.15,.62)
def nha_dao_mo(): d,s=nha_dao(); return blur(d,s,9,'translate(960,540) scale(1.45) translate(-1000,-540)')
def vach():
    """vách ván sát ống kính, ánh bếp hắt từ bên trái"""
    s=van(0,1920,0,1090,55)+lop('lv1',120,900,1400,'#D8641E',.46)+rect(0,0,W,H,'#04030A','opacity=".22"')
    return xong(s,.18,.72)
def nen_chieu():
    """nền đất và chiếu, nhìn từ trên xuống"""
    R=random.Random(31); s=rect(0,0,W,H,'#20150F')+''.join(el(R.randint(0,1920),R.randint(0,1080),R.randint(4,20),R.randint(3,10),R.choice(('#33231A','#160E09')),0) for _ in range(230))
    s+=p('M150,230 L1760,180 L1880,1000 L60,1040Z','#5A4426',9)+''.join(ln(f'M{150-k*3},{230+k*27} L{1760+k*4},{180+k*27}',c='#3E2E18',w=5) for k in range(1,30))+''.join(ln(f'M{a},215 L{a-40},1030',c='#4A381F',w=4) for a in range(260,1760,90))
    s+=lop('lc1',300,200,1200,'#D8641E',.4)
    return xong(s,.16,.72)
def toi(): return xong(rect(0,0,W,H,'#020203'),.12,.2)
N=dict(toi=toi,nha_dao=nha_dao,nha_dao_mo=nha_dao_mo,vach=vach,nen_chieu=nen_chieu)
