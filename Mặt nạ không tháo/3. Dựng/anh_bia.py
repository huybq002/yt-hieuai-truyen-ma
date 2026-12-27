"""Vẽ ảnh bìa YouTube bằng chính hình của tập → ../2. Video/anh-bia-A.jpg, -B.jpg (1920×1080, dưới 2 MB).
Chạy: python anh_bia.py   (cần nen/ đã vẽ và Playwright như khi dựng: đặt TRUYENMA_PW nếu cần)"""
import os,sys,subprocess,tempfile,base64
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.abspath(os.path.join(HERE,'..','..','.claude','skills','hieuai-truyen-ma','engine'))
sys.path[:0]=[ENG,HERE]; sys.dont_write_bytecode=True
import canh,tap
from dao_dien import LOC,F,vai_ao,g,p,ln,el
import ron,hinh as H
RA=os.path.join(HERE,'..','2. Video')
def chu(x,y,s,co,mau,day,neo='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{neo}" font-family="Be Vietnam Pro" font-weight="800" font-size="{co}" fill="{mau}" '
            f'stroke="#07040A" stroke-width="{day}" stroke-linejoin="round" paint-order="stroke">{s}</text>')
def anh(ten,x=0,k=1.0,mo=4):
    b=base64.b64encode(open(os.path.join(HERE,'nen',ten+'.png'),'rb').read()).decode()
    return f'<filter id="xa{ten}"><feGaussianBlur stdDeviation="{mo}"/></filter><image href="data:image/png;base64,{b}" x="{x}" y="{-540*(k-1):.0f}" width="{1920*k:.0f}" height="{1080*k:.0f}" filter="url(#xa{ten})"/>'
def quang(x,y,rx,ry,c,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def tru(x,y,rx,ry,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity="{o}" filter="url(#r_mo30)"/>'
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'
def nguoi(n,x,y,s,bieu,liec=0,rot=0,**k):
    return vai_ao(n,x,y,s)+f'<g transform="translate({x},{y}) scale({s},{s*1.08:.3f}) rotate({rot})">{ron.mat_nguoi(n,bieu=bieu,liec=liec,chop=0,**k)}</g>'

def bia_A():
    """mẹ đút cơm cho cái mặt gỗ đang cười, người con thật đứng khóc bên cạnh"""
    s=anh('nha_dao',-60,1.1,6)+'<rect width="1920" height="1080" fill="#05030A" opacity=".42"/>'
    s+=quang(1400,560,620,560,'#FF8A30',.45)+tru(380,620,520,620,.35)
    s+=mau('lua',H.mat_o(0,1430,520,1.75,mat=1,liec=-1,cuoi=1,com=9,mo=.45))
    s+=mau('lua',H.thia_tay(0,1225,800,1.75,r=-8))
    s+=mau('dem',nguoi('phu_van2',440,690,3.0,'khoc',liec=9,rot=-4,mo_mieng=.55))
    s+=quang(150,700,260,420,'#5C9AD0',.22)
    s+=chu(530,270,'MẸ ƠI!',290,'#F6F0DC',46)
    s+=chu(1420,95,'TRUYỆN MA TÂY BẮC',58,'#F0C46A',14)
    return s

def bia_B():
    """một khuôn mặt nửa là người, nửa đã thành cái mặt gỗ"""
    s=anh('vach',-60,1.1,7)+'<rect width="1920" height="1080" fill="#02060E" opacity=".45"/>'
    x,y,k=600,590,4.1
    s+=quang(x-120,860,620,420,'#FF7A28',.5)+tru(1520,560,600,700,.5)
    s+=mau('lua',nguoi('phu_van1',x,y,k,'so',liec=4,mo_mieng=.4))
    nua=f'<clipPath id="nua"><path d="M{x},0 L{x-26},200 L{x+22},390 L{x-18},540 L{x+26},690 L{x-14},820 L{x+16},960 L{x-6},1090 L{x+800},1090 V0Z"/></clipPath>'
    s+=nua+f'<g clip-path="url(#nua)">{mau("lua",H.mat_o(0,x,y+30,1.92,mat=1,liec=-.4,cuoi=1,day=False,toc=0))}</g>'
    s+=ln(f'M{x-20},250 L{x+22},390 L{x-18},540 L{x+26},690 L{x-14},820 L{x+6},900',c='#140A06',w=11)
    s+=chu(1420,520,'ĐỪNG',300,'#F6F0DC',46)+chu(1420,830,'ĐEO!',300,'#E8362C',46)
    s+=chu(1420,190,'TRUYỆN MA TÂY BẮC',58,'#F0C46A',14)
    return s

def chup(ten,than):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{canh.D}{F}{LOC}{than}{ron.phu(.12,.5)}</svg>'
    with tempfile.TemporaryDirectory() as d:
        i,o=os.path.join(d,'a.svg'),os.path.join(d,'a.png'); open(i,'w',encoding='utf8').write(svg)
        subprocess.run(['node',os.path.join(ENG,'chup.mjs'),i,o,'1920','1080','1'],check=True)
        ra=os.path.join(RA,f'anh-bia-{ten}.jpg'); subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-q:v','3',ra],check=True)
    print(ra,os.path.getsize(ra)//1024,'KB')
if __name__=='__main__':
    os.makedirs(RA,exist_ok=True)
    for ten,f in(('A',bia_A),('B',bia_B)): chup(ten,f())
