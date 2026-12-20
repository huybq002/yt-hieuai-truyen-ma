"""Vẽ lại các bảng tra cứu trong assets/ (chạy sau khi thêm người/nền vào kho)."""
import os,sys
from nhanvat import *
from canh import D,rect
from ve import chup
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/assets/'; F="font-family=\"'Be Vietnam Pro'\" text-anchor=\"middle\""
def svg(w,h,s): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{D}</defs>{s}</svg>'
n=list(C); c=7; h=-(-len(n)//c); s=rect(0,0,280*c,540*h,'#E9DDC6')
for i,k in enumerate(n):
    x,y=140+280*(i%c),540*(i//c); s+=dat(k,x,y+440,.98)+f'<text x="{x}" y="{y+482}" {F} font-size="21" font-weight="700" fill="#2A1C12">{C[k]["ten"].replace(" (ma)","").replace(" (người kể)","")}</text><text x="{x}" y="{y+510}" {F} font-size="19" fill="#8A4A1E">{k}</text>'
chup(svg(280*c,540*h,s),G+'nhan-vat/bang-nhan-vat.png',280*c,540*h)
mt=['mo','cuoi','nham','to','buon','gian','gia']; mi=['thuong','cuoi','noi1','noi2','noi3','so','buon']; s=rect(0,0,1960,900,'#E9DDC6')
for i,(a,b) in enumerate(zip(mt,mi)):
    x=140+280*i; s+=f'<g transform="translate({x},170)">{dau("thanh",mat_=a,may_={"to":"lo","buon":"lo","gian":"gian","cuoi":"cuoi"}.get(a,"thuong"),mieng_=b)[0]}</g><text x="{x}" y="320" {F} font-size="22" font-weight="700" fill="#2A1C12">mat_={a}</text><text x="{x}" y="350" {F} font-size="20" fill="#8A4A1E">mieng_={b}</text>'
for i,(k,o,t) in enumerate((('thanh',dict(dang='ngoi'),"dang=ngoi"),('mot',dict(dang='quy',tt=(-12,-72),tp=(12,72)),"dang=quy, chắp tay"),('thanh',dict(tang=True),"tang=True (khăn tang)"),('mot',dict(ma=True),"ma=True (bị nhập)"),('dua',{},"la_ma (ma)"),('thanh',dict(nghieng=-11,tp=(-140,-20),phai_tren=True),"giơ tay: tp=(-140,-20)"),('thanh',dict(gia=True),"gia=True (nếp nhăn)"))): s+=dat(k,140+280*i,790,.95,**o)+f'<text x="{140+280*i}" y="845" {F} font-size="19" fill="#2A1C12">{t}</text>'
chup(svg(1960,900,s),G+'nhan-vat/bang-net-mat-dang.png',1960,900)
import subprocess
N=sorted(f for f in os.listdir(G+'nen') if f.endswith('.png')); w=480; hh=-(-len(N)//4); s=rect(0,0,w*4,310*hh,'#17100F'); import base64,tempfile
for i,f in enumerate(N):
    t=tempfile.mktemp(suffix='.jpg'); subprocess.run(['ffmpeg','-y','-v','error','-i',G+'nen/'+f,'-vf','scale=480:-1','-q:v','3',t]); b=base64.b64encode(open(t,'rb').read()).decode(); os.remove(t); x,y=w*(i%4),310*(i//4); s+=f'<image x="{x}" y="{y}" width="480" height="270" href="data:image/jpeg;base64,{b}"/><text x="{x+240}" y="{y+297}" {F} font-size="22" font-weight="700" fill="#FFEFC4">{f[:-4]}</text>'
chup(svg(w*4,310*hh,s),G+'nen/../bang-nen.png',w*4,310*hh); print('xong')
