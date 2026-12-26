"""Vẽ ảnh bìa YouTube bằng chính hình của tập → ../2. Video/anh-bia-A.jpg, -B.jpg (1920×1080, dưới 2 MB).
Chạy: python anh_bia.py   (cần nen/ đã vẽ và Playwright như khi dựng: đặt TRUYENMA_PW nếu cần)"""
import os,sys,subprocess,tempfile,base64
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.abspath(os.path.join(HERE,'..','..','.claude','skills','hieuai-truyen-ma','engine'))
sys.path[:0]=[ENG,HERE]; sys.dont_write_bytecode=True
import canh,tap
from chung import *
import canh_2 as Q,canh_3 as J
from dao_dien import F
RA=os.path.join(HERE,'..','2. Video')
def chu(x,y,s,co,mau,day,neo='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{neo}" font-family="Be Vietnam Pro" font-weight="800" font-size="{co}" fill="{mau}" '
            f'stroke="#07040A" stroke-width="{day}" stroke-linejoin="round" paint-order="stroke">{s}</text>')
def anh(ten,x=0,k=1.0,mo=4,cat=''):
    b=base64.b64encode(open(os.path.join(HERE,'nen',ten+'.png'),'rb').read()).decode()
    return f'<filter id="xa{ten}"><feGaussianBlur stdDeviation="{mo}"/></filter><g {cat}><image href="data:image/png;base64,{b}" x="{x}" y="{-540*(k-1):.0f}" width="{1920*k:.0f}" height="{1080*k:.0f}" filter="url(#xa{ten})"/></g>'
def quang(x,y,rx,ry,c,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def tru(x,y,rx,ry,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity="{o}" filter="url(#r_mo30)"/>'
def mat(n,x,y,s,r,m): return g(x,y,s,r,m)

def bia_A():
    """hai người vợ sát hai bên cửa: trong nhà ấm mà cười sai, ngoài cửa ướt lạnh và mặt đang nhạt đi"""
    s='<rect width="1920" height="1080" fill="#050B18"/><clipPath id="tr"><rect width="960" height="1080"/></clipPath><clipPath id="ph"><rect x="960" width="960" height="1080"/></clipPath>'+anh('nhabep',-200,1.0,4,'clip-path="url(#tr)"')+anh('ngoai',620,1.0,5,'opacity=".55" clip-path="url(#ph)"')
    s+=quang(430,560,560,560,'#FF8A30',.42)+quang(1500,470,480,520,'#5C9AD0',.34)
    trong=vai_ao('trongb',0,0,1.0)+g(0,0,1,0,ron.mat_nguoi('trongb',bieu='cuoi',liec=9,mo_mieng=.35,chop=0))
    ngoai=vai_ao('uot',0,0,1.0)+g(0,0,1,0,D.mat_phan('uot',.75,.16,.3,.75,id_='bn',bieu='so',mo_mieng=.55,chop=0,liec=-7))
    s+=mau('am',g(470,420,3.4,-5,trong))+mau('dem',g(1450,420,3.4,5,ngoai))
    s+=''.join(VI.giot(.35+i*.31,x,y,y+300,1.6,0,2.4) for i,(x,y) in enumerate(((1235,560),(1690,600),(1330,820))))
    s+='<rect x="934" y="-10" width="52" height="1100" fill="#1C130C" stroke="#07040A" stroke-width="12"/><rect x="946" y="-10" width="9" height="1100" fill="#5A4028"/>'
    s+=tru(960,1010,1100,170,.72)
    s+=chu(960,975,'<tspan fill="#F6F0DC">AI LÀ </tspan><tspan fill="#E8362C">VỢ?</tspan>',280,'#fff',44)
    return s

def bia_B():
    """một khuôn mặt nửa là vợ, nửa nhẵn như măng vừa lột"""
    s=anh('nhabep',-60,1.1,6)+'<rect width="1920" height="1080" fill="#02060E" opacity=".45"/>'
    s+=quang(560,900,620,420,'#FF7A28',.5)+tru(1560,540,560,700,.55)
    x,y,k=610,500,4.3
    s+=mau('am',vai_ao('in',x,y,k))
    s+=mau('am',g(x,y,k,0,ron.mat_nguoi('in',bieu='so',chop=0,liec=4,mo_mieng=.3)))
    tron=g(x,y,k,0,D.mat_phan('trongb',0,0,0,0,id_='bt',chop=0)+f'<g>{p("M22,-20 Q46,-40 70,-20 Q46,0 22,-20Z","#E9E4D2",3)}{el(46,-20,8.5,8.5,"#120A08",0)}</g>')
    s+=f'<clipPath id="nua"><path d="M{x},0 L{x-26},180 L{x+22},330 L{x-18},470 L{x+26},600 L{x-14},740 L{x+16},900 L{x+700},900 V0Z"/></clipPath><g clip-path="url(#nua)">{mau("som",tron)}</g>'
    s+=f'<path d="M{x-14},230 L{x+22},330 L{x-18},470 L{x+26},600 L{x-14},740 L{x+4},860" fill="none" stroke="#1A0C0A" stroke-width="9" stroke-linejoin="round"/>'
    s+=chu(1475,500,'ĐỪNG',240,'#F6F0DC',38)+chu(1475,770,'MỞ CỬA',188,'#E8362C',36)
    s+=chu(1475,190,'TRUYỆN MA TÂY BẮC',58,'#F0C46A',14)
    return s

def chup(ten,than):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{canh.D}{F}{than}{ron.phu(.12,.5)}</svg>'
    with tempfile.TemporaryDirectory() as d:
        i,o=os.path.join(d,'a.svg'),os.path.join(d,'a.png'); open(i,'w',encoding='utf8').write(svg)
        subprocess.run(['node',os.path.join(ENG,'chup.mjs'),i,o,'1920','1080','1'],check=True)
        ra=os.path.join(RA,f'anh-bia-{ten}.jpg'); subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-q:v','3',ra],check=True)
    print(ra,os.path.getsize(ra)//1024,'KB')
if __name__=='__main__':
    os.makedirs(RA,exist_ok=True)
    for ten,f in(('A',bia_A),('B',bia_B)): chup(ten,f())
