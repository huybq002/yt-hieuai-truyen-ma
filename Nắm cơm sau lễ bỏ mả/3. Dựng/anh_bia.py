"""Vẽ ảnh bìa YouTube bằng chính hình của tập → ../2. Video/anh-bia-A.jpg, -B.jpg (1920×1080, dưới 2 MB).
Chạy: python anh_bia.py   (cần Playwright như khi dựng: đặt TRUYENMA_PW nếu cần)"""
import os,sys,subprocess,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); ENG=os.path.join(HERE,'..','..','.claude','skills','hieuai-truyen-ma','engine')
sys.path[:0]=[os.path.abspath(ENG),HERE]; sys.dont_write_bytecode=True
import canh,ron,tap,hinh_tap as H
from nhanvat import p,ln,el
RA=os.path.join(HERE,'..','2. Video')

def chu(x,y,s,co,mau,day,neo='middle',them=''):
    return (f'<text x="{x}" y="{y}" text-anchor="{neo}" font-family="Be Vietnam Pro" font-weight="800" font-size="{co}" fill="{mau}" '
            f'stroke="#07040A" stroke-width="{day}" stroke-linejoin="round" paint-order="stroke" {them}>{s}</text>')
def quang(x,y,rx,ry,c,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#r_mo30)" style="mix-blend-mode:screen"/>'
def tru(x,y,rx,ry,o): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#000" opacity="{o}" filter="url(#r_mo30)"/>'
def nen_cau_thang(mo=6,toi=.34,dx=0,k=1.0):
    return ('<rect width="1920" height="1080" fill="#05070C"/>'
            f'<filter id="xa" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="{mo}"/></filter>'
            f'<g filter="url(#xa)"><g transform="translate({dx},0) scale({k})">{ron.canh_cau_thang()}</g></g><rect width="1920" height="1080" fill="#02060E" opacity="{toi}"/>')
def nam_com(x,y,s):
    """nắm cơm trắng trên mảnh lá, trong bàn tay xám"""
    la=p('M-210,40 Q-120,-50 0,-30 Q150,-60 230,20 Q120,110 -20,96 Q-150,104 -210,40Z','#2F5A38',9)+ln('M-190,40 Q0,20 210,22',c='#163020',w=7)
    com=p('M-118,10 C-132,-84 -62,-132 4,-132 C86,-132 132,-70 116,12 C92,56 -92,58 -118,10Z','#F1ECD8',10)+H.com_hat(0,-50,96,66,90,5)
    return f'<g transform="translate({x},{y}) scale({s})">{la}{com}</g>'

def bia_A():
    s=nen_cau_thang(mo=7,toi=.42,dx=300,k=1.12)
    s+=quang(560,520,640,620,'#5E8CA8',.34)+tru(1500,480,620,560,.5)
    s+=f'<g transform="translate(560,560) scale(5.1) rotate(-7)"><g filter="url(#r_vien)"><g filter="url(#r_ban)">{ron.dau_ma(5,.85,1.0)}</g></g></g>'
    s+=quang(560-168,460,70,60,'#D8F0C8',.34)+quang(560+160,430,70,60,'#D8F0C8',.34)
    s+=tru(1010,1060,420,200,.6)
    s+=ron.ban_tay(1000,1130,-90,3.2)+nam_com(1000,930,1.12)
    s+=chu(1530,112,'TRUYỆN MA TÂY NGUYÊN',52,'#F0C46A',12)
    s+=chu(1540,515,'BỎ',312,'#F6F0DC',38)+chu(1540,860,'MẢ',312,'#E8362C',38)
    return s

def bia_B():
    s=nen_cau_thang(mo=2.5,toi=.14,dx=-240,k=1.14)
    s+=quang(1330,620,520,620,'#7CA8C0',.3)
    s+=ron.ma_doi(1620,1150,1.45,cui=1,sang=0,mieng=0)
    s+=ron.tuong(1260,1120,1.5,tay='bat',moi=True,mat_mo=1)
    s+=tru(330,800,560,520,.6)
    s+=f'<g transform="translate(420,1010) scale(1)">{H.g(0,0,1,0,"")}</g>'
    s+=(f'<g filter="url(#r_vien)">'+p('M40,1100 C90,860 250,800 430,800 C610,800 770,870 820,1100Z','#4A3A52',12)+'</g>'
        f'<g transform="translate(430,640) scale(3.5) rotate(-4)">{ron.mat_nguoi("len",bieu="so",liec=12,mo_mieng=.55)}</g>')
    s+=quang(560,620,260,330,'#FF9A40',.22)
    s+=chu(70,250,'CÒN CƠM?',196,'#F6F0DC',32,'start')
    s+=chu(78,330,'TRUYỆN MA TÂY NGUYÊN',50,'#F0C46A',12,'start')
    return s

def chup(ten,than):
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{canh.D}{ron.DEFS}{than}{ron.phu(.14,.62)}</svg>')
    with tempfile.TemporaryDirectory() as d:
        i,o=os.path.join(d,'a.svg'),os.path.join(d,'a.png'); open(i,'w',encoding='utf8').write(svg)
        subprocess.run(['node',os.path.join(ENG,'chup.mjs'),i,o,'1920','1080','1'],check=True)
        ra=os.path.join(RA,f'anh-bia-{ten}.jpg')
        subprocess.run(['ffmpeg','-y','-v','error','-i',o,'-q:v','3',ra],check=True)
    print(ra,os.path.getsize(ra)//1024,'KB')

if __name__=='__main__':
    os.makedirs(RA,exist_ok=True)
    for ten,f in(('A',bia_A),('B',bia_B)): chup(ten,f())
