"""Vẽ ảnh bìa YouTube bằng chính hình của tập → ../2. Video/anh-bia-A.jpg, -B.jpg (1920×1080, dưới 2 MB).
Chạy: python anh_bia.py   (cần nen/ đã vẽ và Playwright như khi dựng: đặt TRUYENMA_PW nếu cần)"""
import os,sys,subprocess,tempfile,base64
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.abspath(os.path.join(HERE,'..','..','.claude','skills','hieuai-truyen-ma','engine'))
sys.path[:0]=[ENG,HERE]; sys.dont_write_bytecode=True
import canh,ron,tap,canh_cau
from kit import ln,el,p,NV,M
from dao_dien import F as DEFS_
import vat as V_
RA=os.path.join(HERE,'..','2. Video')
def chu(x,y,s,co,mau,day,neo='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{neo}" font-family="Be Vietnam Pro" font-weight="800" font-size="{co}" fill="{mau}" '
            f'stroke="#07040A" stroke-width="{day}" stroke-linejoin="round" paint-order="stroke">{s}</text>')
def anh(ten,x=0,k=1.0,mo=4):
    b=base64.b64encode(open(os.path.join(HERE,'nen',ten+'.png'),'rb').read()).decode()
    return f'<filter id="xa{ten}"><feGaussianBlur stdDeviation="{mo}"/></filter><image href="data:image/png;base64,{b}" x="{x}" y="{-540*(k-1):.0f}" width="{1920*k:.0f}" height="{1080*k:.0f}" filter="url(#xa{ten})"/>'
def quang(x,y,rx,ry,c,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def tru(x,y,rx,ry,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity="{o}" filter="url(#r_mo30)"/>'

def liep(x0,x1,w=46,cach=190):
    """cánh cửa liếp nan tre chắn trước, viền sáng lửa phía người nhìn"""
    s=''.join(ln(f'M{x},-30 L{x+8},1110',c='#1A0E06',w=w)+ln(f'M{x-w*.3:.0f},-30 L{x+8-w*.3:.0f},1110',c='#B0662A',w=8) for x in range(x0,x1,cach))
    return s+ln(f'M{x0-60},150 H{x1}',c='#1A0E06',w=54)+ln(f'M{x0-60},930 H{x1}',c='#1A0E06',w=54)

def bia_A():
    """con thú lông đen mắt người đứng ngoài cửa liếp, chữ AI GÕ?"""
    s=anh('rung_dem',-60,1.1,6)+'<rect width="1920" height="1080" fill="#02050A" opacity=".35"/>'
    s+=quang(1320,520,720,640,'#6A9AC8',.45)+tru(1320,700,520,420,.3)
    cx,cy,k=1700,640,3.3
    s+=V_.g(cx,cy,k,V_.thu_nam(0,1,.01))
    hx,hy=cx-200*k,cy+20*k
    for sx in(-1,1):
        ex,ey=hx+(sx*44-14)*k,hy-16*k
        s+=(f'<ellipse cx="{ex}" cy="{ey}" rx="92" ry="60" fill="#FFC040" opacity=".55" filter="url(#r_mo9)"/>'
            +el(ex,ey,52,40,'#F8ECC0',8)+el(ex,ey,12,28,'#3A0800',0)+el(ex-16,ey-14,8,8,'#FFFFFF',0))
    s+=V_.g(hx-10,hy+62*k,.46,V_.mieng_ngai(0,.35,dom=0,rang=True,hong=False))
    s+=liep(720,2000,30,300)
    s+=quang(120,940,460,380,'#FF8A30',.5)
    s+=chu(480,520,'AI',300,'#F6F0DC',50)+chu(480,850,'GÕ?',300,'#E8362C',50)
    s+=chu(90,110,'TRUYỆN MA DÂN GIAN',58,'#F0C46A',14,'start')
    return s

def bia_B():
    """kẻ mang mặt người bạn: cười, mắt xanh không chớp, củ ngải phát sáng"""
    s=anh('nha',-60,1.1,7)+'<rect width="1920" height="1080" fill="#02060E" opacity=".55"/>'
    s+=quang(1240,520,620,620,'#3FAE80',.5)+quang(200,820,520,420,'#FF7A28',.55)
    s+=M('dacgia','cuoi',x=1300,y=520,s=4.3,chop_=False,xanh=1.0,ls='lanh',liec=-6)(0,0)
    s+=V_.g(1300,748,.42,V_.mieng_ngai(0,.3,dom=0,rang=True,hong=False))
    s+=quang(520,880,330,240,'#8CFFC0',.6)+V_.g(520,860,2.3,V_.ngai(0,1.0))
    s+=V_.g(480,1150,1.35,V_.ban_tay(NV['sang']['da'],NV['sang']['ao'],cong=.3),20)
    s+=chu(470,390,'ĐỪNG',260,'#F6F0DC',44)+chu(470,660,'MỞ!',260,'#E8362C',44)
    s+=chu(90,100,'TRUYỆN MA DÂN GIAN',52,'#F0C46A',14,'start')
    return s

def chup(ten,than):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{canh.D}{DEFS_}{than}{ron.phu(.12,.5)}</svg>'
    with tempfile.TemporaryDirectory() as d:
        i,o=os.path.join(d,'a.svg'),os.path.join(d,'a.png'); open(i,'w',encoding='utf8').write(svg)
        subprocess.run(['node',os.path.join(ENG,'chup.mjs'),i,o,'1920','1080','1'],check=True)
        ra=os.path.join(RA,f'anh-bia-{ten}.jpg'); subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-q:v','3',ra],check=True)
    print(ra,os.path.getsize(ra)//1024,'KB')
if __name__=='__main__':
    os.makedirs(RA,exist_ok=True)
    for ten,f in(('A',bia_A),('B',bia_B)): chup(ten,f())
