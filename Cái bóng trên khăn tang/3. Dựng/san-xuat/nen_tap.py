from pathlib import Path
import runpy
from canh import D,p,ln,el,rect,lg,dua
N=runpy.run_path(str(Path(__file__).resolve().parent.parent/'nen_tap.py'))['N']
def rach_sang():
    d=D+lg('sky_r',[(0,'#8A9A9B'),(1,'#CFCEAF')])+lg('water_r',[(0,'#8B8D6B'),(1,'#5F756A')])
    b=rect(0,0,1920,1080,'url(#sky_r)')+p('M0,440 Q450,422 820,455 Q1350,475 1920,422 V650 H0Z','#68724C',0)+rect(0,640,1920,440,'url(#water_r)')
    for i,x in enumerate(range(-100,2000,240)):
        y=560+i%2*25
        b+=p(f'M{x},{y-100} h180 v145 h-180Z','#6D5F42',5)+p(f'M{x-22},{y-100} L{x+84},{y-181} L{x+205},{y-100}Z','#55543C',6)
        b+=rect(x+40,y-58,46,100,'#514734')+ln(f'M{x+20},{y+45}v55 M{x+160},{y+45}v55',c='#493B2B',w=9)
    for i,x in enumerate([25,280,570,875,1170,1590,1880]):b+=dua(x,560,1.1,'#637D49',-12 if i%2 else 16)
    b+=p('M0,600 Q450,625 940,647 Q1400,658 1920,620 L1920,672 Q1020,695 0,650Z','#B0A17B',0)
    return d,b
N['rach_sang']=rach_sang
