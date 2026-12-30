"""Nền tĩnh riêng: gian nhà đám tang miền Tây. Tách nền khỏi chuyển động."""
import random,math
from canh import D,rg,lg,rect,ln,p,el
import ron
R=lambda seed:random.Random(seed)
def gian_tang():
    d=D+ron.DEFS+lg('t_wall',[(0,'#262D31'),(.5,'#655541'),(1,'#3A302D')])+lg('t_floor',[(0,'#54463B'),(1,'#282A31')])+rg('t_lamp',950,730,1060,[(0,'#D4A46A',.52),(.42,'#8B683D',.17),(1,'#071820',.54)])
    s=rect(0,0,1920,1080,'#252A31')+p('M0,112 L1920,145 V835 L0,835Z','url(#t_wall)',0)+p('M0,835 H1920 V1080 H0Z','url(#t_floor)',0)
    r=R(76)
    # individual plank shades and grain; perspective through rafters and side frames.
    for i in range(23):
        x=i*87-40; col=r.choice(('#66513D','#7A6549','#57483D','#544739','#665945'))
        s+=rect(x,145,83,689,col,'opacity=".33"')+ln(f'M{x},145 Q{x-5},450 {x+3},835',c='#26252A',w=5)+ln(f'M{x+7},145 V830',c='#92765A',w=1.6,e='opacity=".52"')
        for j in range(9):
            xx=x+r.uniform(12,70); y=r.uniform(150,790); h=r.uniform(22,105)
            s+=ln(f'M{xx:.1f},{y:.1f} q{r.uniform(-5,5):.1f},{h*.5:.1f} 1,{h:.1f}',c=r.choice(('#A08862','#332F2D','#3B3934')),w=r.uniform(.7,2),e='opacity=".36"')
        yy=r.uniform(230,670); s+=el(x+43,yy,7,15,'#2F2C29',0,'opacity=".47"')+f'<ellipse cx="{x+43}" cy="{yy}" rx="15" ry="30" stroke="#A08060" stroke-width="1.5" fill="none" opacity=".16"/>'
    for x in range(-400,2500,190):s+=ln(f'M{960+(x-960)*.22:.0f},835 L{x},1080',c='#28282B',w=5)
    for y in (858,910,994):s+=ln(f'M0,{y} H1920',c='#2E2B29',w=4)
    s+=p('M0,0 H1920 V121 L0,91Z','#1A2025',0)+p('M0,104 L1920,139 V158 L0,125Z','#3B332E',3)
    for x in (39,1810):s+=p(f'M{x},85 h66 l-8,995 h-81Z','#342B28',6)+ln(f'M{x+13},110 l-10,925',c='#796449',w=4)
    # Altar on left, framed portrait, incense bowl and folded white cloth.
    s+=p('M97,500 L310,500 L338,526 H76Z','#594635',5)+rect(108,526,20,230,'#332B29')+rect(290,526,20,230,'#332B29')
    s+=rect(135,294,117,167,'#362D29','stroke="#A08A63" stroke-width="4"')+rect(143,302,101,151,'#646056')+el(193,357,25,31,'#353638',0)+p('M154,446 Q151,387 192,387 Q235,387 233,446Z','#3E3D3C',1)
    s+=p('M178,487 Q169,469 182,453 H219 Q230,471 221,487Z','#524438',3)
    for i in range(3):s+=ln(f'M{187+i*11},460 l-5,-52',c='#87654C',w=2)+el(182+i*11,408,2,2,'#DE9F62',0)
    s+=p('M98,510 L150,506 L170,527 L105,532Z','#C7BDA6',3)
    # Open slatted window, storm blue light through.
    s+=rect(1490,273,250,282,'#2A2223','stroke="#211F24" stroke-width="13"')+rect(1504,287,223,255,'#273D49')
    for x in (1545,1610,1674):s+=rect(x,287,10,255,'#382E2C')
    s+=rect(1504,405,223,9,'#382E2C')+p('M1504,542 H1727 L1830,735 L1510,742Z','#7397B2',0,'opacity=".10"')
    s+=rect(0,0,1920,1080,'url(#t_lamp)')
    return d,s
N={'gian_tang':gian_tang}
