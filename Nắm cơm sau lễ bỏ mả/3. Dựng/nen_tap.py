"""Nền riêng của tập (kiểu rợn). Chạy: tm.py nen <đoạn>"""
from nen import *
import ron,random
def xong(s): return D+ron.DEFS, s+ron.phu(.16,.55)
def vach_nua(mau,khe,seed=3):
    R=random.Random(seed); s=rect(0,0,W,H,'#07060A')
    x=0
    while x<W:
        w=R.randint(54,82); s+=p(f'M{x},-10 L{x+w},-10 L{x+w},860 L{x},860Z',R.choice(mau),6)+ln(f'M{x+w*.4:.0f},{R.randint(40,300)} l{R.randint(-6,6)},{R.randint(120,420)}',c='#0B0807',w=4)
        if R.random()<.22: s+=rect(x+w-3,R.randint(80,300),7,R.randint(180,480),khe,'opacity=".85"')
        x+=w+3
    s+=p('M-10,300 H1930 V340 H-10Z','#1B120C',7)+p('M-10,850 H1930 V1090 H-10Z','#1A120E',8)
    return s+''.join(ln(f'M-10,{y} H1930',c='#0A0705',w=5) for y in(930,1010))
def thang(): return xong(ron.canh_cau_thang())
def vach(): return xong(vach_nua(('#221A17','#1C1614','#261C18'),'#6E93A8')+rect(0,0,W,H,'#0A1428','opacity=".28"'))
def bepron():
    s=vach_nua(('#241A15','#1E1613','#2A1E17'),'#4F6E80',8)+'<radialGradient id="l" gradientUnits="userSpaceOnUse" cx="1380" cy="900" r="760"><stop offset="0" stop-color="#C85A1E" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    s+=rect(0,0,W,H,'url(#l)','style="mix-blend-mode:screen"')+el(1380,930,170,40,'#120C0A',7)+''.join(ln(f'M{1380+a},{930+b} l{c},{d}',c='#3A2416',w=22) for a,b,c,d in((-130,6,150,-22),(120,10,-140,-26),(-20,26,40,-52)))+''.join(el(1380+a,928+b,9,6,'#FF9A3C',0) for a,b in((-30,0),(12,8),(44,-6),(-4,-12)))
    return xong(s)
def bepam():
    s=vach_nua(('#8A5A34','#7A4E2E','#96663C'),'#FFD590',12)+'<radialGradient id="l" gradientUnits="userSpaceOnUse" cx="1340" cy="800" r="1100"><stop offset="0" stop-color="#FFB24A" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    s+=rect(0,0,W,H,'url(#l)','style="mix-blend-mode:screen"')+lua(1420,930,1.3)
    return D+ron.DEFS,s+ron.phu(.14,.5)
def mo_trong():
    s=ron.canh_nha_mo()
    # khúc gỗ đế còn đó, tượng đã đi mất; vệt kéo lê trên đất
    s+=ln('M1090,990 Q900,1030 640,1085 M1170,1000 Q990,1052 790,1095',c='#0C0706',w=26)+ln('M1090,990 Q900,1030 640,1085',c='#4A3326',w=8)
    s+=el(1150,1000,150,26,'#000',0,'opacity=".5"')+p('M1036,820 L1042,996 Q1150,1022 1258,996 L1264,820Z','#4C4034',8)+el(1150,820,114,24,'#6B5A46',8)+el(1150,820,70,13,'none',3)+ln('M1086,850 l-4,120 M1200,848 l6,118',c='#2A201A',w=5)
    return xong(s)
def thang_toi():
    """chính cái sân chân thang, nhoè và tối: nền cho cận tượng, cận mặt ma"""
    s=f'<g filter="url(#r_mo9)"><g transform="translate(960,540) scale(2.1) translate(-1240,-760)">{ron.canh_cau_thang()}</g></g>'
    s+=rect(0,0,W,H,'#03060A','opacity=".55"')
    return xong(s)
N=dict(thang=thang,vach=vach,bepron=bepron,bepam=bepam,mo_trong=mo_trong,thang_toi=thang_toi)
