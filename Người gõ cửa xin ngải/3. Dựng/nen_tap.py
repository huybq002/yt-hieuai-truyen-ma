"""Nền riêng của tập 8. Chạy: tm.py nen <đoạn>."""
from nen import *
import math,random
import ron

def xong(s,hat=.15,goc=.55): return D+ron.DEFS, s+ron.phu(hat,goc)
def vach(mau='#2A2018',seed=3,y1=930):
    """vách phên đan: nan đứng bản to, nẹp ngang"""
    R=random.Random(seed); s=rect(0,0,W,y1,mau); x=0
    while x<W:
        w=R.randint(46,70); s+=p(f'M{x},0 h{w-7} v{y1} h{-w+7}Z',R.choice(('#2E2218','#342618','#281C12')),3); x+=w
    for y in (190,520,790): s+=p(f'M-10,{y} H1930 V{y+26} H-10Z','#1C120A',6)
    return s
def dat(y=930,seed=5):
    R=random.Random(seed); s=rect(0,y,W,H-y,'#1E140E')
    s+=''.join(el(R.randint(0,1920),R.randint(y+10,H-10),R.randint(6,34),R.randint(3,10),R.choice(('#32241A','#271B13','#3C2C1F')),0) for _ in range(150))
    return s
def cua_lip():
    """trong nhà Sang lúc khuya: vách phên, áo tơi, chum nước; ô cửa để cảnh vẽ cánh liếp động"""
    s=vach()+dat()
    s+=p('M180,250 C130,330 100,520 110,660 Q200,690 300,660 C310,520 280,330 230,250Z','#4A3A20',8)+''.join(ln(f'M{205+i*4},270 L{130+i*30},660',c='#2E2412',w=5) for i in range(6))+ln('M205,200 V256',w=8)
    s+=p('M1560,720 C1500,760 1500,900 1560,940 H1720 C1780,900 1780,760 1720,720Z','#32241C',9)+el(1640,720,84,22,'#1A100A',8)
    s+=rect(0,0,W,H,'#05040A','opacity=".3"')+lop_('c1',960,520,880,'#4A7090',.3)+lop_('c2',1700,980,520,'#A85A18',.3)
    return xong(s,.18,.85)
def lop_(i,x,y,r,c,o):
    return (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<rect width="1920" height="1080" fill="url(#{i})" style="mix-blend-mode:screen"/>')
def giuong():
    """nhìn từ trên xuống: chiếu cói trên chõng tre"""
    R=random.Random(9); s=rect(0,0,W,H,'#5E4A28')
    s+=''.join(ln(f'M0,{y} H1920',c=R.choice(('#6E5832','#52401F','#77603A')),w=R.choice((5,8))) for y in range(8,1080,17))
    for x in (70,1850): s+=p(f'M{x-26},-10 H{x+26} V1090 H{x-26}Z','#8A2A20',7)
    s+=rect(0,0,W,H,'#08060C','opacity=".45"')+lop_('g1',1700,120,1200,'#D0701C',.45)+lop_('g2',200,980,900,'#2A4A70',.35)
    return xong(s,.18,.9)
def san_dem():
    """ngoài sân đêm trăng: núi đen, nhà tranh, cửa liếp, bụi tre"""
    R=random.Random(12)
    s='<linearGradient id="sd_t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1830"/><stop offset="1" stop-color="#2E4A64"/></linearGradient>'+rect(0,0,W,H,'url(#sd_t)')
    s+=el(330,170,210,210,'#6A8AA8',0,'opacity=".35" filter="url(#r_mo30)"')+el(330,170,74,74,'#EEF2DC',0)
    s+=p('M-20,520 L220,330 L470,450 L760,250 L1060,470 L1330,360 L1640,500 L1940,380 V760 H-20Z','#0C1620',0)
    s+=p('M860,330 L1180,150 H1940 V330Z','#2A2012',9)+''.join(ln(f'M{(x:=R.randint(930,1910))},{R.randint(230,300)} l{R.randint(-26,6)},{R.randint(30,70)}',c=R.choice(('#4A3A1E','#1C1408')),w=6) for _ in range(150))
    s+=p('M900,326 H1940 V830 H900Z','#1E1710',9)+''.join(ln(f'M{x},340 V820',c='#140E09',w=7) for x in range(940,1920,58))
    s+=p('M1080,430 H1340 V830 H1080Z','#3A2816',9)+''.join(ln(f'M{x},436 V826',c='#1C1208',w=6) for x in range(1106,1340,28))+''.join(ln(f'M1080,{y} H1340',c='#5A4024',w=10) for y in (500,640,770))
    s+=''.join(ln(f'M{x},900 C{x-20},600 {x+R.randint(-60,40)},300 {x+R.randint(-90,90)},-30',c='#0A140E',w=R.randint(14,24)) for x in (40,110,170,1800,1880))
    s+=rect(0,826,W,254,'#1A1E20')+''.join(el(R.randint(0,1920),R.randint(850,1070),R.randint(10,60),R.randint(3,11),'#2E383C',0) for _ in range(90))
    s+=lop_('sd1',500,720,900,'#5A84A8',.35)
    return xong(s,.18,.8)
def toi(): return xong(rect(0,0,W,H,'#030203'),.12,.2)
N=dict(cua_lip=cua_lip,giuong=giuong,san_dem=san_dem,toi=toi)
