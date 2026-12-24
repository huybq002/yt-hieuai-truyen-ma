"""Nền riêng của tập. Mỗi nền là một hàm trả (defs, svg) khổ 1920×1080, đăng ký vào N rồi chạy: tm.py nen <đoạn>
Đuôi 'mo' = nền đã làm mờ cho cận cảnh. Xem mẫu trong engine/nen.py (giengdem, bactrong…) và đồ vật trong engine/canh.py."""
from nen import *
def vidu():
    d=D+lg('t',[(0,'#1B2749'),(1,'#48667E')]); s=rect(0,0,W,H,'url(#t)')+rung(520,'#2B4550',5)+rect(0,560,W,520,'#44563C')
    return datdem(d,s,960,600)
N={}          # vd N=dict(vidu=vidu, vidumo=lambda: blur(*vidu(),9,'translate(960,540) scale(1.7) translate(-960,-560)'))
