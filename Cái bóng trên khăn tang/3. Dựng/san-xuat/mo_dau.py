"""Cảnh 1–3: dùng đúng họa hình đã duyệt của V3, mốc chuyển theo giọng thật.
Các mốc tương đối trong hoạt họa V3 được co theo thời lượng thật của góc.
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from canh_cau import hook,whole,wall,whisper,close_hanh,cloth_macro,remembrance,floorhand,end,goc,head,G,lamp,F
from canh import p,rect,ln,el,dua,xuong
from dien import em,giu,nhieu
AMB_THEM={'tang_nhe':dict(de=-17,gio=-20,lua=-17)}
def warp(f,l,r):
    def scene(t,a,b):return f(l+(r-l)*max(0,min(1,(t-a)/max(.01,b-a))),l,r)
    return scene
def rach(t,a,b):
    # Chuyển hồi tưởng: đường rạch nước lớn, xuồng và mái nhà lá ven bờ.
    u=em((t-a)/max(.1,b-a));q=''
    for i in range(15):
        x=50+i*130+20*nhieu(t,.3,i); y=695+i%4*67
        q+=ln(f'M{x:.0f},{y} q80,-10 160,0',c='#B2C1A1',w=3,e='opacity=".42"')
    q+=xuong(650+420*u,815,1.2)
    return q
def canh(M):
    a=M.cau('Nhưng trên vách');b=M.cau('Chị Hai.');c=M.cau('Chị nghe lời')
    d=M.cau('Cái bóng sau');e=M.cau('Rồi nó đưa');f=M.chu('tay',e);g=M.chu('khăn',f+.03)
    h=M.cau('Mấy chục năm');i=M.cau('Không phải vì');j=M.cau('Mà vì chính');k=M.cau('Chuyện bắt đầu')
    # Tránh 2 góc trùng khung ở lời ngắn; tất cả đều gắn cụm lời.
    cuts=[(0,goc(hook,(1.10,1000,520),(1.22,995,505)),'tang_nhe','im'),
      (min(1.55,a*.53),goc(whole,(1,960,540),(1.06,960,540)),'tang_nhe','im'),
      (a,goc(warp(wall,5,9),(1.02,960,490),(1.16,1090,475)),'tang_nhe','mo'),
      (b,goc(whisper,(1.01,960,540),(1.09,960,510)),'tang_nhe','im'),
      (c,goc(whole,(1.05,960,540),(1.17,1090,540)),'tang_nhe','mo'),
      (d,goc(warp(wall,12.5,15.6),(1.10,1065,490),(1.19,1160,470)),'tang_nhe','tram'),
      (e,goc(warp(close_hanh,15.6,17),(1,960,540),(1.1,960,540)),'tang_nhe','cang'),
      (f,goc(warp(close_hanh,17,19),(1.2,1130,455),(1.28,1100,440)),'tang_nhe','cang'),
      (g,goc(cloth_macro,(1.05,960,490),(1.17,1000,450)),'tang_nhe','im'),
      (h,goc(remembrance,(1,960,540),(1.08,960,520)),'tang_nhe','tram'),
      (i,goc(floorhand,(1.03,960,540),(1.15,1090,600)),'tang_nhe','cang'),
      (j,goc(warp(end,26.4,29.12),(1,960,540),(1.10,960,520)),'tang_nhe','tram'),
      (k,goc(rach,(1,960,540),(1.05,960,540),bg='rach_sang'),'ngay_nuoc','am')]
    # Chia phần hồi tưởng dài bằng một cận cảnh không làm lệch lời.
    if M.tong-k>5.6:cuts.append((k+(M.tong-k)*.5,goc(rach,(1.2,1060,610),(1.3,1060,610),bg='rach_sang'),'ngay_nuoc','am'))
    if any(y[0]<=x[0] for x,y in zip(cuts,cuts[1:])): raise ValueError('Cần kiểm tra lại mốc ASR mở đầu')
    return cuts
def tieng(M):
    a=M.cau('Nhưng trên vách');d=M.cau('Cái bóng sau');e=M.cau('Rồi nó đưa');g=M.chu('khăn',e+.2);k=M.cau('Chuyện bắt đầu')
    return [('cloth_cc0',0,.08,.45),('tram',.12,.08,0),('creak_cc0',a+.2,.07,.35),('creak_cc0',d+.25,.05,.5),('whoosh',e+.15,.05,.35),('cloth_cc0',g,.09,.35),('cheo',k+.4,.045,-.35)]
def ma(M):return []
def chu_man(M):
    t=M.cau('Chị Hai.')+.5
    return [(t,t+4,['Truyện hư cấu, sáng tác để giải trí.','Không dành cho trẻ em.'],140)]
