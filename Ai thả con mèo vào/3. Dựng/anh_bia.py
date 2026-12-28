"""Vẽ ảnh bìa YouTube bằng chính hình của tập → ../2. Video/anh-bia-A.jpg, -B.jpg (1920×1080, dưới 2 MB).
Chạy: python anh_bia.py   (cần nen/ đã vẽ và Playwright như khi dựng: đặt TRUYENMA_PW nếu cần)"""
import os,sys,subprocess,tempfile,base64
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.abspath(os.path.join(HERE,'..','..','.claude','skills','hieuai-truyen-ma','engine'))
sys.path[:0]=[ENG,HERE]; sys.dont_write_bytecode=True
import canh,tap
from dao_dien import LOC,F,vai_ao,g,p,ln,el
import ron,hinh as H,do_vat as D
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
def mau(ls,m): return f'<g filter="url(#f_{ls})">{m}</g>'

def bia_A():
    """cái xác ngồi dậy mở trừng mắt (da xám xanh, tóc bạc, đúng như trong phim), con mèo đen mắt xanh ngồi phía trước"""
    s=anh('buong',-60,1.1,7)+'<rect width="1920" height="1080" fill="#02050A" opacity=".6"/>'
    s+=quang(1390,470,640,620,'#4FA89A',.42)+tru(1390,620,420,520,.35)+quang(520,760,400,360,'#FF8A30',.55)
    s+=D.mat_xam(1390,450,3.15,mo=.6)
    s+=D.meo_ngoi(0,520,1010,2.0)
    s+=chu(560,340,'AI THẢ?',240,'#F6F0DC',44)
    s+=chu(130,95,'TRUYỆN MA DÂN GIAN',58,'#F0C46A',14,'start')
    return s

def bia_B():
    """nửa mặt bà hiền đang cười (ánh đèn ấm), nửa mặt cái xác (xám xanh, lạnh)"""
    x,y,sc=620,500,4.2
    s=anh('buong_mo',-60,1.1,7)+'<rect width="1920" height="1080" fill="#02060E" opacity=".55"/>'
    s+=quang(260,760,560,520,'#FF7A28',.55)+quang(1000,420,460,600,'#4FA89A',.36)+tru(1500,560,620,700,.5)
    s+=(f'<clipPath id="c_trai"><rect x="-200" y="-200" width="{x+200}" height="1500"/></clipPath><clipPath id="c_phai"><rect x="{x}" y="-200" width="2400" height="1500"/></clipPath>'
        +'<g clip-path="url(#c_trai)">'+mau('lua',H.ba(x,y,sc,xac=False,mo=.5,xoa=False))+'</g>'
        +'<g clip-path="url(#c_phai)">'+H.ba(x,y,sc,xac=True,mo=.4,xoa=False)+'</g>'
        +ln(f'M{x},{y-200*sc} q14,{90*sc} -8,{190*sc} t6,{170*sc}',c='#0A0406',w=14))
    s+=chu(1440,520,'ĐỪNG',290,'#F6F0DC',46)+chu(1440,830,'THƯA!',290,'#E8362C',46)
    s+=chu(1440,190,'TRUYỆN MA DÂN GIAN',58,'#F0C46A',14)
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
